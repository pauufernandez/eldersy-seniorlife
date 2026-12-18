# Eldersy: organització del projecte

## 1. L'empresa

Eldersy desenvolupa tecnologia senzilla per a persones grans que viuen soles. Tres principis guien les nostres decisions:

- **L'autonomia primer.** La persona gran decideix qui veu les seves dades.
- **Simplicitat.** Poques opcions per pantalla i accions de menys de deu segons.
- **Transparència amb el client.** Diem què està fet, què és simulat i què falta.

## 2. Equip

| Rol | Persona | Responsabilitat |
|---|---|---|
| Product Owner | Professor, com a representant del client | Fixa els requisits a través de l'enunciat, en marca les prioritats i accepta la feina entregada |
| Scrum Master | Pau Yi | Porta les reunions, manté el tauler al dia, treu obstacles i fa d'enllaç entre el Product Owner i l'equip |
| Developer | Pau Fernández | Desenvolupa el producte |
| Developer | Ivan Arias | Desenvolupa el producte |

El repartiment concret de tasques es decideix a cada sprint.

## 3. Origen de la idea

Vam començar amb una pluja d'idees, apuntada en un bloc de notes. D'allà va sortir Eldersy.

<img src="image.png" alt="Pluja d'idees inicial de l'equip" width="400">

Moltes d'aquestes idees es van convertir en elements del product backlog:

| Idea | Element del backlog |
|---|---|
| Revisió mèdica, historial mèdic, trucades amb el metge | PB-12 |
| Polsera sense pantalla | PB-13 |
| Monitoratge 24/7 | PB-14 i PB-16 |
| Control de privacitat | PB-15 |
| Recordatoris de medicació | PB-18 |
| Grups propers per ubicació | PB-20 |
| Botó SOS | PB-21 |

## 4. Product backlog

El product backlog recull **tota la feina del projecte** en una sola llista ordenada, del més prioritari al menys. Surt de dues fonts:

- **Les preguntes de l'enunciat**, que donen els elements d'anàlisi, disseny i gestió.
- **Les entrevistes amb el client**, que donen les funcionalitats del producte, escrites com a històries d'usuari.

Aquest és el punt de partida: tots els elements estan **pendents**. A cada sprint n'agafem uns quants i els dividim en tasques a l'sprint backlog.

**Com llegir-lo**

- **Ordre:** posició a la llista. Pot canviar abans de cada sprint; l'ID no canvia mai.
- **Bloc:** tipus de feina (anàlisi, disseny, producte o gestió).
- **Preg.:** pregunta de l'enunciat. La 10 i la 11 són opcionals.
- **Prioritat:** 🔴 Alta, 🟡 Mitjana, 🟢 Baixa.
- **Punts:** esforç relatiu amb l'escala del planning poker (1, 2, 3, 5, 8, 13). No són hores.

