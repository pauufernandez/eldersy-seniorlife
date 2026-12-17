"""Entitats i objectes de valor (preguntes 8 i 9)."""

from dataclasses import dataclass
from datetime import datetime, time
from enum import Enum

from .errors import DadesInvalides


class Rol(str, Enum):
    PERSONA_GRAN = "persona gran"
    FAMILIAR = "familiar"
    SANITARI = "personal sanitari"


class TipusDada(str, Enum):
    """Categories sobre les quals la persona gran dona permís (CU10)."""

    ACTIVITAT = "activitat"
    SON = "son"
    CONSTANTS = "constants vitals"
    MEDICACIO = "medicació"


class NivellRisc(str, Enum):
    BAIX = "baix"
    MITJA = "mitjà"
    ALT = "alt"


@dataclass(frozen=True)
class Persona:
    id: str
    nom: str
    rol: Rol
    telefon: str
    codi_historia_clinica: str | None = None


@dataclass(frozen=True)
class ConstantVital:
    """Constant identificada pel nom. `valors` són els noms dels seus valors."""

    nom: str
    unitats: str
    tipus_dada: TipusDada
    valors: tuple[str, ...] = ("valor",)


CONSTANTS = {
    c.nom: c
    for c in (
        ConstantVital("Passos", "passos", TipusDada.ACTIVITAT),
        ConstantVital("Son", "h", TipusDada.SON),
        ConstantVital("Freqüència cardíaca", "bpm", TipusDada.CONSTANTS),
        ConstantVital("Oxigen en sang", "%", TipusDada.CONSTANTS),
        ConstantVital("Temperatura", "°C", TipusDada.CONSTANTS),
        ConstantVital("Pressió arterial", "mmHg", TipusDada.CONSTANTS, ("sistòlica", "diastòlica")),
    )
}


def obtenir_constant(nom: str) -> ConstantVital:
    try:
        return CONSTANTS[nom]
    except KeyError:
        raise DadesInvalides(f"Constant vital desconeguda: {nom}") from None


@dataclass(frozen=True)
class Medicament:
    nom: str
    dosi: str
    horaris: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.nom.strip() or not self.dosi.strip():
            raise DadesInvalides("Cada medicament necessita nom i dosi.")
        if not self.horaris:
            raise DadesInvalides(f"Falta l'horari de {self.nom}.")
        for hora in self.horaris:
            try:
                time.fromisoformat(hora)
            except ValueError:
                raise DadesInvalides(f"Horari incorrecte: {hora} (format HH:MM).") from None


@dataclass(frozen=True)
class Llindar:
    """Rang acceptat per a un dels valors d'una constant."""

    constant: str
    nom: str
    minim: float
    maxim: float
    risc: NivellRisc
    valor: str = "valor"

    def __post_init__(self) -> None:
        if self.valor not in obtenir_constant(self.constant).valors:
            raise DadesInvalides(f"{self.constant} no té el valor «{self.valor}».")
        # Escrit en positiu perquè un NaN també es rebutgi.
        if not self.minim < self.maxim:
            raise DadesInvalides(f"Llindar {self.nom}: el mínim ha de ser menor que el màxim.")

    def es_superat_per(self, mesura: "Mesura") -> bool:
        if mesura.constant != self.constant:
            return False
        posicio = obtenir_constant(self.constant).valors.index(self.valor)
        return not self.minim <= mesura.valors[posicio] <= self.maxim


@dataclass(frozen=True)
class Dispositiu:
    num_serie: str
    nom: str
    usuari_id: str
    constants: tuple[str, ...]
    potencia_w: float
    frequencia_s: int

    def __post_init__(self) -> None:
        if not self.num_serie.strip() or not self.nom.strip():
            raise DadesInvalides("El dispositiu necessita nom i número de sèrie.")
        if not self.constants:
            raise DadesInvalides("El dispositiu ha de monitoritzar almenys una constant.")
        for constant in self.constants:
            obtenir_constant(constant)
        if not self.potencia_w > 0 or self.frequencia_s <= 0:
            raise DadesInvalides("La potència i la freqüència han de ser positives.")


@dataclass(frozen=True)
class Mesura:
    num_serie: str
    usuari_id: str
    constant: str
    data_hora: datetime
    valors: tuple[float, ...]

    def __post_init__(self) -> None:
        constant = obtenir_constant(self.constant)
        if len(self.valors) != len(constant.valors):
            raise DadesInvalides(
                f"{self.constant} necessita {len(constant.valors)} valor(s): "
                + ", ".join(constant.valors)
            )
        if any(not 0 <= v < float("inf") for v in self.valors):
            raise DadesInvalides("Els valors han de ser números positius.")
        if self.data_hora.tzinfo is None:
            raise DadesInvalides("La data de la mesura ha d'incloure la zona horària.")

    @property
    def unitats(self) -> str:
        return obtenir_constant(self.constant).unitats

    @property
    def text(self) -> str:
        return "/".join(f"{v:g}" for v in self.valors) + f" {self.unitats}"


@dataclass(frozen=True)
class Franja:
    """Hora de l'agenda d'un professional sanitari."""

    id: int
    sanitari_id: str
    inici: datetime


@dataclass(frozen=True)
class Acces:
    """Entrada de l'historial que la persona gran pot consultar (CU11)."""

    usuari_id: str
    persona_id: str
    accio: str
    data_hora: datetime
