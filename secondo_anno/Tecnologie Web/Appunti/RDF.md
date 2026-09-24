[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: December 17, 2025
Created by: Riccardo Marchesini
Last updated time: December 17, 2025 2:36 PM

# RDF

**Resource Description Framework.** Rappresentare l’informazione in maniera divisa in triple **soggetto-predicato-oggetto**:

- il **Soggetto** è una risorsa (ha un URI);
- l'**Oggetto** è una risorsa (ha un URI) o un letterale (una
stringa, un numero, una data, ecc.);
- Il **Predicato** è una relazione tra risorse, una proprietà.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image.png)

**E** e **B** avranno 2 URI diversi. Tutti i soggetti sono URI, tutti i predicati sono verbi, tutti gli oggetti possono essere URI o letterali come titoli, nomi propri, date, numeri… .  L’insieme di diverse entità crea dei **grafi RDF**.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%201.png)

Queste entità possono essere assegnate a dei tipi/classi, gruppi “omogenei” di informazioni, come la classe delle persone, dei libri… . Attraverso linguaggi di più alto livello come Owl si possono gestire queste classi e questi dati.

Con RDF non ci sono più strutture complesse come le tabelle, ma solo rapporti individuali e isolati tra entità sparse, che possono non appartenere a uno schema. RDF combinato con OWL permette ad Intelligenze Artificiali di ragionare sui dati RDF e di estrarre informazioni efficientemente.

### **Relazioni n-arie**

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%202.png)

E’ difficile gestire le relazioni n-arie, ci sono molti modi ma complicati, questo è uno: creo un oggetto terzo che diventa il soggetto di tanti oggetti diversi così da definire entità complesse.

### Reificazione

E’ difficile gestire la **reificazione**: quando devo collegare un’entità intera a un’altra, e.g., Wikipedia dice che Umberto Eco ha scritto "Il nome della rosa" .

Qui non c'è una relazione n-aria da rendere con un blank
node. Questa va considerata come composta di due frasi
separate (due triple):

1. Wikipedia dice X
2. Umberto Eco ha scritto "Il nome della rosa" (questa è X)
    1. Per rendere possibile questo bisogna rappresentare la seconda frase come un'entità autonoma (reificazione) e poi usare l'id di questa per la prima frase.

Wikipedia scrive un terzo oggetto da cui ripartono le altre entità. Nel modello a reificazione ho separazione a 2 livelli: l’entità che fa l’azione e che dice questa cosa che diventa il soggetto di tutto. Umberto Eco non è oggetto di niente, è soggetto della proprietà subject. 

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%203.png)

### Named graph

Posso dare un nome ai miei grafi.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%204.png)

Umberto Eco non è più globale, è locale di un sottografo del mio grafo che si chiama G1.

# Esempio lunghetto

Gestiamo dei film con titolo, anno, regista, protagonista. Modello iniziale: ogni riga rappresnta un’istanza (un film) e una colonna una specifica proprietà.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%205.png)

Se volessi tutti gli attori del film? Posso aggiungere altre colonne…

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%206.png)

Se volessi tutto il cast, devo creare una seconda tabella e collegarla alla prima:

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%207.png)

“Non è un paese per vecchi” ha due registi. Non è più una tabella di attori ma di persone, e diventa il ruolo che ogni persona ha nel film. In questo caso ho il problema per cui la nuova tabella non è la rappresentazione di tutte le persone e dei film che hanno fatto, ma viceversa: tutte le volte che ogni persona ha partecipato a un film.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%208.png)

![image.png](665ae2d4-8dbf-4265-a9f6-baa45a25a0a1.png)

Risolvo creando una terza tabella che collega i film, le partecipazioni delle persone ai film, e le persone. **Relazione M-N.**

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%209.png)

JSON non permette le relazioni M-N quindi devo reinventare le chiavi e gestirmele da solo (quindi ritorno a usare le tabelle perdendo il vantaggio di JSON).

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/RDF/image%2010.png)

Il modello a grafo fa tutto facilmente e scala bene. Queste sono tutte sequenze di triple, rendendo le informazioni il più frammentate possibile, magari difficili da leggere e sicuramente difficili da gestire. 

![image.png](image%2011.png)

Tutti i miei dati sono in realtà URI.

![image.png](image%2012.png)

## Quindi

### Il modello tabellare

– deve trasformare tutto in tabelle
– genera tabelle di collegamento (join) per ogni tipo di relazione
– è basato su schemi, e si aspetta che ogni entità venga descritta in maniera
omogenea secondo lo schema
– Ogni entità che ha informazioni diverse rispetto allo schema richiede di
modificare lo schema o di omettere le informazioni extra.
– Ha spesso colonne aggiuntive e celle vuote

