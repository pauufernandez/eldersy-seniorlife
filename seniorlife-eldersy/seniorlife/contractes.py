"""Contractes entre capes. Els serveis només coneixen aquestes interfícies."""

from abc import ABC, abstractmethod
from datetime import datetime

from .domini.alertes import Alerta
from .domini.entitats import Acces, Dispositiu, Franja, Mesura, Persona, TipusDada
from .domini.registre_medic import RegistreMedic


class RepositoriPersones(ABC):
    @abstractmethod
    def obtenir(self, persona_id: str) -> Persona:
        """Retorna la persona. Llança NoTrobat si no existeix."""

    @abstractmethod
    def desar(self, persona: Persona) -> None: ...

    @abstractmethod
    def vincular(self, usuari_id: str, persona_id: str) -> None:
        """Afegeix una persona a la xarxa de l'usuari."""

    @abstractmethod
    def xarxa(self, usuari_id: str) -> list[Persona]: ...

    @abstractmethod
    def usuaris_de(self, persona_id: str) -> list[Persona]:
        """Persones grans que tenen aquesta persona a la xarxa."""


class RepositoriRegistres(ABC):
    @abstractmethod
    def obtenir(self, usuari_id: str) -> RegistreMedic:
        """Retorna el registre. Llança NoTrobat si no s'ha iniciat."""

    @abstractmethod
    def desar(self, registre: RegistreMedic) -> None:
        """Desa tot l'agregat o, si hi ha un error, no en desa res."""

    @abstractmethod
    def de_sanitari(self, sanitari_id: str) -> list[RegistreMedic]: ...


class AgendaSanitaria(ABC):
    @abstractmethod
    def franges_lliures(self, des_de: datetime) -> list[Franja]: ...

    @abstractmethod
    def reservar(self, franja_id: int, usuari_id: str) -> Franja:
        """Reserva de forma atòmica. Llança EstatIncorrecte si ja no és lliure."""

    @abstractmethod
    def afegir(self, sanitari_id: str, inici: datetime) -> None: ...


class RepositoriPermisos(ABC):
    @abstractmethod
    def obtenir(self, usuari_id: str, persona_id: str) -> set[TipusDada]: ...

    @abstractmethod
    def desar(self, usuari_id: str, persona_id: str, tipus: set[TipusDada]) -> None: ...

    @abstractmethod
    def esborrar_tots(self, usuari_id: str) -> None: ...

    @abstractmethod
    def anotar_acces(self, acces: Acces) -> None: ...

    @abstractmethod
    def accessos(self, usuari_id: str) -> list[Acces]:
        """Historial, de més recent a més antic."""


class RepositoriMesures(ABC):
    @abstractmethod
    def desar_dispositiu(self, dispositiu: Dispositiu) -> None:
        """Llança DadesInvalides si el número de sèrie ja existeix."""

    @abstractmethod
    def dispositiu(self, num_serie: str) -> Dispositiu: ...

    @abstractmethod
    def dispositius_de(self, usuari_id: str) -> list[Dispositiu]: ...

    @abstractmethod
    def desar_mesura(self, mesura: Mesura) -> None: ...

    @abstractmethod
    def mesures_de(self, usuari_id: str) -> list[Mesura]: ...

    @abstractmethod
    def desar_clau(self, resum_clau: str, usuari_id: str, caducitat: datetime) -> None: ...

    @abstractmethod
    def clau(self, resum_clau: str) -> tuple[str, datetime] | None:
        """Retorna (usuari_id, caducitat) o None."""


class Notificador(ABC):
    """Canal de sortida: trucada, SMS, notificació push..."""

    @abstractmethod
    def avisar(self, persona_id: str, text: str) -> None: ...


class ObservadorAlertes(ABC):
    """Observer: rep cada alerta que genera el servei de monitoratge."""

    @abstractmethod
    def alerta_generada(self, alerta: Alerta) -> None: ...


class Rellotge(ABC):
    @abstractmethod
    def ara(self) -> datetime:
        """Hora actual amb zona horària. Se substitueix als tests."""
