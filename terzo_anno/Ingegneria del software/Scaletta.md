Ecco una **scaletta dettagliata dei moduli e degli argomenti chiave** da studiare per l'esame di Ingegneria del Software, strutturata sulla base del programma e delle prove d'esame presenti nei materiali del corso.

---

### 1. Introduzione all'Ingegneria del Software e Ciclo di Vita (SDLC)

- **Concetto di Ingegneria del Software**: definizione come disciplina metodologica ed empirica per lo sviluppo, la manutenzione e la misura della qualità del software.
- **Ciclo di Vita del Software (SDLC)**: le fasi fondamentali di analisi dei requisiti, progettazione architetturale e di dettaglio, codifica e debugging, testing/verifica, deployment e manutenzione.
- **Aspetti Economici e Produttività**: stima dello sforzo (_effort_, espresso in persone-tempo), misura della produttività (LoC/effort) e costi del software (con focus sulla manutenzione come fase economicamente prevalente).
- **Sfide e Miti**: il mito del _"Silver Bullet"_, la legge di Brooks e il ruolo dell'Intelligenza Artificiale (LLM) nelle varie fasi del ciclo di vita.

---

### 2. Ingegneria dei Requisiti

- **Classificazione dei Requisiti**: distinzione tra requisiti funzionali, non funzionali/di qualità e vincoli (a livello business, utente e sistema).
- **Qualità e Misurabilità**: utilizzo del modello **ISO/IEC 25010:2023** per trasformare requisiti informali e vaghi in metriche verificabili.
- **Formati di Specifica**:
    - **Casi d'Uso (Use Case)**: struttura, attori, scenari e relazioni di estensione (`extend`) e inclusione (`include`).
    - **User Story**: stesura tramite tecniche agili e criteri di accettazione verificabili (es. formato Gherkin o EARS).

---

### 3. Processi di Sviluppo, Agilità e Frameworks

- **Sviluppo Iterativo vs Sequenziale**: motivazioni teoriche e pratiche del modello iterativo basato su cicli di feedback ravvicinati.
- **Metodologie Agili e Extreme Programming (XP)**: principi del Manifesto Agile, pratiche di Test-Driven Development (TDD), refactoring, integrazione continua (CI) e rilascio continuo.
- **Framework Scrum**:
    - **Ruoli**: Product Owner, Scrum Master, Developers.
    - **Eventi**: Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective.
    - **Artefatti e Impegni**: Product Backlog, Sprint Backlog, Incremento, Definition of Done (DoD).
    - **Metriche Agili**: velocità del team e lettura dei grafici _Burndown_.
- **Framework Essence (OMG)**: il Kernel, i tre domini (Cliente, Soluzione, Endeavor) e il tracciamento dello stato tramite gli _Alpha_ (Requisiti, Sistema Software, Lavoro, Team, Modo di Lavorare).

---

### 4. Modellazione Object-Oriented e UML

- **Fondamenti OO**: classi, oggetti, ereditarietà, polimorfismo, _late binding_, distinzione concettuale e sintattica tra _overloading_ e _overriding_.
- **Diagrammi UML per l'Esame Pratico**:
    - **Diagramma delle Classi**: estrazione di classi, attributi, metodi e relazioni (associazione, aggregazione, composizione, ereditarietà) da un testo descrittivo.
    - **Diagramma dei Casi d'Uso**: modellazione delle funzionalità utente.
    - **Diagramma di Attività**: rappresentazione di flussi di lavoro o logiche operative.

---

### 5. Progettazione Architetturale e Design Patterns

- **Principi di Architettura**: scomposizione modulare, accoppiamento (_coupling_), coesione (_cohesion_), _information hiding_ e modularità.
- **Design Patterns (Gang of Four)**:
    - **Creazionali**: Singleton, Factory Method, Abstract Factory, Builder, Prototype/Clone.
    - **Strutturali**: Decorator, Proxy.
    - **Comportamentali**: Strategy (con focus applicativo), Visitor, Chain of Responsibility, Mediator.

---

### 6. Qualità del Software, Testing e Verifica (V&V)

- **Tassonomia dei Malfunzionamenti**: distinzione formale tra errore (umano), difetto (_fault/bug_ nel codice) e guasto (_failure_ in esecuzione).
- **Tecniche di Testing**:
    - **Black-box Testing**: test funzionale basato su specifiche di ingresso/uscita.
    - **White-box Testing**: test strutturale basato sulla conoscenza del codice sorgente.
    - **Criteri di Copertura White-box**: copertura dei comandi (_statement_), delle decisioni (_branch_) e dei cammini (_path_).
- **Misurazione della Qualità e Analisi Statica**:
    - Metodologia **Goal-Question-Metric (GQM)**.
    - Metrice di complessità: Complessità Ciclomatica di McCabe e Lines of Code (LOC).
    - Analisi statica del codice (es. Quality Gate con SonarQube).
- **Testing del Codice Generato da AI/LLM**: rischi legati ad allucinazioni (es. dipendenze inesistenti o _slopsquatting_), verifica della sicurezza e debito tecnico.

---

### 7. Linguaggi di Programmazione e Paradigmi

- **C++**: ereditarietà virtuale, polimorfismo parametrico tramite Template e specializzazione dei template.
- **Java**: interfacce e classi astratte, implementazione dei pattern comportamentali (es. Strategy) e caratteristiche del type system (es. assenza di metaclassi).
- **Python**: supporto alla programmazione OO, utilizzo di decoratori, type hints, riflessione e introspezione.
- **Cenni sui Paradigmi**: programmazione logica (Prolog) in contrapposizione ai paradigmi imperativo, OO e funzionale.

---
