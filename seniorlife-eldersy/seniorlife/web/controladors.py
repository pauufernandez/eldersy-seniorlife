"""Controladors (MVC): llegeixen el formulari, criden el servei i trien la vista."""

import secrets
from datetime import datetime
from functools import wraps
from zoneinfo import ZoneInfo

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from ..aplicacio import Aplicacio
from ..domini.entitats import (
    CONSTANTS,
    Dispositiu,
    Llindar,
    Medicament,
    NivellRisc,
    Rol,
    TipusDada,
)
from ..domini.errors import DadesInvalides, ErrorDomini, NoTrobat
from ..serveis.permisos import CalConfirmacio

MESOS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
PERSONES_DEMO = ("rosa", "antonio", "marta", "pascual")

bp = Blueprint("web", __name__)


def app() -> Aplicacio:
    return current_app.config["SENIORLIFE"]


@bp.app_template_filter("data")
def format_data(moment: datetime) -> str:
    """Format demanat a la pregunta 8: dia, mes amb tres lletres, any i zona horària."""
    local = moment.astimezone(ZoneInfo("Europe/Madrid"))
    return f"{local.day} {MESOS[local.month - 1]} {local.year}, {local:%H:%M} {local.tzname()}"


@bp.before_app_request
def preparar_peticio() -> None:
    if request.endpoint == "static":
        return
    session.setdefault("csrf", secrets.token_urlsafe(16))
    if request.method == "POST" and not secrets.compare_digest(
        request.form.get("csrf", "").encode(), session["csrf"].encode()
    ):
        abort(400, "Formulari caducat. Torna a carregar la pàgina.")
    g.persona = app().persones.obtenir(session["persona"]) if "persona" in session else None


@bp.app_errorhandler(ErrorDomini)
def error_domini(error: ErrorDomini):
    """Qualsevol regla incomplerta torna a la pàgina anterior amb el motiu."""
    if request.method == "POST":
        flash(str(error), "error")
        return redirect(url_for("web.inici"))
    return render_template("error.html", missatge=str(error)), 403


def amb_rol(*rols: Rol):
    def decorador(vista):
        @wraps(vista)
        def protegida(*args, **kwargs):
            if g.persona is None:
                return redirect(url_for("web.entrar"))
            if g.persona.rol not in rols:
                abort(403)
            return vista(*args, **kwargs)

        return protegida

    return decorador


# ------------------------------------------------------------------ accés
@bp.route("/entrar", methods=["GET", "POST"])
def entrar():
    """Accés de demostració, sense contrasenya. No és apte per a producció."""
    if request.method == "POST":
        if request.form.get("persona") not in PERSONES_DEMO:
            abort(400)
        session["persona"] = request.form["persona"]
        return redirect(url_for("web.inici"))
    return render_template(
        "entrar.html", persones=[app().persones.obtenir(p) for p in PERSONES_DEMO]
    )


@bp.post("/sortir")
def sortir():
    session.clear()
    return redirect(url_for("web.entrar"))


@bp.get("/")
@amb_rol(*Rol)
def inici():
    if g.persona.rol is Rol.PERSONA_GRAN:
        return render_template("inici.html", avisos=app().avisos.llegir(g.persona.id))
    registres = []
    if g.persona.rol is Rol.SANITARI:
        registres = app().registre.pendents(g.persona.id)
    return render_template(
        "inici_professional.html",
        avisos=app().avisos.llegir(g.persona.id),
        usuaris=app().persones.usuaris_de(g.persona.id),
        registres=registres,
    )


# ---------------------------------------------- CU01, part de la persona gran
@bp.get("/registre")
@amb_rol(Rol.PERSONA_GRAN)
def registre():
    r = app().registre.iniciar(g.persona.id)
    try:
        dates = app().registre.dates_disponibles(g.persona.id)
    except ErrorDomini:
        dates = None
    return render_template("registre.html", r=r, dates=dates, text_medicacio=_a_linies(r.medicacio))


@bp.post("/registre/consentiment")
@amb_rol(Rol.PERSONA_GRAN)
def consentiment():
    if request.form.get("accepta") == "si":
        app().registre.acceptar_consentiment(g.persona.id)
        return redirect(url_for("web.registre"))
    flash("No s'ha activat el registre mèdic.")
    return redirect(url_for("web.inici"))


