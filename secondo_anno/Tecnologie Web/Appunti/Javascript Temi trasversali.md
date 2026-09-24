[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: December 5, 2025
Created by: Riccardo Marchesini
Last updated time: February 5, 2026 3:27 PM

```jsx
let el = document.getElementById('someId')
el.classList.add('red')
```

Se l’elemento con id `someId` non esiste, viene sollevata un’eccezione e l’esecuzione viene interrotta.

In JS i valori sono tipati ma le variabili no. Posso fare **static checking**: senza eseguire il codice faccio delle analisi statiche sul testo del programma e correggo senza eseguire. Sennò **debugging**. 

---

# Typescript

Linguaggio open-source di Microsoft che ha come scopo rendere più facile l’analisi statica dei tipi di JS. Permette di annotare i valori di ritorno e altre strutture con i tipi a cui appartengono, sia primitivi che complessi. Un sistema automatico di controllo verifica se le varie parti del codice sono compatibili, durante la traduzione da TS a JS per il browser.

```jsx
let el = document.getElementById('someId');
el.classList.add('red');

compile time error: 'el' is possibly 'null'.
```

document.getElementById restituisce un valore di tipo HTMLElement o null, e questo tipo quindi potrebbe essere null.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image.png)

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%201.png)

TS introduce (da Java) varie cose come le interfacce, le classi private, public, static, readonly, super e i decoratori. 

---

# Routing

Assegnazione di uno stato diverso ad ogni stato dell’applicazione web. Necessario con frameworks come Ajax e Node.

## server-side

Più semplice da gestire. Ipotizziamo che il server stia eseguendo navigazione e che la pagina si aspetti un’intera pagina HTML come risposta alle richieste HTTP, piuttosto che componenti. Posso manipolare il metodo HTTP, il protocollo, il path, la query e gli header della richiesta.

**Express** è un’interfaccia di Node per il web. Crea un meccanismo di routing server-side. Node come punto di partenza di qualsiasi richiesta prende il file index.

```jsx
// file index.js
var express = require('express'); // sintassi vecchia, ora 'import'
var app = express();
var routes = require('./routes.js');
app.use('/', routes);
app.listen(8000); # file routes.js
var express = require('express');
```

```jsx
// file router.js
var router = express.Router();
router.get('/', function(req, res){
	res.send('<p>This is the home page</p>');
});
router.get('/about', function(req, res){
	res.send('<p>This is the about page</p>');
});
router.post('/contacts', function(req, res){
	res.send('<p>This is the contacts page</p>');
});
module.exports = router;
```

Solo gli URL generati dai metodi esposti possono essere acceduti.

I più famosi SSG e SSR sono **Next.js** per React e **Nuxt** per Vue. Permettono di fare entrambe le cose. Sfrutto la potenza computazionale del server per creare la pagina HTML corrispondente all’esecuzione ricorsiva di tutti i template e componenti della mia pagina. Lo scopo è per creare una home immediatamente utilizzabile e posso creare dei contenuti che non dipendono dall’heap dell’utente, come F.A.Q; o anche che dipendono da esso, come risultati di ricerca.

SSG: a compile time ho creato delle pagine HTML e le ho già pronte, quando l’utente fa click su un route che ho già, la carico.

SSR: ho l’esecutore JS server-side che genera componenti, HTML, eccetera e le passa al client per la visualizzazione ⇒ computazione divisa tra compile time e runtime ma sempre server-side.

Next fa routing automatico.

```jsx
// main.jsx
import React from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import App from './App';
ReactDOM.createRoot(document.getElementById('root')).render(
  <BrowserRouter>
    <App />
  </BrowserRouter>
);
```

```jsx
// App.jsx
import { Routes, Route, Link } from 'react-router-dom';
import Home from './Home';
import About from './About';
export default function App() {
  return (
    <>
      <nav>
        <Link to="/">Home</Link>
        <Link to="/about">About</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
      </Routes>
    </>
  );
}
```

```jsx
// pages/index.jsx
import Link from 'next/link';
export default function Home() {
  return (
    <>
      <nav>
        <Link href="/">Home</Link>
        <Link href="/about">About</Link>
      </nav>
      <h1>Home page</h1>
    </>
  );
}
```

**_app.jsx** è un file speciale che carica in background tutte le pagine, è eseguito da Next.js prima di tutte le pagine e permette di impostare configurazioni, layout, ecc… .

### SSR

Ogni volta che bisogna visualizzare nuovo contenuto lo script manda i parametri dell'operazione al server, che genera immediatamente un nuovo HTML che viene mandato in risposta al browser.

### SSG

Lo stato della computazione è mantenuto server-side, e in fase di compilazione lo script crea in maniera statica un alto numero di pagine HTML una per ogni un possibile stato del contenuto. Durante la navigazione non c'è nessuna computazione, ma solo la scelta di quale pagina HTML spedire al browser.

