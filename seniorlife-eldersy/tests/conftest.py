from datetime import datetime, timedelta, timezone

import pytest

from seniorlife.aplicacio import carregar_demo, crear_aplicacio
from seniorlife.contractes import Rellotge
from seniorlife.domini.entitats import (
    CONSTANTS,
    Dispositiu,
    Llindar,
    Medicament,
    NivellRisc,
)
from seniorlife.infraestructura.base_dades import BaseDades

INICI = datetime(2026, 12, 17, 8, 0, tzinfo=timezone.utc)


class RellotgeFals(Rellotge):
    def __init__(self) -> None:
        self.moment = INICI

    def ara(self) -> datetime:
        return self.moment

    def avancar(self, **temps) -> None:
        self.moment += timedelta(**temps)


@pytest.fixture
def rellotge():
    return RellotgeFals()


@pytest.fixture
def app(tmp_path, rellotge):
    cami = str(tmp_path / "prova.db")
    aplicacio = crear_aplicacio(cami, rellotge)
    carregar_demo(aplicacio, INICI)
    yield aplicacio
    BaseDades.instancia(cami).tancar()


MEDICACIO = [Medicament("Medicament A", "1 comprimit", ("08:00", "20:00"))]
LLINDARS = [
    Llindar("Freqüència cardíaca", "Repòs", 50, 110, NivellRisc.MITJA),
    Llindar("Oxigen en sang", "Crític", 90, 100, NivellRisc.ALT),
]


@pytest.fixture
def amb_cita(app):
    app.registre.iniciar("rosa")
    app.registre.acceptar_consentiment("rosa")
    app.registre.omplir_formulari("rosa", "rosa", "Hipertensió", "")
    app.registre.introduir_medicacio("rosa", "rosa", MEDICACIO)
    app.registre.concertar_cita("rosa", app.registre.dates_disponibles("rosa")[0].id)
    return app


@pytest.fixture
def actiu(amb_cita):
    app = amb_cita
    app.registre.configurar_seguiment("pascual", "rosa", LLINDARS, ["antonio"])
    app.monitoratge.vincular_dispositiu(
        Dispositiu("SN-1", "Polsera", "rosa", tuple(CONSTANTS), 0.5, 60)
    )
    app.registre.validar("pascual", "rosa")
    return app
