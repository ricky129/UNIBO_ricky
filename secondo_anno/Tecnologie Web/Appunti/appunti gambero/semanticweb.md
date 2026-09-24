[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# Metadati e Semantic Web

12/12/2025

# Metadati

Il web si deve allineare alle restirizioni sui contenuti (es. +18).

Modello che divide i domini dei contenuti non può funzionare.

**PICS:** Platorm for Internet Content Selection

Attribuzione di etichette (che non sono fisse) → alle associazioni di difesa interessa che il contenuto di affidabile oppure no.

Viene creato un maccanismo di **meta-tag** che possono riguardare un qualunque insieme aperto di etichettatura (+18 o no, violenza o no, truffa o no) ecc.

L’utente può configurare il suo browser (ad esempio configurazione per il minore) filtrando per i contenuti che hanno un attribuzione semantica di un certo tipo.

# Organizzazione delle informazioni

## Metadati e metainformazioni

Una qualunque informazione a proposito del documento nella sua interezza può essere di tipo:

### Interno o Esterno o Riflessivo

- **Interno**: titolo di un libro
- **Esterno**: codice identificativo di un libro
- **Riflessivo**: es. all’interno della saga di Harry Potter si parla del libro di Newt Scamander *Animali fantastici e dove trovarli*.

### Autoriale o Redazionale

- **Metadati autoriali**: forniti dall’autore del documento
- **Metadati redazionali**: forniti da membri della catena di produzione del documento.

### Oggettivo o Soggettivo

- **Oggettivi**: Metadati su cui non c’è discussione
- **Soggettivi**: metadati soggetti a interpretazione su cui ci può essere dissenso o critica.

### Dessettivo o Anti-dissettivi

- **Dissettivo**: si applica ad ogni parte del documento (se io sono autore del documento, ogni frase all’interno è mia)
- **Anti-dissettivo**: un documento che parla di calcio, ogni singola frase non è detto che parli di calcio.

---

# Uso dei metadati

- Classifiche, cataloghi, organiazzazione di documenti
- Ricerche su concetti, invece che su termini, parole presenti nei documenti
- Analisi e statistiche su basi documentali massicce.

**Problematiche:**

- Ambiguità nei valori usati nei metafati
- Ambiguità dello scopo dei metadati
- varietà eccessiva di termini utilizzati nei metadati.

## Vocabolari controllato

Aluni metadati richiedono che i valori siano compresi in un insieme di aperto di valori:

- Dotati di significato e di applicabilità
- Non ridondanti
- Non ambigui
- Completi risetto al dominio dei possibili valori

## Tassonomia

Crea una **gerarchia tra i termini di un vocabolario controlato**, in grado di esplicare relazioni di specificità o generalità tra i termini. Non cambia il metadato ne i valori possibili, fornisce un ordine e una organizzazione ai termini del vocabolario controllato. Non esistono attribuzioni se non all’ultimo ramo della tassonomia (categorie controllate e gerarchiche).

Le classi astratte (classe a cui non posso attribuire un’istanza) sono un modello tassonomico.

La tassonomia appartiene al modello che gli umani utilizzano per organizzare la concezione della realtà.

## Tesauro

Linguaggio di indicizzazioni controllato organizzato in cui le relazioni sono più ricche rispetto alla sola tassonomia.

- **Gerarchia**: relazione di subordinazione all’interno di un albero gerarchico.
- **Preferenziale o sinonimica**: Indica tra più termini per lo stesso concetto, quello che viene preferito, messo in primo piano.
    - Regola/norma, week-end/finesettimana
- **Associativa**: Relazione indentica tra due termini di una relazione ne di equivalenza ne di supordinazione, ma comunque esistente e innegabile
    - Barca/nave, ecologia/inquinamento ecc.

## Classificazione a faccette

Essite un modello in cui il metadato è attribuito a duna specifica caratteristica, quindi genero delle faccette.

- tipo documento
- destinatatio
- titolo
- autore

I metadati chiave come URL sono il dato più importante perché è l’identificatore

## Ontologie

una composizione di classi, in relazione con le altre attarverso il rifermimento esplicito (diretto o indirett) espresso nelle proprietà di uno schema di classificazione a faccette.

Quando i valori di una proprietà sono termini, usiamo un tesauro, altrimenti una ontologia.

### Folksonomie

Organizzazione di una classificazione in cui emergono delle keyword più frequenti (analisi statistica) → senso se esiste una massa critica

---

# Serializzazioni del semantic web

Tra tutti qusti cambia la serializzazione.

- RDF-XML
- Turtle (trig)
- JSON-LD
- RDFa iniettare tramite documento HTML delle asserzioni di tipo ontologico e semantico. Un’applicazione semanticamente precisa ha la possiblità di essere.

## Dublin Core

- Title
- Subject
- Descritpion
- Source
- Type
- Relation
- Coverage

- Creator
- Publisher
- Contributor
- Rights

- ….
- …..
- ….

## FRBR

Quando due documenti sono copie fisiche dello stesso documento eppure sono in due formati diversi.

- **Work**: creazione intellettuale distinta
- **Expression**: varianti delle versioni di una stessa opera letteriaria
- **Manifestation**: rappresentazone di un espressione sulla base di requisiti di un medium (tipo di file differente con contenuto identico)
- **Item**: esemplare individuale di una manifestazione (copie di un file pdf)

## SKOS

Rappresentazione di tesauri all’interno di documenti RDF.

Classe fondamentale: concetto

Etichette associate: rappresentazione in diverse lingue

## Wikidata

Grafo della conoscenza collettivo che vengono mantenuti dalla WikiMedia Foundation.

Nato per centralizzare le infobox di wikipedia e armonizzare i dati per omogenizzare i documenti per le varie lingue.

**Identificativo stabile**

- Distingue tra individuo (Q) e proprietà (P)
- I tag più brevi sono quelli con importanza maggiore

**Basato su RDF con estensioni**

….

## Schema.org

Gli autori di pagine web possono aggiungere della indicizzazione semantica per motori di ricerca creato da Google.

Non ci sono ontologie di restrizione, sintassi molto libera.

## CIDOC-CRM

Ontologia concettuale schematizzata in ambito beni culturali.

Evento è la struttura fondamentale (es. MonaLisa è associata all’evento creazione che è associata all’evento creativo che coinvolge Leonardo da Vinci).

---

17/12/2025

# Semantic Web

Il web semantic fornisce una struttura comune che consente di condividire e riutilizzare i dati in maniera uniforme.

Concetti associati a nomenclatura a classi che si collegano tra loro attraverso proprietà che permettano di fare collegamenti tra istanze delle varie classi.

Abbiamo un dominio di conoscenza che utilizzamo per creare delle strutture di informazioni molto ricche.

Sintassi: XML, JSON-MD, Turtle, Microdata → equivalenti e basati su RDF.

## RDF (Resource Description Framework)

Collega un soggetto(risorsa con URI) ad un oggetto (risorsa con URI o numero,stringa ecc) attraverso ad un predicato(risorsa URI).

![image.png](attachment:c770095e-0a1a-4276-aadb-fc742c335a81:image.png)

- Ontologia RDF deginisce il vocaboario di base RDF.
- Ontologia RDF definisce regola da rispettare per creazione di triple RDF
- Ontologia RDFS esentede RDF definendo anche delle regole per creare onntologie compatibili con RDF.

### Vantaggi

- Rapporti individuali tra entità e entità
- Struttura minimale e atomicizzata
- Parallelizzabilità del processo di ….(indipendenza tra i vari flussi)
- RDF combinato con OWL permette ad AI di ragionare su dati RDF e di estrarre informazioni molto efficacemente.
    - OWL è costruto sulle basi della logica della descrizione
    - Le DL hanno solo relazoni binarie o unarie → ragionamento rapido

### Svantaggi

- Frammentazione: un db relazionale di dimensione medie aumenta di  tantissimo la complessità
- La tripla limita la definizione di relazioni N-arie (eredaitata dalla Description Logic)
    - Risoluzione tramite un nodo che crea relazioni tra più entità.
    
    ![image.png](attachment:da731a3e-c504-4755-aad3-5b62d5a6fad6:image.png)
    
- Attribuzione di informazioni (provenienza e freschezza).
    - Risolto in parte dalla reificazione: affido un URI ad una tripla per farla diventare parte di un’altra tripla.
    
    ![image.png](attachment:35af635c-75a4-43bf-9a11-00475e54f918:image.png)
    

Named Graaph: modo per creare delle isole separate dall’identificatore permettendo di avere una reificazione più semplificata.

![image.png](attachment:9bd982bc-4bac-4527-bcac-37af11259ed9:image.png)

Umbero eco è oggetto della proprietà subject.

### Esempio

![image.png](attachment:b845d887-2e55-43d4-a61c-71bbb936e65c:image.png)

![image.png](attachment:8db18fa2-77d4-40aa-a21d-f0b5cb01dca8:image.png)

![image.png](attachment:fbfab18c-a0e8-47a1-95bb-64b1670d94b3:image.png)

![image.png](attachment:dac41636-d733-40d8-9a7e-b698fabad1f3:image.png)

![image.png](attachment:8bafe7c1-6d54-4ea6-a576-db23893b58f7:image.png)

![image.png](attachment:b0ca6b3c-5f86-48fa-b8b9-46b6cb92467a:image.png)

![image.png](attachment:72795e79-db18-41ae-ae01-80fe1514a839:image.png)

Uso JSON come se fosse un modello tabellare

![image.png](attachment:b247cb53-e027-4064-bc94-9a73cd6502aa:image.png)

Modello aggregato RDF

![image.png](attachment:4b567e93-7f7e-4d5d-9709-d4fbfa8a70cc:image.png)

Ridefinizione in triple

![image.png](attachment:e035aed4-10b0-43b4-955e-8b18a112fb47:image.png)

Ridefinizione in URI

**Il modello tabellare**
–  deve trasformare tutto in tabelle
– genera tabelle di collegamento (join) per ogni tipo di relazione
– è basato su schemi, e si aspetta che ogni entità venga descritta in maniera
omogenea secondo lo schema
– Ogni entità che ha informazioni diverse rispetto allo schema richiede di
modificare lo schema o di omettere le informazioni extra.
– Ha spesso colonne aggiuntive e celle vuote
**Il modello gerarchico**
– non ha bisogno di schemi
– ammette senza problemi difformità tra entità senza campi vuoti.
– funziona molto bene per relazioni 1-N
– Non funziona per niente per relazioni M-N, anzi si fa tutto a mano
**Il modello a grafo**
– non ha bisogno di schemi
– ammette senza problemi difformità tra entità, senza campi vuoti.
– Funziona bene sia per relazioni 1-N sia per M-N, ma scompone anche i
campi di record in relazioni 1-N o M-N

- Non esiste omogeneità

# RDF - Serializzazione

- RDF/ XML
- Turtle
- JSON-LD

## JSON-LD

Contesto: parte della struttura json in cui elenco le abbreviazioni che vado ad effettuare nel file.

```json
[
{
"@id":"https://dbpedia.org/umbertoeco",
"@type": "http://xmlns.com/foaf/0.1/person" ,
"http://xmlns.com/foaf/0.1/name": "Umberto Eco",
"http://xmlns.com/foaf/0.1/made": {
"@id":"http://www.mysite.com/books/Il_nome_della_rosa",
"@type": "http://purl.org/ontology/bibo/Book" ,
"http://purl.org/dc/terms/title": "Il nome della rosa"
}
}
]
```

```json

{
"@context": {
"a": "@type",
"title": "http://purl.org/dc/terms/title",
"foaf": "http://xmlns.com/foaf/0.1/",
"Umberto Eco": "https://dbpedia.org/umbertoeco",
"Nome della Rosa": "http://www.mysite.com/books/Il_nome_della_rosa",
"Person": "http://xmlns.com/foaf/0.1/person",
"Book": "http://purl.org/ontology/bibo/Book"
},
"Umberto Eco": {
"a": "Person" ,
"foaf:name": "Umberto Eco",
"foaf:made": {
"Nome della Rosa": {
"a": "Book",
"title": "Il nome della rosa"
}
}
}
}
```

# RDFa e Microdata

Embedding di RDF all’interno di HTML.

- about
- porperty:
- resource: risorsa terza che sto descrivendo

microdat è simile

# RDFs e OWL

# SPARQL

Linguaggio per formattare delle query secondo l’uso di RDF.