## client-side

Problema delle **Single Page Applications** o **SPA** e.g., Google Maps. E’ compito dell’applicazione JS di aggiornare esplicitamente lo stack di history. Ci sono vari metodi:

### Client-side rendering CSR

L’applicazione JS che parte alla partenza della mia SPA crea un meccanismo che gestisce come si relaziona lo stack della mia SPA con lo stack di history, creando delle pagine fittizie.

### Location e history

`window.location` contiene la “pagina” in cui sono al momento. se cambio il DOM ma non cambio pagina, non cambierà mai. History API permette di accedere in lettura/scrittura allo stack di history con metodi `back()`, `forward()` e `go()`.

### Routing fatto a mano

```html
<!doctype html>
<html>
	<body>
		<nav><ul>
			<li><a href="#" onclick="goto('home')">Home</a></li>
			<li><a href="#" onclick="goto('about')">About</a></li>
			<li><a href="#" onclick="goto('contacts')">Contacts</a></li>
		</nav>
		<main id="content"> </main>
			<footer> Altre cose sempre uguali </footer>
	</body>
</html>
```

```jsx
let routes = {
	home: `<h1>Welcome to my home page</
	<p>Some content for the home page</p>`,
	about: `<h1>About this web site</h1>
	<p>It was created by Fabio Vitali © 2025</p>`,
	contacts: `<h1>Contacts</h1>
	<p>Write to fabio.vitali@unibo.it</p>`
}
```

```jsx
const content = document.getElementById('content');
function goto(destination) {
	content.innerHTML = routes[destination];
	let newUri = "/" + destination ;
	window.history.pushState( {path: destination}, "", newUri );
}
```

`pushState()` aggiunge un nuovo elemento allo stack chiamato `newUri` nella posizione `destination`.

### Angular router

Libreria che devo importare e specifico tutti gli URI che voglio gestire. Assume che ogni stato (”pagina”) della mia applicazione sia un componente. Uso la direttiva `routerLink` nei link invece di `href`.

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
export class AppRoutingModule { }
```

```html
<nav>
	<a class="button" routerLink="">Home</a>
	<a class="button" routerLink="about">About</a>
	<a class="button" routerLink="contacts">Contacts</a>
</nav>
```

### React router

Uso la libreria React Router che definisce dei componenti che mi creano delle routes. Creo un componente Route per ciascuna route dentro al componente base dell’applicazione, `App`.

```jsx
// App.js
import { Routes, Route } from 'react-router-dom';
import Home from './Pages/Home';
import About from './Pages/About';
import Contacts from './Pages/Contacts';
const App = () => {
  return (
    <>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/contacts" element={<Contacts />} />
      </Routes>
    </>
  );
};
export default App;
```

`<> ... </>` è un elemento fittizio che posso manipolare. I vari elementi `Route` creano delle diverse pagine, che sono dei frammenti JSX → dei componenti.

### Vue router

Ha un router separato chiamato `vue-router`. Crea un oggetto a cui passo tutte le mie route e il componente definito esplicitamente. Avrò un main, ovvero la `RouterView`, e un `nav` che definisce gli elementi navigabili (cliccabile).

```jsx
import { createMemoryHistory, createRouter } from 'vue-router';
import HomeView from './HomeView.vue';
import AboutView from './AboutView.vue';
import ContactsView from './ContactsView.vue';
const routes = [
  { path: '/', component: HomeView },
  { path: '/about', component: AboutView },
  { path: '/contacts', component: ContactsView },
];
const router = createRouter({
  history: createMemoryHistory(),
  routes,
});
```

```html
<template>
  <nav>
    <RouterLink to="/">Home</RouterLink>
    <RouterLink to="/about">About</RouterLink>
    <RouterLink to="/contacts">Contacts</RouterLink>
  </nav>
  <main>
    <RouterView />
  </main>
