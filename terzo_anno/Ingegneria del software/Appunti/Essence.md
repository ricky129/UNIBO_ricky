Lo standard **OMG Essence** fornisce una **teoria comune e un linguaggio condiviso** per descrivere, valutare e migliorare qualsiasi processo di sviluppo software, indipendentemente dalla metodologia adottata dal team. Questa guida raccoglie tutti i concetti fondamentali richiesti per l'esame, partendo dalle origini dello standard e dalla struttura del Kernel fino alla composizione delle pratiche, all'analisi di Scrum, ai giochi collaborativi e alla gestione dello sviluppo assistito da modelli linguistici di grandi dimensioni. Ogni sezione integra la teoria con i casi pratici e gli esercizi svolti presentati durante il corso.
# 1. Origini, natura e obiettivi dello standard OMG Essence
Lo sviluppo software soffre storicamente di una forte frammentazione: team e organizzazioni adottano pratiche in modo disomogeneo, spesso senza una base teorica condivisa che consenta di valutarne l'efficacia reale e di migliorarle in modo sistematico. Per superare questa mancanza di fondamenti scientifici, nel 2009 **Ivar Jacobson**, Bertrand Meyer e Richard Soley avviarono **SEMAT**, Software Engineering Method and Theory, un'iniziativa accademica e industriale dedicata alla creazione di una teoria solida per la disciplina. Ivar Jacobson, co-autore del metodo RUP e pioniere dei casi d'uso, è considerato il padre del framework. Dopo anni di lavoro collaborativo e validazione su casi reali, nel **2012** venne pubblicata la prima specifica del Kernel di Essence, che nel **2014** divenne ufficialmente uno standard dell'**Object Management Group**, lo stesso organismo internazionale che governa UML e BPMN.

Per comprendere Essence è essenziale evitare un equivoco frequente: **Essence non è una nuova metodologia** in competizione con Scrum, Kanban, RUP o SAFe. Al contrario, è un **metamodello standardizzato** che descrive l'essenza stessa di qualsiasi processo di sviluppo. Mentre una metodologia prescrive ruoli, eventi o artefatti specifici da seguire, Essence fornisce un **nucleo comune e un linguaggio universale** per rappresentare ciò che una metodologia fa, individuare ciò che lascia implicito o scoperto e integrare pratiche diverse come **mattoncini intercambiabili** su misura per il contesto del team.

La tabella seguente mette a confronto le caratteristiche di una metodologia tradizionale con quelle del metamodello Essence, chiarendo perché lo standard risulti agnostico e universale.

| Dimensione                | Metodologia tradizionale                           | Standard OMG Essence                                     |
| ------------------------- | -------------------------------------------------- | -------------------------------------------------------- |
| Natura                    | Processo o framework prescrittivo da adottare      | Metamodello standardizzato per descrivere processi       |
| Rapporto con altri metodi | Spesso alternativo o rigido                        | Integrativo, potenzia e compone pratiche diverse         |
| Focus della valutazione   | Completamento di documenti o rispetto di cerimonie | Raggiungimento di esiti osservabili e stato di salute    |
| Adattabilità              | Richiede adattamenti esterni al metodo             | Permette di comporre pratiche modulari attorno al Kernel |

Questa impostazione sposta l'attenzione dallo studio meccanico di un singolo processo al **pensiero critico sui processi**, permettendo di **diagnosticare i problemi** di un progetto e di **adattare il metodo di lavoro** in base al contesto.
# 2. Il Kernel, le tre aree di interesse e i sette Alpha
Il cuore dello standard è il **Kernel**, un **insieme minimo e universale di elementi essenziali che devono progredire** in qualsiasi iniziativa software. Al centro del Kernel si trovano sette concetti fondamentali chiamati **Alpha**, elementi essenziali dello sforzo di sviluppo rilevanti per valutarne il progresso e la salute. La vera innovazione introdotta dagli Alpha risiede nel cambio di prospettiva: invece di verificare se un documento è stato prodotto, si verifica se determinati **esiti concreti** sono stati raggiunti.

Il Kernel organizza i sette Alpha in **tre aree di interesse** distinte, ciascuna identificata da un colore specifico per offrire una visione immediata e olistica del progetto:
- **Customer**, in verde: rappresenta il valore per utenti e committenti e garantisce che il progetto resti focalizzato sul soddisfare bisogni reali e generare impatto concreto. Comprende gli Alpha **Opportunity** e **Stakeholders**.
- **Solution**, in giallo: riguarda la specifica e lo sviluppo tecnico del sistema, assicurando che la soluzione sia ben definita, coerente e in evoluzione controllata. Comprende gli Alpha **Requirements** e **Software System**.
- **Endeavor**, in blu: gestisce l'organizzazione del lavoro, le persone e gli strumenti, assicurando che il modo di operare sia efficace, sostenibile e adatto al contesto. Comprende gli Alpha **Work**, **Team** e **Way of Working**.

