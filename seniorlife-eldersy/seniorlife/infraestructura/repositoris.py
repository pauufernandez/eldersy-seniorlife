"""Repositoris SQLite. Implementen els contractes de persistència."""

import json
import sqlite3
from datetime import datetime, timezone

from ..contractes import (
    AgendaSanitaria,
    RepositoriMesures,
    RepositoriPermisos,
    RepositoriPersones,
    RepositoriRegistres,
)
from ..domini.entitats import (
    Acces,
    Dispositiu,
    Franja,
    Llindar,
    Medicament,
    Mesura,
    NivellRisc,
    Persona,
    Rol,
    TipusDada,
)
from ..domini.errors import DadesInvalides, EstatIncorrecte, NoTrobat
from ..domini.registre_medic import Estat, RegistreMedic
from .base_dades import BaseDades


def _a_text(moment: datetime) -> str:
    """Les dates es desen en UTC perquè l'ordre de text sigui l'ordre temporal."""
    return moment.astimezone(timezone.utc).isoformat(timespec="microseconds")


class PersonesSQLite(RepositoriPersones):
    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def obtenir(self, persona_id: str) -> Persona:
        files = self._bd.consultar("SELECT * FROM persones WHERE id = ?", persona_id)
        if not files:
            raise NoTrobat("Persona desconeguda.")
        return self._crear(files[0])

    def desar(self, persona: Persona) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT INTO persones VALUES (?, ?, ?, ?, ?) ON CONFLICT(id) DO UPDATE SET "
                "nom = excluded.nom, telefon = excluded.telefon, codi_hc = excluded.codi_hc",
                (
                    persona.id,
                    persona.nom,
                    persona.rol.value,
                    persona.telefon,
                    persona.codi_historia_clinica,
                ),
            )

    def vincular(self, usuari_id: str, persona_id: str) -> None:
        with self._bd.transaccio() as c:
            c.execute("INSERT OR IGNORE INTO xarxa VALUES (?, ?)", (usuari_id, persona_id))

    def xarxa(self, usuari_id: str) -> list[Persona]:
        return [
            self._crear(f)
            for f in self._bd.consultar(
                "SELECT p.* FROM persones p JOIN xarxa x ON x.persona_id = p.id "
                "WHERE x.usuari_id = ? ORDER BY p.nom",
                usuari_id,
            )
        ]

    def usuaris_de(self, persona_id: str) -> list[Persona]:
        return [
            self._crear(f)
            for f in self._bd.consultar(
                "SELECT p.* FROM persones p JOIN xarxa x ON x.usuari_id = p.id "
                "WHERE x.persona_id = ? ORDER BY p.nom",
                persona_id,
            )
        ]

    @staticmethod
    def _crear(f: sqlite3.Row) -> Persona:
        return Persona(f["id"], f["nom"], Rol(f["rol"]), f["telefon"], f["codi_hc"])