| Ordre | ID | Element | Què cal fer o història d'usuari | Bloc | Preg. | Prioritat | Punts |
|---|---|---|---|---|---|---|---|
| 1 | PB-24 | Commitment | Correu al client amb la presentació de l'empresa, la filosofia i què entregarem i quan | Gestió | – | 🔴 Alta | 1 |
| 2 | PB-01 | Requisits no funcionals | Tres requisits amb descripció, tipus i stakeholders | Anàlisi | 1 | 🔴 Alta | 2 |
| 3 | PB-02 | Requisits funcionals | Quatre històries d'usuari extretes de les entrevistes | Anàlisi | 2 | 🔴 Alta | 2 |
| 4 | PB-03 | Conflictes i dependències | Dos conflictes entre requisits i un cas de dependència, raonats | Anàlisi | 3a i 3b | 🔴 Alta | 2 |
| 5 | PB-04 | Llista de casos d'ús | Mínim deu casos d'ús, amb nom i actor iniciador | Anàlisi | 4 | 🔴 Alta | 2 |
| 6 | PB-05 | Diagrames de casos d'ús | Mínim tres diagrames, un d'ells el registre mèdic | Anàlisi | 5 | 🔴 Alta | 3 |
| 7 | PB-06 | Descripcions dels casos d'ús (DCUS) | Plantilla completa dels mateixos casos, amb escenari principal i alternatius | Anàlisi | 5 | 🔴 Alta | 8 |
| 8 | PB-07 | Diagrames d'activitat | Mínim dos, un d'ells el registre mèdic | Disseny | 6 | 🔴 Alta | 5 |
| 9 | PB-08 | Diagrames de seqüència | Mínim dos, a partir dels casos d'ús descrits | Disseny | 7 | 🔴 Alta | 8 |
| 10 | PB-09 | Model del domini: xarxa social i visites | Diagrama de classes, claus i restriccions d'integritat | Disseny | 8 | 🔴 Alta | 5 |
| 11 | PB-10 | Model del domini: constants vitals i alertes | Diagrama de classes, claus, restriccions i canvis en les classes reutilitzades | Disseny | 9 | 🔴 Alta | 8 |
| 12 | PB-12 | Registre mèdic | Com a persona gran, vull completar el meu registre mèdic i que un professional el validi, per tal de tenir un seguiment adaptat a mi | Producte | 11 | 🔴 Alta | 13 |
| 13 | PB-15 | Permisos i accessos | Com a persona gran, vull decidir qui veu cada dada i saber quan hi ha entrat, per tal de mantenir la meva privacitat | Producte | 11 | 🔴 Alta | 8 |
| 14 | PB-13 | Vincular un wearable | Com a persona gran, vull vincular la meva polsera, per tal que les meves mesures arribin a l'aplicació | Producte | 11 | 🔴 Alta | 3 |
| 15 | PB-14 | Consultar dades de salut | Com a persona gran o familiar autoritzat, vull consultar les dades recollides, per tal de seguir l'estat de salut | Producte | 11 | 🔴 Alta | 5 |
| 16 | PB-16 | Alertes de salut | Com a personal sanitari, vull rebre i gestionar una alerta quan una mesura surt del llindar, per tal d'actuar a temps | Producte | 11 | 🔴 Alta | 8 |
| 17 | PB-25 | Memòria | Document únic, revisat, versionat i accessible per al client | Gestió | – | 🔴 Alta | 5 |
| 18 | PB-26 | Demo final | Guió, dades de prova i presentació del producte | Gestió | – | 🔴 Alta | 3 |
| 19 | PB-11 | Wireframes | Pantalles més significatives per a la persona gran, el familiar i el personal sanitari | Disseny | 10 | 🟡 Mitjana | 3 |
| 20 | PB-17 | Consultar la medicació | Com a persona gran, vull consultar la meva medicació i la posologia, per tal de seguir la pauta prescrita | Producte | 11 | 🟡 Mitjana | 2 |
| 21 | PB-18 | Recordatoris i preses | Com a persona gran, vull rebre recordatoris i confirmar cada presa, per tal de no oblidar-me'n cap | Producte | 11 | 🟡 Mitjana | 5 |
| 22 | PB-22 | Accés amb contrasenya | Com a usuari, vull entrar amb les meves credencials, per tal que ningú més accedeixi a les meves dades | Producte | 11 | 🟡 Mitjana | 3 |
| 23 | PB-21 | Ajuda d'emergència | Com a persona gran, vull demanar ajuda amb un sol botó, per tal de rebre assistència ràpidament | Producte | 11 | 🟡 Mitjana | 5 |
| 24 | PB-19 | Videotrucades | Com a persona gran, vull fer videotrucades amb familiars, amics i voluntaris, per tal de mantenir el contacte | Producte | 11 | 🟡 Mitjana | 13 |
| 25 | PB-23 | Electrocardiograma i son detallat | Com a personal sanitari, vull veure l'electrocardiograma i els cicles i interrupcions del son, per tal de fer un seguiment més complet | Producte | 11 | 🟡 Mitjana | 5 |
| 26 | PB-20 | Missatges i grups | Com a persona gran, vull enviar missatges i trobar grups del meu interès, per tal de conèixer gent i sentir-me acompanyada | Producte | 11 | 🟢 Baixa | 13 |

**Total:** 26 elements i 140 punts.

### Criteris per ordenar-lo

1. **Primer, el que és obligatori.** El commitment i les preguntes 1 a 9 van davant de les opcionals, la 10 i la 11.
2. **Després, les dependències.** Primer definim què ha de fer el sistema, després com ho farà i finalment el codi.
3. **Al producte, primer el mòdul de salut.** El registre mèdic, els permisos, el wearable, les dades i les alertes depenen entre si i formen un mòdul que es pot provar sencer. L'enunciat permet entregar mòduls parcials amb la funcionalitat força completa.
4. **La memòria i la demo tenen prioritat alta**, però depenen de la resta i per això tanquen el grup.

## 5. Com treballem cada sprint

