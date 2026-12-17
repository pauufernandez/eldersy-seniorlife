"""CU08, CU09, CU15 i CU16: wearables, mesures i alertes."""

import hashlib

from ..contractes import (
    ObservadorAlertes,
    Rellotge,
    RepositoriMesures,
    RepositoriPersones,
    RepositoriRegistres,
)
from ..domini.alertes import Alerta, AlertaPersonalMedic, FabricaAlertes, TipusAlerta
from ..domini.entitats import (
    CONSTANTS,
    Dispositiu,
    Llindar,
    Mesura,
    NivellRisc,
    TipusDada,
)
from ..domini.errors import AccesDenegat, DadesInvalides, EstatIncorrecte
from ..domini.registre_medic import RegistreMedic
from .permisos import ServeiPermisos

TELEFON_URGENCIES = "112"


class ServeiMonitoratge:
    def __init__(
        self,
        persones: RepositoriPersones,
        registres: RepositoriRegistres,
        mesures: RepositoriMesures,
        permisos: ServeiPermisos,
        rellotge: Rellotge,
    ) -> None:
        self._persones = persones
        self._registres = registres
        self._mesures = mesures
        self._permisos = permisos
        self._rellotge = rellotge
        self._observadors: list[ObservadorAlertes] = []

    def subscriure(self, observador: ObservadorAlertes) -> None:
        self._observadors.append(observador)

    def vincular_dispositiu(self, dispositiu: Dispositiu) -> None:
        registre = self._registres.obtenir(dispositiu.usuari_id)
        if not registre.te_consentiment:
            raise EstatIncorrecte("Cal el consentiment abans de vincular un wearable.")
        self._mesures.desar_dispositiu(dispositiu)
        registre.wearable_vinculat()
        self._registres.desar(registre)

    def dispositius_de(self, usuari_id: str) -> list[Dispositiu]:
        return self._mesures.dispositius_de(usuari_id)

    def rebre_mesura(
        self, num_serie: str, constant: str, valors: tuple[float, ...]
    ) -> list[Alerta]:
        """Desa la mesura i retorna les alertes que ha generat."""
        dispositiu = self._mesures.dispositiu(num_serie)
        registre = self._registres.obtenir(dispositiu.usuari_id)
        if not registre.actiu:
            raise EstatIncorrecte("El seguiment no està actiu: la mesura no es desa.")
        if constant not in dispositiu.constants:
            raise DadesInvalides(f"{dispositiu.nom} no mesura {constant}.")
        mesura = Mesura(num_serie, dispositiu.usuari_id, constant, self._rellotge.ara(), valors)
        self._mesures.desar_mesura(mesura)

        alertes = [
            alerta
            for llindar in registre.llindars
            if llindar.es_superat_per(mesura)
            for alerta in self._crear_alertes(registre, mesura, llindar)
        ]
        for alerta in alertes:
            if isinstance(alerta, AlertaPersonalMedic):
                self._mesures.desar_clau(
                    _resum(alerta.clau_acces), registre.usuari_id, alerta.caducitat
                )
            for observador in self._observadors:
                observador.alerta_generada(alerta)
        return alertes

    def consultar(self, persona_id: str, usuari_id: str) -> dict[TipusDada, list[Mesura]]:
        """Mesures que la persona té permís per veure, agrupades per tipus."""
        tipus_visibles = [
            t
            for t in (TipusDada.ACTIVITAT, TipusDada.SON, TipusDada.CONSTANTS)
            if persona_id == usuari_id or self._permisos.pot_veure(persona_id, usuari_id, t)
        ]
        if not tipus_visibles:
            raise AccesDenegat("No tens permís per veure les dades d'aquesta persona.")
        for tipus in tipus_visibles:
            self._permisos.autoritzar_consulta(persona_id, usuari_id, tipus)
        return self._agrupar(usuari_id, tipus_visibles)

    def consultar_amb_clau(self, persona_id: str, clau: str) -> dict[TipusDada, list[Mesura]]:
        """Accés del personal mèdic amb la clau temporal d'una alerta."""
        trobada = self._mesures.clau(_resum(clau))
        if trobada is None or self._rellotge.ara() >= trobada[1]:
            raise AccesDenegat("La clau no és correcta o ha caducat.")
        usuari_id = trobada[0]
        registre = self._registres.obtenir(usuari_id)
        registre.comprovar_sanitari(persona_id)
        return self.consultar(persona_id, usuari_id)

    # --------------------------------------------------------- interns
    def _crear_alertes(
        self, registre: RegistreMedic, mesura: Mesura, llindar: Llindar
    ) -> list[Alerta]:
        usuari = self._persones.obtenir(registre.usuari_id)
        tipus_dada = CONSTANTS[mesura.constant].tipus_dada
        destinataris = [(TipusAlerta.PERSONAL_MEDIC, registre.sanitari_id)]
        destinataris += [(TipusAlerta.CUIDADOR, c) for c in registre.cuidadors]
        comunes = dict(
            usuari=usuari,
            mesura=mesura,
            llindar=llindar,
            risc=llindar.risc,
            creada=self._rellotge.ara(),
        )
        alertes = [
            FabricaAlertes.crear(
                tipus,
                telefon=self._persones.obtenir(persona_id).telefon,
                destinatari_id=persona_id,
                **comunes,
            )
            for tipus, persona_id in destinataris
            # Una persona sense permís tampoc no rep la dada dins d'una alerta.
            if self._permisos.pot_veure(persona_id, usuari.id, tipus_dada)
        ]
        if llindar.risc is NivellRisc.ALT:
            alertes.append(
                FabricaAlertes.crear(
                    TipusAlerta.URGENCIES,
                    telefon=TELEFON_URGENCIES,
                    destinatari_id="urgencies",
                    **comunes,
                )
            )
        return alertes

    def _agrupar(self, usuari_id: str, tipus: list[TipusDada]) -> dict[TipusDada, list[Mesura]]:
        resultat: dict[TipusDada, list[Mesura]] = {t: [] for t in tipus}
        for mesura in self._mesures.mesures_de(usuari_id):
            grup = CONSTANTS[mesura.constant].tipus_dada
            if grup in resultat:
                resultat[grup].append(mesura)
        return resultat


def _resum(clau: str) -> str:
    """Només es desa el resum: qui llegís la base de dades no tindria la clau."""
    return hashlib.sha256(clau.encode()).hexdigest()
