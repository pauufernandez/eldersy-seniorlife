# Eldersy: mòdul de salut de SeniorLife

Primera versió executable (pregunta 11). Cobreix el registre mèdic (CU01), la vinculació de wearables (CU09), els permisos i accessos (CU10 i CU11), la consulta de dades (CU08 i CU16) i la generació d'alertes.

## Executar

Cal Python 3.10 o superior.

```
python -m venv .venv
.venv\Scripts\activate          (Windows)
source .venv/bin/activate       (Linux o Mac)
pip install -r requirements-dev.txt
python executar.py              -> http://127.0.0.1:5000
python -m pytest                -> tests
```

## Prova ràpida

1. Entra com a **Rosa**: accepta el consentiment, omple el formulari i tria una data.
2. Entra com a **Dr. Pascual Peña**: afegeix un llindar, marca l'Antonio com a cuidador i valida.
3. Torna a entrar com a **Rosa**: a «Les meves dades de salut», vincula un wearable i envia una mesura fora del llindar.
4. Entra com a **Antonio**: veuràs l'alerta i les constants vitals.
5. Com a **Rosa**, a «Qui em monitoritza», retira-li el permís o desactiva-ho tot.

Per començar de nou, atura el programa i esborra `seniorlife.db`.

## Estructura

| Carpeta | Contingut |
|---|---|
| `seniorlife/domini` | Entitats, regles, estats del registre i fàbrica d'alertes |
| `seniorlife/contractes.py` | Interfícies entre capes |
| `seniorlife/serveis` | Casos d'ús |
| `seniorlife/infraestructura` | SQLite i avisos simulats |
| `seniorlife/web` | Controladors i vistes |
| `tests` | Tests unitaris i d'integració |

## Límits d'aquesta versió

- L'accés és de demostració i no demana contrasenya. No s'ha de fer servir amb dades reals.
- Les trucades, el 112, la videoconferència i el wearable són simulats.
- La base de dades no està xifrada.
