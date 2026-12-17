"""Canals d'avís. En aquesta versió les trucades i els SMS són simulats."""

from datetime import datetime, timezone

from ..contractes import Notificador, ObservadorAlertes, Rellotge
from ..domini.alertes import Alerta
from .base_dades import BaseDades


class BustiaAvisos(Notificador, ObservadorAlertes):
    """Desa els avisos a la bústia de cada persona, sense trucar de debò."""

    def __init__(self, bd: BaseDades) -> None:
        self._bd = bd

    def avisar(self, persona_id: str, text: str) -> None:
        with self._bd.transaccio() as c:
            c.execute("INSERT INTO avisos (persona_id, text) VALUES (?, ?)", (persona_id, text))

    def alerta_generada(self, alerta: Alerta) -> None:
        self.avisar(
            alerta.destinatari_id,
            f"[Risc {alerta.risc.value}] (trucada simulada al {alerta.telefon}) "
            + alerta.missatge(),
        )

    def llegir(self, persona_id: str) -> list[str]:
        return [
            f["text"]
            for f in self._bd.consultar(
                "SELECT text FROM avisos WHERE persona_id = ? ORDER BY id DESC", persona_id
            )
        ]


class RellotgeSistema(Rellotge):
    def ara(self) -> datetime:
        return datetime.now(timezone.utc)
