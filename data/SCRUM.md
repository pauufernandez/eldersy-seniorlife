# Eldersy: organització del projecte

## 1. L'empresa

Eldersy desenvolupa tecnologia senzilla per a persones grans que viuen soles. Tres principis guien les nostres decisions:

- **L'autonomia primer.** La persona gran decideix qui veu les seves dades.
- **Simplicitat.** Poques opcions per pantalla i accions de menys de deu segons.
- **Transparència amb el client.** Diem què està fet, què és simulat i què falta.

## 2. Equip

| Rol | Persona | Responsabilitat | Feina feta |
|---|---|---|---|
| Scrum Master | Pau Yi | Facilita les reunions, treu obstacles, vetlla perquè se segueixi Scrum i fa visible el progrés de l'equip | Actualitzar el tauler, portar les reunions puntuals, dirigir la retrospectiva i preparar la demo |
| Developer | Pau Fernández | Desenvolupa el producte | Diagrames (preguntes 5 a 9), wireframes i codi amb els seus tests |
| Product Owner | Ivan Arias | Prioritza el backlog i accepta la feina | Requisits, conflictes i dependències, llista de casos d'ús i descripcions DCUS |

## 3. Origen de la idea

Com va sorgir Eldersy?
Vam fer un Brainstorming i d'alla vam treure la nostra empresa. (Fet en un bloc de notes. Dia 05/12/26)

<img src="image.png" alt="brainstorming" width="400">

## 4. Product backlog

La prioritat és una proposta: l'ha de confirmar el Product Owner. L'estimació l'ha de fer l'equip.
Fem un Product Backlog on imprimim totes les funcionalitats que haura de tenir la nostra empresa pel dia 18 de Dic. 
De cada funcionalitat especifiquem la seva prioritat, estat i estimació del que ha de fer.
Estimem la dificultat amb planning Poker
Utilitzem Trello. (Dia 07/12/26)

<img src="image-1.png" alt="alt text" width="450">
<img src="image-2.png" alt="alt text" width="450">

## 5. Sprints

Hem agrupat la feina en tres sprints, amb durades diferents.

| Sprint | Final | Objectiu | Preguntes |
|---|---|---|---|
| 1 | 8 de desembre | Entendre el problema, aclarir les necessitats de la nostra empresa, i poder mostrar-li al client una idea formal | 1 a 5 |
| 2 | 16 de desembre | Dissenyar el comportament, el model de dades del domini i els wireframes visuals de l'aplicació | 6 a 10 |
| 3 | 18 de desembre | Implementar el prototip funcional, revisar i polir tota la memòria, i preparar la demo final per al client | Totes |

### Sprint 1: entendre el problema

- **Entrega:** 8 de desembre de 2026
- **Objectiu:** acordar amb el client què ha de fer el sistema
- **Resultat:** preguntes 1 a 5 (requisits, conflictes, casos d'ús i DCUS)

**Per què l'entrega arriba fins a la pregunta 5**

Les preguntes 1 a 5 defineixen *què* ha de fer el sistema, i de la 6 a la 11 es defineix *com*. Els diagrames d'activitat i de seqüència, les classes i el codi es basen en els casos d'ús. Un canvi del client en un cas d'ús obligaria a refer-los. Tallar aquí permet que el client ho validi abans de dissenyar i programar.

**SPRINT BACKLOG** (Dia 08/12/2026)

<img src="image-3.png" alt="alt text" width="450">

### Sprint 2: disseny del sistema i wireframes

- **Entrega:** 16 de desembre de 2026
- **Objectiu:** dissenyar el comportament, el model de dades del domini i els wireframes visuals de l'aplicació
- **Resultat:** preguntes 6 a 10 (diagrames d'activitat i de seqüència, model del domini i wireframes)
- **Canvi a partir del feedback:** les associacions entre actors i casos d'ús ja no porten punta de fletxa

**Per què aquesta fase va abans del codi**

Un cop validats els casos d'ús de l'Sprint 1, aquest sprint se centra en definir *com* funcionarà internament el sistema i com es veurà. Fer els diagrames, el model del domini i els wireframes abans de programar ens evita haver de refer codi més endavant i deixa tota la base llesta per implementar el prototip a l'Sprint 3.

**SPRINT BACKLOG** (Dia 16/12/2026)

<img src="image-4.png" alt="alt text" width="450">

### Sprint 3: prototip funcional, memòria i demo final

- **Entrega:** 18 de desembre de 2026
- **Objectiu:** implementar el prototip funcional, revisar i polir tota la memòria, i preparar la demo final per al client
- **Resultat:** pregunta 11 (codi del mòdul de salut amb 51 tests), revisió de la memòria i organització del projecte
- **Tasques:**
  - [x] Pujar la memòria i el codi al repositori
  - [x] Crear el tauler a Trello amb l'estat real de cada element
  - [x] Estimar el backlog amb Planning Poker
  - [ ] Provar l'aplicació entre tots tres i anotar els errors
  - [x] Fer la retrospectiva
  - [x] Preparar la demo

**Per què el repositori comença aquí**

Les preguntes 1 a 10 són principalment documentació i es van treballar fora de Git. Vam crear el repositori en aquesta fase final, quan ja disposàvem del codi de la pregunta 11 per pujar, i per això té pocs commits. 
PD: Tot aquest .md es va fer en un Google Docs, passat a un .md per millorar la formalitat amb el client.

**SPRINT BACKLOG** (Dia 18/12/2026)

<img src="image-5.png" alt="alt text" width="450">

### Proper sprint (proposta)

- **Objectiu:** que el mòdul es pugui provar amb usuaris
- **Candidats:** accés amb contrasenya, convidar persones, marcar alertes com a ateses i recordatoris de medicació

## 6. Definició de fet

Una funcionalitat està feta quan:

1. Compleix el flux principal i els alternatius del seu cas d'ús.
2. Té tests i passen tots.
3. Comprova els permisos de qui hi accedeix.
4. La memòria i el README estan actualitzats.
5. El Product Owner l'ha acceptada.

## 7. Retrospectiva

Data: 17/12/2026

| Què ha anat bé | Què cal millorar | Què farem diferent |
|---|---|---|
| Els últims sprints han anat molt més fluids i ens hem coordinat millor | Al principi ens vam coordinar malament i vam anar molt apurats de temps; tampoc vam registrar el seguiment des del principi | Tauler actualitzat des del primer dia, millor repartiment inicial de la feina i un commit per tasca acabada |
| Vam saber prioritzar una versió prèvia coherent i funcional per ensenyar al client | No hem pogut acabar totes les funcionalitats previstes | Definir millor l'abast de cada sprint i ajustar les expectatives des del principi |
| En general ens hem organitzat bé i ens hem anat entenent entre nosaltres | No hem fet *Daily Scrums*; només hem fet alguna trucada puntual per WhatsApp per veure com anava, però res rutinari ni formal | Fixar una *Daily Scrum* curta (10-15 min) i periòdica per detectar bloquejos i seguir el progrés de forma constant |
