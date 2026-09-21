[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]] | [[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/URI URL Route|Appunti Vitali: URI URL Route]]

# **URI: Uniform Resource Identifier**

Per l’interazione tra applicazioni web vengono utilizzati i protocollli HTTP e HTTPS.

L’URI è un meccanismo di identificazione della risorsa di rete. Essa deve essere univoca.

### Possibili risorse

- In un database e l’URI è la chiave di ricerca.
- Risultato dell’elaborazione di un’applicazione e l’URI i parametri in input.
- Potrebbe essere un file caricato sulla rete.

Gli URI permettono a WWW di **definire i nomi** e gli **indirizzi** di oggetti, le risorse, su Internet.

- **URL**: Locator una sinassi che contiene informazioni immediatamente utilizzabili per accedere alla risorsa (es: indirizzo di rete)
    - Contiene tutte le informazione necessarie di acesso all’informazione.
    - Fragilità.
- **URN**: Names permette una etichettatura permanente e non ripudiabile della risorsa indipendentemente dal riportare informazioni sull’accesso.
    - Garantiscono stabilità
    - Transpilling da URN a URL

Dfferenze:

- Permanenza
- Accessibilità diretta alla risorsa

## Sintassi URI

- **Identificano**, non eseguono, non hanno interazione
- **Trascrivibili**: sono stringhe composte da pochi caratteri specifici
- Fornisce **spazi di nomi** organizzati gerarchicamente:
    - Caratteri separatori  `: / ? #`
    - `schema**://**[authority]**/**[path]**?**[query]**#**[fragment]`
- **Schema:**
    - **HTTP/HTTPS** `http(s)://host/path[?query][#fragment]`
    - **FILE** `file://host/path[#fragment]` (soitamente la parte host e’ omessa)
    - **DATA** `[<media type>][;base64],<data>`
        - Media type MIME (es: text/plain, image/png)
        - Possibile codificare il dato (di solito base64)
        - Dati della risorsa
    - **FTP** `ftp://[user[:password]@]host[:port]/path`
        - Mancanza di user → connessione anonima
        - Password sconsigliata da inserire nell’URI
        - Porta di default = 21
- **Authority** suddivisa a sua volta in:
    - `authoritity = [userinfo @] host: port`
    - Userinfo andato in disuso, si usa la sintassi `host:port`
    - Port può essere omessa se si sta utilizzando una porta weel-known come la 80 di HTTP
    - La presenza esplicita di un’**authority** individua un organizzazione gerarchica dello spazio dei nomi a cui sono delegati i nomi che possono essere ulteriormente delegati.
- **Path**
    - Parte identificativa della risorsa all’interno dello spazio di nomi identificato dallo schema e se esistente dalla authority.
    - Poiché la presenza di una authority evidenzia un spazio di nomi gerarchico sotto la gestione di quest’ultima. In questi casi la parte path è divisa in blocchi separati da slash, in cui ciascuno è componente del path.
    - Path separator:  `/`
- **Query**: solitamente parametri passati all’URI per specificare un risultato dinamico.
    - La parte query sta dopo il `?` e prima del carattere `#`
    - Foma tipica: `nome1=valore&nome2=valore&nome3=valore+con+molte+parole`
- **Fragment**: individua una risorsa secondaria della risorsa primaria.
    - Sta dopo il carattere `#`
    - Non comunica nulla a livello server, che risponderà con l’intera risorsa, sarà poi al livello client l’arrivo diretto al frammento del documento interessato.

## Caratteri ammessi negli URI

I caratteri ammessi negli URI possono essere

- **Non riservati:** contengono caratteri alfanumerici e alcuni caratteri di punteggiatura privi di ambiguità
    - `unreserved: ALPHA | DIGIT | "." | "_" | "-" | "~"`
- **Riservati**: hanno delle funzioni particolari in uno o più schemi di URI
    - `reserved: ";" | "/" | ":" | "?" | "@" | "&" | "=" | "+" | "$" | ","`
- **Escaped**: fanno riferimento alle seguenti tipologie di caratteri
    - Caratteri non US-ASCII → ISO Latin-1 > 127
    - Caratteri di controllo: US-ASCII < 32
    - Caratteri unwise: `"{" | "}" | "\" | "|" | "^" | "[" | "]" | "`"`
    - Delimitatori `" ", "<", ">", "#", "%"`
    - Caratteri riservati quando non utilizzati nel loro contesto riservato

### Estensione application/x-www-form-urlencoded

Estensione della codifica URI applicata anche a risorse tramesse con HTTP (es. contenuto della POST)

- Codici non alfanumerici sono sostituiti da `%HH` (HH: codice hex del carattere)
- Spazi → `+`
- Nomi dei controlli separati da `&`
- Valore e’ separato da `=`

`http://mysite.com/app?user=Fabio+Vitali&num=127`

## Route

- **Managed route**: il server associa la parte `PATH` ogni URI ad una risorsa o attraverso il file system locale (risorse statiche) oppure generate attraverso una computazione (risorse dinamiche).

Esempio di managed route

```jsx
var router = requere("express").Router();

function getName(req, res) {
res.send("<p>Davide</p>");
}

function getEmail(req, res) {
res.send("davide.gamberini7@studio.unibo.it")
}

router.get("/name", getName) -> <p>Davide</p>
router.get("/email", getEmail) -> davide.gamberini7@studio.unibo.it"
app.use("/css", express.static(`css`)) -> cotenuto del file css/style.css
```