Ogni Alpha evolve attraverso una **sequenza ordinata di stati**. La tabella seguente riepiloga tutti i sette Alpha con la rispettiva area, la definizione ufficiale e la sequenza completa degli stati prevista dal Kernel.

| Alpha           | Area     | Definizione                                                                                              | Sequenza degli stati                                                                        |
| --------------- | -------- | -------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| Opportunity     | Customer | Insieme di circostanze che rendono appropriato sviluppare o modificare un sistema software               | Identified, Solution Needed, Value Established, Viable, Addressed, Benefit Accrued          |
| Stakeholders    | Customer | Persone, gruppi o organizzazioni che influenzano o sono influenzati da un sistema software               | Recognized, Represented, Involved, In Agreement, Satisfied for Deployment, Satisfied in Use |
| Requirements    | Solution | Ciò che il sistema software deve fare per cogliere l'opportunità e soddisfare gli stakeholder            | Conceived, Bounded, Coherent, Acceptable, Addressed, Fulfilled                              |
| Software System | Solution | Sistema composto da software, hardware e dati il cui valore primario deriva dall'esecuzione del software | Architecture Selected, Demonstrable, Usable, Ready, Operational, Retired                    |
| Work            | Endeavor | Attività che comporta sforzo mentale o fisico svolta per raggiungere un risultato                        | Initiated, Prepared, Started, Under Control, Concluded, Closed                              |
| Team            | Endeavor | Gruppo di persone attivamente impegnate nello sviluppo, manutenzione, consegna o supporto di un sistema  | Seeded, Formed, Collaborating, Performing, Adjourned                                        |
| Way of Working  | Endeavor | Insieme su misura di pratiche e strumenti usati da un team per guidare e supportare il proprio lavoro    | Principles Established, Foundation Established, In Use, In Place, Working Well, Retired     |
## Come funziona l'avanzamento per checkpoint
Ogni stato di un Alpha è definito da una checklist di condizioni osservabili chiamate **checkpoint**. Un Alpha avanza a un nuovo stato soltanto quando **tutte le voci della checklist** di quello stato sono soddisfatte sulla base di **evidenze verificabili** o di un accordo informato del team, mai per una semplice aspirazione o perché è stato compilato un artefatto. Per esempio, nell'Alpha Requirements, la sola aggiunta di una nuova user story nel backlog non fa avanzare lo stato: è necessario soddisfare i checkpoint della comprensione condivisa, da **Conceived** ad **Acceptable**, prima di passare alla realizzazione, **Addressed**, e alla piena verifica, **Fulfilled**. Analogamente, più artefatti diversi possono concorrere insieme a soddisfare un singolo checkpoint, ma **il completamento di un documento non sostituisce mai la valutazione dell'Alpha** corrispondente.

Il **monitoraggio congiunto dei sette Alpha** consente di governare il progetto in modo equilibrato, collegando la dimensione del valore di business a quella tecnica e organizzativa.
# 3. Valutazione della salute del progetto e diagnostica delle anomalie
Valutare la salute di un progetto con Essence significa distinguere chiaramente tra lo **stato corrente**, ovvero l'ultimo stato di cui il team può dimostrare tutti i checkpoint con **evidenze reali**, e lo **stato successivo desiderato**. Quando emergono **disallineamenti tra gli stati** dei diversi Alpha, il Kernel mette subito in luce i rischi nascosti.

Tra le anomalie tipiche segnalate nei materiali del corso rientrano:
- Un Alpha **Software System** già avanzato verso stati dimostrativi o operativi mentre **Requirements** resta poco delimitato o privo di accordo con gli stakeholder: **una pipeline di rilascio solida non compensa requisiti non delimitati**.
- La confusione tra **dimensione del backlog** e **maturità dei requisiti**: avere molte voci nel backlog non significa che i requisiti siano coerenti o accettati.
- **Stakeholder** che dichiarano soddisfazione senza evidenze provenienti dall'**uso reale del sistema**.
- Un **Way of Working** dichiarato consolidato nonostante problemi ricorrenti dimostrino la necessità di adattarlo.
## Caso svolto: UniMagic dopo tre settimane
Un esempio centrale del corso riguarda il progetto **UniMagic** dopo tre settimane di lavoro. Le evidenze raccolte mostrano che il team ha intervistato dodici studenti e quattro membri del personale amministrativo, dispone di un **prototipo cliccabile** che dimostra la prenotazione degli appuntamenti, gestisce un **backlog di 46 elementi** con livello di dettaglio disomogeneo e ha una pipeline di deployment funzionante, ma **non ha ancora avviato la revisione della privacy**.

