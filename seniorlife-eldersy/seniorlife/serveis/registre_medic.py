"""CU01: completar el registre mèdic."""

from ..contractes import (
    AgendaSanitaria,
    Notificador,
    Rellotge,
    RepositoriMesures,
    RepositoriPersones,
    RepositoriRegistres,
)
from ..domini.entitats import Franja, Llindar, Medicament, Rol, TipusDada
from ..domini.errors import AccesDenegat, EstatIncorrecte, NoTrobat
from ..domini.registre_medic import RegistreMedic
from .permisos import ServeiPermisos


class ServeiRegistreMedic:
    def __init__(
        self,
        persones: RepositoriPersones,
        registres: RepositoriRegistres,
        agenda: AgendaSanitaria,
        mesures: RepositoriMesures,
        permisos: ServeiPermisos,
        notificador: Notificador,
        rellotge: Rellotge,
    ) -> None:
        self._persones = persones
        self._registres = registres
        self._agenda = agenda
        self._mesures = mesures
        self._permisos = permisos
        self._notificador = notificador
        self._rellotge = rellotge

    # ---------------------------------------------------- persona gran
    def iniciar(self, usuari_id: str) -> RegistreMedic:
        if self._persones.obtenir(usuari_id).rol is not Rol.PERSONA_GRAN:
            raise AccesDenegat("Només la persona gran pot activar el seu registre mèdic.")
        try:
            return self._registres.obtenir(usuari_id)
        except NoTrobat:
            registre = RegistreMedic(usuari_id)
            self._registres.desar(registre)
            return registre

    def acceptar_consentiment(self, usuari_id: str) -> None:
        registre = self._registres.obtenir(usuari_id)
        registre.acceptar_consentiment()
        self._registres.desar(registre)
        self._permisos.anotar(usuari_id, usuari_id, "Consentiment de seguiment acceptat")

    def omplir_formulari(
        self, autor_id: str, usuari_id: str, malalties: str, historial: str
    ) -> None:
        registre = self._registre_editable(autor_id, usuari_id)
        registre.omplir_formulari(autor_id, malalties, historial)
        self._registres.desar(registre)

    def introduir_medicacio(
        self, autor_id: str, usuari_id: str, medicaments: list[Medicament]
    ) -> None:
        registre = self._registre_editable(autor_id, usuari_id)
        registre.introduir_medicacio(autor_id, medicaments)
        self._registres.desar(registre)

    def confirmar_dades(self, usuari_id: str) -> None:
        registre = self._registres.obtenir(usuari_id)
        registre.confirmar_dades()
        self._registres.desar(registre)

    def dates_disponibles(self, usuari_id: str) -> list[Franja]:
        self._registres.obtenir(usuari_id).comprovar_llest_per_cita()
        return self._agenda.franges_lliures(self._rellotge.ara())

    def concertar_cita(self, usuari_id: str, franja_id: int) -> Franja:
        registre = self._registres.obtenir(usuari_id)
        # Es comprova abans de reservar per no ocupar una hora que no es farà servir.
        registre.comprovar_llest_per_cita()
        lliures = {f.id for f in self._agenda.franges_lliures(self._rellotge.ara())}
        if franja_id not in lliures:
            raise EstatIncorrecte("Aquesta hora ja no està disponible. Tria'n una altra.")
        franja = self._agenda.reservar(franja_id, usuari_id)
        registre.programar_revisio(franja.sanitari_id, franja.inici)
        self._registres.desar(registre)
        self._persones.vincular(usuari_id, franja.sanitari_id)
        self._permisos.concedir_inicials(usuari_id, self._persones.obtenir(franja.sanitari_id))
        self._notificador.avisar(franja.sanitari_id, "Tens una nova revisió de registre mèdic.")
        return franja

    # ------------------------------------------------ personal sanitari
    def pendents(self, sanitari_id: str) -> list[RegistreMedic]:
        return [r for r in self._registres.de_sanitari(sanitari_id) if r.te_consentiment]

    def consultar(self, sanitari_id: str, usuari_id: str) -> RegistreMedic:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        self._permisos.autoritzar_consulta(sanitari_id, usuari_id, TipusDada.MEDICACIO)
        return registre

    def completar_dades(
        self, sanitari_id: str, usuari_id: str, malalties: str, historial: str
    ) -> None:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        registre.completar_dades(malalties, historial)
        self._registres.desar(registre)

    def modificar_posologia(
        self, sanitari_id: str, usuari_id: str, medicaments: list[Medicament]
    ) -> None:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        registre.modificar_posologia(medicaments)
        self._registres.desar(registre)
        self._permisos.anotar(usuari_id, sanitari_id, "Posologia modificada")

    def configurar_seguiment(
        self, sanitari_id: str, usuari_id: str, llindars: list[Llindar], cuidadors: list[str]
    ) -> None:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        familiars = {p.id for p in self._persones.xarxa(usuari_id) if p.rol is Rol.FAMILIAR}
        if not set(cuidadors) <= familiars:
            raise NoTrobat("Els cuidadors han de ser familiars de la xarxa de la persona.")
        registre.configurar_seguiment(llindars, cuidadors)
        self._registres.desar(registre)

    def demanar_proves(self, sanitari_id: str, usuari_id: str, motiu: str) -> None:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        registre.demanar_proves(motiu)
        self._registres.desar(registre)
        self._notificador.avisar(usuari_id, f"Has de concertar una altra cita: {motiu}")

    def validar(self, sanitari_id: str, usuari_id: str) -> RegistreMedic:
        registre = self._registre_assignat(sanitari_id, usuari_id)
        registre.validar(te_wearable=bool(self._mesures.dispositius_de(usuari_id)))
        self._registres.desar(registre)
        self._permisos.anotar(usuari_id, sanitari_id, "Perfil mèdic validat")
        self._notificador.avisar(usuari_id, f"Perfil validat: {registre.estat.value}.")
        for cuidador_id in registre.cuidadors:
            self._permisos.concedir_inicials(usuari_id, self._persones.obtenir(cuidador_id))
            self._notificador.avisar(cuidador_id, "Rebràs les alertes de salut configurades.")
        return registre

    # --------------------------------------------------------- interns
    def _registre_editable(self, autor_id: str, usuari_id: str) -> RegistreMedic:
        if autor_id != usuari_id:
            familiars = {p.id for p in self._persones.xarxa(usuari_id) if p.rol is Rol.FAMILIAR}
            if autor_id not in familiars:
                raise AccesDenegat("Només la persona gran o un familiar poden omplir el formulari.")
        return self._registres.obtenir(usuari_id)

    def _registre_assignat(self, sanitari_id: str, usuari_id: str) -> RegistreMedic:
        registre = self._registres.obtenir(usuari_id)
        registre.comprovar_sanitari(sanitari_id)
        if not registre.te_consentiment:
            raise AccesDenegat("La persona ha retirat el consentiment.")
        return registre
