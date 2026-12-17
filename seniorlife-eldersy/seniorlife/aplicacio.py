"""Arrel de composició: aquí, i només aquí, es trien les implementacions."""

from dataclasses import dataclass
from datetime import datetime, time, timedelta, timezone

from .contractes import Rellotge, RepositoriPersones
from .domini.entitats import Persona, Rol
from .infraestructura.avisos import BustiaAvisos, RellotgeSistema
from .infraestructura.base_dades import BaseDades
from .infraestructura.repositoris import (
    AgendaSQLite,
    MesuresSQLite,
    PermisosSQLite,
    PersonesSQLite,
    RegistresSQLite,
)
from .serveis.monitoratge import ServeiMonitoratge
from .serveis.permisos import ServeiPermisos
from .serveis.registre_medic import ServeiRegistreMedic


@dataclass(frozen=True)
class Aplicacio:
    persones: RepositoriPersones
    agenda: AgendaSQLite
    avisos: BustiaAvisos
    permisos: ServeiPermisos
    registre: ServeiRegistreMedic
    monitoratge: ServeiMonitoratge


def crear_aplicacio(cami_bd: str, rellotge: Rellotge | None = None) -> Aplicacio:
    rellotge = rellotge or RellotgeSistema()
    bd = BaseDades.instancia(cami_bd)
    persones, registres, agenda = PersonesSQLite(bd), RegistresSQLite(bd), AgendaSQLite(bd)
    mesures, avisos = MesuresSQLite(bd), BustiaAvisos(bd)
    permisos = ServeiPermisos(persones, registres, PermisosSQLite(bd), avisos, rellotge)
    registre = ServeiRegistreMedic(persones, registres, agenda, mesures, permisos, avisos, rellotge)
    monitoratge = ServeiMonitoratge(persones, registres, mesures, permisos, rellotge)
    monitoratge.subscriure(avisos)
    return Aplicacio(persones, agenda, avisos, permisos, registre, monitoratge)


def carregar_demo(app: Aplicacio, avui: datetime | None = None) -> None:
    """Persones i agenda fictícies. Es pot executar més d'una vegada."""
    for persona in (
        Persona("rosa", "Rosa Vidal", Rol.PERSONA_GRAN, "600000001", "HC-0001"),
        Persona("antonio", "Antonio Garcia", Rol.FAMILIAR, "600000002"),
        Persona("marta", "Marta Garcia", Rol.FAMILIAR, "600000003"),
        Persona("pascual", "Dr. Pascual Peña", Rol.SANITARI, "600000004"),
    ):
        app.persones.desar(persona)
    app.persones.vincular("rosa", "antonio")
    app.persones.vincular("rosa", "marta")
    avui = avui or datetime.now(timezone.utc)
    for dia in (1, 2, 3):
        data = (avui + timedelta(days=dia)).date()
        for hora in (9, 11, 16):
            app.agenda.afegir("pascual", datetime.combine(data, time(hora), timezone.utc))