Analizzando queste evidenze tramite gli stati degli Alpha emerge una diagnosi precisa:
- **Requirements** è al massimo nello stato **Bounded**: esistono interviste e un backlog, ma i vincoli sulla privacy restano irrisolti e mancano coerenza e accordo completo.
- **Software System** è nello stato **Demonstrable**: il prototipo mostra uno scenario funzionante, ma manca la prontezza operativa.
- **Work** è nello stato **Started**: l'esecuzione è iniziata, ma l'incertezza su priorità e ambito impedisce di dichiararlo **Under Control**.
- **Stakeholders** è nello stato **Represented**: diversi gruppi hanno contribuito, ma non sono ancora stati raggiunti accordo formale e soddisfazione.

La decisione operativa che ne deriva è chiara: lo squilibrio principale sta tra una soluzione già dimostrabile e requisiti di privacy ancora non chiariti. Nell'iterazione successiva il team deve **evitare di espandere l'implementazione** finché non avrà stabilito un **accordo con gli stakeholder sugli scenari sensibili per la privacy** e sui relativi criteri di accettazione.
## Protocollo di valutazione in 30 minuti
Per eseguire una valutazione rapida ed efficace, il team può seguire una procedura strutturata in quattro passi:
1. Selezionare **due o tre Alpha rilevanti** per la decisione corrente.
2. Lasciare che ciascun partecipante valuti gli stati **in modo indipendente** in base alle evidenze disponibili.
3. Discutere esclusivamente i **checkpoint contestati** e le **dipendenze critiche** tra Alpha.
4. Registrare l'esito in un **evidence record** che riporti Alpha, stato corrente proposto, evidenze a supporto, eventuali dubbi o dissensi, stato successivo obiettivo con le evidenze mancanti, azione correttiva, responsabile e data di riesame.

Questo approccio trasforma la valutazione da giudizio soggettivo a **conversazione strutturata orientata alle azioni correttive**.
# 4. Essentializing Practices: descrivere e comporre le pratiche
Se il Kernel fornisce i punti di ancoraggio universali, le **pratiche** forniscono la guida operativa specifica per il contesto. Il processo con cui si traduce una pratica concreta nel linguaggio standard di Essence si chiama **essenzializzazione**. Un metodo di lavoro completo nasce proprio dalla **composizione di più pratiche essenzializzate attorno al Kernel**.

Il linguaggio Essence utilizza **quattro tipi principali di elementi**, affiancati dai **pattern**:
- **Alpha**: elemento essenziale dello sforzo di sviluppo di cui si traccia il progresso tramite stati. Una pratica può introdurre un proprio **Alpha specifico** solo se ha un **ciclo di vita autonomo** rilevante per le decisioni, oppure un **sotto-Alpha** quando approfondisce un concetto già appartenente a un Alpha del Kernel, evitando duplicazioni.
- **Work Product**: artefatto tangibile prodotto durante il lavoro, dotato di **livelli di dettaglio** che indicano quando è sufficientemente maturo per l'uso. Fornisce evidenze per uno o più Alpha ma **non sostituisce la valutazione dei loro stati**.
- **Activity**: azione svolta dai praticanti che fa avanzare o valuta uno o più Alpha, caratterizzata da **condizioni di ingresso e di uscita** e collocata all'interno di uno degli **Activity Spaces** del Kernel. Le attività devono restare sufficientemente piccole da potersi combinare con altre pratiche.
- **Competency**: abilità, conoscenza o capacità necessaria per svolgere un determinato tipo di lavoro, **distinta dal titolo formale del ruolo**. Deve includere **competenze di dominio e di verifica**, non solo l'uso di strumenti.
- **Pattern**: soluzione riutilizzabile a un problema ricorrente. Un **pattern di ruolo** raggruppa responsabilità e regole di collaborazione, collegando più pratiche **senza trasformare i ruoli in Alpha del Kernel**.
## Lo schema descrittivo in otto parti
Per rendere le pratiche confrontabili e componibili, il corso adotta uno schema ripetibile in otto punti:
1. **Scopo** della pratica.
2. **Alpha interessati** nel Kernel.
3. **Work Products** prodotti e relativi livelli di dettaglio.
4. **Activities** con condizioni di ingresso e uscita.
5. **Competencies** richieste e livelli attesi.
6. **Criteri di progresso**.
7. **Esempio applicativo** concreto.
8. **Supporto tramite LLM** e relative salvaguardie.
## Composizione di pratiche, sovrapposizioni e lacune
Un team può combinare pratiche diverse, ad esempio Product Ownership per guidare valore e priorità, User Stories o Use Cases per sviluppare i requisiti, Scrum per coordinare il lavoro iterativo, TDD e pratiche architetturali per la qualità tecnica e Retrospettive per adattare il Way of Working. Mappando le attività sugli **Activity Spaces** del Kernel è possibile diagnosticare la composizione: una **sovrapposizione** è accettabile se responsabilità ed evidenze restano chiare, un **conflitto** emerge quando due pratiche prescrivono decisioni incompatibili, mentre una **lacuna** si verifica quando un Alpha o un Activity Space importante rimane privo di guida operativa.
## Esempi svolti: Use Case Lite e Code Review
Nel caso di **Use Case Lite**, la pratica si aggancia all'Alpha **Requirements** del Kernel introducendo due sotto-Alpha, **Use Case** e **Use-Case Slice**, tre Work Products, ovvero Use-Case Model, Use-Case Narrative e Use-Case Slice Test Cases, e quattro attività distribuite tra gli spazi **Understand the Requirements** e **Test the System**: Find Actors and Use Cases, Slice the Use Cases, Prepare a Use-Case Slice e Test a Use-Case Slice.