</template>;
```

### Routing dinamico

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%202.png)

---

# Binding

Collegamento tra parti diverse dell’app, DOM e componenti, nel caso in cui lo stato evolve nel tempo.

Il binding può essere:

- **monodirezionale** (one-way binding): esiste una locazione primaria del dato, che è unica ed è quella che riceve il nuovo valore, e tante locazioni secondarie, a cui il nuovo valore viene propagato automaticamente.
- **bidirezionale** (two-way binding): tutte le locazioni del dato sono modificabili e qualunque di essa riceve il nuovo dato lo propaga a tutte le altre locazioni.

Altri nomi: stage management in React, Signals in Angular, Reactivity, Observer/observable, watchable… .

## Model-View-Controller e Model-View-ViewModel

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%203.png)

**MVC** divide l'interazione tra:

- il Modello, che rappresenta la natura concettuale del dato;
- La Vista, che è un widget che mostra all'utente il dato;
- Controller, che allinea il modello alla vista e si occupa dell'interazione con l'utente.

**MVVM** divide l'interazione tra:

- il Modello, come sopra;
- La Vista, come sopra;
- Il ViewModel, che collega (binding) elementi della vista alle strutture del modello e lascia che sia il widget a propagare le modifiche al modello.

Esempio: fogli di calcolo dove varie celle dipendono da altre e so di quali controllare lo stato se cambio lo stato di una, leggendo l’**albero delle dipendenze**.

### Data binding fatto a mano (MVC)

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%204.png)

### Data binding fatto a mano (MVVM)

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%205.png)

## Singular - Angular

Ogni binding è composto da **valore**, **oggetto**, **template**.

Disintingue 4 tipi: interpolazioni di HTML, binding di proprietà (classi, id), binding di eventi, binding direzionale (input).

Creo una coppia di funzioni usata per modificare un oggetto che voglio osservare. Basato sul pattern **observer**. Usa `get()` e `set()`.

```jsx
const val = signal(initial); val.set(newVal);
```

Posso eseguire codice prima che questi componenti vengono modificati.

```jsx
import { signal } from '@angular/core';
const count = signal(0); // getter:
count()
console.log('The count is: ' + count());
count.set(3); // setter:
count.set(newVal)
setInterval(() => count.update(c => c + 1), 1000);
```

`signal(N)` crea un `signal`, sia che sia un oggetto con metodi sia una funzione.

- N è il valore di inizializzazione del signal;
- Usato come funzione restituisce il valore attuale del segnale;
- `set()`, con un nuovo valore, e `update()`, con una funzione di aggiornamento, permettono di modificare il valore.

## Hooks - React

Il modello di React è basato sugli **hooks**, meccanismi automatici che associano qualche evento all’aggiornamento dei componenti. Introdotti dalla keyworkd `useXxx()`.

- `useState()`: associo una funzione di aggiornamento a un oggetto attivo
    
    ```jsx
    const [numbers, updateNumbers] = React.useState([]);
    const onClick = () => {
    	updateNumbers([...numbers, Math.random()]);
    }
    ```
    
    `updateNumbers()` si occupa di informare tutti gli oggetti che sono interessati al mio oggetto, che il suo valore è cambiato.
    
- `useContext()`: permette di passare valori su e giù per la catena di componenti senza passaggio esplicito negli attributi dei props. Evita di dover definire le classi o altro per tutti i componenti genitori dell’elemento che voglio usare.
    
    ```jsx
    function Button() {
    	const theme = useContext(ThemeName); //defined elsewhere
    }
    ```
    
- `useEffect()`: collega tra di loro vari oggetti in un modo tale per cui si notificano a vicenda dei propri aggiornamenti.
    
    ```jsx
    function MyButton() {
    	useEffect(() => { // Codice eseguito dopo ogni render });
    return <button />;
    }
    ```
    
    ```jsx
    function NumberList() {
      const [numbers, updateNumbers] = React.useState([]);
      const [counter, updateCounter] = React.useState(0);
      React.useEffect(() => {
        if (numbers) updateNumbers([...numbers, counter]);
      }, **[counter]**);
      const incrementCounter = () => {
        updateCounter(counter + 1);
      };
    }
    ```
    
    Serve che l’effetto sia nello scope sia dell’elemento modificato che del modificante, per questo a volte devo creare dei componenti di markup fittizzi solo per questo.
    

## Vue

Vue gestisce **data binding out of the box**. Soltanto creando l’oggetto in questione lo rendo dinamicamente aggiornabile. Ogni valore presentato dentro allo script viene costantemente rivalutato e riaggiornato ogni volta che il DOM associato viene modificato. 

```jsx
<script setup>
  const count = ref(0);
  function increment() {
    count.value++;
  }
</script>
<template>
  <span class="counter">{{ count }}</span>
</template>
```

Questo succede quando lo stato e la view dello stato sono in rapporto 1:1. Nel caso contrario, devo definire l’oggetto come `reactive`, che permette ad un oggetto di associarsi a più componenti diversi.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20Temi%20trasversali/image%206.png)

## Mutation observer - browser

Esegue un’azione ogni volta che un elemento specificato del DOM viene cambiato per qualunque motivo: input, cambia l’innerHTML, … . Non è un meccanismo di **gestione dello stato** ma di **binding**. Efficiente e velocissimo più di Angular e React. Molto utile nel caso in cui io non abbia un controllo centralizzato di tutti i cambiamenti del DOM, ma voglia comunque fare qualcosa ogni volta che un componente diverso cambia qualcosa.

```jsx
let observer = new MutationObserver(mutations => {
  for (let mutation of mutations) {
    for (let node of mutation.addedNodes) {
      if (node.matches('.special')) {
        node.classList.add('animate');
      }
    }
  }
});
let main = document.querySelector('main');
observer.observe(main, { childList: true, subtree: true });
```