[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: February 4, 2026 10:26 AM

# XPath

Sintassi (pensata per XML) usata per specificare delle espressioni di navigazione sull’albero DOM in maniera compatta ed efficiente. Per gerarchia usa la stessa sintassi di Unix. Ha una sintassi estesa e una compatta.

```jsx
/child::doc/child::chapter/
```

Cerca un array di elementi figli diretti della radice e il cui nome è `doc`, su ognuno di loro cerca l’array degli elementi figli diretti di ciascun doc e si chiamano `chapter`. Su ciascuno di loro cerca a qualunque livello di profondità, che si chiamano `para`.

# jQuery

## Contesto e Sintassi

**jQuery** è stata una libreria **JavaScript** fondamentale che ha semplificato la manipolazione del **DOM**, la gestione degli eventi e le chiamate **AJAX**;

- Nonostante sia stata parzialmente **sostituita** da API native come **querySelector**, **querySelectorAll** e **Fetch**, la sua **influenza** e il suo uso in siti **legacy** restano significativi;
- Per ogni comando della libreria si usa il simbolo **$** come prefisso, che è la **funzione centrale**;
- In **JavaScript**, il simbolo **$** è un **identificatore valido**; **jQuery** sfrutta questo definendo una funzione **$()** che è un **alias** per il costruttore **jQuery()**;
- La funzione **$()** accetta tipicamente un **selettore CSS** come parametro, permettendo una **selezione degli elementi concisa**;

## Sintassi di Selezione: jQuery vs. JS Nativo

- **jQuery ($)**: La funzione **`$(selector)`** (es. **`$('#mioId')`**) restituisce un **oggetto jQuery** contenente gli elementi selezionati, su cui si possono **incatenare metodi** della libreria;
- **JavaScript Nativo**: **`document.querySelector(selector)`** restituisce **il primo** elemento corrispondente, mentre **`document.querySelectorAll(selector)`** restituisce una **NodeList** di tutti gli elementi corrispondenti;
- La percezione di avere **"due sintassi per fare selezione"** deriva dal fatto che molti **strumenti di sviluppo del browser** (non lo standard **JavaScript** in sé) definiscono delle **funzioni helper** nella console;
    - Nelle DevTools, spesso **`$(selector)`** è un alias per **`document.querySelector(selector)`**;
    - Nelle DevTools, la funzione **`$$(selector, context)`** è un alias per **`document.querySelectorAll(selector)`**;
- Questa funzione **`$$(selector, context)`** **(solo nella console)** è una **convenzione** che permette di fare selezione tramite **selettore CSS** e, in alcuni contesti, **XPath**, e la sua utilità è che spesso **restituisce un Array**, anziché una **NodeList**, semplificando l'uso di metodi come **`.map()`**;

---

# AJAX

XMLHTTPRequest è una libreria Microsoft per lo scambio di messaggi asincroni in [[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/HTTP]] fra browser e web server, scollegati dalla navigazione. Il mio documento HTML caricato a inizio navigazione rimarrà quello, con XMLHTTPRequest chiederò dei frammenti di dati via HTTP con cui potrò aggiornare efficientemente il mio documento, evitando la navigazione (l’HTML rimane quello durante la richiesta). Nel 99% delle applicazioni di questa libreria usa frammenti JSON, non XML. Le richieste non avvengono come navigazione ma come trasmissione di dati. Per questo i pulsanti back e forwards non funzionano perché l’HTML originale non è mai cambiato, e il mio stack è rimasto sempre quello. Tornando indietro si esce dal sito che si sta visitando, e.g., Google Maps. Questo porta anche a dei problemi con la condivisione dei link: link che portano alla homepage del sito invece che a sotto-pagine (risolvibile con JS che aggiorna il link della pagina corrente). Ha anche dei problemi di accessibilità.

## Creare un’applicazione AJAX

Posso usare la libreria originale XMLHTTPRequest o qualche wrapper. In tutti i casi:

1. istanzio la libreria
2. attivo la richiesta
3. creato il canale client-server
    
    ```jsx
    open(metodo HTTP, URL a cui inviare la richiesta, booleano: sync - false o async - true);
    send([body della richiesta]);
    setRequestHeader('Content-Type', 'mime/type');
    ```
    
4. il server riceve la richiesta
5. la esegue
6. rimanda indietro la risposta
    
    ```jsx
    request.responseText(); oppure request.responseXML();
    ```
    
7. l’applicazione elabora i dati e eventualmente modifica il DOM della pagina;

Il problema è il tempo necessario al server per elaborare la richiesta.

Una connessione XMLHTTPRequest ha 5 tipi di stati di readiness diversi:

1. uninitialize: non sta succedendo niente, stato normale dell’applicazione;
2. loading: apre la richiesta e inizia a mandare i dati al server;
3. loaded: il server sta elaborando;
4. interactive: il server sta mandando indietro i dati;
5. complete: finita la trasmissione: `readyState` cambia(to da `function myHandler()`) a 4 subito se la richiesta era `async`. 

---

# Axios

Libreria open source basata su promesse, usata da React e Vue. La funzione `get()` comincia la richiesta in maniera asincrona, “promette” che quando tornerà (`readyState == 4`) verrà chiamata la funzione di risoluzione della promessa  (oppure usando `async/await`).

# Fetch

Funzione di libreria dei browser ispirata a jQuery. Molto facile da usare, non richiede dipendenze/configurazioni. Basato sulle promesse, di defualt fa un `GET`, bisogna specificare manualmente se si vuole fare un `POST`.

`respone => response.json` non restituisce un json ma una promessa di un json. Il secondo parametro di fetch è opzionale e permette di configurare la richiesta (body, metodo…).

# Programmazione asincrona

```jsx
let msg = document.getElementById('msg') ;
window.setTimeout(() => {
msg.innerHTML += '<p>0 secondi sono passati</p>' ;
}, 0);
msg.innerHTML = '<p>via!</p>' ;
```

Javascript prima esegue completamente lo script in corso, e DOPO esegue quelli in callback.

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

Il codice scriverà “Ho messo nel forno l’arrosto”, perché verrà eseguito tutto il codice precedente e poi verranno eseguiti i callback, anche se la chiamata ajax è pressoché istantanea e se è già in cache.

## Le promesse

Oggetto che contiene due funzioni, `reject()` e `resolve()`. Quando creo l’oggetto specifico queste due funzioni (anche solo una).

```jsx
function searchBetterProducts(query) {
let orders, products, opinions ;
promiseSearch('orders',query)
.then( data => {
orders = data;
return promiseSearch('products',orders);
}).then( data => {
products = data;
return promiseSearch('opinion',products)
}).then( data => {
opinions = data
let output = prepareTable(orders,products,opinions);
document.getElementById("display").innerHTML = output;
})
}
function promiseSearch(dbName, query) {
let async = true;
return new Promise(function(resolve) {
let DB = dbConnect("http://www.site.com",dbName, acct, pwd)
DB.search(query, async, function(data) {
resolve(data);
}
```

Le 3 funzioni di callback vengono eseguite in sequenza piuttosto che annidate, garantendo l’integrità di `data` alla fine. `DB.search()` richiede come parametro la funzione di callback. 

---

Sempre client-side
– Manipolazione del DOM, UI, animazioni. Logica puramente di presentazione (mostra/nascondi, paginazione)
– Gestione eventi utente (click, tasti, drag&drop).
– Validazione “di cortesia” dei form (feedback immediato).
– Logica utente: geolocalizzazione, notifiche, clipboard, media, ecc.
– Accesso ad API del browser: window, document, ecc.
– Storage locale non sensibile: localStorage, ecc.

Sempre server-side
– Permanenza dei dati e storage: database e filesystem del server.
– Autenticazione utente e autorizzazioni.
– Gestione di credenziali e chiavi segrete: API key, token, password, etc.
– Business rules che non devono essere visibili/manipolabili dal client.
– Business rules che non debbono essere modificate dal client (il client è compromesso per definizione)
– Log applicativi affidabili e audit trail.

Si può scegliere se client-side o server-side
– Rendering HTML: tutto client-side (SPA), tutto server-side (SSR), ibrido.
– Routing applicativo: router lato client, routing REST lato server, combinazioni.
– Validazione dati (di solito: duplicata client+server).
– Formattazione e trasformazione dati (sorting, filtri, ricerche non critiche).
– Caching di dati non sensibili.
– Parte della logica di state management