Nell'esercizio svolto di **essenzializzazione della Code Review**, la pratica viene definita con scopo di valutare le modifiche al codice prima dell'integrazione e condividere conoscenza implementativa. L'Alpha primario è **Software System**, supportato da Team e Way of Working; il Work Product è il **Review Record** con rilievi, decisioni ed evidenze di verifica; le attività sono Prepare Review, Examine Change, Resolve Findings e Confirm Integration; le competenze richieste coprono sviluppo, testing, comprensione del sistema e comunicazione costruttiva; infine l'LLM può suggerire domande di revisione purché un **revisore qualificato verifichi ogni rilievo**.

Saper scomporre qualsiasi pratica secondo questi elementi permette di analizzare in profondità anche framework completi come Scrum.
# 5. Scrum attraverso Essence e Scrum Lite
**Scrum** è il caso di studio principale con cui nel corso si mostra come Essence renda esplicite le relazioni lasciate implicite dalle guide tradizionali. Nel modello essenziale di Scrum, noto anche come **Scrum Lite**, i concetti della Scrum Guide vengono classificati secondo il linguaggio Essence e collegati direttamente agli **Alpha del Kernel**.

La tabella seguente mostra la mappatura completa degli elementi di Scrum nel linguaggio Essence.

| Categoria Essence  | Elementi di Scrum                                                             | Collegamento con il Kernel                                                       |
| ------------------ | ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| Pattern di ruolo   | Product Owner, Scrum Master, Scrum Team                                       | Sostengono Opportunity, Stakeholders, Requirements, Team, Work e Way of Working  |
| Attività           | Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective, Refinement | Fanno avanzare gli Alpha nelle aree Solution ed Endeavor                         |
| Prodotti di lavoro | Product Backlog, Sprint Backlog, Increment, Definition of Done                | Forniscono evidenze per Requirements, Work e Software System                     |
| Alpha di pratica   | Sprint, Product Backlog Item                                                  | Sprint è sotto-Alpha di Work; Product Backlog Item è sotto-Alpha di Requirements |
## Pattern di ruolo
- **Product Owner**: responsabile delle decisioni sul valore del prodotto e dell'ordinamento del backlog; rappresenta una **funzione decisionale unitaria e non un comitato**, richiede rappresentanza degli stakeholder e competenza analitica e sostiene gli Alpha **Opportunity**, **Stakeholders** e **Requirements**.
- **Scrum Master**: supporta l'adozione efficace e il miglioramento di Scrum, aiuta a **rimuovere gli impedimenti** e rafforza l'autonomia del team; sostiene principalmente **Team** e **Way of Working**.
- **Scrum Team**: riunisce le competenze necessarie per creare un **Increment utilizzabile**, pianifica e adatta collettivamente il lavoro, condivide la responsabilità della qualità e fornisce evidenze sull'avanzamento di **Team** e **Work**.
## Attività
Ogni attività di Scrum ha uno scopo operativo preciso e fa avanzare in modo mirato gli Alpha universali:
- **Sprint Planning**: definisce lo **Sprint Goal**, seleziona Product Backlog Item coerenti verificando capacità, dipendenze e prontezza e costruisce un piano iniziale credibile; porta **Work** verso **Under Control** e **Requirements** verso **Coherent**.
- **Daily Scrum**: breve ispezione del progresso verso lo Sprint Goal e adattamento del piano sulla base delle evidenze correnti, utile a **far emergere gli impedimenti** senza trasformarsi in un semplice resoconto individuale; mantiene **Work** in **Under Control** e sostiene **Team** in **Collaborating**.
- **Sprint Review**: ispezione dell'Increment reale con gli stakeholder rilevanti per discutere valore ottenuto e mancante e aggiornare decisioni e priorità del backlog, usando **evidenze del sistema anziché una presentazione cerimoniale**; fornisce evidenze per **Software System** in **Demonstrable** e **Usable** e porta **Stakeholders** verso **In Agreement**.
- **Sprint Retrospective**: ispezione di Team e Way of Working per scegliere un **piccolo esperimento di miglioramento** con responsabile e criteri di successo, verificandone l'effetto in uno Sprint successivo; agisce su **Way of Working** verso **In Place** e **Working Well** e consolida **Team** verso **Performing**.
- **Refinement**: attività continua di rifinitura dei Product Backlog Item che aumenta il **livello di dettaglio** quando diventa utile a renderli pronti per gli Sprint futuri, supportando **Requirements** e **Work**.
## Prodotti di lavoro
- **Product Backlog**: elenco ordinato del lavoro pianificato sul prodotto, il cui ordine esprime le **decisioni correnti sul valore**; supporta gli Alpha Requirements e Work **ma non li sostituisce**.
- **Sprint Backlog**: insieme dei Product Backlog Item selezionati per lo Sprint e **piano operativo** per raggiungere lo **Sprint Goal**, aggiornato dal team man mano che emergono nuove informazioni.
- **Increment**: risultato integrato del lavoro completato in forma coerente che fornisce evidenze sull'evoluzione di **Software System**; deve soddisfare la **Definition of Done**, pur potendo ancora rivelare requisiti insoddisfatti tramite il feedback degli stakeholder.
- **Definition of Done**: insieme condiviso delle **condizioni di qualità** richieste per considerare completo un Increment; fornisce evidenze oggettive per i checkpoint di **Software System** e **Work** ed evolve al cambiare dei rischi, dell'architettura o delle aspettative operative.
## Alpha di pratica
- **Sprint**: **iterazione a durata fissa** che organizza una porzione delimitata di Work attorno a un obiettivo condiviso, lo **Sprint Goal**. Il suo ciclo di vita evolve attraverso quattro stati monitorabili:
  - **Prepared**: obiettivo, ambito, partecipanti e condizioni supportano l'avvio dello Sprint.
  - **In Progress**: il team coordina il lavoro e gestisce le informazioni emergenti.
  - **Reviewed**: gli stakeholder ispezionano l'Increment e i risultati raggiunti.
  - **Closed**: le decisioni di follow-up e le azioni di miglioramento sono registrate.
