[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

**AJAX:** Asincrounous Javascript And XML.

Permette l’aggiornamento asincrono di alcune porzioni selezionate di pagine HTML.

Si utilizzano delle combinazioni di linguaggi come:

- HTML e CSS
- **Manipolazione dinamica del DOM** attraverso JavaScript
- Libreria **XMLHttpRequest** per lo scambio di messaggi asincroni fra browser e web server.
- XML o JSON come meta-linguaggi per l’interscambio di dati

# Architettura AJAX

Nelle applicazioni classiche (sincrone), il client richiede una risorsa, o un’elaborazione da parte del server e rimane in attesa fino a quando il server non risponde correttamente.

Nel nostro caso il nostro server sarà incaricato di fornire delle modifiche al DOM del client, quindi avviene una richiesta tramite HTTP da parte client che attende la risposta del server che risponderà attraverso una risposta HTTP.

![image.png](attachment:d7ecf0f5-344c-473e-8684-70c52c4e731b:image.png)

![image.png](attachment:53272aad-740d-424a-82b2-16aa2b613478:image.png)

Nelle applicazione AJAX a livello client esiste un **motore AJAX** che il browser interroga attraverso richieste delle chiamate a funzione JavaScript. Il motore risponde con l’HTML e il CSS che servono per modificare il DOM visualizzato.

![image.png](attachment:9cb33e72-c5ab-4360-b2be-625298745846:image.png)

## AJAX: Vantaggi

- **Usabilità e Velocità**: pagine interattive e veloci per la minore quantità di dati scambiati. Il motore AJAX non risponde con intere pagine, quindi l’attesa del caricamento è minore.
- **Portabilità**: ampiamente supportato, platoform-independent, non richiede plug-in.

## AJAX: Svantaggi

- **Navigazione**: non si può tornare indietro, non funziona l’inserimento di segnalibri essendo il DOM visualizzato il risultato delle azioni compiute dall’utente.
- **Accessibilità**: nei browser non visuali non è supportato
- **Configurazione**: necessaria l’abilitazione degli script Javascript
- **Compatibilità**: è necessario un test su diversi browser per verificarne il funzionamento.

---

# Creazione di un applicazione AJAX

1. Creazione e Configurazione delle richieste per il server
    1. Con `XMLHTTPRequest`
    2. Con Funzioni di libreria che *nascondono* XMLHTTPRequest
    3. con `fetch`
2. Attivazione della Richiesta HTTP
3. …aspetto…
4. Ricezione della risposta HTTP e analisi dei dati (o errore)
5. Modifiche al DOM della pagina

## 1: La richiesta XHR

### Preparazione della richiesta HTTP

```jsx
if (window.XMLHTTPRequest) {
let request = new XMLHTTPRequest();
// SINCRONA
request.open('GET', 'http://www.example.org/file.json',false);
// ASINCRONA
request.onreadystatechange = myHandler;
request.open('GET', 'http://www.example.org/file.json',true);
}
```

1. La funzione `open()` prepara la connessione HTTP che può essere sincrona e bloccante o asincrona.
2. Nel caso di funzione asincrona, prima di attivare la richiesta è necessario specificare la funzione che si occuperà di gestire la risposta e aprire la connessione con il server
3. I paramentri della open specificano
    1. Metodo HTTP della richiesta
    2. URL a cui inviare la richiesta
    3. Booleano che indica se la richiesta è asincrona

### Invio della richiesta

La richeista viene inviata tramite `send(body)` . Il cui contenuto è il body della richiesta

- **POST:** per la richiesta post, il body è una query-strin
    - `body = “name1=value1&name2=value2`
- **GET:** per la richeista get il body è **null**
- Puuò essere anche un diverso tipo di dati per cui devo specificarne il tipo MIME.
    - `request.setRequestHeader('Content-Type', 'mime/tipe');`

## 2: La risposta XHR

La funzione asincronoa incaricata di gestire la risposta deve cotnrollare lo stato della richiesta.

**`readyState` :**

- 0 = uninitialize
- 1 = loading
- 2 = loaded
- 3 = interactive
- 4 = complete

```jsx
function myHandler() {
if (request.readyState == 4) {
//risposta ricevuta
} else {
//risposta non ancora ricevuta
}

if (request.status == 200) {
//perfetto
} else {
// problema 404 -> client
// problema 500 -> Server
}
}
```

È possibile leggere la risposta inviata dal server  utilizzando

- `request.reposponseText`
- `request.responseXML`

---

## Codice completo (modalità sincrona)

```jsx
function getData() {
try {
// ATTIVO LA CONNESSIONE AJAX
myXHR = new XMLHTTPRequest();
myXHR.open('GET', "http://www.server.it/server", false);
myXHR.send(null);
} catch(errore) {
alert("Caricamento impossibile!");
}
}
```

## Codice completo (modalità asincrona)

```jsx
function myHandler() {
if (request.readyState == 4) {
if (request.status == 200) {
// legge la risposta
let d = JSON.parse(myXHR.responseText);
// modifico il documento corrente
data = prepareHTML(d);
document.querySelector('#result').innerHTML = data;
} else {
// problema 404 -> client
// problema 500 -> Server
}
} else {
throw(Error);
}
}

function getData() {
// ATTIVO LA CONNESSIONE AJAX
myXHR = new XMLHTTPRequest();
myXHR.onreadystatehandler = myHandler;
myXHR.open('GET', "http://www.server.it/server", true);
myXHR.send(null);
}
```

---

# Axios

Libreria open source basata sul meccanismo delle **promise**.

```jsx
const axios = require('axios');

axios.get("http://www.server.it/server")
.then((d) => 
{
let data = prepareHTML(d);
document.querySelector('#result').innnerHTML = data;
alert('Caricamento completato');
}).catch( (error) =>
{
alert("Caricamento impossibile");
});
```

### Async e Await

```jsx
const axios = require('axios');

async function getData() {
try {
let response = await axios.get("http://www.server.it/server");
let data = prepareHTML(response.data);
document.querySelector('#result').innerHTML = data;
} catch (error) {
alert("Caricamento impossibile");
}
}
```

---

# Fetch

Libreria standard dei browser ispirata a jQuery. Permette di fare richieste jQuery basato su **promesse**. Ogni singolo passaggio è una promessa, incluso la ricezione e la decodifica della risposta.

```jsx
fetch('http://www.server.it/server')
.then(response => response.json())
.then( d => {
let data = prepareHTML(d);
document.querySelector('#result').innerHTML = data;
alert('Caricamento effettuato');
})
.catch( (error) => {
alert("Caricamento impossibile");
} )
```

Un parametro opzionale permette di configurare la richiesta HTTP:

```jsx
fetch('http://www.server.it/server', {
method: 'POST',
headers: {
'Content-Type': 'application/json'
},
body: JSON.stringify(formData);
})
.then(response => response.json())
.then( d => {
let data = prepareHTML(d);
document.querySelector('#result').innerHTML = data;
alert('Caricamento effettuato');
}).catch( (error) => {
alert("Caricamento impossibile");
} )
```

---

# Programmazione asincrona

```jsx
function test() {
el.innerHTML += "Ho messo ";
ajax = new AjaxCall('GET', "http://www.mysite.com", true);
ajax.success = (data) => { el.innerHTML += "l'arrosto "};
ajax.error = (data) => { el.innerHTML += "la verdura "};
ajax.send();
el.innerHTML += "nel forno " ;
}
let el = document.getElementById('test')
el.innerHTML = '';
test(); 
```

Domanda: qual è il contenuto dell’elemento con id=’test’ dopo l’esecuzione dello script dell’esempio seguente?

Dato che si ha una chiamata AJAX asincrona, le funzioni asincrone invocate verranno eseguite indipendentemente dallo script che le esegue, dunque verranno esseguite in seguito. Supponendo l’esito positivo della richiesta, otteniamo:

`Ho messo nel forno l'arrosto`

La funzione AJAX viene eseguita asincronicamente rispetto allo script di invocazione.

## Esempi più realistici: db research

Abbiamo **esigenze di asincronicità** ogni volta che abbiamo l’esigenza di **chiamare un servizio** sulla cui disponibilità o sui cui tempi di esecuzione **non possiamo fare affidamento**, ovvero non ne abbiamo il controllo diretto.

```jsx
function searchProducts (query, db) {
let db = dbConnect("http://site.com", db, acct, pwd);
let result = db.search(query, false);
let output = prepareTable(result);
document.querySelector("#display").innerHTML = output;
}
```

In questo caso abbiamo posto `asynchrounous = false` ciò vuol dire che devo aspettare in attesa il ritorno della funzione [**db.search**](http://db.search) su cui non abbiamo il controllo diretto, e questo potrebbe avere tempi di esecuzione più o meno lunghi rendendo l’esperienza dell’utente poco fluida.

L’esperienza peggiora ancora se le l’esecuzione avesse necessità, a catena di tante altre richeiste non controllabili.

**Esempio:**

```jsx
function seatchBetterProducts(query){
let async = ???
let orderDB = dbConnect("http://www.site.com","orders" ,acct,pwd)
let productDB = dbConnect("http://www.site.com","products"
,acct,pwd)
let opinionDB = dbConnect("http://www.site.com","opinions"
,acct,pwd)

let orders = orderDB.search(query, async);
let products = productDB.search(query, async)
let opinions = oèinionsDB.search(query, async);

let output = prepareTable(orders, products, opinions)
document.querySelector("#display").innerHTML = output;

}
```

# Programmazione asincrona: Must-have

Cosa è necessario controllare:

1. Corretta esecuzione del codice: non possiamo far continuare l’algoritmo se non ho ricevuto i dati esterni.
2. Tenere il browser libero mentre eseguo il codice esterno.
3. Flusso unico dell’algoritmo.
4. Usare variabili locali popolate correttamente.

## Tentativo 0: async = true

```jsx
function seatchBetterProducts(query){
let async = ???
let orderDB = dbConnect("http://www.site.com","orders" ,acct,pwd)
let productDB = dbConnect("http://www.site.com","products"
,acct,pwd)
let opinionDB = dbConnect("http://www.site.com","opinions"
,acct,pwd)

let orders = orderDB.search(query, async);
let products = productDB.search(query, async)
let opinions = oèinionsDB.search(query, async);

let output = prepareTable(orders, products, opinions)
document.querySelector("#display").innerHTML = output;

}
```

Non funziona perché i search 2, 3 vengono attivat quando sto aspettando il risultato del primo.

## Tentativo 1: logica server-side

Uso un linguaggio multi-thread server-side e fare un unica richiesta al server che si occupa lui di tutti i dettagli.

```jsx
function searchBetterProducts(query) {
 let async = false;
 let DB = dbConnect("http://www.site.com","*",acct,pwd)
 let all = DB.chainedSearch(query,["order","products","opinions"],async);
 let output = prepareTable(all.orders, all.products, all.opinions);
 document.getElementById(“display").innerHTML = output;
}
```

La richiesta rimane sincrona, ho un’attesa dovuta dai tempi di risposta del server e non ho grandi vantaggi AJAX. Inoltre ditribuisco la logica dell’applciazione su due luoghi, con complessità della gestione.

## Tentativo 2: codice asincrono e callback

Nei casi di richeista semplici posso passare una funzione callback come argomento di chiamata a funzione, che viene eseguita alla conclusione del servizio.

```jsx
function searchSomeProducts(query) {
 let async = true;
 let orderDB = dbConnect("http://www.site.com","orders"
,acct,pwd)
 orderDB.search(query, async, **(data) => {
 let output = prepareTable(data);
 document.getElementById(“display").innerHTML = output;
 });**
}
```

È una soluzione plausibile, ma:

- Le callback non possono restituire valori alla funzione chiamante, eseguono azioni coi dati ottenuti
- Sono funzioni indipendenti e vengono eseguite alla fine dell’esecuzione della funzione che le chiama.
- Hanno accesso alle variabili locali della funzione chiamante grazie alla closure, ma non viceversa.

Essendo JS **single-thread**, le callback verranno sempre chiamate al termine delle funzioni che le lanciano e hanno un ambiente indipendente. Con più query in sequenza la faccenda si complica ed entriamo ne **callback hell.**

## Tentativo 3: le promises

Una promessa è un oggetto che, si promette, tra un po’ conterrà un valore. La promessa è **creata dalla funzione chiamante** e **mantenuta dalla funzione chiamata**.

```jsx
function promiseSearch(db, query) {
let async = true;
return new Promise (resolve) => {
let DB = dbConnect("http://www.site.com",db,acct,pwd)
DB.search(query, async, function(data) {
resolve(data)
}
}
}

function searchSomeProducts(query) {
promiseSearch('orders', query).then( (data) => {
let output = prepareTable(data);
document.querySelector('#display').appendChild(output);
}
}
```

Con le promises semplifichiamo il callback hell nelle chiamate a catena cone le concatenazioni dei `then()`.

## Tentativo 4: generator/yield

Vantaggio: mantiene il flusso naturale della funzione chiamante e le suoe variabili locali.

**Generator:** meta-funzione che ha la possbilità di stopparsi a riprendere la sua esecuzione

**yield**: mette in attesa l’assegnazione di valore fino che non si chiude l’esecuzione della funzione.

**next()**: fa proseguire l’esecuzione della funzione fino al prossimo `yield`.

```jsx
function* simpleGenerator() {
let a = "1 blocco\n"
yield "Prima pausa";
a += "2 blocco\n"
yield "seocndo pausa"
a+= "3 blocco"
console.log(a);
}

const generator = simpleGenerator();
let a = generator.next();
let b = generator.next();
let c = generator.next();

console.log(a, b, c);
// CONSOLE
1 blocco
2 blocco
3 blocco

{value: "prima pausa", done: false}
{value: "seconda pausa", done: false}
{value: undefined, done: true}
```

```jsx
function* seatchBetterProducts(query){
let async = **false**

let orderDB = dbConnect("http://www.site.com","orders" ,acct,pwd)
let orders = **yield** orderDB.search(query, async);
**generator.next()**

let productDB = dbConnect("http://www.site.com","products"
,acct,pwd)
let products = **yield** productDB.search(query, async)
**generator.next()**

let opinionDB = dbConnect("http://www.site.com","opinions"
,acct,pwd)
let opinions = **yield** opinionsDB.search(query, async);
**generator.next()**

let output = prepareTable(orders, products, opinions)
document.querySelector("#display").innerHTML = output;
}

let generator = searchBetterProducts(query);
generator.next();
```

## Tentativo 5: async/await

La funzione **async** non viene eseguita, ma bloccata e riattivata più volte fino alla conclusone della chiamata **await**, poi prosegue normalmente con lo stesso stack, le stesse variabili locali e lostesso contesto di esecuzione.
