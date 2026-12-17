"""Errors propis del domini. Els controladors els tradueixen a missatges."""


class ErrorDomini(Exception):
    """Base de tots els errors esperables."""


class DadesInvalides(ErrorDomini):
    """Les dades no compleixen les regles del domini."""


class EstatIncorrecte(ErrorDomini):
    """L'operació no és possible en l'estat actual del registre."""


class AccesDenegat(ErrorDomini):
    """La persona no té permís per fer l'operació."""


class NoTrobat(ErrorDomini):
    """L'element demanat no existeix."""
