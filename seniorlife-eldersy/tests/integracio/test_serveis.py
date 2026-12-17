"""Tests d'integració: serveis amb repositoris SQLite reals."""

import pytest

from seniorlife.domini.alertes import (
    AlertaCuidador,
    AlertaPersonalMedic,
    AlertaUrgencies,
)
from seniorlife.domini.entitats import Dispositiu, Persona, Rol, TipusDada
from seniorlife.domini.errors import (
    AccesDenegat,
    DadesInvalides,
    EstatIncorrecte,
    NoTrobat,
)
from seniorlife.domini.registre_medic import Estat
from seniorlife.infraestructura.base_dades import BaseDades
from seniorlife.serveis.permisos import CalConfirmacio

from ..conftest import LLINDARS

FC = "Freqüència cardíaca"


# ------------------------------------------------------------------ CU01
def test_cami_principal_activa_el_seguiment(actiu):
    r = actiu.registre.consultar("pascual", "rosa")
    assert r.estat is Estat.ACTIU
    assert r.llindars == LLINDARS and r.cuidadors == ["antonio"]
    assert any("alertes" in a for a in actiu.avisos.llegir("antonio"))


def test_sense_wearable_queda_pendent_fins_que_es_vincula(amb_cita):
    app = amb_cita
    app.registre.configurar_seguiment("pascual", "rosa", LLINDARS, [])
    assert app.registre.validar("pascual", "rosa").estat is Estat.PENDENT_WEARABLE
    app.monitoratge.vincular_dispositiu(Dispositiu("SN-9", "P", "rosa", (FC,), 0.5, 60))
    assert app.registre.consultar("pascual", "rosa").estat is Estat.ACTIU


def test_una_franja_no_es_pot_reservar_dues_vegades(amb_cita):
    app = amb_cita
    with pytest.raises(EstatIncorrecte):
        app.agenda.reservar(1, "rosa")


def test_no_es_pot_triar_una_franja_passada(app, rellotge):
    app.registre.iniciar("rosa")
    app.registre.acceptar_consentiment("rosa")
    app.registre.omplir_formulari("rosa", "rosa", "Cap", "")
    app.registre.introduir_medicacio("rosa", "rosa", [])
    franja = app.registre.dates_disponibles("rosa")[0]
    rellotge.avancar(days=30)
    assert app.registre.dates_disponibles("rosa") == []
    with pytest.raises(EstatIncorrecte):
        app.registre.concertar_cita("rosa", franja.id)


def test_si_calen_proves_es_pot_concertar_una_altra_cita(amb_cita):
    app = amb_cita
    app.registre.demanar_proves("pascual", "rosa", "Analítica")
    assert app.registre.consultar("pascual", "rosa").estat is Estat.PENDENT_PROVES
    with pytest.raises(EstatIncorrecte):
        app.registre.validar("pascual", "rosa")
    app.registre.concertar_cita("rosa", app.registre.dates_disponibles("rosa")[0].id)
    assert app.registre.consultar("pascual", "rosa").estat is Estat.PENDENT_REVISIO


def test_un_altre_metge_no_pot_veure_ni_validar(amb_cita):
    app = amb_cita
    app.persones.desar(Persona("joan", "Dr. Joan", Rol.SANITARI, "699"))
    for accio in (app.registre.consultar, app.registre.validar):
        with pytest.raises(AccesDenegat):
            accio("joan", "rosa")


def test_un_desconegut_no_pot_omplir_el_formulari(app):
    app.registre.iniciar("rosa")
    app.registre.acceptar_consentiment("rosa")
    app.persones.desar(Persona("eva", "Eva", Rol.FAMILIAR, "698"))
    with pytest.raises(AccesDenegat):
        app.registre.omplir_formulari("eva", "rosa", "Cap", "")


def test_el_cuidador_ha_de_ser_familiar_de_la_xarxa(amb_cita):
    with pytest.raises(NoTrobat):
        amb_cita.registre.configurar_seguiment("pascual", "rosa", LLINDARS, ["pascual"])


# ------------------------------------------------------- mesures i alertes
def test_mesura_normal_no_genera_alertes(actiu):
    assert actiu.monitoratge.rebre_mesura("SN-1", FC, (72,)) == []
    assert actiu.monitoratge.consultar("rosa", "rosa")[TipusDada.CONSTANTS][0].valors == (72,)


def test_risc_mitja_avisa_metge_i_cuidador(actiu):
    alertes = actiu.monitoratge.rebre_mesura("SN-1", FC, (130,))
    assert [type(a) for a in alertes] == [AlertaPersonalMedic, AlertaCuidador]
    assert "130 bpm" in actiu.avisos.llegir("antonio")[0]


