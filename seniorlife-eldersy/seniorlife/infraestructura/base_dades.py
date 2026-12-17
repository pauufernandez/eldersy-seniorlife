"""Connexió única a SQLite (patró Singleton) i esquema."""

import sqlite3
import threading
from collections.abc import Iterator
from contextlib import contextmanager

ESQUEMA = """
CREATE TABLE IF NOT EXISTS persones (
    id TEXT PRIMARY KEY, nom TEXT NOT NULL, rol TEXT NOT NULL,
    telefon TEXT NOT NULL, codi_hc TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS xarxa (
    usuari_id TEXT NOT NULL REFERENCES persones(id),
    persona_id TEXT NOT NULL REFERENCES persones(id),
    PRIMARY KEY (usuari_id, persona_id));
CREATE TABLE IF NOT EXISTS registres (
    usuari_id TEXT PRIMARY KEY REFERENCES persones(id), estat TEXT NOT NULL,
    malalties TEXT NOT NULL, historial TEXT NOT NULL, medicacio_contestada INTEGER NOT NULL,
    omplert_per TEXT REFERENCES persones(id), confirmat INTEGER NOT NULL,
    sanitari_id TEXT REFERENCES persones(id), cita TEXT, motiu_proves TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS medicaments (
    usuari_id TEXT NOT NULL REFERENCES registres(usuari_id),
    nom TEXT NOT NULL, dosi TEXT NOT NULL, horaris TEXT NOT NULL,
    PRIMARY KEY (usuari_id, nom));
CREATE TABLE IF NOT EXISTS llindars (
    usuari_id TEXT NOT NULL REFERENCES registres(usuari_id),
    constant TEXT NOT NULL, nom TEXT NOT NULL, minim REAL NOT NULL, maxim REAL NOT NULL,
    risc TEXT NOT NULL, valor TEXT NOT NULL, CHECK (minim < maxim),
    PRIMARY KEY (usuari_id, constant, nom));
CREATE TABLE IF NOT EXISTS cuidadors (
    usuari_id TEXT NOT NULL REFERENCES registres(usuari_id),
    persona_id TEXT NOT NULL REFERENCES persones(id),
    PRIMARY KEY (usuari_id, persona_id));
CREATE TABLE IF NOT EXISTS franges (
    id INTEGER PRIMARY KEY, sanitari_id TEXT NOT NULL REFERENCES persones(id),
    inici TEXT NOT NULL, usuari_id TEXT REFERENCES persones(id),
    UNIQUE (sanitari_id, inici));
CREATE TABLE IF NOT EXISTS permisos (
    usuari_id TEXT NOT NULL, persona_id TEXT NOT NULL, tipus TEXT NOT NULL,
    PRIMARY KEY (usuari_id, persona_id, tipus));
CREATE TABLE IF NOT EXISTS accessos (
    id INTEGER PRIMARY KEY, usuari_id TEXT NOT NULL, persona_id TEXT NOT NULL,
    accio TEXT NOT NULL, data_hora TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS dispositius (
    num_serie TEXT PRIMARY KEY, nom TEXT NOT NULL,
    usuari_id TEXT NOT NULL REFERENCES persones(id), constants TEXT NOT NULL,
    potencia_w REAL NOT NULL, frequencia_s INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS mesures (
    id INTEGER PRIMARY KEY, num_serie TEXT NOT NULL REFERENCES dispositius(num_serie),
    usuari_id TEXT NOT NULL, constant TEXT NOT NULL, data_hora TEXT NOT NULL,
    valors TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS claus (
    resum TEXT PRIMARY KEY, usuari_id TEXT NOT NULL, caducitat TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS avisos (
    id INTEGER PRIMARY KEY, persona_id TEXT NOT NULL, text TEXT NOT NULL);
"""


class BaseDades:
    """Una sola connexió per fitxer, compartida per tots els repositoris."""

    _instancies: dict[str, "BaseDades"] = {}
    _bloqueig_classe = threading.Lock()

    @classmethod
    def instancia(cls, cami: str) -> "BaseDades":
        with cls._bloqueig_classe:
            if cami not in cls._instancies:
                cls._instancies[cami] = cls(cami)
            return cls._instancies[cami]

    def __init__(self, cami: str) -> None:
        self._cami = cami
        self._bloqueig = threading.RLock()
        self._connexio = sqlite3.connect(cami, check_same_thread=False)
        self._connexio.row_factory = sqlite3.Row
        self._connexio.execute("PRAGMA foreign_keys = ON")
        self._connexio.executescript(ESQUEMA)

    @contextmanager
    def transaccio(self) -> Iterator[sqlite3.Connection]:
        """Confirma en sortir; si hi ha una excepció, ho desfà tot."""
        with self._bloqueig, self._connexio:
            yield self._connexio

    def consultar(self, sql: str, *parametres) -> list[sqlite3.Row]:
        with self._bloqueig:
            return self._connexio.execute(sql, parametres).fetchall()

    def tancar(self) -> None:
        with self._bloqueig_classe:
            self._instancies.pop(self._cami, None)
        self._connexio.close()
