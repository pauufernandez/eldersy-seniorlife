"""Alertes (pregunta 9) i la seva fàbrica (patró Factory)."""

import secrets
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum

from .entitats import Llindar, Mesura, NivellRisc, Persona
from .errors import DadesInvalides

VALIDESA_CLAU = timedelta(hours=24)


class TipusAlerta(str, Enum):
    URGENCIES = "serveis d'urgència"
    PERSONAL_MEDIC = "personal mèdic"
    CUIDADOR = "cuidador"


@dataclass(frozen=True)
class Alerta(ABC):
    usuari: Persona
    mesura: Mesura
    llindar: Llindar
    risc: NivellRisc
    telefon: str
    destinatari_id: str
    creada: datetime

    tipus = None  # cada subclasse el defineix

    def __post_init__(self) -> None:
        if not self.telefon.strip():
            raise DadesInvalides("Una alerta necessita un telèfon de contacte.")

    @property
    def resum(self) -> str:
        return (
            f"{self.usuari.nom}: {self.mesura.constant} {self.mesura.text}, "
            f"fora del llindar «{self.llindar.nom}» "
            f"({self.llindar.minim:g}-{self.llindar.maxim:g})"
        )

    @abstractmethod
    def missatge(self) -> str:
        """Dades que s'envien al destinatari."""


@dataclass(frozen=True)
class AlertaUrgencies(Alerta):
    necessita_ambulancia: bool = True
    tipus = TipusAlerta.URGENCIES

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.risc is not NivellRisc.ALT:
            raise DadesInvalides("Una alerta d'urgències sempre és de nivell alt.")
        if not self.usuari.codi_historia_clinica:
            raise DadesInvalides("Falta el codi de la història clínica.")

    def missatge(self) -> str:
        ambulancia = "sí" if self.necessita_ambulancia else "no"
        return (
            f"{self.resum}. Ambulància: {ambulancia}. "
            f"Història clínica: {self.usuari.codi_historia_clinica}."
        )


@dataclass(frozen=True)
class AlertaPersonalMedic(Alerta):
    clau_acces: str = field(default_factory=lambda: secrets.token_urlsafe(16), repr=False)
    tipus = TipusAlerta.PERSONAL_MEDIC

    @property
    def caducitat(self) -> datetime:
        return self.creada + VALIDESA_CLAU

    def missatge(self) -> str:
        return f"{self.resum}. Clau d'accés (24 h): {self.clau_acces}"


@dataclass(frozen=True)
class AlertaCuidador(Alerta):
    tipus = TipusAlerta.CUIDADOR

    def missatge(self) -> str:
        return f"{self.resum}. Truca-li i comprova com està. Si no respon, avisa el 112."


class FabricaAlertes:
    """Únic lloc on es decideix quina classe d'alerta es crea."""

    _classes = {
        classe.tipus: classe for classe in (AlertaUrgencies, AlertaPersonalMedic, AlertaCuidador)
    }

    @classmethod
    def crear(cls, tipus: TipusAlerta, **dades) -> Alerta:
        try:
            classe = cls._classes[tipus]
        except KeyError:
            raise DadesInvalides(f"Tipus d'alerta desconegut: {tipus}") from None
        return classe(**dades)
