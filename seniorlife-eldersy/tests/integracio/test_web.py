"""Recorregut complet pels controladors, com faria un navegador."""

import pytest

from seniorlife.web import crear_web


class Navegador:
    def __init__(self, web, persona):
        self.client = web.test_client()
        self.client.get("/entrar")
        self.post("/entrar", persona=persona)

    def get(self, url):
        resposta = self.client.get(url, follow_redirects=True)
        return resposta.status_code, resposta.get_data(as_text=True)

    def post(self, url, **dades):
        with self.client.session_transaction() as sessio:
            dades["csrf"] = sessio["csrf"]
        return self.client.post(url, data=dades, follow_redirects=True).get_data(as_text=True)


@pytest.fixture
def web(app):
    return crear_web(app)


def test_recorregut_complet(web):
    rosa, metge, fill = (Navegador(web, p) for p in ("rosa", "pascual", "antonio"))
    assert "Consentiment" in rosa.get("/registre")[1]
    rosa.post("/registre/consentiment", accepta="si")
    assert "Escriu «nom; dosi; hores»" in fill.post(
        "/formulari/rosa", malalties="Cap", historial="", medicacio="res"
    )
    fill.post("/formulari/rosa", malalties="Cap", historial="", medicacio="A; 1; 08:00")
    assert "omplert un familiar" in rosa.get("/registre")[1]
    rosa.post("/registre/confirmar")
    assert "Cita confirmada: 18 Dec 2026, 10:00 CET" in rosa.post("/registre/cita", franja="1")

    assert "Rosa Vidal" in metge.get("/revisio/rosa")[1]
    metge.post(
        "/revisio/rosa/llindar",
        constant="Pressió arterial|sistòlica",
        nom="Alta",
        minim="90",
        maxim="140",
        risc="alt",
    )
    metge.post("/revisio/rosa/cuidadors", cuidador="antonio")
    assert "pendent de wearable" in metge.post("/revisio/rosa/validar")
    rosa.post("/dispositiu", num_serie="SN-7")
    assert "Alertes enviades: 3" in rosa.post(
        "/simular", constant="Pressió arterial", valors="180/85"
    )
    assert "180/85 mmHg" in fill.get("/")[1]
    assert "180/85 mmHg" in fill.get("/dades/rosa")[1]

    assert "Vols continuar?" in rosa.post("/permisos", accio="desactivar")
    assert "Canvis desats" in rosa.post("/permisos", accio="desactivar", confirmat="si")
    assert fill.get("/dades/rosa")[0] == 403


def test_cada_rol_nomes_entra_on_li_toca(web):
    assert Navegador(web, "antonio").get("/permisos")[0] == 403
    assert Navegador(web, "rosa").get("/revisio/rosa")[0] == 403
    assert Navegador(web, "marta").get("/dades/rosa")[0] == 403


def test_sense_sessio_va_a_entrar(web):
    assert "Qui ets?" in web.test_client().get("/", follow_redirects=True).get_data(as_text=True)


def test_un_formulari_sense_token_es_rebutja(web):
    client = web.test_client()
    client.get("/entrar")
    assert client.post("/entrar", data={"persona": "rosa"}).status_code == 400


def test_el_text_de_l_usuari_s_escapa(web):
    rosa = Navegador(web, "rosa")
    rosa.get("/registre")
    rosa.post("/registre/consentiment", accepta="si")
    rosa.post("/formulari/rosa", malalties="<script>x</script>", historial="", medicacio="")
    assert "<script>x" not in rosa.get("/registre")[1]