Cada sprint comença en divendres. No ens reunim cada dia: fem dos *daily scrums* per sprint, el dilluns i el dimecres.

| Reunió | Quan | Què hi fem | Qui hi és |
|---|---|---|---|
| Sprint planning | A l'inici | Fixem l'objectiu de l'sprint, triem elements del product backlog, els dividim en tasques i n'estimem l'esforç | Tot l'equip |
| Daily scrum | El dilluns i el dimecres | Cadascú explica què ha fet, què farà i quins problemes té | Tot l'equip |
| Sprint review | Al final | Comparem el resultat amb l'objectiu i recollim el feedback del client | Tot l'equip i, quan hi ha entrega, el Product Owner |
| Sprint retrospective | Després de la review | Decidim què mantenim, què deixem de fer i què comencem a fer | Tot l'equip |

**Com llegir els sprint backlogs.** Les quatre últimes columnes mostren l'estat de cada tasca al planning, als dos dailies i al final de l'sprint:

⬜ Pendent · 🔄 En curs · ✅ Fet · 🟠 Parcial (en falta una part, que torna al product backlog)

### On guardem la feina

Durant tot el projecte hem treballat amb els fitxers en local i compartits a Google Drive: la memòria, els diagrames, el codi i la documentació. La documentació s'ha anat fent a cada sprint. El repositori de GitHub l'hem creat el 17 de desembre, en acabar l'sprint 3, només per fer l'entrega. Per això té pocs commits i tots són d'aquell dia, i no reflecteix el ritme real de la feina.

### Definició de fet

**Qualsevol tasca**

1. Fa tot el que demana l'enunciat o la història d'usuari, sense cap part pendent.
2. És coherent amb la resta de la feina: els mateixos noms, actors i casos d'ús.

**Documents i diagrames**

3. L'ha revisat algú de l'equip que no n'és l'autor.
4. Està incorporat a la memòria.

**Codi**

5. Té tests i passen tots.
6. Comprova els permisos de qui hi accedeix.
7. El README explica com executar-lo i què és simulat.

Si en falta alguna, la tasca queda com a 🟠 parcial, no suma punts i el que falta torna al product backlog.

## 6. Sprint 1: entendre el problema

| Inici | Final | Elements | Punts |
|---|---|---|---|
| Divendres, 27 de novembre de 2026 | Divendres, 4 de desembre de 2026 | PB-24 (commitment) i PB-01 a PB-06 (preguntes 1 a 5) | 20 |

### 6.1. Sprint planning

**Data:** divendres, 27 de novembre · **Assistents:** tot l'equip

**Sprint goal:** acordar amb el client *què* ha de fer el sistema, abans de decidir *com* ho farà.

**Per què aquestes tasques primer.** Les preguntes 1 a 5 defineixen què ha de fer el sistema, i de la 6 a la 11 es defineix com. Els diagrames d'activitat i de seqüència, les classes i el codi es basen en els casos d'ús. Si el client canvia un cas d'ús més tard, s'han de refer. Tallar aquí permet que ho validi abans de dissenyar i programar.

**Repartiment.** Pau Fernández i Ivan Arias es reparteixen els requisits. Després, Pau fa els diagrames de casos d'ús i Ivan la llista i les descripcions. Pau Yi envia el commitment al Product Owner el mateix 27 de novembre, abans de la data límit del 30, i s'encarrega del procés i de l'entrega.

**Sprint backlog**