def test_risc_alt_avisa_tambe_urgencies(actiu):
    alertes = actiu.monitoratge.rebre_mesura("SN-1", "Oxigen en sang", (82,))
    assert isinstance(alertes[-1], AlertaUrgencies)
    assert "HC-0001" in actiu.avisos.llegir("urgencies")[0]


def test_la_clau_caduca_a_les_24_hores(actiu, rellotge):
    clau = actiu.monitoratge.rebre_mesura("SN-1", FC, (130,))[0].clau_acces
    rellotge.avancar(hours=23, minutes=59)
    assert actiu.monitoratge.consultar_amb_clau("pascual", clau)
    with pytest.raises(AccesDenegat):
        actiu.monitoratge.consultar_amb_clau("antonio", clau)
    rellotge.avancar(minutes=1)
    with pytest.raises(AccesDenegat):
        actiu.monitoratge.consultar_amb_clau("pascual", clau)


def test_numero_de_serie_unic(actiu):
    with pytest.raises(DadesInvalides):
        actiu.monitoratge.vincular_dispositiu(Dispositiu("SN-1", "P", "rosa", (FC,), 0.5, 60))


# ------------------------------------------------------------ CU10 i CU11
def test_marta_no_te_permis_fins_que_la_rosa_l_hi_dona(actiu):
    with pytest.raises(AccesDenegat):
        actiu.monitoratge.consultar("marta", "rosa")
    actiu.permisos.modificar("rosa", "marta", {TipusDada.ACTIVITAT})
    assert set(actiu.monitoratge.consultar("marta", "rosa")) == {TipusDada.ACTIVITAT}


def test_cada_consulta_queda_a_l_historial(actiu):
    actiu.monitoratge.consultar("antonio", "rosa")
    ultim = actiu.permisos.accessos("rosa")[0]
    assert (ultim.persona_id, ultim.accio) == ("antonio", "Consulta: constants vitals")


def test_una_consulta_repetida_seguida_s_anota_un_cop(actiu, rellotge):
    def consultes():
        return [a for a in actiu.permisos.accessos("rosa") if a.persona_id == "antonio"]

    actiu.monitoratge.consultar("antonio", "rosa")
    actiu.monitoratge.consultar("antonio", "rosa")
    assert len(consultes()) == 1
    rellotge.avancar(minutes=6)
    actiu.monitoratge.consultar("antonio", "rosa")
    assert len(consultes()) == 2


def test_retirar_permisos_amb_alertes_demana_confirmacio(actiu):
    with pytest.raises(CalConfirmacio):
        actiu.permisos.modificar("rosa", "antonio", {TipusDada.SON})
    assert actiu.permisos.pot_veure("antonio", "rosa", TipusDada.CONSTANTS)
    actiu.permisos.modificar("rosa", "antonio", {TipusDada.SON}, confirmat=True)
    tipus = [type(a) for a in actiu.monitoratge.rebre_mesura("SN-1", FC, (130,))]
    assert AlertaCuidador not in tipus
    assert "Ha canviat qui rep les alertes." in actiu.avisos.llegir("pascual")[1]


def test_desactivar_tot_atura_mesures_i_accessos(actiu):
    with pytest.raises(CalConfirmacio):
        actiu.permisos.desactivar_tot("rosa")
    actiu.permisos.desactivar_tot("rosa", confirmat=True)
    with pytest.raises(EstatIncorrecte):
        actiu.monitoratge.rebre_mesura("SN-1", FC, (130,))
    for persona in ("antonio", "pascual"):
        with pytest.raises(AccesDenegat):
            actiu.monitoratge.consultar(persona, "rosa")
    with pytest.raises(AccesDenegat):
        actiu.registre.consultar("pascual", "rosa")


# ------------------------------------------------------------ persistència
def test_base_dades_es_unica_per_fitxer(tmp_path):
    cami = str(tmp_path / "u.db")
    bd = BaseDades.instancia(cami)
    assert BaseDades.instancia(cami) is bd
    bd.tancar()


def test_si_falla_desar_no_queden_canvis_parcials(actiu):
    from seniorlife.infraestructura.repositoris import RegistresSQLite

    repo = RegistresSQLite(actiu.avisos._bd)
    registre = repo.obtenir("rosa")
    registre.malalties, registre.cuidadors = "Canvi", ["no-existeix"]
    with pytest.raises(Exception):
        repo.desar(registre)
    assert repo.obtenir("rosa").malalties == "Hipertensió"
    assert repo.obtenir("rosa").llindars == LLINDARS
