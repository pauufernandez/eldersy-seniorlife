"""RegistreMedic: agregat amb els estats i les regles del CU01."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

from .entitats import Llindar, Medicament
from .errors import AccesDenegat, DadesInvalides, EstatIncorrecte


class Estat(str, Enum):
    INICIAT = "pendent de consentiment"
    ESBORRANY = "esborrany"
    PENDENT_REVISIO = "pendent de revisió"
    PENDENT_PROVES = "pendent de validació (calen proves)"
    PENDENT_WEARABLE = "validat, pendent de wearable"
    ACTIU = "seguiment actiu"
    DESACTIVAT = "seguiment desactivat"


EN_REVISIO = (Estat.PENDENT_REVISIO, Estat.PENDENT_PROVES)
CONSENTIT = (Estat.ESBORRANY, *EN_REVISIO, Estat.PENDENT_WEARABLE, Estat.ACTIU)


@dataclass
class RegistreMedic:
    usuari_id: str
    estat: Estat = Estat.INICIAT
    malalties: str = ""
    historial: str = ""
    # None: encara no s'ha contestat. []: «Cap medicació».
    medicacio: list[Medicament] | None = None
    omplert_per: str | None = None
    confirmat: bool = False
    sanitari_id: str | None = None
    cita: datetime | None = None
    motiu_proves: str = ""
    llindars: list[Llindar] = field(default_factory=list)
    cuidadors: list[str] = field(default_factory=list)

    # ---------------------------------------------------- persona gran
    def acceptar_consentiment(self) -> None:
        self._exigir(Estat.INICIAT, Estat.DESACTIVAT)
        self.estat = Estat.ESBORRANY
        # Després d'una retirada cal tornar a revisar les dades i la configuració.
        self.confirmat = False
        self.llindars, self.cuidadors = [], []

    def omplir_formulari(self, autor_id: str, malalties: str, historial: str) -> None:
        self._exigir(Estat.ESBORRANY)
        if not malalties.strip():
            raise DadesInvalides("Indica les malalties conegudes o escriu «Cap».")
        self.malalties, self.historial = malalties.strip(), historial.strip()
        self._anotar_autor(autor_id)

    def introduir_medicacio(self, autor_id: str, medicaments: list[Medicament]) -> None:
        self._exigir(Estat.ESBORRANY)
        self.medicacio = _sense_repetits(medicaments)
        self._anotar_autor(autor_id)

    def confirmar_dades(self) -> None:
        """La persona gran revisa el que ha omplert un familiar."""
        self._exigir(Estat.ESBORRANY)
        self._exigir_complet()
        self.confirmat = True

    def comprovar_llest_per_cita(self) -> None:
        self._exigir(Estat.ESBORRANY, Estat.PENDENT_PROVES)
        self._exigir_complet()
        if not self.confirmat:
            raise EstatIncorrecte("La persona gran ha de revisar i confirmar les dades.")

    def programar_revisio(self, sanitari_id: str, cita: datetime) -> None:
        self.comprovar_llest_per_cita()
        self.sanitari_id, self.cita = sanitari_id, cita
        self.estat = Estat.PENDENT_REVISIO

    # ------------------------------------------------ personal sanitari
    def comprovar_sanitari(self, sanitari_id: str) -> None:
        if self.sanitari_id != sanitari_id:
            raise AccesDenegat("Aquest registre té assignat un altre professional.")

    def completar_dades(self, malalties: str, historial: str) -> None:
        self._exigir(*EN_REVISIO)
        if not malalties.strip():
            raise DadesInvalides("Les malalties conegudes no poden quedar buides.")
        self.malalties, self.historial = malalties.strip(), historial.strip()

    def modificar_posologia(self, medicaments: list[Medicament]) -> None:
        self._exigir(*EN_REVISIO)
        self.medicacio = _sense_repetits(medicaments)

    def configurar_seguiment(self, llindars: list[Llindar], cuidadors: list[str]) -> None:
        self._exigir(*EN_REVISIO)
        claus = [(ll.constant, ll.nom) for ll in llindars]
        if len(claus) != len(set(claus)):
            raise DadesInvalides("Hi ha dos llindars amb el mateix nom per a una constant.")
        self.llindars, self.cuidadors = list(llindars), list(dict.fromkeys(cuidadors))

    def demanar_proves(self, motiu: str) -> None:
        self._exigir(*EN_REVISIO)
        if not motiu.strip():
            raise DadesInvalides("Indica quines proves o quina informació falta.")
        self.motiu_proves = motiu.strip()
        self.estat = Estat.PENDENT_PROVES

    def validar(self, te_wearable: bool) -> None:
        self._exigir(Estat.PENDENT_REVISIO)
        if not self.llindars:
            raise DadesInvalides("Configura almenys un llindar abans de validar.")
        self.motiu_proves = ""
        self.estat = Estat.ACTIU if te_wearable else Estat.PENDENT_WEARABLE

    # ------------------------------------------------------- seguiment
    def wearable_vinculat(self) -> None:
        if self.estat is Estat.PENDENT_WEARABLE:
            self.estat = Estat.ACTIU

    def desactivar(self) -> None:
        self._exigir(*CONSENTIT)
        self.estat = Estat.DESACTIVAT

    @property
    def te_consentiment(self) -> bool:
        return self.estat in CONSENTIT

    @property
    def actiu(self) -> bool:
        return self.estat is Estat.ACTIU

    # --------------------------------------------------------- interns
    def _exigir(self, *estats: Estat) -> None:
        if self.estat not in estats:
            raise EstatIncorrecte(f"No es pot fer: el registre està «{self.estat.value}».")

    def _exigir_complet(self) -> None:
        if not self.malalties or self.medicacio is None:
            raise DadesInvalides("Falten dades del formulari o de la medicació.")

    def _anotar_autor(self, autor_id: str) -> None:
        self.omplert_per = autor_id
        self.confirmat = autor_id == self.usuari_id


def _sense_repetits(medicaments: list[Medicament]) -> list[Medicament]:
    noms = [m.nom.strip().lower() for m in medicaments]
    if len(noms) != len(set(noms)):
        raise DadesInvalides("Hi ha un medicament repetit.")
    return list(medicaments)