| Tasca | Element | Responsable | Prioritat | Punts | 27/11 | 30/11 | 2/12 | 4/12 |
|---|---|---|---|---|:---:|:---:|:---:|:---:|
| T1.1 Redactar els tres requisits no funcionals | PB-01 | Pau Fernández | 🔴 Alta | 2 | ⬜ | ✅ | ✅ | ✅ |
| T1.2 Redactar les quatre històries d'usuari | PB-02 | Ivan Arias | 🔴 Alta | 2 | ⬜ | ✅ | ✅ | ✅ |
| T1.3 Identificar i raonar dos conflictes entre requisits | PB-03 | Pau Fernández | 🔴 Alta | 1 | ⬜ | 🔄 | ✅ | ✅ |
| T1.4 Identificar i raonar les dependències | PB-03 | Pau Fernández | 🔴 Alta | 1 | ⬜ | 🔄 | ✅ | ✅ |
| T1.5 Llistar els casos d'ús amb l'actor iniciador | PB-04 | Ivan Arias | 🔴 Alta | 2 | ⬜ | ✅ | ✅ | ✅ |
| T1.6 Diagrama de CU01, Completar registre mèdic | PB-05 | Pau Fernández | 🔴 Alta | 1 | ⬜ | ⬜ | 🔄 | ✅ |
| T1.7 Diagrama de CU02, Fer videotrucada | PB-05 | Pau Fernández | 🔴 Alta | 1 | ⬜ | ⬜ | 🔄 | ✅ |
| T1.8 Diagrama de CU10, Gestionar permisos de seguiment | PB-05 | Pau Fernández | 🔴 Alta | 1 | ⬜ | ⬜ | 🔄 | ✅ |
| T1.9 DCUS de CU01, Completar registre mèdic | PB-06 | Ivan Arias | 🔴 Alta | 5 | ⬜ | 🔄 | ✅ | ✅ |
| T1.10 DCUS de CU02, Fer videotrucada | PB-06 | Ivan Arias | 🔴 Alta | 1 | ⬜ | ⬜ | 🔄 | ✅ |
| T1.11 DCUS de CU10, Gestionar permisos de seguiment | PB-06 | Ivan Arias | 🔴 Alta | 2 | ⬜ | ⬜ | 🔄 | ✅ |
| T1.12 Enviar el correu de commitment al Product Owner | PB-24 | Pau Yi | 🔴 Alta | 1 | ⬜ | ✅ | ✅ | ✅ |

**Tasques de l'Scrum Master (Pau Yi).** No sumen punts perquè no són elements del producte.

| Tasca | 27/11 | 30/11 | 2/12 | 4/12 |
|---|:---:|:---:|:---:|:---:|
| S1.1 Muntar el tauler i mantenir-lo al dia | ⬜ | 🔄 | 🔄 | ✅ |
| S1.2 Convocar i portar les reunions | ⬜ | 🔄 | 🔄 | ✅ |
| S1.3 Revisar que els diagrames i les DCUS coincideixin | ⬜ | 🔄 | 🔄 | ✅ |
| S1.4 Ajuntar les parts i preparar l'entrega | ⬜ | ⬜ | 🔄 | ✅ |

### 6.2. Daily scrums

**Dilluns, 30 de novembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Requisits no funcionals (T1.1) | Conflictes i dependències (T1.3 i T1.4) | Cap |
| Ivan Arias | Històries d'usuari i llista de casos d'ús (T1.2 i T1.5) | DCUS del registre mèdic (T1.9) | Cap |
| Pau Yi | Correu de commitment enviat el 27 de novembre i tauler muntat amb les tasques de l'sprint (T1.12 i S1.1) | Actualitzar el tauler i començar a revisar el que ja està fet (S1.3) | Cap |

**Dimecres, 2 de desembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Conflictes i dependències (T1.3 i T1.4) | Els tres diagrames de casos d'ús (T1.6 a T1.8) | Cap |
| Ivan Arias | DCUS del registre mèdic (T1.9) | DCUS de la videotrucada i dels permisos (T1.10 i T1.11) | Cap |
| Pau Yi | Tauler actualitzat i revisió començada (S1.1 i S1.3) | Acabar la revisió i preparar l'entrega (S1.3 i S1.4) | Cap |

**Progrés (burn-down)**

| Moment | Punts fets | Punts pendents |
|---|---|---|
| Planning, 27 de novembre | 0 | 20 |
| Daily, 30 de novembre | 7 | 13 |
| Daily, 2 de desembre | 14 | 6 |
| Final, 4 de desembre | 20 | 0 |

### 6.3. Sprint review

**Data:** divendres, 4 de desembre · **Assistents:** tot l'equip i el Product Owner

Va ser la primera trobada amb el client i la primera entrega.

| Sprint goal | Resultat |
|---|---|
| Acordar què ha de fer el sistema | Preguntes 1 a 5 completes: 3 requisits no funcionals, 4 històries d'usuari, 2 conflictes, 1 anàlisi de dependències, 16 casos d'ús i 3 casos amb diagrama i DCUS. Commitment enviat el 27 de novembre |

**Punts completats:** 20 de 20.

**Feedback rebut:** les associacions entre actors i casos d'ús no han de portar punta de fletxa. Es corregeix a l'sprint 2.

**Com continuem:** amb els casos d'ús definits, el següent pas és el disseny (PB-07 a PB-10).

### 6.4. Sprint retrospective

**Data:** divendres, 4 de desembre · **Assistents:** tot l'equip

