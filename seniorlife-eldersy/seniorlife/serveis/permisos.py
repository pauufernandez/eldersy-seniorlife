"""CU10 i CU11: permisos de seguiment i historial d'accessos."""

from datetime import timedelta

from ..contractes import (
    Notificador,
    Rellotge,
    RepositoriPermisos,
    RepositoriPersones,
    RepositoriRegistres,
)
from ..domini.entitats import CONSTANTS, Acces, Persona, Rol, TipusDada
from ..domini.errors import AccesDenegat, EstatIncorrecte, NoTrobat

# Dins d'aquest marge, la mateixa consulta repetida compta com un sol accés.
MARGE_CONSULTA = timedelta(minutes=5)


class CalConfirmacio(EstatIncorrecte):
    """El canvi té conseqüències i la persona gran l'ha de confirmar."""


class ServeiPermisos:
    def __init__(
        self,
        persones: RepositoriPersones,
        registres: RepositoriRegistres,
        permisos: RepositoriPermisos,
        notificador: Notificador,
        rellotge: Rellotge,
    ) -> None:
        self._persones = persones
        self._registres = registres
        self._permisos = permisos
        self._notificador = notificador
        self._rellotge = rellotge

    def qui_em_monitoritza(self, usuari_id: str) -> list[tuple[Persona, set[TipusDada]]]:
        return [
            (p, self._permisos.obtenir(usuari_id, p.id)) for p in self._persones.xarxa(usuari_id)
        ]

    def accessos(self, usuari_id: str) -> list[Acces]:
        return self._permisos.accessos(usuari_id)

    def modificar(
        self, usuari_id: str, persona_id: str, nous: set[TipusDada], confirmat: bool = False
    ) -> None:
        persona = self._persona_de_la_xarxa(usuari_id, persona_id)
        if nous and not self._te_consentiment(usuari_id):
            raise EstatIncorrecte("Cal activar el registre mèdic abans de compartir dades.")
        anteriors = self._permisos.obtenir(usuari_id, persona_id)
        if nous == anteriors:
            return
        retirats = anteriors - nous
        if retirats and not confirmat:
            if not nous:
                raise CalConfirmacio(f"{persona.nom} deixarà de veure totes les teves dades.")
            if retirats & self._tipus_amb_alertes(usuari_id):
                raise CalConfirmacio(
                    f"{persona.nom} deixarà de rebre alertes sobre les dades que retires."
                )
        self._permisos.desar(usuari_id, persona_id, nous)
        llista = ", ".join(sorted(t.value for t in nous)) or "cap"
        self.anotar(usuari_id, usuari_id, f"Permisos de {persona.nom}: {llista}")
        self._notificador.avisar(persona_id, f"Els teus permisos han canviat. Ara veus: {llista}.")
        if retirats & self._tipus_amb_alertes(usuari_id):
            self._avisar_sanitari(usuari_id, persona_id, "Ha canviat qui rep les alertes.")

    def desactivar_tot(self, usuari_id: str, confirmat: bool = False) -> None:
        registre = self._registres.obtenir(usuari_id)
        if not confirmat:
            raise CalConfirmacio("Ningú podrà veure les teves dades i no hi haurà alertes.")
        implicats = [p for p, tipus in self.qui_em_monitoritza(usuari_id) if tipus]
        registre.desactivar()
        # Primer s'atura el seguiment: si fallés el pas següent, ningú hi tindria accés.
        self._registres.desar(registre)
        self._permisos.esborrar_tots(usuari_id)
        self.anotar(usuari_id, usuari_id, "Seguiment desactivat")
        for persona in implicats:
            self._notificador.avisar(persona.id, "La persona ha desactivat el seguiment.")

    def autoritzar_consulta(self, persona_id: str, usuari_id: str, tipus: TipusDada) -> None:
        """Comprova el permís i deixa constància de l'accés."""
        if persona_id == usuari_id:
            return
        if not self.pot_veure(persona_id, usuari_id, tipus):
            raise AccesDenegat(f"No tens permís per veure: {tipus.value}.")
        accio = f"Consulta: {tipus.value}"
        limit = self._rellotge.ara() - MARGE_CONSULTA
        if not any(
            a.persona_id == persona_id and a.accio == accio and a.data_hora > limit
            for a in self._permisos.accessos(usuari_id)
        ):
            self.anotar(usuari_id, persona_id, accio)

    def pot_veure(self, persona_id: str, usuari_id: str, tipus: TipusDada) -> bool:
        return self._te_consentiment(usuari_id) and tipus in self._permisos.obtenir(
            usuari_id, persona_id
        )

    def concedir_inicials(self, usuari_id: str, persona: Persona) -> None:
        """Permisos que s'informen en el consentiment del registre mèdic.

        Si la persona gran ja n'ha triat uns, es respecten.
        """
        if not self._permisos.obtenir(usuari_id, persona.id):
            tipus = set(TipusDada) if persona.rol is Rol.SANITARI else {TipusDada.CONSTANTS}
            self._permisos.desar(usuari_id, persona.id, tipus)

    def anotar(self, usuari_id: str, persona_id: str, accio: str) -> None:
        self._permisos.anotar_acces(Acces(usuari_id, persona_id, accio, self._rellotge.ara()))

    # --------------------------------------------------------- interns
    def _persona_de_la_xarxa(self, usuari_id: str, persona_id: str) -> Persona:
        for persona in self._persones.xarxa(usuari_id):
            if persona.id == persona_id:
                return persona
        raise NoTrobat("Aquesta persona no és a la teva xarxa.")

    def _te_consentiment(self, usuari_id: str) -> bool:
        try:
            return self._registres.obtenir(usuari_id).te_consentiment
        except NoTrobat:
            return False

    def _tipus_amb_alertes(self, usuari_id: str) -> set[TipusDada]:
        try:
            llindars = self._registres.obtenir(usuari_id).llindars
        except NoTrobat:
            return set()
        return {CONSTANTS[ll.constant].tipus_dada for ll in llindars}

    def _avisar_sanitari(self, usuari_id: str, persona_id: str, text: str) -> None:
        sanitari_id = self._registres.obtenir(usuari_id).sanitari_id
        if sanitari_id and sanitari_id != persona_id:
            self._notificador.avisar(sanitari_id, text)