—Lo schema è lo scheletro della struttura tabellare, viene creato prima dei dati.

### Il modello gerarchico

– non ha bisogno di schemi
– ammette senza problemi difformità tra entità senza campi vuoti.
– funziona molto bene per relazioni 1-N
– Non funziona per niente per relazioni M-N, anzi si fa tutto a mano

### Il modello a grafo

– non ha bisogno di schemi
– ammette senza problemi difformità tra entità, senza campi vuoti.
– Funziona bene sia per relazioni 1-N sia per M-N, ma scompone anche i
campi di record in relazioni 1-N o M-N.

# Serializzazioni

Creare un modello digitale di rappresentazione di dati RDF. Ci sono RDF/XML, Turtle, JSON-LD, RDFa, Microdata… .

## Esempi

Esempio 1: “Umberto Eco è autore de Il Nome della Rosa”
Esempio 2: “Fabio Vitali è autore di un libro”
Esempio 3: “Wikipedia scrive che Umberto Eco è autore de Il
Nome della Rosa”
Come possiamo scriverli in Turtle, RDF/XML o JSON-LD o in
un microformato?

## Turtle

Facile e veloce, posso definire dei prefissi che mi abbreviano gli URI.

```json
@prefix : <http://www.mysite.com/books/>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.
@prefix dc: <http://purl.org/dc/terms/>.
@prefix db: <https://dbpedia.org/>.
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>.
db:umbertoeco
rdf:type foaf:person;
foaf:name "Umberto Eco";
foaf:made :Il_nome_della_rosa.
:Il_nome_della_rosa
a <http://purl.org/ontology/bibo/Book>;
dc:title "Il nome della rosa".
```

Gli URI completi debbono essere inseriti tra `<` e `>`, Il punto e virgola aggrega triple con lo stesso soggetto, Il predicato "a" è un'abbreviazione di `rdf:type`.

**Reificazione:**

```json
@prefix : <http://www.mysite.com/books/>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.
@prefix dc: <http://purl.org/dc/terms/>.
@prefix db: <https://dbpedia.org/>.
<http://www.wikipedia.org> my:writes _:S1.
_:S1 a rdf:Statement;
rdf:subject db:umbertoeco;
rdf:predicate foaf:made;
rdf:object: :Il_nome_della_rosa.
```

`S1` è lo statement che collega le entità. 

## JSON-LD

Deve rappresentare modelli RDF ed essere compatibile con la sintassi JSON → semplificazione nomi proprietà equivalente ai prefissi di Turtle. E’ un file JSON. Usa il contesto: parte di JSON che elenca le abbreviazioni che userò nel resto del file.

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

- Ogni individuo del dataset è un oggetto in un array del JSON;
- I nomi di proprietà che iniziano con `@` sono riservati al linguaggio JSON-LD;
- `@id` è l'uri dell'oggetto, `@type` il rdf:type.

**Contesto:**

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
    "a": "Person",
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

L'oggetto predefinito `@context` può essere usato per introdurre nomi leggibili, anche al posto di URI o frammenti di URI (prefissi).

**Altri esempi sulle slide…**

## RDFa e Microdata

embedding di RDF all’interno di HTML nascosti tra gli attributi del modello HTML di riferimento. 

“Umberto Eco è autore de Il Nome della Rosa”

```html
<!doctype html>
<html
  xmlns="http://www.mysite.com/books/"
  xmlns:foaf="http://xmlns.com/foaf/0.1/"
  xmlns:dc="http://purl.org/dc/terms/"
  xmlns:db="https://dbpedia.org/"
  xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
>
  <head>
    <meta charset="utf-8" />
    <title>RDFa Example</title>
  </head>
  <body>
    <p about="db:umbertoeco" typeof="foaf:person">
      <span property="foaf:name">Umberto Eco</span>
      <span rel="foaf:made"
        >è autore de
        <span resource=":Il_nome_della_rosa">
          <span property="dc:title">Il Nome della Rosa</span>
        </span>
      </span>
    </p>
  </body>
</html>
```

L'attributo about indica il soggetto di ogni tripla nel sottoalbero in cui è presente.
• Usiamo l'attributo prpperty per ogni proprietà il cui valore è esplictamente contenuto nel testo
• Altrimenti usiamo l'attributo rel, e specifichiamo il valore con property, se testuale, e resource
se è un'entità.
• In questo caso la resource diventa il soggetto di tutte le proprietà al suo interno