| Continuar | Deixar de fer | Començar a fer |
|---|---|---|
| Definir què ha de fer el sistema abans de dissenyar-lo | Repartir la feina sense coordinar-nos prou i anar justos de temps | Repartir millor la feina des de l'inici de l'sprint |
| Prioritzar una versió coherent per ensenyar al client | Parlar les coses sense apuntar-les | Tenir el tauler al dia i apuntar els acords de cada reunió |

## 7. Sprint 2: dissenyar el sistema

| Inici | Final | Elements | Punts |
|---|---|---|---|
| Divendres, 4 de desembre de 2026 | Divendres, 11 de desembre de 2026 | PB-07 a PB-10 (preguntes 6 a 9) | 26 |

### 7.1. Sprint planning

**Data:** divendres, 4 de desembre, després de l'entrega · **Assistents:** tot l'equip

**Sprint goal:** definir *com* funcionarà el sistema: el comportament i el model de dades.

**Per què aquestes tasques ara.** Parteixen dels casos d'ús de l'sprint 1 i són la base del codi. Fer els diagrames i el model del domini abans de programar evita refer feina a l'sprint 3.

**Repartiment.** Cada developer fa un tipus de diagrama de comportament i un model del domini. Pau Yi continua amb el procés i la revisió.

**Sprint backlog**

| Tasca | Element | Responsable | Prioritat | Punts | 4/12 | 7/12 | 9/12 | 11/12 |
|---|---|---|---|---|:---:|:---:|:---:|:---:|
| T2.1 Treure les puntes de fletxa dels diagrames de casos d'ús (feedback de l'sprint 1) | PB-05 | Pau Fernández | 🔴 Alta | – | ⬜ | ✅ | ✅ | ✅ |
| T2.2 Diagrames de seqüència de CU01, Completar registre mèdic | PB-08 | Pau Fernández | 🔴 Alta | 5 | ⬜ | ✅ | ✅ | ✅ |
| T2.3 Diagrama de classes de constants vitals i alertes | PB-10 | Pau Fernández | 🔴 Alta | 5 | ⬜ | 🔄 | ✅ | ✅ |
| T2.4 Diagrama de seqüència de CU02, Fer videotrucada | PB-08 | Pau Fernández | 🔴 Alta | 3 | ⬜ | ⬜ | 🔄 | ✅ |
| T2.5 Claus, restriccions i canvis de classes de constants vitals i alertes | PB-10 | Pau Fernández | 🔴 Alta | 3 | ⬜ | ⬜ | 🔄 | ✅ |
| T2.6 Diagrama d'activitat de CU01, Completar registre mèdic | PB-07 | Ivan Arias | 🔴 Alta | 3 | ⬜ | ✅ | ✅ | ✅ |
| T2.7 Diagrama de classes de xarxa social i visites | PB-09 | Ivan Arias | 🔴 Alta | 3 | ⬜ | 🔄 | ✅ | ✅ |
| T2.8 Diagrama d'activitat de CU10, Gestionar permisos de seguiment | PB-07 | Ivan Arias | 🔴 Alta | 2 | ⬜ | ⬜ | 🔄 | ✅ |
| T2.9 Claus i restriccions de xarxa social i visites | PB-09 | Ivan Arias | 🔴 Alta | 2 | ⬜ | ⬜ | 🔄 | ✅ |

**Tasques de l'Scrum Master (Pau Yi)**

| Tasca | 4/12 | 7/12 | 9/12 | 11/12 |
|---|:---:|:---:|:---:|:---:|
| S2.1 Mantenir el tauler al dia | ⬜ | 🔄 | 🔄 | ✅ |
| S2.2 Convocar i portar les reunions | ⬜ | 🔄 | 🔄 | ✅ |
| S2.3 Revisar que els diagrames coincideixin amb les DCUS i que els dos models del domini encaixin | ⬜ | 🔄 | 🔄 | ✅ |
| S2.4 Ajuntar les parts a la memòria | ⬜ | ⬜ | 🔄 | ✅ |

### 7.2. Daily scrums

**Dilluns, 7 de desembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Correcció de les fletxes i seqüència del registre mèdic (T2.1 i T2.2) | Diagrama de classes de constants vitals i alertes (T2.3) | Cap |
| Ivan Arias | Activitat del registre mèdic (T2.6) | Diagrama de classes de xarxa social i visites (T2.7) | Cap |
| Pau Yi | Tauler actualitzat amb les tasques de l'sprint (S2.1) | Revisar els diagrames del registre mèdic amb la DCUS (S2.3) | Cap |