- **Product Backlog Item**: singola voce di lavoro che evolve dall'idea iniziale al contributo completato attraverso comprensione, prontezza, implementazione e accettazione, collegando gli Alpha **Requirements**, **Work** e **Software System**.
## Caso svolto: the troubled Sprint su UniMagic
Nella terza iterazione di UniMagic, un piccolo team di startup sotto pressione per il contratto con la University of Warthog subisce le dimissioni improvvise di uno sviluppatore, accumula problemi tecnici di integrazione e mantiene requisiti poco chiari sulla privacy. Lo Sprint Backlog presenta dodici elementi ma **nessun Sprint Goal esplicito**; otto elementi sono stati codificati, cinque superano i test, **solo tre soddisfano la Definition of Done** e il **Product Owner non ha ancora esaminato l'Increment**.

La diagnosi tramite Essence individua immediatamente le criticità:
- **Sprint** è ancora **In Progress**, poiché mancano le condizioni di revisione e retrospettiva.
- **Work** non è dimostrabilmente **Under Control**, perché le evidenze di completamento e di ambito sono in conflitto.
- **Requirements** presenta elementi **non ancora confermati dal Product Owner**.
- **Software System** dispone di evidenze **Done soltanto per tre elementi su dodici**.

Le azioni correttive indicate dalla soluzione sono **definire uno Sprint Goal coerente** ed **esaminare l'Increment integrato con il Product Owner**, quindi usare la retrospettiva per capire perché siano entrati nello Sprint elementi **privi di adeguata prontezza**.
# 6. Carte, giochi collaborativi e sviluppo assistito da LLM
Uno degli aspetti più distintivi di Essence è la traduzione del Kernel in **carte fisiche**. Le carte **esternalizzano le definizioni** degli stati e dei checkpoint, trasformando concetti astratti in strumenti tangibili per guidare conversazioni strutturate attorno alle evidenze. In questi giochi, **il disaccordo tra i membri del team non è un ostacolo ma un segnale diagnostico prezioso** che evidenzia incertezze nascoste, lasciando comunque al team la **responsabilità finale del giudizio**.