- **File-system route**: server associa la radice della parte `PATH` ad una directory del file system locale e ogni file name valido all’interno dei quella directory genera un URI corretto e funzionante.

Esempio di file system route

![image.png](attachment:1272f10d-466c-450b-ad93-08e99aa72c03:image.png)

## URI References (URIRef)

- **URI Assoluto:** contiene tutte le parti necessarie e predefinite dal suo schema.
- **URI Reference**: fa riferimento ad un URI di base rispetto al quale fornisce porzioni differenti.
    - Es: URI reference `pippo.html` all’interno di un documento `http://www.sito.com/uno/due/pluto.html` fa riferimento ad un documento il cui URI assoluto è `http://www.sito.com/uno/due/pippo.html`

## Operazioni sugli URI

### URI Resolution

Corrisponde alla generazione dell’URI assoluto corrispondente all’URI reference, si esegue quando l’URI è un URI reference a cui non corrisponde una risorsa fisica, ovvero un URI che non è un URL.

- Input: URI→Output: URI

![1000068087.jpg](attachment:cc421bdd-dbbb-409a-837b-9e2d96c9f163:649d31ea-8169-45ec-a58a-29c5e326e6fe.png)

![1000068088.jpg](attachment:e50506d4-d3ef-4ea2-8c89-5fb217d92363:4bb91127-9e23-4d1b-a4c6-c1f4f073bd86.png)

### URI Dereferencing

La fornitura della risorsa identificata dall’URI, ad esempio il documento ricercato

- Input: URI → Output: risorsa

### Esempio di risoluzione

Dato l’URI base `http://ww.sito.com/uno/due/tre` → tre è un documento

- pippo: `http://ww.sito.com/uno/due/pippo`
- ./pippo: `http://ww.sito.com/uno/due/pippo`
- #pluto: `http://ww.sito.com/uno/due/tre#pluto`
- .pippo#pluto `http://ww.sito.com/uno/due/pippo#pluto`
- . `http://ww.sito.com/uno/due/`
- ./ `http://ww.sito.com/uno/due/`
- .. `http://ww.sito.com/uno/`
- ../ `http://ww.sito.com/uno/`
- ../pippo `http://ww.sito.com/uno/pippo`
- ../..`http://ww.sito.com`
- ../../pippo `http://ww.sito.com/pippo`
- pippo:pluto `http://ww.sito.com/pippo:pluto`

---

## CDN (Content Delivery Network)

Rete di **server** commerciali che servono per **distribuire in maniera omogenea contenuti** di grande successo **senza inutili duplicazioni** di occupazione e trasmissione di file.

Un uso corretto dei CDN **permette di sfruttare al meglio anche le capacità di caching** delle macchine end-user o dei nodi intermedi della rete.

In pratica i CDN sono dei repository giganti che permettono di evitare la duplicazione delle librerie più utilizzate.

Tecnicamente è sempre possible possibile utilizzare librerie come Tailwing, Bootstrap, Angular ecc. perche’ distribuite tramite CDN. 

## Il problema delle URL non permanenti

L’organizzazione URI non è direttamente collegabile a come è salvato nel file system del server, la risorsa. Le nuove tecnologie permettono di svincolare la forma dell’URI da tutti i dettagli connessi alla sua memorizzazione. Questo e’ fondamentale per le risorse di un progetto tipico che sono in continuo aggiornamento.

Esistono diversi schemi di URL che permettono ad un URL di essere un URN.

Un sistema server-side prende un URL a cui non corrisponde una risorsa fisica e identifica quale sia l’URL fisico corretto per quella risorsa.

- **Dereferenziazione**: il sistema converte l’URI virtuale nell’URI fisico, in seguito accede alla risorsa e la restituisce.
- **Redirezione**: tramite una risposta speciale (302 temporary redirect) e l’URI permette temporaneamente l’accesso alla risorsa corretta.
- **Rewriting**: alcuni routing di tipo file system possono essere trasformato in un routing gestito attraverso un helper di routing. Nasconde i dettagli dell’implementazione, realizza sistemi di nomi che possono durare anche oltre la vita del software utilizzato, permette di esprimere informazioni sematiche sulla struttura del sito.

### URL template

Sintassi comune per la definizione di pattern di URL che utlizzzino segnaposto da personalizzare via applicazione. Vengono utilizzate spesso nela definizione di **API** e framework Javascript per il routing. 

- Template: `https://api.example.com/users{/id}{?q, lang}`
- Dati: `{ "id": 42, "q": "bologna", "lang": "it" }`
- Espansione: `https://api.example.com/users/42?q=bologna&lang=it`

### CURIE (Compact URI)

Modalita’ di espressione compatta di famiglie di URI che condvido lo stesso prefisso `[prefix:curie]` 

Esempio con **XML namespaces**

```html
<html xmlns:dom="http://www.dominio.com/">
<p>Si veda <a href="[dom:doc1]">doc 1</a></p>
</html>
```

In questo caso `[dom:doc1]` e’ il CURIE e viene risolto con `http://www.dominio.com/doc1` 

## Linked Data

Informazioni strutturate presenti all’interno della rete.

- URI per l’identificazione di oggetti
- HTTP URI in modo da referienziare gli oggetti e permetterne la ricerca da parte di persone e user agent.
- Fornire informazioni utili sull’oggetto quando la sua URI e’ dereferenziata, usando formati standard come RDF.
- Includere link ad altre URI relative ai dati esposti per migliorare la ricerca di altre informazioni relative nel Web.