**Dimecres, 9 de desembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Diagrama de classes de constants vitals i alertes (T2.3) | Seqüència de la videotrucada, i claus i restriccions (T2.4 i T2.5) | Cap |
| Ivan Arias | Diagrama de classes de xarxa social i visites (T2.7) | Activitat dels permisos, i claus i restriccions (T2.8 i T2.9) | Cap |
| Pau Yi | Diagrames del registre mèdic revisats (S2.3) | Revisar els dos models del domini i ajuntar-ho tot a la memòria (S2.3 i S2.4) | Cap |

**Progrés (burn-down)**

| Moment | Punts fets | Punts pendents |
|---|---|---|
| Planning, 4 de desembre | 0 | 26 |
| Daily, 7 de desembre | 8 | 18 |
| Daily, 9 de desembre | 16 | 10 |
| Final, 11 de desembre | 26 | 0 |

### 7.3. Sprint review

**Data:** divendres, 11 de desembre · **Assistents:** tot l'equip

| Sprint goal | Resultat |
|---|---|
| Definir com funcionarà el sistema | Preguntes 6 a 9 completes: diagrames d'activitat de CU01 i CU10, diagrames de seqüència de CU01 i CU02, i els dos models del domini amb claus i restriccions |

**Punts completats:** 26 de 26, sense bloquejos. El feedback de l'sprint 1 està aplicat.

**Com continuem:** amb el disseny tancat, passem als wireframes i al codi del mòdul de salut.

### 7.4. Sprint retrospective

**Data:** divendres, 11 de desembre · **Assistents:** tot l'equip

| Continuar | Deixar de fer | Començar a fer |
|---|---|---|
| Coordinar-nos com en aquest sprint, que ha anat més fluid que el primer | – | Definir millor l'abast de l'sprint, sobretot el del codi |

## 8. Sprint 3: construir la demo

| Inici | Final | Elements | Punts |
|---|---|---|---|
| Divendres, 11 de desembre de 2026 | Dijous, 17 de desembre de 2026 | PB-11 a PB-16, PB-25 i PB-26 (preguntes 10 i 11) | 48 |

Tanquem l'sprint el dijous perquè l'endemà, 18 de desembre, és la demo amb el client.

### 8.1. Sprint planning

**Data:** divendres, 11 de desembre · **Assistents:** tot l'equip

**Sprint goal:** tenir un mòdul de salut que es pugui ensenyar funcionant, i la memòria acabada.

**Per què aquestes tasques ara.** El codi es basa en els casos d'ús i el model del domini dels sprints anteriors. Triem el mòdul de salut perquè es pot provar sencer, del registre mèdic fins a l'alerta.

**Repartiment.** Pau Fernández i Ivan Arias fan el codi entre tots dos; Pau n'assumeix la major part. Ivan fa també els wireframes. Pau Yi s'encarrega de la documentació i de la preparació de la demo. Al final, quan tot està acabat, es crea el repositori i s'hi puja l'entrega.

**Sprint backlog**

| Tasca | Element | Responsable | Prioritat | Punts | 11/12 | 14/12 | 16/12 | 17/12 |
|---|---|---|---|---|:---:|:---:|:---:|:---:|
| T3.1 Registre mèdic: consentiment, formulari, cita, revisió i validació | PB-12 | Pau Fernández i Ivan Arias | 🔴 Alta | 13 | ⬜ | ✅ | ✅ | ✅ |
| T3.2 Permisos per persona i tipus de dada, i historial d'accessos | PB-15 | Pau Fernández i Ivan Arias | 🔴 Alta | 8 | ⬜ | 🔄 | 🔄 | 🟠 |
| T3.3 Vincular el wearable i rebre mesures simulades | PB-13 | Pau Fernández i Ivan Arias | 🔴 Alta | 3 | ⬜ | 🔄 | ✅ | ✅ |
| T3.4 Consultar les dades segons els permisos | PB-14 | Pau Fernández i Ivan Arias | 🔴 Alta | 5 | ⬜ | ⬜ | 🔄 | ✅ |
| T3.5 Generar i enviar les alertes | PB-16 | Pau Fernández i Ivan Arias | 🔴 Alta | 8 | ⬜ | ⬜ | 🔄 | 🟠 |
| T3.6 Wireframes de tauleta: inici i triar contacte | PB-11 | Ivan Arias | 🟡 Mitjana | 1 | ⬜ | ✅ | ✅ | ✅ |
| T3.7 Wireframes de tauleta: registre mèdic i permisos | PB-11 | Ivan Arias | 🟡 Mitjana | 1 | ⬜ | 🔄 | ✅ | ✅ |
| T3.8 Wireframes de mòbil: medicació, dades i alerta | PB-11 | Ivan Arias | 🟡 Mitjana | 1 | ⬜ | ⬜ | 🔄 | ✅ |
| T3.9 Ajuntar i revisar la memòria | PB-25 | Pau Yi | 🔴 Alta | 3 | ⬜ | 🔄 | 🔄 | ✅ |
| T3.10 Documentar l'organització del projecte | PB-25 | Pau Yi | 🔴 Alta | 2 | ⬜ | 🔄 | 🔄 | ✅ |
| T3.11 Preparar la demo | PB-26 | Pau Yi | 🔴 Alta | 3 | ⬜ | ⬜ | 🔄 | ✅ |
| T3.12 Crear el repositori de GitHub i pujar-hi tot per a l'entrega | PB-25 | Pau Yi i Pau Fernández | 🔴 Alta | – | ⬜ | ⬜ | ⬜ | ✅ |