class RegistresSQLite(RepositoriRegistres):
    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def obtenir(self, usuari_id: str) -> RegistreMedic:
        files = self._bd.consultar("SELECT * FROM registres WHERE usuari_id = ?", usuari_id)
        if not files:
            raise NoTrobat("El registre mèdic encara no s'ha iniciat.")
        return self._crear(files[0])

    def de_sanitari(self, sanitari_id: str) -> list[RegistreMedic]:
        files = self._bd.consultar(
            "SELECT * FROM registres WHERE sanitari_id = ? ORDER BY cita", sanitari_id
        )
        return [self._crear(f) for f in files]

    def desar(self, r: RegistreMedic) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT INTO registres VALUES (?,?,?,?,?,?,?,?,?,?) "
                "ON CONFLICT(usuari_id) DO UPDATE SET estat = excluded.estat, "
                "malalties = excluded.malalties, historial = excluded.historial, "
                "medicacio_contestada = excluded.medicacio_contestada, "
                "omplert_per = excluded.omplert_per, confirmat = excluded.confirmat, "
                "sanitari_id = excluded.sanitari_id, cita = excluded.cita, "
                "motiu_proves = excluded.motiu_proves",
                (
                    r.usuari_id,
                    r.estat.value,
                    r.malalties,
                    r.historial,
                    r.medicacio is not None,
                    r.omplert_per,
                    r.confirmat,
                    r.sanitari_id,
                    _a_text(r.cita) if r.cita else None,
                    r.motiu_proves,
                ),
            )
            for taula in ("medicaments", "llindars", "cuidadors"):
                c.execute(f"DELETE FROM {taula} WHERE usuari_id = ?", (r.usuari_id,))
            c.executemany(
                "INSERT INTO medicaments VALUES (?,?,?,?)",
                [(r.usuari_id, m.nom, m.dosi, json.dumps(m.horaris)) for m in r.medicacio or []],
            )
            c.executemany(
                "INSERT INTO llindars VALUES (?,?,?,?,?,?,?)",
                [
                    (r.usuari_id, ll.constant, ll.nom, ll.minim, ll.maxim, ll.risc.value, ll.valor)
                    for ll in r.llindars
                ],
            )
            c.executemany(
                "INSERT INTO cuidadors VALUES (?,?)", [(r.usuari_id, p) for p in r.cuidadors]
            )

    def _crear(self, f: sqlite3.Row) -> RegistreMedic:
        uid = f["usuari_id"]
        medicacio = [
            Medicament(m["nom"], m["dosi"], tuple(json.loads(m["horaris"])))
            for m in self._bd.consultar(
                "SELECT * FROM medicaments WHERE usuari_id = ? ORDER BY rowid", uid
            )
        ]
        llindars = [
            Llindar(
                x["constant"], x["nom"], x["minim"], x["maxim"], NivellRisc(x["risc"]), x["valor"]
            )
            for x in self._bd.consultar(
                "SELECT * FROM llindars WHERE usuari_id = ? ORDER BY rowid", uid
            )
        ]
        cuidadors = [
            x["persona_id"]
            for x in self._bd.consultar(
                "SELECT * FROM cuidadors WHERE usuari_id = ? ORDER BY rowid", uid
            )
        ]
        return RegistreMedic(
            usuari_id=uid,
            estat=Estat(f["estat"]),
            malalties=f["malalties"],
            historial=f["historial"],
            medicacio=medicacio if f["medicacio_contestada"] else None,
            omplert_per=f["omplert_per"],
            confirmat=bool(f["confirmat"]),
            sanitari_id=f["sanitari_id"],
            cita=datetime.fromisoformat(f["cita"]) if f["cita"] else None,
            motiu_proves=f["motiu_proves"],
            llindars=llindars,
            cuidadors=cuidadors,
        )


class AgendaSQLite(AgendaSanitaria):
    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def afegir(self, sanitari_id: str, inici: datetime) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT OR IGNORE INTO franges (sanitari_id, inici) VALUES (?, ?)",
                (sanitari_id, _a_text(inici)),
            )

    def franges_lliures(self, des_de: datetime) -> list[Franja]:
        return [
            self._crear(f)
            for f in self._bd.consultar(
                "SELECT * FROM franges WHERE usuari_id IS NULL AND inici > ? ORDER BY inici",
                _a_text(des_de),
            )
        ]

    def reservar(self, franja_id: int, usuari_id: str) -> Franja:
        with self._bd.transaccio() as c:
            canvi = c.execute(
                "UPDATE franges SET usuari_id = ? WHERE id = ? AND usuari_id IS NULL",
                (usuari_id, franja_id),
            )
            if canvi.rowcount == 0:
                raise EstatIncorrecte("Aquesta hora ja no està disponible. Tria'n una altra.")
        return self._crear(self._bd.consultar("SELECT * FROM franges WHERE id = ?", franja_id)[0])

    @staticmethod
    def _crear(f: sqlite3.Row) -> Franja:
        return Franja(f["id"], f["sanitari_id"], datetime.fromisoformat(f["inici"]))


