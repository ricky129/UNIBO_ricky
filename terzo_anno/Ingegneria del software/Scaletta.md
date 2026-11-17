# 1. **Fondamenti di Ingegneria del software e ciclo di vita**
> Lucidi: [[Lucidi/1 La produzione del sw.pdf|1 La produzione del sw]] · [[Lucidi/2_ing_sw.pdf|2_ing_sw]]

- **Definizione e natura della disciplina**: l'Ingegneria del software come disciplina metodologica ed empirica.
- **Ciclo di vita del software**: le fasi di analisi dei requisiti, progettazione, codifica, testing, deployment e manutenzione.
- **Vincoli di progetto**: il triangolo di ferro composto da tempo, costo e scopo.
- **Economia e attributi del software**: differenza tra attributi interni ed esterni del software e gestione dei costi di manutenzione.

---

# 2. **Ingegneria dei requisiti e modellazione UML**
> Lucidi: [[Lucidi/6_requisiti_2026_v3 - 6_requisiti_2026_v3.pdf|6_requisiti_2026_v3]] · [[Lucidi/A2026.IS.L01.IntroUML.P1.pdf|IntroUML P1]] · [[Lucidi/A2026.IS.L01.IntroUML.P2.pdf|IntroUML P2]]

- **Tipologie di requisiti**: distinzione tra requisiti funzionali, requisiti di qualità e vincoli di sistema.
- **Standard di qualità**: classificazione delle caratteristiche di qualità secondo il modello ISO/IEC 25010.
- **Tecniche di specifica**: modellazione dei requisiti mediante Use Case con relazioni di `include` ed `extend`, e User Story con criteri di accettazione formulati in Gherkin o EARS.
- **Diagrammi UML per l'analisi e la progettazione**: diagrammi delle classi, di attività, di sequenza, di stato e dei pacchetti.

---

# 3. **Framework Essence e Alpha States**
> Lucidi: [[Lucidi/02_Alpha_States_and_Project_Health.pptx|Alpha States & Project Health]] · [[Lucidi/03_Essentializing_Practices.pptx|Essentializing Practices]] · [[Lucidi/CF01.GettingStarted.pdf|CF01 Getting Started]] · [[Lucidi/CF03.StudioAndPDSL.pdf|CF03 Studio & PDSL]]

- **Architettura dello standard OMG Essence**: framework agnostico per descrivere e migliorare i processi di sviluppo.
- **Aree di interesse del Kernel**: Cliente, Soluzione e Impresa.
- **I 7 Alpha del Kernel**: Opportunity e Stakeholders per il Cliente, Requirements e software System per la Soluzione, Work, Team e Way of Working per l'Impresa.
- **Stati degli Alpha e Checkpoint**: monitoraggio oggettivo dello stato di salute del progetto tramite i criteri di progresso degli stati.
- **Essentializing Practices**: descrizione delle pratiche in otto parti tramite Alpha di pratica, Work Products, Attività, Competenze e Pattern.

---

# 4. **Processi Agili e Scrum in Essence**
> Lucidi: [[Lucidi/3 processi agili (rev) - 3 processi agili.pdf|3 Processi Agili]] · [[Lucidi/4 Scrum_v2.pdf|4 Scrum v2]] · [[Lucidi/04_Scrum_Through_Essence.pptx|Scrum Through Essence]]

- **Principi e pratiche agili**: concetti di Extreme Programming come Test-Driven Development, refactoring, integrazione continua e proprietà collettiva.
- **Framework Scrum**: ruoli di Product Owner, Scrum Master e Team, eventi di Sprint Planning, Daily Scrum, Review e Retrospective, ed artefatti come Product Backlog, Sprint Backlog ed Incremento con la Definition of Done.
- **Modellazione di Scrum in Essence**: definizione dello Sprint come sotto-Alpha di Work e del Product Backlog Item come sotto-Alpha di Requirements.

---

# 5. **Design patterns e architettura del software**
> Lucidi: [[Lucidi/A2025.IS.L02.DesignPatterns.pdf|Design Patterns]] · [[Lucidi/A2025.IS.L03.softwareArchitectures.pdf|software Architectures]] · [[Lucidi/L04.FocusOnJavaStrategyPattern.pdf|Focus: Java Strategy Pattern]]

- **Principi di progettazione modulare**: accoppiamento, coesione e information hiding.
- **Design Patterns della banda dei quattro**:
    - **Creazionali**: Singleton, Factory Method, Abstract Factory, Builder, Prototype.
    - **Strutturali**: Decorator, Proxy.
    - **Comportamentali**: Strategy, Visitor, Chain of Responsibility, Mediator.
- **Focus sullo Strategy Pattern**: struttura e applicazione del pattern nei linguaggi ad oggetti.

---

# 6. **Programmazione e linguaggi: Java, C++ e Python**
> Lucidi: [[Lucidi/L04.FocusOnJavaStrategyPattern.pdf|Focus: Java Strategy Pattern]] · [[Lucidi/20250922.TemplatesInCpp.pdf|Templates in C++]] · [[Lucidi/20250922.ExtraLectureOnVF.ppt|Extra Lecture: Virtual Functions]] · [[Lucidi/L05.softwareEngineeringInPython.pdf|SW Engineering in Python]] · [[Lucidi/L05.softwareEngineeringInPython.Updated.pdf|SW Engineering in Python (Updated)]]

- **Concetti di orientamento agli oggetti**: late binding, ereditarietà virtuale, distinzione tra overloading ed overriding.
- **Polimorfismo parametrico**: confronto tra i generici in Java e l'uso dei template con specializzazione in C++.
- **Python nell'Ingegneria del software**: implementazione dei decorator e gestione del codice modulare.

---

# 7. **Qualità del moftware, testing e metriche**
> Lucidi: [[Lucidi/14_sw_quality_2026.pdf|14 SW Quality 2026]]

- **Concetti base della qualità**: distinzione tra errore, difetto e guasto.
- **Verifica e Validazione**: differenza tra assicurarsi di costruire il prodotto nel modo giusto e costruire il prodotto giusto.
- **Piramide dei test**: test di unità, di integrazione, di sistema e di accettazione.
- **Tecniche di testing**:
    - **Black-box**: partizione in classi di equivalenza, analisi dei valori limite e test basati su casi d'uso.
    - **White-box**: criteri di copertura dei comandi, delle decisioni e dei cammini, e calcolo della complessità ciclomatica.
- **Misurazione della qualità**: approccio Goal-Question-Metric e configurazione dei Quality Gate nelle pipeline di rilascio.

---

# 8. **Ingegneria del software assistita da IA e LLM**
> Lucidi: [[Lucidi/05_Essence_Games_and_LLM_Assisted_Development.pptx|Essence Games & LLM-Assisted Development]] · [[Lucidi/Il-Futuro-dellIngegneria-del-software.pptx|Il Futuro dell'Ingegneria del software]]

- **Modalità di utilizzo dei modelli di linguaggio**: utilizzo degli LLM come Assistente, Collaboratore o Agente nel ciclo di vita software.
- **Sicurezza e qualità del codice generato**: impatto del codice generato sugli Alpha di Essence, verifica indipendente dei test, gestione delle allucinazioni e controllo del debito tecnico.