@bp.route("/formulari/<usuari_id>", methods=["GET", "POST"])
@amb_rol(Rol.PERSONA_GRAN, Rol.FAMILIAR)
def formulari(usuari_id: str):
    dades = {"malalties": "", "historial": "", "medicacio": ""}
    if request.method == "POST":
        dades = {camp: request.form.get(camp, "") for camp in dades}
        try:
            medicaments = _llegir_medicacio(dades["medicacio"])
            app().registre.omplir_formulari(
                g.persona.id, usuari_id, dades["malalties"], dades["historial"]
            )
            app().registre.introduir_medicacio(g.persona.id, usuari_id, medicaments)
        except DadesInvalides as error:
            flash(str(error), "error")
        else:
            flash("Dades desades.")
            desti = "web.registre" if g.persona.id == usuari_id else "web.inici"
            return redirect(url_for(desti))
    elif g.persona.id == usuari_id:
        r = app().registre.iniciar(usuari_id)
        dades = {
            "malalties": r.malalties,
            "historial": r.historial,
            "medicacio": _a_linies(r.medicacio),
        }
    return render_template("formulari.html", usuari_id=usuari_id, dades=dades)


@bp.post("/registre/confirmar")
@amb_rol(Rol.PERSONA_GRAN)
def confirmar():
    app().registre.confirmar_dades(g.persona.id)
    return redirect(url_for("web.registre"))


@bp.post("/registre/cita")
@amb_rol(Rol.PERSONA_GRAN)
def cita():
    franja = app().registre.concertar_cita(g.persona.id, _enter(request.form.get("franja")))
    flash(f"Cita confirmada: {format_data(franja.inici)}.")
    return redirect(url_for("web.registre"))


# ------------------------------------------------ CU01, part del professional
@bp.get("/revisio/<usuari_id>")
@amb_rol(Rol.SANITARI)
def revisio(usuari_id: str):
    r = app().registre.consultar(g.persona.id, usuari_id)
    familiars = [p for p in app().persones.xarxa(usuari_id) if p.rol is Rol.FAMILIAR]
    return render_template(
        "revisio.html",
        r=r,
        usuari=app().persones.obtenir(usuari_id),
        familiars=familiars,
        valors=[(c.nom, v, c.unitats) for c in CONSTANTS.values() for v in c.valors],
        riscos=list(NivellRisc),
        text_medicacio=_a_linies(r.medicacio),
    )


@bp.post("/revisio/<usuari_id>/<accio>")
@amb_rol(Rol.SANITARI)
def accio_revisio(usuari_id: str, accio: str):
    servei, jo, f = app().registre, g.persona.id, request.form
    try:
        if accio == "dades":
            medicaments = _llegir_medicacio(f.get("medicacio", ""))
            servei.completar_dades(jo, usuari_id, f.get("malalties", ""), f.get("historial", ""))
            if medicaments != servei.consultar(jo, usuari_id).medicacio:
                servei.modificar_posologia(jo, usuari_id, medicaments)
            flash("Dades actualitzades.")
        elif accio == "llindar":
            r = servei.consultar(jo, usuari_id)
            constant, _, valor = f.get("constant", "").partition("|")
            nou = Llindar(
                constant,
                f.get("nom", "").strip() or "General",
                _real(f.get("minim")),
                _real(f.get("maxim")),
                NivellRisc(f.get("risc", "mitjà")),
                valor or "valor",
            )
            servei.configurar_seguiment(jo, usuari_id, [*r.llindars, nou], r.cuidadors)
        elif accio == "cuidadors":
            r = servei.consultar(jo, usuari_id)
            servei.configurar_seguiment(jo, usuari_id, r.llindars, f.getlist("cuidador"))
            flash("Cuidadors desats.")
        elif accio == "proves":
            servei.demanar_proves(jo, usuari_id, f.get("motiu", ""))
            flash("S'ha demanat una altra cita.")
        elif accio == "validar":
            flash(f"Perfil: {servei.validar(jo, usuari_id).estat.value}.")
        else:
            abort(404)
    except (DadesInvalides, NoTrobat) as error:
        flash(str(error), "error")
    return redirect(url_for("web.revisio", usuari_id=usuari_id))


