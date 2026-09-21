[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: December 3, 2025
Created by: Riccardo Marchesini
Last updated time: February 5, 2026 3:14 PM

# Angular.js

Alla base di tutto c’è il pattern MVC e MVVM (Model-View-ViewModel): astrae lo stato di "view" e il comportamento. Mentre il modello di "presentazione" astrae una vista in una maniera che non dipende da una specifica piattaforma interfaccia utente. Dal 2014 cambia in Angular. Sviluppato da Google.

**Dependency injection** per l’implementazione di librerie di template, per testing isolata di codice. Lasciati stare i concetti di templating e MVC.

Il **model** è una struttura dati JSON che può essere caricata dinamicamente tramite AJAX.

```json
{
	"users" : [{
		"name": "Fabio Vitali",
		"tel": "051 2094872",
		"studenti": 120
	},{
		"name": "Angelo Di Iorio",
		"tel": "051 2094889",
		"studenti": 60
	}]
}
```

La **view** è un frammento HTML che viene decorato con attributi che iniziano con `ng-` e placeholders con la sintassi `{{nome}}` .

```html
<html>
	<body ng-app="simpleApp">
		<h1>Un semplice test Angular</h1>
		<table border="1" ng-controller="listCtrl">
			<tr>
			<th>Nome</th><th>Tel</th><th>studenti</th>
		</tr>
			<tr ng-repeat="person in list">
				<td>{{person.name}}</td>
				<td>{{person.tel}}</td>
				<td align='right'>{{person.studenti}}</td>
		</tr>
		</table>
	</body>
</html> 
```

Il **controller** è il codice JS che lega la view al model.

```jsx
var simple = angular.module('simpleApp', []);
simple.controller('listCtrl', function($scope, $http){
	$http.get('list.json').success(function(data) {
		$scope.list = data.users;
	});
});
```

Il **module** è il contenitore di tutte le parti che costituiscono un’applicazione AngularJS.

La **directive** è una struttura di markup (elemento, attributo, classe) a cui associare un comportamento specifico.

## CLI

Esiste una **CLI** per gestire i progetti.

![image.png](Frameworks/image.png)

![image.png](Frameworks/image%201.png)

# React

Nasce tra Angular.js e Angular da Facebook. Instagram nel 2012 prima app importante creata con React. Da un motore di template, con React
Native (2015) un ambiente di progettazione integrato che comprende anche gli ambienti mobili. Attraverso React Native posso prendere applicazioni HTML/JS e convertirle in applicazioni native su iPhone/Android/Browser (quindi anche PC).

## Principi base

### Virtual DOM

Una copia identica del DOM, faccio tutte le interpolazioni e sostituizioni dentro a questo VDOM, e quando ho finito aggiorno il DOM reale con queste modifiche. Dispendioso di memoria e computazione.

### One-way data binding

Tramite il **binding** posso collegare delle parti del DOM ad uno store, e quindi ogni modifica viene effettuata allo store. Lo store chiederà al Virtual DOM di rieseguire il rendering dell'elemento associato, e da lì propagata al DOM.

### Universal rendering

Grazie a questa indipendenza posso partire con un VDOM già popolato perché io ho precedentemente eseguito le funzioni di inizializzazione e ho salvato lo stato del VDOM con il server side rendering (nel caso di Next).

### JSX

Un mix di javascript, XML e CSS per semplificare la realizzazione di template HTML che includono computazioni e calcolo di espressioni
Javascript / Typescript. Babel è il transpiler di React che controlla la coesistenza. Il vantaggio di JSX è che poiché HTML e JS condividono lo stesso spazio, la separazione sintattica tra la variabile stringa di JS e l’HTML che sta dentro le variabili stringhe si perde (virgolette, escaping…).

```jsx
root.render(<Hello name="Fabio" />);
```

Non ha bisogno delle virgolette di ambiente perché render si aspetta questo tipo di parametro.

JSX definisce alla vecchia maniera dei costruttori del mio prototype:

```jsx
function Hello( {name}) {
 return <h1>Hello, {name || "world"}!</h1>;
}
```

# Vue.js

Nato nel 2014 all’interno di Google (ma non più supportato da esso) come alternativa semplificata di Angular. Nasce come motore template e diventa motore a componenti, struttura più semplice e lightweight di Angular. Non ha scopes, dependency injections e controller.

A differenza di Angular, che prende il controllo dell’intera applicazione, con Vue posso gestire solo i componenti che voglio. Non posso creare componenti reattivi con primitive ma solo con oggetti.

```jsx
<body>
		<div id="app">
			<button @click="count++">
			 Hai cliccato {{count}} volte.
			</button>
		</div>
		<script type="module" >
		 import { createApp } from 'vue'
		 createApp({
			 data() {
				 return { count: 0 }
			 }
	 }).mount('#app')
	 </script>
</body>
```

### Single File Component

Il Single File Component (SFC) contiene:

- I template HTML da inserire nel DOM;
- Gli stili CSS locali da non condividere;
- I dati su cui effettuare le operazioni;
- I metodi visibili solo localmente.

```jsx
<script setup>
	let count = 0

	function increment() {
	 count++
	}
</script>

<template>
	<button @click="increment">
		Hai cliccato {{ count }} volte.
	</button>
</template>

<style scoped>
	button {
		color: red;
	}
</style>
```

**Props e slots**:

```jsx
import { createApp } from 'vue' const app = createApp({}) app.component('modal', { props: ['id', 'title'], template: `
<div class="modal" tabindex="-1" :id="id">
  <div class="modal-header">
    <h5 class="modal-title">{{title}}</h5>
    <button type="button" class="btn-close"></button>
  </div>
  <div class="modal-body">
    <slot></slot>
  </div>
  <div class="modal-footer">
    <button type="button">Close</button>
  </div>
</div>
` })

```

`<div class="modal" tabindex="-1" :id="id" >` 

Il valore di questo id non è id, ma è il valore interpolato dal prop, che in questo caso corrisponde a info:

```jsx
<modal id="info" title="Informazioni">
 <p>Un po' di informazioni</p>
</modal>
```

`{{title}}` è una variabile di interpolazione diretta, mentre `id(info)` è un valore di un attributo.

# Svelte

Molto leggero circa 2kb, richiede build, supporta JS e TS. Le variabili globali sono il modello dell’applicazione, lo statement `$` introduce variabili reattive.

```html
<script>
  let count = 1;
  $: doubled = count * 2;
</script>
<p>Valore: {count}, il doppio vale {doubled}</p>
<button on:click="{()" ="">count = count + 1}> Incrementa valore</button>
```

Un file .svelte è un file che svelte compila in un eseguibile e template.

```html
// file 'Modal.svelte'
<div class="modal" tabindex="-1" style="{hidden?'display:none;':''}">
  <div class="modal-header">
    <h5 class="modal-title">{title}</h5>
    <button type="button" class="btn-close"></button>
  </div>
  <div class="modal-body">
    <slot></slot>
  </div>
  <div class="modal-footer">
    <button type="button" on:click="{toggle}">Close</button>
  </div>
</div>
<script>
  export let title = 'Default';
  export let hidden = true;
  function toggle() {
    hidden = !hidden;
  }
</script>
```

```html
// file 'App.svelte'
<script>
  import Modal from './Modal.svelte';
</script>
<main>
  <h1>Hello Modal!</h1>
  <Modal title="my title" hidden>
    <p>Hello World</p>
  </Modal>
</main>
```

Lo `slot` viene sostituito da `Hello World`.

# WebComponents

Modello di componentistica implementato da tutti i browser, che ha un modello semplificato, molto meno espressivo, meno dipendenze da lib terze, in HTML/JS. Posso creare dei **custom elements**: tag HTML personalizzati. Posso creare uno **shadow DOM**: inattivo, diverso dal principale e ci preparo le cose che andrò a visualizzare sul DOM principale, e **HTML template**: interpolazione.

![image.png](Frameworks/image%202.png)

Un componente è una classe associata ad un elemento di markup con prefisso e registrata nell'array globale customElement. Il codice non ha bisogno di librerie, funziona subito.

```html
<my-modal id="m1" title="Hello world">
	<p>Some content</p>
</my-modal>
```

```html
<script>
  customElements.define(
    'my-modal',
    class extends HTMLElement {
      constructor() {hx-put="/account"
	hx-confirm="Are you sure?">hx-put="/account"
	hx-confirm="Are you sure?">
        super();
        let tpl = document.getElementById('modalTpl').content;
        const shadowRoot = this.attachShadow({ mode: 'open' });
        shadowRoot.appendChild(tpl.cloneNode(true));
      }
    },
  );
</script>
<template id="modalTpl">
  <div class="modal" tabindex="-1">
    <div class="modal-header">
      <h5 class="modal-title"><slot name="title"></slot></h5>
      <button type="button" class="btn-close"></button>
    </div>
    <div class="modal-body">
      <slot></slot>
    </div>
    <div class="modal-footer">
      <button type="button">Close</button>
    </div>
  </div>
</template>

```

# HTMX

Rinuncia al 99% della logica client-side destinata al rendering (JSON → HTML). Si aspetta di ricevere direttamente frammenti HTML. Definisco attributi con prefisso `hx` .

```html
<button
		hx-post="/getData"
		hx-trigger="click"
		hx-target="#targetDiv"
		hx-swap="outerHTML">
	Carica dati
</button>
```

```html
<button
		hx-delete="/account"
		hx-confirm="Are you sure?">
Cancella Account
</button>
<button
		hx-put="/account"
		hx-confirm="Are you sure?">
	Aggiorna dati
</button>
```

# Alpine

jQuery ma più moderno, un’unica libreria da aggiungere e nessuna build. Gli attributi sono il meccanismo di interpolazione → meno JS da scrivere perché questi attributi hanno come valore un piccolo frammento JS da eseguire quando il frammento viene usato.

```html
<div class="modal" tabindex="-1" id="modal1" x-data="{hidden: true}" x-bind:style="{hidden?'display:none;':''}">
  <div class="modal-header">
    <h5 class="modal-title">{title}</h5>
    <button type="button" class="btn-close"></button>
  </div>
  <div class="modal-body" x-html="(await axios.get('/modalContent.html')).data"></div>
  <div class="modal-footer">
    <button type="button" x-on:click="{hidden = !hidden}">Close</button>
  </div>
</div>
```

# Ecosistemi per i framework a componenti

## La pipeline di Angular

- `ng new app-name` crea un progetto: struttura cartelle, opzioni di TypeScript, test, config, build.
- `ng generate component/service/module` aggiunge all'app strutture
usando un'organizzazione di file pre-impostata.
- `ng serve` avvia il dev server: compila al volo, apre il browser, ricarica dopo ogni salvataggio.
- transpiling: Angular richiede TypeScript. La transpilazione in JavaScript è parte fondamentale del build.
- Bundler: Durante `ng serve` e `ng build` angular usa un bundler integrato (webpack / esbuild) per gestire import, asset, riorganizzazione del codice.
- `ng build --configuration` production produce in dist/ i bundle
ottimizzati:
- ng test esegue i test di modulo, `ng lint` controlla lo stile e i problemi comuni nel codice (usando ESLint).
- L'output di `ng build` si carica su cloud o server.

## La pipeline di React

Usa Vite, scritto dallo stesso inventore di Vue nel 2020.

- `npm create vite@latest nome-app -- --template react` crea il progetto, struttura le cartelle, crea l'entry point main.jsx, il file di configurazione di Vite (vite.config.js), specifica se si usa TypeScript (opzionale: `--template react-ts`)
- I componenti vengono creati a mano semplicemente creando file .jsx e importandoli dove serve
- `npm run dev` avvia il dev server: usa esbuild per servire i moduli “quasi direttamente” dal file system, con hot module replacement molto veloce.
- Transpiling: Vite delega a esbuild/plug-in la trasformazione di JSX (e TS) in JavaScript standard.
- Bundler: `npm run build` usa Rollup per creare bundle ottimizzati (code splitting, minify, hashing dei file)
- `npm run preview` simula in locale l’app come sarà servita in produzione, usando l’output di build
- L’output di `npm run build` (cartella dist/) si carica su hosting o cloud.

## La pipeline di Vue

Devo creare file .vue che verranno compilati e saranno pronti per il deploy (stessa cosa per Svelte).

- `npm create vue@latest` crea il progetto: struttura le cartelle, genera l'entry point main.js/main.ts, configura vite.config.js e chiede se si vogliono TypeScript, un router, uno store (Pinia), e strumenti ulteriori come ESLint, ecc.
• I componenti e le altre strutture (layout, pagine, store) si creano a mano come file .vue: i Single File Components (SFC) contengono `<template>`, `<script>` (spesso con `script setup`) e `<style>`, più eventuali file JS/TS di supporto.
• `npm run dev` avvia il dev server di Vite con hot module replacement rapido. Il compilatore di Vue trasforma i .vue (e l’eventuale TypeScript) in moduli JavaScript standard.
• `npm run build` usa Vite + Rollup per generare bundle ottimizzati nella cartella dist/, che poi si pubblica su hosting statico o piattaforme cloud.

## WebComponents

Si lavora **senza build**, avrò solo gli custom elements che appena creato sarà disponibile per interpolazione e tutto il resto, dopo essere esportato.

si scrivono classi ES6 che estendono `HTMLElement`,

- si usano moduli nativi con `<script type="module">`,
- si serve tutto con un semplice dev server (anche `python -m http.server`).
- Per progetti più grandi si adotta una pipeline “simile ai framework”:
    - CLI generiche (Vite, esbuild, webpack) per dev server e build;
    - opzionale transpiling (TypeScript → JS);
    - bundler per raggruppare moduli e asset;
    - eventuali librerie come Lit o Stencil che aggiungono sintassi di templating, tooling e comandi propri.
- In tutti i casi, l’output finale è JavaScript standard, più HTML e CSS, da pubblicare su hosting statico o piattaforme cloud.

Un **componente** è un frammetno di codice riutilizzabile, con markup, stile, logica (anche I/O) e comunica all’estenro con callbacks e eventi. I componenti sono **interpolati**, replicabile in maniera ricorsiva tramite gli **slots**: spazi che il componente genitore rende disponibile e di cui chiede l’aggiornamento. I **props** sono i dati che arrivano dall’esterno del componente (dal genitore o dalla pagina), sempre in sola lettura.

## File di codice sorgente collegati

> [!example] Esercizi e implementazioni pratiche di Frameworks
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/react.html|0001244051/react.html]] — Esercitazione pratica su componenti React e stato
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/angular.html|0001244051/angular.html]] — Esercitazione pratica su Angular (binding, direttive e controller)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/vue.html|0001244051/vue.html]] — Esercitazione pratica su Vue.js (reattività e template)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/typescript.html|0001244051/typescript.html]] — Esercitazione pratica su TypeScript e tipizzazione
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/tema/frameworks.html|0001244051/tema/frameworks.html]] — Pagina tematica di confronto tra framework frontend