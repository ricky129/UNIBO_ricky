[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# API Web

Un’API Web desscrive un’interfaccia HTTP che permette ad applicazioni remote di utilizzare i servizi di libreria dell’applicazione che le ha esposte.

- **Applicazioni automatiche** che utilizzano i dati dell’applicazione
- **Applicazioni web** che mostrano all’utente un menù di di opzioni, magari anche un form e gli permettono di eseguire un’azione sui dati dell’applicazione.

# REST (REpresentational State Transfer)

È il modello architetturale che sta dietro al WWW e in generale dietro ad applicazioni web ben progettate secondo i requisiti di HTTP.

Un applicazione REST si basa sull’uso di protocolli di trasporto (HTTP) e di naming (URI) per generare interfacce **generiche** di interazione con l’applicazione e **fortemente connesse** con l’ambiente d’uso.

Le API RESTful devono essere

- consistenti
- predicibili
- facili da usare e da capire

## Modello CRUD

Modello tipico per applicazioni che trattano dei dati

- **Create**: crazione di una nuova istanza nel database
- **Read**: accesso in lettura al database, può filtrare in base ad alcuni parametri o richiederli tutti. Non effettua modifiche.
- **Update**: effettua modifiche a tutti quegli elementi che sono dello stesso tipo.
- **Delete**: elimina dal database gli elementi che hanno determinate caratteristiche.

## Architettura REST

Basata su 4 punti

1. Definire come **risorsa** ogni concetto rilevante dell’applicazione Web.
2. Associare alla risorsa un **URI** come **id** e selettore primario (chiave primaria).
3. Utilizzare i metodi HTTP per esprimere ogni **operazione** dell’applicazione secondo il modello CRUD:
- C:  `POST`
- R: `GET`
- U: `PUT` (per sostituzione totale), `PATCH` (per sostituzione parziale degli attributi del record)
- D: `DELETE`
1. Esprimere in maniera parametrica ogni **rappresentazione dello stato interno della risorsa**, personalizzabile dal richiedente attraverso un ContentType preciso.

### Individui e collezioni

REST identifica due condetti fondamentali come **individui** e **collezioni**

Ogni operazione CRUD avviene su uno e un solo di questi concetti. E a REST sta il compito di affidarci un URI. 

Ciò che passa come corpo di una richiesta e/o risposta non è la risorsa, ma una sua copia rappresentativa.

## Gerarchie e Rounting

Le collezioni possono *contenere* individui o altre collezioni. È consigliabile strtturare gli **URI in modo gerarchico**, per esplicitare queste relazioni.

Questo rende e API più leggibili e il routing più semplificato in molti framework di sviluppo.

- Tutti i clienti: `/clients/`
- Cliente 1234: `/clients/1234`
- Gli ordini di 1234: `/clients/1234/orders/`

### Linee guida per URI REST

- **Collezioni:** plurali
- **Individui:** singolari

I due concetti devono essere subito distinguibili.

### Filtri e ricerca negli URI REST

Un filtro genera un nuovo sotto insieme di risorse specificato attraverso l’applciazione di una qualche **regola**. La gerarchia permette di specificare i tipi più frequenti e rilevanti di un filtro. Altrimenti viene utilizzata la parte di **query** dell’URI.

### Verbi HTTP in REST

- Elencare tutti i clienti
`GET /customers/`
- Accedere ai dati del cliente id=abc123
`GET /customers/abc123`
- Creare un nuovo cliente (il client non decide l'identificatore)
`POST /customers/`
- Creare un nuovo cliente (il client decide l'identificatore)
`PUT /customers/abc123`
- Modificare (tutti) i dati del cliente id=abc123
`PUT /customers/abc123`
- Modificare alcuni dati del cliente id=abc123
`PATCH /customers/abc123/telephones/`
- Cancellare il cliente id=abc123
`DELETE /customers/abc123`

## Descrivere una RESTful API

Una API è definita RESTful se utilizza i principi REST nel fornire accesso ai servizi che offre.

Per documetare un API è necessario definire

- **end-point** (URI/route) separando collezioni da elementi singoli
- **metodi** HTTP di accesso
- **Rappresentazioni** **I/O:** esempio di utilizzo per input e output
- **Condizioni di errore** e i **messaggi** che restituisce in questi casi.

24/10/2025

# Descrivere API con OpenAPI

- end-pint (uri/route)
- Metodi HTTP di accesso: GET, PUT, PATCH, DELETE

## Swagger e OpenAPI

- OpenAPI: serializzato in JSON o YAML
- Ha dei tool che consentono

### YAML

Identazione come python

Oggetto: 

```yaml
studente:
nome: "Bubu"
cognome: "milano"
instagram: "ciao"
```

Collezioni di dati

```yaml
classe:
- studente:
nome: "Bubu"
instagram: "ciao"
- studente:
nome: "Gatto"
instagram: "gatto"
- ....
```

## Endpoint e convenzioni

Standard:

`/endpoint/{parameter}`

Standard per sotto-dati da reperire da una singola entità

`/endpoint/sotto-dato-da-restituire/{parameter}`