# ------------------------------------------------------------- CU10 i CU11
@bp.route("/permisos", methods=["GET", "POST"])
@amb_rol(Rol.PERSONA_GRAN)
def permisos():
    confirmacio = None
    if request.method == "POST":
        f = request.form
        confirmat = f.get("confirmat") == "si"
        try:
            if f.get("accio") == "desactivar":
                app().permisos.desactivar_tot(g.persona.id, confirmat)
            else:
                tipus = {t for t in TipusDada if t.value in f.getlist("tipus")}
                app().permisos.modificar(g.persona.id, f.get("persona", ""), tipus, confirmat)
        except CalConfirmacio as avis:
            camps = [(k, v) for k, v in f.items(multi=True) if k not in ("csrf", "confirmat")]
            confirmacio = {"text": str(avis), "camps": camps}
        else:
            flash("Canvis desats.")
            return redirect(url_for("web.permisos"))
    accessos = app().permisos.accessos(g.persona.id)
    return render_template(
        "permisos.html",
        files=app().permisos.qui_em_monitoritza(g.persona.id),
        tipus=list(TipusDada),
        ultims={a.persona_id: a for a in reversed(accessos)},
        accessos=[(a, app().persones.obtenir(a.persona_id).nom) for a in accessos[:10]],
        confirmacio=confirmacio,
    )


# ---------------------------------------------------- CU08, CU09, CU15 i CU16
@bp.get("/dades/<usuari_id>")
@amb_rol(*Rol)
def dades(usuari_id: str):
    return render_template(
        "dades.html",
        usuari=app().persones.obtenir(usuari_id),
        grups=app().monitoratge.consultar(g.persona.id, usuari_id),
        constants=CONSTANTS.values(),
    )


@bp.post("/clau")
@amb_rol(Rol.SANITARI)
def clau():
    grups = app().monitoratge.consultar_amb_clau(g.persona.id, request.form.get("clau", "").strip())
    return render_template("dades.html", usuari=None, grups=grups, constants=())


@bp.post("/dispositiu")
@amb_rol(Rol.PERSONA_GRAN)
def dispositiu():
    app().monitoratge.vincular_dispositiu(
        Dispositiu(
            num_serie=request.form.get("num_serie", "").strip(),
            nom="Polsera de demostració",
            usuari_id=g.persona.id,
            constants=tuple(CONSTANTS),
            potencia_w=0.5,
            frequencia_s=60,
        )
    )
    flash("Wearable vinculat.")
    return redirect(url_for("web.dades", usuari_id=g.persona.id))


@bp.post("/simular")
@amb_rol(Rol.PERSONA_GRAN)
def simular():
    """Fa de wearable: només es poden simular mesures del dispositiu propi."""
    meus = app().monitoratge.dispositius_de(g.persona.id)
    if not meus:
        raise NoTrobat("Primer has de vincular un wearable.")
    valors = tuple(_real(v) for v in request.form.get("valors", "").split("/"))
    alertes = app().monitoratge.rebre_mesura(
        meus[0].num_serie, request.form.get("constant", ""), valors
    )
    flash(f"Mesura desada. Alertes enviades: {len(alertes)}.")
    return redirect(url_for("web.dades", usuari_id=g.persona.id))


# ---------------------------------------------------------------- interns
def _llegir_medicacio(text: str) -> list[Medicament]:
    """Una línia per medicament: nom; dosi; hores separades per comes."""
    medicaments = []
    for linia in filter(None, (x.strip() for x in text.splitlines())):
        parts = [p.strip() for p in linia.split(";")]
        if len(parts) != 3:
            raise DadesInvalides(f"Escriu «nom; dosi; hores». Revisa: {linia}")
        hores = tuple(h.strip() for h in parts[2].split(",") if h.strip())
        medicaments.append(Medicament(parts[0], parts[1], hores))
    return medicaments


def _a_linies(medicacio: list[Medicament] | None) -> str:
    return "\n".join(f"{m.nom}; {m.dosi}; {', '.join(m.horaris)}" for m in medicacio or [])


def _real(text: str | None) -> float:
    try:
        return float((text or "").strip().replace(",", "."))
    except ValueError:
        raise DadesInvalides("Cal escriure un número.") from None


def _enter(text: str | None) -> int:
    try:
        return int(text or "")
    except ValueError:
        raise DadesInvalides("Tria una de les dates.") from None