**Tasques de l'Scrum Master (Pau Yi)**

| Tasca | 11/12 | 14/12 | 16/12 | 17/12 |
|---|:---:|:---:|:---:|:---:|
| S3.1 Mantenir el tauler al dia | ⬜ | 🔄 | 🔄 | ✅ |
| S3.2 Convocar i portar les reunions | ⬜ | 🔄 | 🔄 | ✅ |

### 8.2. Daily scrums

**Dilluns, 14 de desembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Registre mèdic (T3.1) | Permisos, accessos i wearable (T3.2 i T3.3) | Cap |
| Ivan Arias | Wireframes d'inici i de triar contacte, i suport al codi del registre mèdic (T3.6 i T3.1) | Wireframes del registre mèdic i dels permisos, i suport al codi (T3.7 i T3.2) | Cap |
| Pau Yi | Part de la memòria dels sprints 1 i 2 revisada (T3.9) | Documentar l'organització del projecte (T3.10) | Cap |

**Dimecres, 16 de desembre** · Assistents: tot l'equip

| Persona | Què ha fet | Què farà | Problemes |
|---|---|---|---|
| Pau Fernández | Wearable, i permisos amb historial d'accessos, sense convidar persones (T3.3 i T3.2) | Consulta de dades i alertes (T3.4 i T3.5) | Cap |
| Ivan Arias | Wireframes del registre mèdic i dels permisos, i suport al codi (T3.7 i T3.2) | Wireframes de mòbil i suport al codi de les alertes (T3.8 i T3.5) | Cap |
| Pau Yi | Primera part de la documentació de l'organització (T3.10) | Afegir els wireframes i el codi a la memòria, acabar la documentació i preparar la demo (T3.9 a T3.11) | Cap |

**Progrés (burn-down)**

| Moment | Punts fets | Punts pendents |
|---|---|---|
| Planning, 11 de desembre | 0 | 48 |
| Daily, 14 de desembre | 14 | 34 |
| Daily, 16 de desembre | 18 | 30 |
| Final, 17 de desembre | 32 | 16 |

Una tasca parcial no suma punts fins que està acabada del tot.

### 8.3. Sprint review

**Data:** dijous, 17 de desembre · **Assistents:** tot l'equip

| Sprint goal | Resultat |
|---|---|
| Tenir un mòdul de salut que es pugui ensenyar funcionant | Assolit. Funciona tot el recorregut: registre mèdic, wearable, consulta de dades, permisos i alertes. Té 51 tests, tots correctes, i una cobertura del 91 % |
| Tenir la memòria acabada | Assolit. Respon les preguntes 1 a 11 |

**Punts completats:** 32 de 48. Els 16 que falten són de dues tasques parcials:

| Element | Què funciona | Què falta |
|---|---|---|
| PB-15 Permisos i accessos | Donar i treure permisos per persona i tipus de dada, desactivar-ho tot i veure l'historial d'accessos | Convidar persones noves |
| PB-16 Alertes de salut | Crear l'alerta i avisar urgències, el personal mèdic i el cuidador | Marcar l'alerta com a atesa |

