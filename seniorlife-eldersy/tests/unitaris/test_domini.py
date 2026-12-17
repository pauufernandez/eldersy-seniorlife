"""Tests unitaris: només domini, sense base de dades ni web."""

from datetime import timedelta

import pytest

from seniorlife.domini.alertes import (
    AlertaPersonalMedic,
    AlertaUrgencies,
    FabricaAlertes,
    TipusAlerta,
)
from seniorlife.domini.entitats import (
    Dispositiu,
    Llindar,
    Medicament,
    Mesura,
    NivellRisc,
    Persona,
    Rol,
)
from seniorlife.domini.errors import DadesInvalides, EstatIncorrecte
from seniorlife.domini.registre_medic import Estat, RegistreMedic

from ..conftest import INICI

ROSA = Persona("rosa", "Rosa", Rol.PERSONA_GRAN, "600", "HC-1")
FC = "Freqüència cardíaca"


def mesura(constant=FC, *valors):
    return Mesura("SN-1", "rosa", constant, INICI, valors)


@pytest.mark.parametrize("valor, superat", [(49.9, True), (50, False), (110, False), (110.1, True)])
def test_el_llindar_inclou_els_extrems(valor, superat):
    llindar = Llindar(FC, "Repòs", 50, 110, NivellRisc.MITJA)
    assert llindar.es_superat_per(mesura(FC, valor)) is superat


def test_el_llindar_diastolic_no_mira_el_valor_sistolic():
    llindar = Llindar("Pressió arterial", "D", 60, 90, NivellRisc.ALT, "diastòlica")
    assert not llindar.es_superat_per(mesura("Pressió arterial", 130, 80))
    assert llindar.es_superat_per(mesura("Pressió arterial", 130, 95))


@pytest.mark.parametrize("minim, maxim", [(10, 10), (11, 10), (float("nan"), 10)])
def test_llindar_amb_rang_incorrecte(minim, maxim):
    with pytest.raises(DadesInvalides):
        Llindar(FC, "x", minim, maxim, NivellRisc.BAIX)


@pytest.mark.parametrize("valors", [(), (1, 2), (-1,), (float("nan"),), (float("inf"),)])
def test_mesura_amb_valors_incorrectes(valors):
    with pytest.raises(DadesInvalides):
        mesura(FC, *valors)


def test_mesura_sense_zona_horaria():
    with pytest.raises(DadesInvalides):
        Mesura("SN-1", "rosa", FC, INICI.replace(tzinfo=None), (70,))


@pytest.mark.parametrize(
    "nom, dosi, hores", [("", "1", ("08:00",)), ("A", "1", ()), ("A", "1", ("25:00",))]
)
def test_medicament_incorrecte(nom, dosi, hores):
    with pytest.raises(DadesInvalides):
        Medicament(nom, dosi, hores)


def test_dispositiu_necessita_constants():
    with pytest.raises(DadesInvalides):
        Dispositiu("SN", "Polsera", "rosa", (), 0.5, 60)


def dades_alerta(risc=NivellRisc.ALT, usuari=ROSA):
    return dict(
        usuari=usuari,
        mesura=mesura(FC, 150),
        llindar=Llindar(FC, "Repòs", 50, 110, risc),
        risc=risc,
        telefon="112",
        destinatari_id="x",
        creada=INICI,
    )


def test_la_fabrica_crea_la_classe_adequada():
    alerta = FabricaAlertes.crear(TipusAlerta.URGENCIES, **dades_alerta())
    assert isinstance(alerta, AlertaUrgencies)
    assert "HC-1" in alerta.missatge() and "Ambulància: sí" in alerta.missatge()


def test_urgencies_nomes_amb_risc_alt():
    with pytest.raises(DadesInvalides):
        FabricaAlertes.crear(TipusAlerta.URGENCIES, **dades_alerta(NivellRisc.MITJA))


def test_urgencies_necessita_historia_clinica():
    sense = Persona("rosa", "Rosa", Rol.PERSONA_GRAN, "600")
    with pytest.raises(DadesInvalides):
        FabricaAlertes.crear(TipusAlerta.URGENCIES, **dades_alerta(usuari=sense))


def test_clau_medica_unica_i_valida_24_hores():
    a, b = (FabricaAlertes.crear(TipusAlerta.PERSONAL_MEDIC, **dades_alerta()) for _ in range(2))
    assert isinstance(a, AlertaPersonalMedic)
    assert a.clau_acces != b.clau_acces
    assert a.caducitat - a.creada == timedelta(hours=24)
    assert a.clau_acces not in repr(a)


def test_sense_consentiment_no_es_pot_omplir_el_formulari():
    with pytest.raises(EstatIncorrecte):
        RegistreMedic("rosa").omplir_formulari("rosa", "Cap", "")


def test_cap_medicacio_es_una_resposta_valida():
    r = RegistreMedic("rosa", Estat.ESBORRANY)
    r.omplir_formulari("rosa", "Cap", "")
    with pytest.raises(DadesInvalides):
        r.comprovar_llest_per_cita()
    r.introduir_medicacio("rosa", [])
    r.comprovar_llest_per_cita()


def test_les_dades_d_un_familiar_s_han_de_confirmar():
    r = RegistreMedic("rosa", Estat.ESBORRANY)
    r.omplir_formulari("antonio", "Cap", "")
    r.introduir_medicacio("antonio", [])
    with pytest.raises(EstatIncorrecte):
        r.comprovar_llest_per_cita()
    r.confirmar_dades()
    r.comprovar_llest_per_cita()


def test_no_es_valida_sense_llindars():
    with pytest.raises(DadesInvalides):
        RegistreMedic("rosa", Estat.PENDENT_REVISIO).validar(te_wearable=True)
