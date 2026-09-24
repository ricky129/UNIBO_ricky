[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# Rappresentazione dell’informazione

I dati non hanno significato fino a che non li inserisco in una struttura di contesto che gli attribuisce significato, chiamata **struttura dati**. Le informazioni non esistono nativamente, ma esiste sempre un attore umano o automatico che seleziona i dati e li rende in forma quantificata per la gestione automatica. In questo modo i dati categorizzati che abbiamo servono per dare un’applicazione concreta al programma che li utilizza.

```json
"42" //non ha significato
"age" : 42 
{
"id": 1
"name": "Vittorio"
"age": 42
}
```

I dati per avere senso e diventare quindi informazioni fruibili da applicazioni devono essere categorizzate assegnandoci una **chiave** di lettura, altrimenti come nell’esempio, la singola stringa `"42"` non ha un significato e non e’ sfruttabile da nessuna applicazione.

Le tabelle sono un modo per rappresentare elenchi di dati strutturati in modo omogeneo (tuple, record) con la stessa struttura. 

### Record

Un **record** e’ una collezione di dati etichettati, selezionati perche’ descrivano una singola entita’. La struttura di ciascun record e’ determinata dall’astrazione della collezione di label dei valori necessari per riconoscere e descrivere ogni individuo di una collezione di dati.

Un insieme di record determina una tabella.

### Lista

Sequenza di dati i cui valori sono spesso considerati in modo atomico. Ogni dato fa riferimento, menziona o esprime un valore per una specifica entita’ e sono spesso ordinati secondo un criterio (es. ordine alfabetico).

### Tabella

Rappresentazione dei dati in modo omogeneo. Ogni riga della tabella e’ un record e contraddistingue una singola entita’. Ogni colonna contiene i valori dello stesso campo per ogni record della collezione. Ogni colonna e’ una lista che si riferisce ad un singolo attributo dell’entita’.

**Formati di dati:**

- CSV
- Tab-limited (excel)

### Albero

L’abero e’ una struttura dati creata per rappresentare le gerarchie nelle collezioni.

Le 2 forme di gerarchia piu’ diffuse sono:

- Dominio (es. esercito, catenda di comando aziendale)
- Contenimento (elementi strutturali di una documento)

La gerarchia puo essere trovata anche tra gli elementi di dati che descrivono un’entita signola.

- Librio contiene capitolo, che contengono sezioni, che contengono sottosezioni, che contengono paragrafi, che contengono testo.
- Osservazione: queste entita’ non possono essere descritte da record.

La gerarchia si trova anche tra le entita descritte nella collezione:

- Supervisore coamnda molti task manager, che comandano molti team leader che comandano mlti dipendenti base.
- La collezione rappresenta i prapporti di comando, la quale non puo piu’ essere descritta da una semplice tabella.

Nel markup i testi gestiti come alberi sono ordinati ed etichettati.

**Formati di dati:**

- JSON
- YAML

### Grafo

I grafi sono strutture di dati generiche per la rappresentazione di reti.

Possono essere utilizzati per rappresentare entita’ correlate tra loro.

- I nodi rappresentano gli elemetni di dati e gli archi rappresentano le relazioni tra gli elementi di un’entita’.
    - Esempio: composto chimico e’ descritto dai suoi atomi (nodi)  e dalla loro struttura delle loro disposizioni (chi e’ legati a chi e da quale tipo di legame)

oppure per rappresentare collezioni:

- I nodi rappresentano le singole entita’ e gli archi rappresentano le relazioni tra le entita’.
    - Esempio: persone in una grande organizzazione, dove si vuole mostrare la relazione di comando e tutti i gradi di parentela, amicizia, provenienza ecc,

**Formati di dati:**

- RDF: Turtle (web semantico)

### Testo

Il testo puo’ contenere dati nella misura in cui c’e’ presente uin attore umano o automatico  che identifica e qualifica parte del testo come portatore di un significato proprio che vale la pena quantificare.

Il testo possiede

- Struttura (di contenimento), gli elementi all’interno della gerarchia sono in un ordine che non deve essere ignorato.
    - Nodi devono essere etichettati in modo esplicito
    - Elementi possono contenere altri elementi (cotenuto misto)
- Ordine: alcune parti vengono prima di altre.
- Parti piu’ significative di altre.

**Formati di dati:**

- Plain text
- TROFF, NROFF
- TeX, LeTeX
- Markdown
- HTML, XML

### Altri formati dati multimediali

**Immagini**

- **Raster**
    - Lossless: TIFF, GIF, PNG
    - Lossy: JPG
- **Vettoriale**: SVG

**Contenitori**

- **Archivi:** zip
- **Pacchetti:** (dockx, ODF, PKG, MSI)
- **Audio**: (WAV, TIFF)
- **Multimedia**: (AVI, MPG)

---

# I formati di dati

## CSV (comma separated values) e Tab-delimited

Un formato di dati semplice per lo scambio di **dati tabulari** regolari, strutturati (omogenei).

- Riga = Record → Elemento = Valore per quel Campo
- Prima riga = Elenco Nomi dei campi
- Separatori di campo:  virgola, punto e virgola e barra verticale
- Separatore di riga: a capo
    - Limitato l’utilizzo del testo che deve essere solo normale e composto di brevi frammenti.

il tab-delimited values (excel) sfrutta lo stesso principio di CSV, unica differenza e’ che il carattere di separazione e’ il tabulatore.

## JSON (JavaScript Object Notation)

- Utilizzato principalmente in ambito web perche’ nativo del linguaggio JavaScript
- Contenitori:
    - `{}` → oggetto con attributi di diverso tipo
    - `[]` → lista di oggetti dello stesso tipo
- Coppie `"chiave":"valore"` separate dai due punti.
- I valori possono essere sotto-entita in una gerarchia
- Commenti non supportati
- Rappresenta bene dati in forma tabellare e in forma gerarchica
- Non pensato per il testo, perche’ accetta solo stringhe grezze
- Ottimo per implementazione di API e storage

N.B. rispetto all’oggetto classico di JS, le chiavi sono racchiuse da virgolette.

## YAML (Ain’t a Markup Language)

Formato di dati gerarchico fortemente basato su JSON, ma ispirato alla sintassi Python

- Un file JSON e’ anche un file YAML (YAML e’ superset di JSON)
- Python style: rientri e spazi come modello di annidamento
- Supporta gli stessi valori e strutture di JSON. E permette anche i commenti con `#` .
- Ottimo per file di configurazione e manifest.
    
    ![image.png](attachment:b40d1b7d-7852-478e-8ace-9dd0737bd04e:image.png)
    

## RDF (Resource Description Framework)

- Non un formato reale, ma un modello concettuale in molti formati dati (es. Turtle)
- Crea delle affermazioni **soggetto - predicato - oggetto**.
- Utilizza URI per soggetti, predicati e oggetti che non sono valori atomici
- Affermazioni con lo stesso soggetto possono essere raggruppate poiché si utilizzano riferimenti ad entità come oggetto dei predicati, le entità possono essere citate in molti luoghi
- Vocabolari (es. foaf, dbpedia, …) e ontologie per la validazione dei dati
- Associazioni a classi per le entita per garantire omogeneita dei dati.
- Dati: buona per dati tabulari, assenza di gerarchie
- Testo: semplice
- Riferimenti: supporto completo

# Markdown

Formato testuale che utilizza trucchi nel testo per rappresentare strutture e tipografia

- Dati: inappropriati.
- Dati generici inappropriati.
- Testo: supporto completo per testo lungo.
- Presentazione dei dati: tipografia più semplice
- Riferimenti: collegamenti ipertestuali.

# HTML

Formato per la realizzazione di documenti sul web, il testo e’ racchiuso tra diversi `<tag></tag>` .

Prettamente linguaggio strutturale per definire la struttura di pagine web dopo la nascita di CSS che assume il compito di gestione dello stile. Utilizza i linguaggi CSS e JavScript per asseblare applicazioni piu’ complesse.

- **Dati tabellari**: espressi come testo tramite il tag `<table>`
- **Dati gerarchici:** non nativamente
- **Testo**: supporto completo per testo lungo
- **Riferimenti**: collegamneti ipertesuali

# XML

Meta-linguaggio di markup per documenti testuali

- I testo e’ racchiuso tra dei tag
- Posso gestire e creare grammatiche e linguaggi che wrapperanno i dati dandogli un contesto che gli attribuisco tramite un **vocabolario** o **schema xml**.
- Enfasi sul markup descrittivo, sulle gerarchie,  sui vocabolari personalizzati
- Dati rappresentati in forma testuale
- **Dati gerarchici** rappresentati **nativamente**
- Supporto completo per testo lungo
- Riferimenti: collegamenti ipertestuali

Markup: mezzo per rendere esplicita una particolare interpretazione di un testo scritto. Cosi facendo possiamo comprendere essattament le modalita’ di interpretazioni di certi dati.

---

# A che serve il Markup nelle applicazioni?

Un **formato binario** e’ la memorizzazione esatta delle strutture dati utilizzate nel markup all’interno della memoria. Questo non ha nulla a che vedere con le esigenze di utilizza da parte di esseri umani. 

**Parsing:** L’applicazione deve trasformare quanto prende in input in una struttura interna utilie per le operazioni di modifica e di presentazione.

## Markup esterno vs interno

- **Interno:** inserisce istruzione di presentazone all’interno del testo. Richiede sintassi particolare il markup dal contenuto, tipicamente si adotano segnalatori particolari che cambiano il tipo di interpretazione del documento. La presenza del carattere segnalatore nel testo richiede l’adozione di caratteri di escaping.
- **Esterno**: prevede due blocchi di informazioni: contenuto e markup, separati e collegati da indirezione, basato su indiirzzi, offeset o id per associare con correttezza il markup al contenuto.

## Diversi tipi di markup

### Markup metabolizzato

Markup puntuazionale e presetntazional;e: maiuscole/minuscole, puunteggiatura, spaz e ritorni a capo sono essi stessi elementi di markup.

### Markup procedurale

Sono comandi o istruzioni che il sistema di lettur deve eseguire sul testo. istruzoni su come andare a capo, come decidere i margini ecc. (RTF).

### Markup descrittivo

Descizioni sugli elementi dei documenti che ne specificano ruolo, giustificazione e relazone con gli altri elementi (HTML).

### Metamarkup

Permette di fornire regole di interpretazione del markup e permette di estendere o controllare il significato dela markup stesso. La possibilita di definire macro per l’interpretazione e la visualizzazione del documento, o il processo di definizione degli elementi e delle procedure valide di un documento.

## Formati di markup piu’ utilizzati

### TeX e LaTeX

Linguggio di programmazione turing-completo dotato di oltre 300 **primitive** per la formattazione di testi ed e’ rivolto a programmatori e tipografi sofisticati.

**Metafont** e’ un siterstema per la descrizione delle forme dei caratteri di un font attraverso formule matematiche.

**TeX** permette la generazione di macro che semplifica la generazione di testi con alcune specifiche per scrivere documenti di tipo diverso; sceinza, musica, matematica ecc. Nel 1985 Leslie Lamport implemento’ **LaTeX**: una raccolata di una ventina di tipi di documento comune come articolo, libro, lettera, annuncio ecc.

## Wikitext e Markdown

### Wikitext

Markup leggero per testi collaborativi: titoli, elenchi, link, tabelle, immagini. Largamente utilizzato per documentazione e knowledge base adatto anche ai non programmatori. Piu’ tardi dalle basi di Wikitext nacque **MediaWiki** framework di riferimento per i testi di wikipedia.

### Markdown

Utilizzato per lo piu’ la la leggibilta di testo puro, possiede un set ristretto di costruttori: titoli, enfasi, link elenchi, code span, blocchi di codice.

E’ estendibile implementando nuovi costrutti come  le tabelle, footnote, tasklist ecc. Utilizzato per README, note, blog, documentazione e static site generation.

---

# Lo standard del Markup: SGML

**Standard Generalized Markup Language**, standard ISO per la definizione di regole per la costruzione dei linguaggi di markup. Si tratta quindi di un meta-linguaggio di markup, che fornisce una grammatica per definire un linguaggio adatto al markup. 

## Caratteristiche di SGML

- Markup posto in maniea leggibilie affianco agli elementi del testo
- Possono essere usati da un programma o da umani
- Il markup e’ un semplice testo facilmente interpretabile.
- Puo; esere utilizzato in contesti diversi dalla sola presentazione su carta
- Permette di definire delle **strutture** a cui i documenti si debbono adeguare, ovvero delle regole per cui il testo puo’ definirsi ben strutturato o meno.
    - Le strutture in SGML sono tipicamente a livelli di dettaglio successivi. Gli elementi del testoi possono comporsi gli uni con gli altri permettendo di specificare la loro struttura in maniera gerarchica.

## Documenti SGML

Un documento inn un linguaggio basato su SGML e’ sempre composto dalle seguenti tre parti

- Dichiarazione SGML
    - Contiene le istruzioni di partenza delle applicazioni SGML
    - Lunga centinaia di righe
    - **Opzionale**: se assente viene usata una dichiarazione di default detta ***Reference Concrete Syntax.***d Questa definisce lunghezze e sintassi standard come l’uso del carattere `<` per l’apertura del tag di markup.
- Dichiarazione di documento (DOCTYPE)
- Istanza del documento
    - Parte del documento che **contiene il testo** vero e proprio, alla quale viene affidato un markup appropriato.
    - **Contente** una collezione di **tag**, **attributi**, **entita’**, **Parsed-Character Data** (il contenuto), commenti ecc.
    - Le applicazione SGML sono in grado di controllare se il contenuto dell’istanza di un documento segue le regole specificate nella dichiarazione di documento.

---

# I componenti del Markup

## Elementi

Gli elemti sono la parter di documento dotate di senso proprio. un elemento e’ individuatoo e riconosciuto da un tag iniziale, un contenuto ed un tag finale. 

Titolo, autorer, oparagrafi sono tutti elementi.

## Alttributi

Sono informazioni aggiuntive sull’elemento che non fanno part e del documento nell’effettivo perche’ sono meta-informazioni. Sonoi posti all’interno del tag iniziale e sarvono per modificare l’impostazione di default di ciascun tag.

 possono trovare sottoforma di coppia `nome="valore"` 

## Entita’

le entita’ sono frammeti di documento memorizzati separatamente e richiamabilil all’interno del documento. Permettono di riutilizzare lo stesso frammento uin molte posizioni garantendo sempre l’esatta corrispondenza deiu dati e pemettendo una modifica semplificata.

## #PCDATA

rappresenta il contenuto vero e proprio del documento e corrisponde alle parole, spazi e punteggiatura che costituiscono il testo. Viene chiamato Parsed Charactere Data perche’ i linguaggi di markup costruiscono dei character data che sono i contenuti testuali veri e propri, poi quello degli elementi (diversi da testo) e’ soggeto ad azione di parsing.

## Processing instruction

Sono elementi particolari spesso di senso procedurale, posti dall’autore o dall’applicazione per dare ulteriori indicazioni su come gestire iol documento XML. 

Esempio; generalmente e’ l’applicazione a decidere quando cambiare pagina, in alcuni casi puo’ essere importante specificare un comando di cambio pagina.

## Documenti ben formati o validi con XML

XML distingue due tipi di documenti rilevanti per le sue applicazioni:

- **Ben formati**: anche se privi di DTD presentano una struttura sufficientemente regolare e comprensibile da poter essere controllata.
    - Tag di apertura e chiusra corrispondono e sono ben annidati
    - Esistono dei tag radice che contiene tutti gli altri
    - Gli elementi vuoti utilizzano un simbolo-tag di fine `<vuoto/>` .
    - Tutti gli attributi sono sempre racchiusi tra virgolette
    - Tutte le entita’.
- **Validi**: solo se presenta un DTD ed appunto possibile validarlo atteraverso il proprio DTD(Document Type Definition)