class PermisosSQLite(RepositoriPermisos):
    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def obtenir(self, usuari_id: str, persona_id: str) -> set[TipusDada]:
        return {
            TipusDada(f["tipus"])
            for f in self._bd.consultar(
                "SELECT tipus FROM permisos WHERE usuari_id = ? AND persona_id = ?",
                usuari_id,
                persona_id,
            )
        }

    def desar(self, usuari_id: str, persona_id: str, tipus: set[TipusDada]) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "DELETE FROM permisos WHERE usuari_id = ? AND persona_id = ?",
                (usuari_id, persona_id),
            )
            c.executemany(
                "INSERT INTO permisos VALUES (?, ?, ?)",
                [(usuari_id, persona_id, t.value) for t in tipus],
            )

    def esborrar_tots(self, usuari_id: str) -> None:
        with self._bd.transaccio() as c:
            c.execute("DELETE FROM permisos WHERE usuari_id = ?", (usuari_id,))

    def anotar_acces(self, acces: Acces) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT INTO accessos (usuari_id, persona_id, accio, data_hora) VALUES (?,?,?,?)",
                (acces.usuari_id, acces.persona_id, acces.accio, _a_text(acces.data_hora)),
            )

    def accessos(self, usuari_id: str) -> list[Acces]:
        return [
            Acces(
                f["usuari_id"],
                f["persona_id"],
                f["accio"],
                datetime.fromisoformat(f["data_hora"]),
            )
            for f in self._bd.consultar(
                "SELECT * FROM accessos WHERE usuari_id = ? ORDER BY id DESC", usuari_id
            )
        ]


class MesuresSQLite(RepositoriMesures):
    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def desar_dispositiu(self, d: Dispositiu) -> None:
        try:
            with self._bd.transaccio() as c:
                c.execute(
                    "INSERT INTO dispositius VALUES (?,?,?,?,?,?)",
                    (
                        d.num_serie,
                        d.nom,
                        d.usuari_id,
                        json.dumps(d.constants),
                        d.potencia_w,
                        d.frequencia_s,
                    ),
                )
        except sqlite3.IntegrityError:
            raise DadesInvalides("Aquest número de sèrie ja està registrat.") from None

    def dispositiu(self, num_serie: str) -> Dispositiu:
        files = self._bd.consultar("SELECT * FROM dispositius WHERE num_serie = ?", num_serie)
        if not files:
            raise NoTrobat("Dispositiu desconegut.")
        return self._crear_dispositiu(files[0])

    def dispositius_de(self, usuari_id: str) -> list[Dispositiu]:
        files = self._bd.consultar("SELECT * FROM dispositius WHERE usuari_id = ?", usuari_id)
        return [self._crear_dispositiu(f) for f in files]

    def desar_mesura(self, m: Mesura) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT INTO mesures (num_serie, usuari_id, constant, data_hora, valors) "
                "VALUES (?,?,?,?,?)",
                (m.num_serie, m.usuari_id, m.constant, _a_text(m.data_hora), json.dumps(m.valors)),
            )

    def mesures_de(self, usuari_id: str) -> list[Mesura]:
        return [
            Mesura(
                f["num_serie"],
                f["usuari_id"],
                f["constant"],
                datetime.fromisoformat(f["data_hora"]),
                tuple(json.loads(f["valors"])),
            )
            for f in self._bd.consultar(
                "SELECT * FROM mesures WHERE usuari_id = ? ORDER BY data_hora DESC, id DESC",
                usuari_id,
            )
        ]

    def desar_clau(self, resum_clau: str, usuari_id: str, caducitat: datetime) -> None:
        with self._bd.transaccio() as c:
            c.execute(
                "INSERT INTO claus VALUES (?, ?, ?)", (resum_clau, usuari_id, _a_text(caducitat))
            )

    def clau(self, resum_clau: str) -> tuple[str, datetime] | None:
        files = self._bd.consultar("SELECT * FROM claus WHERE resum = ?", resum_clau)
        if not files:
            return None
        return files[0]["usuari_id"], datetime.fromisoformat(files[0]["caducitat"])

    @staticmethod
    def _crear_dispositiu(f: sqlite3.Row) -> Dispositiu:
        return Dispositiu(
            f["num_serie"],
            f["nom"],
            f["usuari_id"],
            tuple(json.loads(f["constants"])),
            f["potencia_w"],
            f["frequencia_s"],
        )
