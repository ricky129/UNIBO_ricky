[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: December 10, 2025
Prof: Vitali
Created by: Riccardo Marchesini
Last updated time: February 2, 2026 3:33 PM

MEAN stack: **M**ongo **E**xpress **A**ngular **N**ode.

# Node.js

Ambiente di esecuzione JS progettato per applicazioni server-side. Basato sul motore JS V8 (lo stesso usato da Chrome). Gestito tramite npm. Invece di dedicare un thread ad ogni connessione ricevuta dalla rete, l'applicazione nodeJS utilizza un solo thread per le richieste e tutte ricevono attenzione condivisa. Basato su funzioni asincrone e callback, le quasi usano la sintassi error-first:

```jsx
fs.readFile('test.txt', function(err, data) {
	if(err) {
		console.log('Error: '+err.message);
		return;
	}
	doSomething(data);
});
```

# Express.js

Gestione header richieste, login, persistenza e processing dati.

Basic server:

```jsx
const express = require("express")
const app = express()
	docs_handler = function(request, response){
	var docs = {server : "express"}
response.json(docs);
}
app.get("/docs", docs_handler);
app.listen(8099, function(){
	console.log("\nExpress is running!!! \n")
})
```

**Callback e oggetti res e req**

```jsx
processaRichiesta = function(request, response){
	// legge i dati dall'oggetto request
	var name = request.params.name;
	// produce il risultato
	// ad esempio collegandosi a un database
	…
	const doc = doSomething(name);
	//scrive il risultato nell'oggetto response
	//in formato JSON
	response.json(doc);
}
```

**Routing**

```jsx
app.get('/', function (req, res) {
	res.send('<p>Richiesta GET</p>');
});
app.post('/', function (req, res) {
	res.send('<p>Richiesta POST</p>');
});
```

Usando `router` posso delegare alcune routes a certi moduli:

![image.png](Node%20%2B%20Express/image.png)

Express ha pochissime funzionalità proprie (routing), ma utilizza un grande numero di librerie middleware personalizzabili in uno stack di servizi progressivamente più complessi.

- Per aggiungere un middleware allo stack:
`app.use(<middleware>)`;
- Un'applicazione Express è allora essenzialmente una sequenza di chiamate a funzioni di middleware tra la richiesta e la risposta.

L’autenticazione come il resto è realizzato con middleware e uno dei più usati è **Passport.js**.

Per le **CORS** si usa il middleware cors per aggiungere gli header `Origin` e `Access-Control-Alllow-Origin` e supportare CORS. Permette di abilitare le successive richieste Ajax su tutti i domini o su domini specifici e di specificare altre opzioni attraverso oggetti JS passati in input.

```jsx
cors = require('cors');
app.use(cors())
app.options('*', cors())
```

**pull**: il client chiede → il server risponde → la comunicazione termina. Funziona bene quando i dati cambiano raramente e non serve sapere subito che qualcosa è cambiato. Il server non può parlare se non viene interrogato, diventa inusfficiente quando servono aggiornamenti immediati. API REST, fetch/axios.

**poll**: simulare il push usando un protocollo pull.

**push**: il client apre una connessione e si pone in attesa, il server invia i dati quando succede qualcosa, senza essere interrogato. **Server-Sent Events** e WebSocket.

**Server-Sent-Events**:

**WebSocket**:

![image.png](Node%20%2B%20Express/image%201.png)

La richiesta di apertura e chiusura avviene tramite HTTP e il resto avviene tramite WebSocket. msg è la variabile che viene ascoltata per i cambiamenti.

![image.png](Node%20%2B%20Express/image%202.png)

# Nodemon

Utility per Node. Node.js fa prefetch e cache degli script, quindi non posso fare hot patches. Nodemon tiene sotto controllo tutti i file di una directory, e ogni volta che percepisce il salvataggio di una modifica riavvia node.js automaticamente, ma ci mette circa 5/10 secondi.

# **Concetti comuni nei framework a componenti**

I framework a componenti sono nati per via della crescente complessità che le interfacce delle applicazioni web stanno avendo.

Le pagine sono molte, aumentano gli stati e le interazioni.

**Iniziano a crearsi nuove esigenze**:

Riuso e manutenibilità del codice: incapsulando HTML e ottenendo stile e logica riutilizzabili

Allineamento tra stato e inferfaccia: binding e i modelli reattivi riducono i bug di mancata sincronizzazione tra visualizzazione e stato della computazione.

Ecosistema di tool e performance: CLI, bundler, dev-server, ottimizzazioni di build rendono scalabili anche progetti grandi.

## **Concetti comuni**

**Componenti**: contiene un frammento di interfaccia riutilizzabile

Markup, stile e logica incapsulati in un’unità coerente, con un nome e scopo preciso.

Stile (frammenti di CSS locali)

CSS di componente

CSS di tema (colori, font, margini ecc.)

Logica: interazioni tra le parti del markup e di interpolazione

Riceve dati in ingresso(proprietà, attributi ecc.) e aggiorna li suo output quando i dati cambiano.

Comunica verso l’esterno con eventi e funzioni di callback.

**Template**: frammento di HTML (o JSX/simili) che crea una struttura visiva base, che viene usata per generare il DOM finale della mia visualizzazione.

**Interpolazione**: Prendo informazioni disponibili nello scope del mio componente e le vado porre in locazioni precise, rendendo dinamico il componente.

**Props(Proprietà)**: informazioni ricevute dall’esterno dal componente, in modalità di sola lettura.

**Stato**: informazioni interne al componentre che, quando cambiano forzano il re-rendering della vista per mantenere un allineamento tra dati e interfaccia.

**Binding (collegamento dati)**: permette l’allineamento automatico tra stato e interfaccia.

**Pagina**: componente wrapper che contiene tanti altri componenti.

### **Ecosistema per build**

Il moderno sviluppo web ha abbandonato il semplice caricamento di file via FTP per adottare una **build pipeline** sofisticata.

**CLI**: crea progetti, genera file, lancia dev server e build

**Dev Server**: server locale che ricarica automaticamente la pafina ogni volta che si salva un file sorgente.

**Bundler**: Processo che esegue transpiling, bundling, minificazione (identificazione e ottimizzazione del codice ripetuto) e ottimizzazioni: produce i file di produzione da mettere online.

**Transpilling**: traduzione di codice TS o JSX in JavaScript (unico linguaggio di script interpretato dai browser).

**Test & Lint**: controlli automatici su correttezza e stile del codice

**Deploy**: pubblicazione finale dei file di build sulla macchina ospite o su cloud.

## **Routing**

Con il vecchio approccio (LAMP) con applicazione che seguono perfettamente la logica di design CRUD, l’impostazione di un **routing server-side**, ovvero l’assegnazione di un URI a ciascuna azione.

Ma con le applicazioni Ajax e Node e la crescia esponenziale dell’uso delle Single-Page Application, si complicano un po’ questi aspetti. Dividiamo il problema in due categorie:

### **Routing server-side**

È il server a decidere quale contenuto inviare basandosi su tre fattori:

**Metodo HTTP**

**URI** richiesto

**Header** della richiesta

// EXPRESS
router.get('/about', ...)

## **Router client-side**

Il broeser non carica mai una nuova pagina dal server. La navigazione è **simulata** da script che modficano il **DOM**. All’interno di questo approccio troviamo:

**CSR (client-side rendering)**: la pagina arriva vuota, JS scarica dati (JSON) e costruisce tutto sul momento.

Metodo classico delle applicazioni AJAX.

**SSR(server-side rendering)**: il server genera HTML iniziale per ogni richiesta, utile per velocizzare e migliorare la SEO.

Implementato in Next.js

**SSG(static site generation)**: tutte le possibili pagine vengono generate come file statici in fase di build.

Implementato in Next.js

Queste soluzioni servono per permettere una navigazione del browser simile a quella che avremmo per le applicazione web classiche utilizzando funzioni della libreria **History** per *ingannare* il browser e permettere di modificare lo stack di history, per cui ogni modifica della pagina è navigabile e è possibile utilizzare le funzionalità di bookmark.

## **Le differenze dei principali frameworks**

### **Angular**

Piattaforma estremamente opinionata la cui filosofia passa dal modello MVC alla CBA(Component-Based Architecture), costruendo il DOM da zero partendo da module TypeScript.

**TypeScript**: linguaggio standard da cui si fa transpilling in JavaScript.

**Decoratori**: annotazioni di tipo @ come @Component  e @Directive per definire il comportamento delle classi.

**Moduli**: Insiemi logici di componenti. servizi e direttive pensati per essere riutilizzabili.

**Dependency Injection**: Fondamentale per la gestione degli oggetti e dei servizi.

**Binding**: Utilizza i decoratori e una sintassi handlebars-like {{}} per i template per gestire il passaggio dei dati.

### **Ecosistema di build**

**Angular CLI:**

ng serve gestisce compilazione e dev server.

ng build --configuration production produce i bundle ottimizzati per la pubblicazione.

### **Routing**

Libreria RouterModule

Creo un componente per ciascuna Route e genero un RouterModule

Uso la direttiva routerLink invece di href .

```jsx
import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { HomeComponent } from './components/home/home.component';
import { AboutComponent } from './components/about/about.component';
import { ContactComponent } from './components/contact/contact.component';
const routes:Routes = [
{ path: '', redirectTo: 'home' }, //default route
{ path: 'home', component: HomeComponent },
{ path: 'about', component: AboutComponent },
{ path: 'contacts', component: ContactComponent }
];
@NgModule({
	imports: [RouterModule.forRoot(routes)],
	exports: [RouterModule]
})
export class AppRoutingModule {};

<nav>
	<a class="button" routerLink="">Home</a>
	<a class="button" routerLink="about">About</a>
	<a class="button" routerLink="contacts">Contacts</a> 
</nav>
```

### **React.js**

Piattaforma view-first che lascia molte decisioni implementative al programmatore.

**Virtual DOM**: React non modifica direttamente il dom, ma si fa una copia in memoria di esso, lo modica quando lo stato della logica applicativa cambia e lo proietta all’utente solo quando la fase di rendering è completa.

**JSX**: estensione di JS che permette di scrivere markup HTML direttamente nel codice logico, facilitando la creazione dei template.

**Binding**: binding mono-direzionale, ogni modifica passa attraverso uno store che aggiorna il VDOM. Questo rende prevedibile il comportamento dell’aplicazione, poiché è chiaro chi ha modificato uno stato.

### **Ecosistema di Build**

**Vite**: toolchain estremamente veloce che usa esbuild per il dev server e Rollup per creazione dei file di produzione finali.

### **Routing**

ReactRouter libreria esterna

### **Vue.js**

Framework progressivo.

**Single File Component**: i file .vue contenfono in un unico posto lo script(logica applicativa), il template(HTML) e lo stile(CSS).

**Flessibilità**: può essere usato come un semplice script in una pagina HTML tradizionale o come parte di una toolchain con routing e store.

**Iinterpolazione e Reattività**: accede direttamente a una struttura dati unica e aggiorna il DOM immediatamente tramite funzioni di call back all’interazione dell’utente.

**Binding**: flessibile sotto questo punto di vista perché supporta il binding bidirezionale (utile nei form).

Meccanismo: una struttura unica mantiene i dati, ogni interazione dell’utente attiva una funzione di **callback** che interagisce con i dati e aggiorna il DOM immediatamente.

### **Ecosistema di Build**

**Vite** toolchain estremamente veloce che usa esbuild per il dev server e Rollup per creazione dei file di produzione finali.