La tabella seguente sintetizza i principali giochi collaborativi presentati nel corso e il loro obiettivo operativo.

| Gioco o tecnica        | Meccanismo operativo                                                                                                                      | Scopo principale                                                     |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| Progress Poker         | Ogni partecipante sceglie in segreto lo stato supportato dalle evidenze, poi tutti rivelano insieme e si discutono le divergenze maggiori | Allineare la percezione sullo stato corrente ed esporre incertezze   |
| Team Status Game       | Si selezionano gli Alpha rilevanti, si posizionano le carte dello stato corrente discutendo e si registrano evidenze mancanti             | Definire la fotografia attuale del progetto e le azioni successive   |
| Alpha State Cards Game | Si confrontano le valutazioni individuali chiedendo a ciascuno di giustificare le proprie affermazioni con prove concrete                 | Verificare la solidità delle evidenze dopo cambiamenti significativi |
| Milestone Mapping      | Il team stabilisce insieme quali stati degli Alpha costituiscono le milestone del progetto                                                | Costruire una roadmap condivisa e trasparente                        |
| Checkpoint             | Sessioni periodiche di verifica della salute del progetto basate sugli stati degli Alpha                                                  | Monitorare il progresso oggettivo nel tempo                          |
| Chasing the State      | Si sceglie un Alpha obiettivo e lo stato successivo, si esaminano i checkpoint non ancora soddisfatti e si pianificano azioni mirate      | Progettare l'iterazione per produrre le evidenze mancanti            |
| Objective Go           | Si fissa un obiettivo concreto e si identificano gli stati di tutti gli Alpha necessari a supportarlo                                     | Esporre le dipendenze tra Customer, Solution ed Endeavor             |
| Mad, Sad, Glad         | Si raccolgono segnali emotivi sull'iterazione collegandoli a Team e Way of Working                                                        | Tradurre i problemi ricorrenti in esperimenti di miglioramento       |
## Sviluppo assistito da LLM attraverso la lente di Essence
L'introduzione dei modelli linguistici di grandi dimensioni modifica profondamente il **Way of Working**, perché rende **economica e veloce la generazione di artefatti mentre la verifica rimane costosa**. Nonostante questo cambiamento, **i sette Alpha del Kernel restano pienamente validi**: gli LLM non eliminano Opportunity, Stakeholders o Requirements, il codice generato appartiene comunque a Software System e **la responsabilità di Work e Way of Working resta umana**.

Un punto chiave per l'esame riguarda la domanda se **un LLM possa essere considerato un membro del Team**. La risposta è **no**: l'Alpha Team riguarda **persone responsabili** che collaborano verso un risultato e assumono impegni verso gli stakeholder. Un modello **non possiede responsabilità giuridica o professionale**, quindi il suo impiego va modellato all'interno di **Way of Working** e dei relativi **Work Products**, **mai dentro Team**.

Il corso distingue tre modalità d'uso degli LLM, ciascuna bisognosa di controlli specifici:
- **Assistant**: il modello propone bozze o materiali che una persona esamina.
- **Collaborator**: persona e modello raffinano iterativamente un Work Product.
- **Agent**: il modello esegue più azioni delimitate sotto controlli espliciti.

In tutti e tre i casi vale una regola rigorosa: **un Work Product generato dall'IA non equivale a un avanzamento di stato dell'Alpha**. Un backlog, un test o un frammento di codice generati sono soltanto **evidenze candidate**; fluidità e volume possono nascondere la mancanza di validazione tecnica o di accordo con gli stakeholder. Ogni contributo AI attraversa un **ciclo di vita in cinque fasi**: **Requested**, con contesto, vincoli e criteri di accettazione espliciti; **Generated**, registrando modello, prompt e output quando serve tracciabilità; **Evaluated**, con controllo umano di pertinenza e difetti; **Verified**, tramite test o evidenze indipendenti; infine **Accepted** o **Rejected**, con decisione tracciabile assunta da una persona nominata e competente.