**Què és simulat a la demo:** el wearable, les trucades, la videoconferència i l'avís al 112. S'hi entra sense contrasenya, i per això aquesta versió no s'ha de fer servir amb dades reals.

**Què queda fora d'aquesta versió:** les xarxes socials, les videotrucades i els recordatoris de medicació.

**Com continuem:** el mòdul es pot ensenyar, però encara no el pot provar una persona usuària amb les seves dades. Aquest és el punt de partida del proper sprint.

### 8.4. Sprint retrospective

**Data:** dijous, 17 de desembre · **Assistents:** tot l'equip

| Continuar | Deixar de fer | Començar a fer |
|---|---|---|
| Prioritzar una versió coherent i funcional per ensenyar al client | Planificar més punts dels que podem acabar: 48, quan als sprints anteriors n'havíem fet 20 i 26. Volíem definir millor l'abast i no ho vam aconseguir | Planificar segons els punts que hem completat als sprints anteriors |
| Coordinar-nos com als dos últims sprints, més fluids que el primer | Treballar només en local i al Drive, i deixar el repositori per a l'entrega | Fer servir el repositori des del primer sprint, amb un commit per cada tasca acabada |
| Dir clarament què està fet, què és simulat i què falta | – | Dividir els elements grans en tasques que es puguin tancar dins l'sprint |

## 9. Proper sprint (proposta)

El projecte s'acaba amb la demo. Si continués, aquest seria el planning de l'sprint 4, que s'hauria d'acordar amb el Product Owner.

### 9.1. Product backlog actualitzat

Després de l'sprint 3, queden pendents aquests elements, en aquest ordre:

| Ordre | ID | Element | Què falta | Prioritat | Punts |
|---|---|---|---|---|---|
| 1 | PB-22 | Accés amb contrasenya | Tot. Puja a prioritat alta: cal abans de fer servir dades reals | 🔴 Alta | 3 |
| 2 | PB-15 | Permisos i accessos | Convidar persones | 🔴 Alta | 3 |
| 3 | PB-16 | Alertes de salut | Marcar-les com a ateses | 🔴 Alta | 2 |
| 4 | PB-17 | Consultar la medicació | Una pantalla pròpia; ara només es veu al registre mèdic | 🟡 Mitjana | 2 |
| 5 | PB-18 | Recordatoris i preses | Tot | 🟡 Mitjana | 5 |
| 6 | PB-21 | Ajuda d'emergència | Tot | 🟡 Mitjana | 5 |
| 7 | PB-19 | Videotrucades | El codi; el disseny ja està fet | 🟡 Mitjana | 13 |
| 8 | PB-23 | Electrocardiograma i son detallat | L'electrocardiograma, i els cicles i interrupcions del son | 🟡 Mitjana | 5 |
| 9 | PB-20 | Missatges i grups | Tot | 🟢 Baixa | 13 |

A PB-15 i PB-16 els punts són només els de la part que falta.

### 9.2. Sprint planning

**Sprint goal:** que una persona gran, el seu familiar i el seu metge puguin provar el mòdul de salut amb el seu propi accés.

**Quants punts hi caben.** Hem completat 20, 26 i 32 punts, una mitjana de 26. En planifiquem 20 per no repetir l'excés de l'sprint 3 i deixar marge per a les proves amb usuaris.

**Sprint backlog**

| Tasca | Element | Prioritat | Punts | Estat |
|---|---|---|---|:---:|
| T4.1 Entrar i sortir amb usuari i contrasenya | PB-22 | 🔴 Alta | 3 | ⬜ |
| T4.2 Convidar una persona i que només tingui accés quan ho accepti | PB-15 | 🔴 Alta | 3 | ⬜ |
| T4.3 Marcar una alerta com a atesa i veure qui l'ha atès | PB-16 | 🔴 Alta | 2 | ⬜ |
| T4.4 Pantalla de medicació amb la posologia | PB-17 | 🟡 Mitjana | 2 | ⬜ |
| T4.5 Enviar els recordatoris a l'hora de cada presa | PB-18 | 🟡 Mitjana | 3 | ⬜ |
| T4.6 Confirmar una presa | PB-18 | 🟡 Mitjana | 2 | ⬜ |
| T4.7 Botó d'ajuda visible a totes les pantalles, amb avís simulat | PB-21 | 🟡 Mitjana | 5 | ⬜ |

Els responsables es decidirien al planning.

**Per a més endavant:** les videotrucades i els missatges i grups formarien el mòdul social, que és l'altre gran objectiu del client.