Per governare questo ciclo servono **prompt ben strutturati** che indichino il ruolo dell'output nell'attività, il contesto minimo sufficiente, il formato atteso del Work Product, i criteri di accettazione e la richiesta esplicita di segnalare le incertezze, ricorrendo eventualmente a una **verifica avversaria** per far emergere affermazioni non supportate, stakeholder omessi e condizioni capaci di ribaltare le priorità. Vanno inoltre presidiate **quattro competenze fondamentali**, ovvero **competenza di dominio**, **competenza di ingegneria del software**, **competenza di verifica** e **alfabetizzazione AI**, per contrastare rischi quali **bias di automazione**, **falsa completezza** dei documenti, **fughe di dati o privacy** nel contesto del modello, variabilità tra esecuzioni ripetute e **nuovo debito tecnico**.

Nel caso svolto sulla **user story di cancellazione appuntamento**, ovvero uno studente che cancella una prenotazione per liberare lo slot a favore di un altro studente, il prompt impone vincoli su utenti autenticati, una prenotazione attiva per slot e scadenza configurabile, **vietando di inventare politiche di notifica o penalità**. L'output genera specifiche API, regole di validazione, casi di errore, test e domande aperte per il Product Owner. L'impatto sugli Alpha è distinto: **Requirements** può avanzare solo quando il Product Owner conferma politiche e criteri di accettazione; **Software System** avanza solo dopo l'integrazione, il superamento dei test di concorrenza e la revisione della privacy su log e notifiche; **Work** diventa controllato rendendo esplicito lo sforzo di revisione; **Way of Working** avanza applicando e migliorando il protocollo sui contributi AI.
# 7. Quiz di verifica per l'esame
Le dieci domande seguenti consentono di verificare la padronanza degli argomenti principali di Essence prima di consultare le soluzioni commentate nella sezione successiva.
1. Qual è la differenza principale tra Essence e una metodologia come Scrum?
2. Quali Alpha compongono l'area di interesse Endeavor del Kernel?
3. Quando avanza effettivamente di stato l'Alpha Requirements?
4. Nel caso UniMagic dopo tre settimane, quale anomalia critica emerge confrontando Software System e Requirements?
5. Qual è la differenza tra un sotto-Alpha e un Alpha specifico di pratica nel linguaggio Essence?
6. Nel modello Scrum Lite, come vengono classificati Sprint, Product Backlog Item, Increment e Product Owner?
7. Quale evento Scrum fa avanzare principalmente gli stati di Software System e Stakeholders attraverso l'ispezione dell'Increment?
8. Come funziona il gioco del Progress Poker e qual è la funzione del disaccordo tra i giocatori?
9. Un LLM può essere modellato all'interno dell'Alpha Team? Perché?
10. Perché la generazione di una specifica o di codice da parte di un LLM non fa avanzare automaticamente gli Alpha di Essence?
## Soluzioni commentate
1. **Natura di metamodello**: Essence non è un metodo prescrittivo da seguire al posto di altri, ma un **metamodello standardizzato** che fornisce un Kernel comune e un linguaggio universale per descrivere, confrontare, valutare e comporre pratiche e metodologie esistenti come Scrum, Kanban o RUP.
2. **Area Endeavor**: comprende i tre Alpha **Work, Team e Way of Working**, dedicati all'organizzazione delle attività, alle persone coinvolte e alle pratiche e strumenti adottati.
3. **Avanzamento di Requirements**: avanza soltanto quando **tutte le voci della checklist** di checkpoint dello stato successivo sono soddisfatte tramite **evidenze verificabili**, non alla semplice scrittura di una nuova user story nel backlog o alla compilazione del codice.
4. **Anomalia UniMagic**: il team dispone di un prototipo cliccabile che rende Software System già nello stato **Demonstrable**, ma i requisiti legati alla privacy restano irrisolti, lasciando Requirements fermo al massimo a **Bounded**; la capacità tecnica dimostrativa non compensa requisiti non delimitati.
5. **Alpha di pratica e sotto-Alpha**: si introduce un Alpha specifico di pratica solo quando il suo **ciclo di vita autonomo** è rilevante per le decisioni, mentre si usa un **sotto-Alpha** quando l'elemento approfondisce un concetto già presente in un Alpha del Kernel, come Sprint per Work e Product Backlog Item per Requirements.
6. **Classificazione in Scrum Lite**: Sprint e Product Backlog Item sono **Alpha di pratica**, Increment è un **Work Product** che fornisce evidenze su Software System, mentre Product Owner è un **Pattern di ruolo**.
7. **Evento di ispezione**: la **Sprint Review**, durante la quale il team e gli stakeholder esaminano l'Increment reale portando Software System verso **Demonstrable** o **Usable** e Stakeholders verso **In Agreement**.
8. **Progress Poker**: ogni membro seleziona **in segreto** la carta dello stato supportato dalle evidenze disponibili e poi tutti rivelano insieme; le **divergenze più ampie** guidano la discussione per far emergere incertezze e raggiungere una comprensione condivisa basata sulle prove.
9. **LLM e Alpha Team**: **no**, perché Team rappresenta persone responsabili che collaborano verso un obiettivo e rispondono degli impegni verso gli stakeholder; l'uso dell'LLM va invece descritto in **Way of Working** e tracciato nei relativi **Work Products**.
10. **Contributo AI e avanzamento**: i materiali generati da un LLM sono soltanto **evidenze candidate**; un Alpha avanza solo dopo **valutazione umana competente, verifica indipendente** tramite test o controlli e accettazione formale da parte di un responsabile nominato.
# 8. Domande aperte di sintesi
Le cinque tracce seguenti richiedono di collegare più concetti del programma e simulano domande di ragionamento orale o scritto d'esame.
1. Spiega in che modo il cambio di prospettiva dagli artefatti ai checkpoint basati su evidenze modifica il modo di monitorare un progetto software rispetto ai metodi tradizionali.
2. Analizza come Essence permette di individuare conflitti, sovrapposizioni e lacune quando un team decide di combinare Scrum con pratiche di Extreme Programming o con i casi d'uso.
3. Ricostruisci la diagnosi completa di uno Sprint problematico usando congiuntamente gli Alpha del Kernel e gli elementi di Scrum Lite, spiegando perché la sola velocity non basta a valutare la salute del progetto.
4. Illustra come i giochi collaborativi di Essence trasformano il disaccordo interno al team in uno strumento diagnostico e descrivi i passaggi del protocollo di valutazione in trenta minuti.
5. Discuti le trasformazioni introdotte dagli LLM nel Way of Working di un team, dettagliando le cinque fasi del ciclo di vita di un contributo AI e le competenze necessarie per evitare il bias di automazione.
# 9. Glossario dei termini chiave
- **Activity**: azione svolta dai praticanti per far avanzare o valutare uno o più Alpha, dotata di condizioni di ingresso e uscita e mappata su uno degli Activity Spaces del Kernel.
- **Alpha**: elemento essenziale di uno sforzo di sviluppo software di cui si monitorano progresso e salute attraverso una sequenza ordinata di stati.
- **Checkpoint**: condizione osservabile e verificabile basata su evidenze che deve essere soddisfatta affinché un Alpha raggiunga o mantenga un determinato stato.
- **Competency**: abilità, conoscenza o capacità richiesta per eseguire in modo affidabile un certo tipo di lavoro, distinta dal ruolo formale.
- **Essenzializzazione**: processo di traduzione di una pratica di ingegneria del software nel linguaggio modulare di Essence, collegandone gli elementi al Kernel universale.
- **Kernel**: nucleo minimo e universale dello standard Essence che contiene le tre aree di interesse Customer, Solution ed Endeavor, i sette Alpha e gli spazi di attività comuni a ogni metodo.
- **Pattern**: soluzione riutilizzabile a un problema ricorrente; i pattern di ruolo definiscono responsabilità e regole di collaborazione tra pratiche diverse.
- **Progress Poker**: gioco collaborativo basato sulle carte degli stati degli Alpha in cui i partecipanti votano in segreto lo stato attuale supportato dalle evidenze e discutono le discrepanze.
- **Scrum Lite**: modello essenzializzato di Scrum che esplicita le relazioni tra ruoli, eventi, artefatti e gli Alpha del Kernel attraverso gli Alpha di pratica Sprint e Product Backlog Item.
- **SEMAT**: iniziativa internazionale fondata nel 2009 da Ivar Jacobson, Bertrand Meyer e Richard Soley per dare all'ingegneria del software una base teorica condivisa, da cui è nato lo standard OMG Essence.
- **Work Product**: artefatto tangibile prodotto durante le attività di sviluppo che fornisce evidenze sullo stato di uno o più Alpha senza sostituirne la valutazione.