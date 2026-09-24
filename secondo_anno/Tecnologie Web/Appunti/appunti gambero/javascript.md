[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# Sintassi base

5/11/2025

# Esecuzione di Script JS

## Client-side: eventi

Passaggio di informazioni ed elaborazioni tramite form.

**Event-oriented**: il browser rimane in attesa di input dall’utente → evento a cui posso associare uno script. (es. `onClick=script()`);

Inserendo una chiamata a funzione Javascript nel valore dell’attributo si crea una **chiamta callback**.

## Server-side: routing

Faccio delle **richeste** ai servizi server-side **sulla base di URI**.

Express.js fornisce un meccanismo per associare una funzione callback ad ogni tipo di URI. Aprendo una connessione vero la risorsa che fa riferimento ad un determinato URI, lo script centrale esegue la funzione corrispondente.

## Esecuzione di script sul browser

**Linguaggio bloccante** → se il browser esegue uno script, non fa nient’altro → single thread.

Lo script deve essere breve e rapido e deve partire esattamente dopo l’evento. Finito lo script, il browser torna in **IDLE** e torna ad essere interattivo.

- **Sincrona**: appena lo script viene letto in un tag `<script>`  o in un `file.js` . Soluzione adata per inizializzare oggetti e variabili da usare anche in un secondo momento.
- **Asincrona**: il codice viene associato ad un evento sul documento.
- **Asincrona**: associo il codice ad un completamento di un’operazione di rete.
    - Operazioni Ajax vengono gestite tramite funzioni callback che vengono eseguite appena la richiesta HTTP asincrona  è completata e i dati sono stati ricevuti.
- **Asincrona:** associo il codice ad un tempo di attesa (timeout) dopo il quale lo script viene eseguito in autonomia.

## Comunicazione di informazioni all’utente: DOM

HTML visualizza l’output di script js in 4 diversi modi:

`document.write(string)` : scrivo direttamente nella finestra del browser

`console.log(string)` : scrivo sulla console del browser

`alert(string)` : scrivo sulla finestra modale di altert. Si blocca finché l’utente non agisce 

`document.getElementById(id).innerHTML = string`: modifico la presentazione del DOM del documento visualizzato, con inner html la pagina html che avevo inizialmente non esiste più.

In seguito alla modifica della piagina tramite lo script, quello che il browser fa visualizzare si chiama **DOM**.

`domLoadEvent()` → evento generato dal browser quando il DOM è interamente caricato.

---

# Tipi di dato

JavaScript permette grande flessibilità per quanto riguarda tipi di dati.

**Built-in**:

- booleani
- numeri (interi e floating-point)
- stringhe
- object: tipo di dato strutturato (di cui fanno parte anche gli array)

**Particolari:**

- undefined
- null

## Variabili

I dati in JavaScript hanno un tipo, ma le variabili no

```jsx
var pippo;
pippo = ‘ciao’;
pippo = 15
pippo = [1, 2, 5]
```

Il tipo è associato al valore non alla variabile.

### Definizione di variabili

- `var pippo = 'ciao'` definisce una variabile nello scope della funzione o del file in cui si trova
- `let pippo = 'ciao'` definisce una variabile nello scope del blocco parentetico o della riga in cui si trova.
- `const pippo = 'ciao'` definisce una variabile il cui valore non potrà più essere modificato.

## Operatori

In JavaScript abbiamo degli operatori che coinvolgono più agenti di tipi **numerici**, **stringhe**, **booleani**.

### Operatori numerici

L’operatore nativo da notare rispetto agli altri linguaggi di programmazione è `**` ovvero l’**esponente**. 

```jsx
let exp = n**m
```

### Operatori per stringhe

Le stringhe effettuano operazioni di concatenazione tramite l’operatore `+` che condivide con i numerici.

```jsx
let str1 = "HEL" + "LO";
console.log(str1) --> "HELLO"

let str2 = 5 + "7"

console.log(str2) --> 57
```

Attezione per esercizi: viene effettuato un casting esplicito se vengono *sommate* una stringa e un qualsiasi altro valore.

### Operatori per booleani

Gli operatori booleani comprendono i classici operatori della logica di bool.

Rimane presente il problema del casting implicito delle stringhe, e dunque ci sono due distinzioni negli operatori di **uguaglianza** e **disuguaglianza**.

| **Uguaglianza con casting** | `==` | `5 == ‘5’ → true` |
| --- | --- | --- |
| **Disuguaglianza con casting** | `!=`  | `5 != '5' -> false` |
| **Uguaglianza senza casting** | `===` | `5 === '5' -> false` |
| **Disuguaglianza senza casting** | `!==`  | `5 !== '5' -> true` |

## Strutture di controllo

### Condizionali

- `if-then else if else`
- Operatore ternario: `b==5 ? 'pippo' : 'paperino'`
- `switch case default`

### Cicli

- `while`
- `do while`
- `for`
- `for in` (foreach)

### Gestione delle eccezioni

- `try-catch`

---

# Object

JavaScript ha un unico tipo di dato strutturato chiamato **object** e sono strutturati in coppie nome-valore, i quali a loro volta possono essere essi stessi degli object.

```jsx
let persona = {
nome: 'Giuseppe',
cognome: 'Rossi',
altezza: 180,
nascita: new Date(1995, 3, 12)
}

```

### Accesso alle proprietà di un Object

Ci sono due sinastti per accedere alle proprietà di un object

- **Dot syntax**: `alert(persona.nome + ' ' + persona.cognome);`
- **Square bracket syntax**: `alert(persona['nome'] + ' ' + persona['cognome']);`
    - Il nome della proprietà è una stringa qualunque

Per oggetti annidati basta moltiplicare i punti o aggiungere più campi di parentesi quadre.

## Array

Array è un object le cui chiavi sono numeri interi assegnati automaticamente. per distinguerlo da un oggetto normale, l’assegnazione diretta viene effettuata tramite parentesi quadre.

```jsx
let nomi = ['Davide', 'Beatrice']
```

N.B. non è ammessa la dot syntax.

### Proprietà di array

- `length`
- `indexOf(item)` : posizione di *item* all’interno del suo array
- `pop()` toglie un valore in fondo e lo restituisce
- `push(item)` aggiunge *item* in fondo all’array
- `shift()` toglie un valore in cima all’array e lo restituisce
- `unshift(item)` aggiunge *item* in cima all’array e restituisce la sua nuova lunghezza
- `slice(start, end)` restituisce un array da start a end (escluso)
- `splice(pos, rimuovi, inserisci)` inserisce e rimuove elementi
- `join(sep)` crea una string usando sep come separatore

# Oggetti predefiniti in JS

**Singleton**

- Math
- JSON

**Multipli**

- Object
- Array
- String
- Date
- Number
- RegExp

---

## JS: String

String contiene metodo disponibili per tutti i valori di tipo stringa

```jsx
let str = 'Precipitevolissimevlmente';
```

- `length` lunghezza della stringa
- `indexOf(sub)` la posizione della sottostringa suba ll’interno della stringa
- `substring(start, end)` restituisce la stringa da start a end (esclusi)
- `substr(start, length)` restituisce la sottostringa a partire da start di lunghezza length
- `split(sep)` separa una stringa in array di stringhe utilizzando sep come separatore.

## JS: JSON

JSON è una singoletto in JavaScript che supporta due soli metodi.

**Valori supportati:**

- String
- number
- boolean
- array
- object

**Metodi supportati:**

- `JSON.stringify(obj)` prende un oggetto JavaScript e lo pone come stringa in formato JSON.
- `JSON.parse(str)` prende una stringa in formato JSON e la pone come oggetto JavaScript.

## JS: Date

Oggetto che esprime un giorno e un orario rappresntandolo come il numero di ms trascorsi dalla mezzanotte del 1 gen 1970 e la data in questione. 

Poiché si tratta di un numero si possono effettuare operazioni aritmetiche e confronti numerici.

- **Costruttore:** `Date()` → `let capodanno = new Date(2026, 0, 1)`
    - I mesi si contano a partire dallo 0
- **`d.getDay()`** il giorno della settimana della data
    - 0 → Domenica; 6 → Sabato
- **`d.toDateString()`** converte la data in una tringa leggibilie
    - `let a = d.toLocalDateString()` → “01/01/2026”
    - `let a = d.toLocalDateString()` → “Thu Jan 01 2025”
- **Operazioni**
    - `let msInADay` = 100*60*6*24
    - `let msSinceCapodanno` = d - Capodanno
    - `daysSinceCapodanno` = Math.round(msSinceCapodanno/msInADay)
    - `let in2025` = d > Capodanno

## Math

Singoletto he reaccoglie funzioni e costanti matematiche utili.

## RegExp

Oggetti speciali che contengono classi di espressioni utilizzate per fare match su stringhe.

```jsx
let str = ‘Precipitevolissimevolmente’

let re = /pi(.)/;

let x = str.match(re)

let y = re.exec(str)
```

Sia x, sia y sono array con due match: `[’pit’ e ‘t’]`

### Namespaces

Namespace pollution: non posso utilizzare certe keyword per salvarle come variabili es: if, for ecc.

## CallBack

Javascript permette di asspciare callback di eventi addo oggetti (dichiarazione locale o globale)

---

# Advanced JS

## JS: `null undefined NaN`

Sono tutti keyword diverse, ma concettualmente affini per anomalie del codice.

- `undefined` è valore predefinito di
    - Variabili dichiarate, ma non inizializzate
    - Parametri non passati
    - Prorprietà mancanti
    - Risultato di una funzione priva di return
- `null`: assegnazione intenzionale di un valore assente.
    - Nei JSON gli oggetti undefined vengono eliminati, quelli null vengono mantenuti.
- `NaN` (not a number) è un numero ottenuto dopo l’insuccesso di un casting o di un’operazione aritmetica.

## Falsy e Truthy

Metatipi che riconoscono se qualcosa ha senso o non ha senso. Ogni valore ammette una valutazione booleana, senza casting.

- **Falsy** tutti valori che se castati a boolean darebbero false:
    - false
    - 0
    - null
    - undefined
    - “”
    - NaN
- **Truthy**: tutti gli altri tipi di valore, quindi avrebbero un senso
    - any non-empty string
    - {}
    - []
    - “0”, “undefined”, “null” → tutte stringhe che rientrano nella prima categoria

Tutti gli operatori e costrutti che prendono valori booleani, accettano valori Falsy e Truthy.

```jsx
// METODO DI CONTROLLO CLASSICO
if (value != null && value.length > 0) {
// do something
}

// METODO FALSY E TRUTHY
if (value) {
//do something
}
```

Se arrivano valori in input che non sono validi. Supponiamo che `param` sia un numero

```jsx
// METODO CLASSICO
if (param == null || param == 0) 
misura = 12px;
else
misura = param + 'px'

// METODO FALSY E TRUTHY
let misura = (param ? param : '12') + 'px';

// METODO FOLLE PAZZO
let misura = (param || '12') + 'px';
```

`||` e `&&` non fanno casting, ma valutatno il valore in maniera booleana. `param` e `'12'` rimangono del tipo originario,  non diventano booleano.

N.B. la valutazione di **and** e **or** parte dal primo operando, se questo è vero nel caso di and, si valuta anche il secondo, se è falso nel caso di or si valuta anche il secondo. 

Nella pratica è utilizzato per **verificare la presenza e istanziazione di una variabiile** o la **disponibilità di una libreria** o un servzio.

```jsx
if (navigator.gpu) {
//eseguo codice utilzzando solo la gpu
}
```

```jsx
//VERIFICA DI PARAMETRO OPZIONALE
fucntion connect(host, protocolo, method) {
if (host === undefined) host = "localhost";
if (protocol === undefined) protocol = "http";
if (method === undefined) method = "GET";
let uri = protocol + "://" + host + "/";
await fetch(uri, { method : method);
...
}

async function connect(host, protocol, method) {
let uri = (protocol || "http") + "://" + (host || "localhost");
await fetch(uri, { method : (method : "GET")}
...
}

```

---

# Funzioni

Le funzioni in javascript sono descritte come oggetti di prima classe.

Le lambda functions si invocano tramite l’operatore `()`.

- Possono essere assegnati a variabili
- Possono essere passate come parametri di funzione
- Possono essere elementi di object
- Possono essere elementi di un array

Possiedono l’operatore `()` proprio che serve per un invocazione senza la dichiarazione della firma della funzione (metodo).

```c
//ASSEGNAZIONE AD UNA VARIABILE
let potenza = function(a, b) {
return Math.pow(a,b)
}
let c = potenza(5,3)

// ASSEGNAZIONE DI UNA FUNZIONE COME
// METODO DI UN OGGETTP
var e = {p:3, q:5, r:7}
e.sum = function() {
return this.p + this.q + this.r
}

//Il NOME SEMPLICE è una variabile
//con le PARENTESI è l'invocazione
if (e.sum)
let c = e.sum();

```

### Function expression

Si può assegnare ad una variabile

```jsx
let potenza = function(a,b) {
return a**b;
} 
let c = potenza(5,3)
```

### Function statement

```jsx
function potenza(a,b) {
return a**b;
} 
let c = potenza(5,3)
```

Appartiene allo spazione dei nomi globali.

### Funzione come oggetto di ritorno

```jsx
let expGenerator = function (e){
return function(b) {
return b**e;
}
}

//creo delle funzioni in serie chiamando il generatore
let cubo = expGenerator(3);
let quad = expGenerator(2);

// cubo e quad sono a tutti gli effetti delle funzioni
let x = cubo(2);
let y = quadrato(5)
```

### Factory

Produttore di oggetti attivi in situazioni in cui si hanno un’ampia varietà di impostazioni iniziali oppure quando l’istanza di oggetto da creare dipende dal contesto in cui ci troviamo.

### Funzione anonima

Esiste solo all’interno del blocco del codice su cui viene dichiarata. Oggetto che viene eseguito e smette di esistere per i blocchi di codice che non lo riguardano.

```jsx
let msg = document.getElementById('msg') ;
msg.innerHTML = '<p>via!</p>' ;
window.setTimeout(function() {
msg.innerHTML += '<p>1 secondo è passato</p>' ;
}, 1000) ;
window.setTimeout(function() {
msg.innerHTML += '<p>2 secondi sono passati</p>' ;
}, 2000) ;
window.setTimeout(function() {
msg.innerHTML += '<p>3 secondi sono passati</p>' ;
}, 3000) ;
```

N.B. la funzione `setTimeOut(f,n)` esegue la funzione **f** dopo **n** secondi dalla sua invocazione.

### Funzioni anonime e bind

La funzione `.bind(obj, args)` permette di associare parametri a funzioni anonime o chiamate indirettamente.

- **`obj` Rappresenta l’oggetto** a cui verrà associata la funzione (cosa trovo nella variabile predefinita this)
- **`args`** sono gli argoment che voglio passare alla funzione.

```jsx
let msg = document.getElementById('msg');
msg.innerHTML = '<p> Via!</p>

for (i = 1; i < 3; i++) {
window.setTimeout( function() {
msg.innerHTML = '<p>' + i +' secondi passati</p>';
}.bind(msg, i),
i*1000
);
}
```

Nel caso studiato a lezione,  la funzione anonima viene chiamata dentro `window.setTimeout()` nel quale tutti le variabili locali come `i` vengono eliminate. La funzione `bind(msg, i)` raccoglie gli elementi che servono alla funzione per essere passati come parametro, ma che se passate come di norma, non sarebbe possibile mantenerle.

## Funzioni di confronto su array

Gli array JS hanno diversi metodi che accettano una funzione come parametro. Permetto di fare specifiche operazioni sugli elementi dell’array in maniera veloce e sistematica

```jsx
let salespeople = [
{ name: 'Alice', cognome: 'Bruni' , sales: 78500 },
{ name: 'Bruno', cognome: 'Verdi' , sales: 135000 },
{ name: 'Carla', cognome: 'Rossi' , sales: 251200 },
{ name: 'Dario', cognome: 'Bianchi', sales: 7500 }
]

let byCognome = function(i,j) {
return i.cognome > j.cognome ? 1 : -1
}
let largerthan100 = function(i) {return i.sales >= 10000}
let best = function(i) {i.best = true}

let sorted salespeople.sort(byCognome)
salespople.filter(largerthan100).forEach(best)
```

- `array.sort(f)` : restituisce un array ordinato sulla base della funzione **f** che deve avere due parametri e restituire
    - 1 → tengo lo stesso ordine
    - -1 → inverto l’ordine
- `array.filter(f)` : restituisce un secondo array che contiene solo gli elmenti che soddisfano la funzione **f→boolean**
- `array.some(f)` : restituisce **true** se almeno un elemento soddisfano **f→boolean**
- `array.every(f)` : restituisce **true** se tutti gli elementi soddisfano **f→boolean**
- `array.find(f)` : restituisce il primo elemento che soddisfa **f→boolean**
- `array.forEach(f)` : esegue su tutto l’array la funzione **f** permettendo di modificarlo direttametne senza fare copie.
- `array.map(f)` : crea un nuovo array in cui tutti gli elementi sono quelli di quello originario a cui è stata applicata **f**.
- `array.reduce(f)` : Esegue su ogni elemento dell’array la funzione **f** passando il risultato dell’esecuzione precendente. Ottimo per fare totali.

### Arrow functions

Definisce uno **zucchero sintattico** per semplificare la scrittura delle **funzioni anonime di callback** e **funzioni filtro** per array.

**Callback:**

```jsx
//SINTASSI TRADIZIONALE
let square = function(x) {
return x * x;
}
let c = square(5);

//SINTASSI FRECCIA
let square = (x) => {
return x * x;
}
let c = square(5);

//SINTASSI FRECCIA A SINGOLA LINEA
let square = (x) => x * x;
let c = square(5);

//FRECCIA IIFE
let c = ( x => x * x )(5);
```

**Filtro Array:**

```jsx
let arr = [1, 2, 3];
let squares = arr.map(function (x) {return x*x)})
let squares = arr.map(x => x*x)
```

**Eventi:**

```jsx
let showHelp = document.querySelect("#showHelp");
let helpDiv = document.queySelect("#helpDiv");
// inverto la visibilità del blocco help
showHelp.onclick = () => helpDiv.classList.toggle('d-none');
```

---

# JS: Object-orientation

JavaScript non prevede classi e sottoclassi per descrivere gli oggetti, ma utilizza la concezione di **prototipo**.

Poiché le funzioni sono oggetti di primo livello, ogni oggetto può contenere al suo intenro delle funzioni, senza ricorrere alla classe.

È possbile istanziare oggetti dichiarandone il contenuto direttamente o chiamandone il **costruttore**.

## JS: Classi

Le classi NON sono entità di primo livello ed al loro posto vengono utilizzati oggetti che provengo dallo stesso costruttore.

```jsx
function Persona(nome, altezza, nascita) {
this.nome = nome
this.altezza = altezza
this.nascita = nascita
this.saluto = () => (return 'ciao')
}

let mario = new Persona("Mario", 185, new Date(2005, 2, 21);

//se un parametro fosse non dichiarato -> undefined
```

**This** è una keyword che si riferisce sempre ad un oggetto.

- All’interno di una classe `this` si riferisce sempre all’istanza
- All’interno di una **callback** di un evento, `this` si riferisce sempre all’oggetto che ha ricevuto l’evento.
    
    ```jsx
    myButton.onClick = function (e) {
    this.innerHTML = "clicked";
    }
    ```
    
- `bind()` esplicto → `this` è l’oggetto a cui ho fatto la `bind()`
    
    ```jsx
    function f() { return this.a};
    
    let g = f.bind( { a: "ciao"} )
    ```
    
- Altrimenti globalmente →`this = window`

# Prototipo

Il prototipo è un’istanza primaria, astratta, sempre accessibile e modificabile, di cui le singole istanea clonano (e se serve modificano) sia membri che metodi.

Il design delle interfacce è contemporaneo e indipendente dalla creazione degli algoritmi e può essere modificato in qualunque momento anche a run-time.

Il prototipo è un oggetto che è condiviso da tutte le istanze create tramite un costruttore.

Si usa per creare o riusare librerie di oggetti e metodi

- Estensione di oggeti built-in
- Estendere proprietà di ogetti precedentemente creati

Ogni oggetto JS ha una proprietà `__proto__` a cui si può aggiungere un membro e associare una funzione.

La **modifica del prototipo** è retroattiva, ovvero cambia sia le nuove istanze che quelle passate.

```jsx
function Persona (nome, altezza, nascita) {
this.nome = nome
this.altezza = altezza
this.nascita = nascita
}

let mario = new Persona("mario", 185, new Date(1,1,2008)

Persona.prototype.welcome = () => {
alter("Benvenuto, " + this.name);
}

mario.welcome();
```

## Utilizzo di prototype

Supponsiamo di fare sempre le stesse operazioni, purché semplici su di un oggetto di tipo primario come una stringa.

```jsx
// OPERAZIONE SOLITA
let a = prompt("Enter file name", "");
let b = ".html";
let c = ".pdf";

if (a.substr(-1*b.length) == b) {
// gestisci file HTML
}
if (a.substr(-1*c.length) == c) {
// gestisci file PDF
}

// DEFINISCO FUNZIONI GLOBALI
function endsWith(string, value) {
return string.substr(-1*value.length) == value)
}

let a = prompt("Enter file name", "");
if (endsWith(a, '.html') {
//gestisci file HTML
}

if(endsWith(a, '.pdf') {
//gestisci file PDF
}

// PROTOTYPE
String.prototype.endsWith = function (value) {
return string.substr(-1*value.length) == value)
}

let a = prompt("Enter file name", "");
if (a.endsWith('.html') {
//gestisci file HTML
}

if(a.endsWith('.pdf') {
//gestisci file PDF
}
```

---

# Scope delle variabili, Closure, IIFE

## JS: variabili

- **Variabil globali**: ogni variabile definita al di fuori dello scope delle funzioni è globale
    - Per tradizione su browser(client-side) le varibili globali sono considerate attributi dell’oggetto window.
    - Server-side sono attributi dell’oggetto module.exports.
- **Variabili di modulo**: ogni variabile definita esternamente alle funzioni, ma in un file etichetta come modulo è globale alle funzioni del modulo, ma è locale solo al modulo.
    - Problema di scoping: conflitti di nomi delle variabili.
- **Variabili di funzioni o locali**: Ogni variabile definita con `var` internamente ad una funzione è locale alla funzione.
    - Lo scope locale sovrascrive quello globale.
- **Variabili di blocco**: Ogni variabile definita con `let` o `const` internamente ad un blocco è locale al blocco ed è definita da quel momento in poi
    - Lo scope di blocco sostituisce quello globale e quello locale se presenti.

## Scope di closure

Una classe non permette la protezione di metodi privati e quindi l’accesso agli attributi di una classe sono tutti manipolabili esternamente, come alla riga `c.state = 7` , nonostante si voglia manipolare lo stato con increment e decrement.

Lo scope della funzione definitente, rimane a disposizione dello scope della funzione definita all’interno.

```jsx
Counter = function() {
this.state = 0; // variabile che vorrei fosse privata
this.incrementa = function() {
return ++this.state
};
this.decrementa = function() {
return --this.state
};
}
var c = new Counter() ;
c.incrementa() ;
var m = c.incrementa() ;
c.state = 7 ;
var n = c.incrementa() ;
```

Quindi nel caso visto a lezione la variabile `state` continua ad esistere anche dopo la fine dell’esecuzione della funzione `Counter()`.

```jsx
Counter = () => {
var state = 0; //privata
return {
incrementa: () => { return ++state},
decrementa: () => { return --state}
}
}

var c = new Counter();
c.incrementa();
var m = c.incrementa;
c.state = 07 //lecita, ma inutile
var n = c.incrementa
```

## IIFE (Immediately Invoked Function Expression)

Funziona anonima creata ed immediatamente invocata.

Serve sostanzialemente per fare **singleton** (oggetti non ripetibili) dotati di closure.

Costruisco, eseguo e distruggo.

```jsx
var people = (() => {
var persone = [];
return {
add: (p) => { persone.push(p)},
lista: () => {return persone.join(', ')}
}
}) **()**
```

---

# Altri aspetti di JS

## Classi: Zucchero sintattico per sintassi similare ai linguaggi OOP

```jsx
// Sintassi tradizione
let Shape = function(id, x, y) {
this.id = id
this.x = x
this.y = y
}

Shape.prototype.move = (x, y) => 
{
this.x = x
this.y = y
}

// Sintassi a classi
class Shape {
constructor (id, x, y) {
this.id = id
this.x = x
this.y = y
}
move (x, y) {
this.x = x
this.y = y
}
}
```

## Template literal

È una terza sintassi per definire **stringhe multi-linea** con **interpolazione di variabili**.

```jsx
let firstname = 'Jane';
let x = `Hello $(firstname)!
How are you today?`;
```

## Optional Chaining

Un array che contiene diversi oggetti, con ogniuno diversi attributi e come ben sappiamo, se un o di questi attributi non è stato settato, questo viene automaticamente settato come `undefined` , valore non analizzabile in fase di iterazione o confronto.

```jsx
// RICERCA CON POSSIBILI ERRORI
for (let i in persone) {
console.log( persone[i].indirizzo.via.numero);
}

// Se uno degli attributi non è settato ottengo
Uncaught TypeError: Cannot read property 'via' of undefined

// RICERCA CON OPTIONAL CHAINING
for (let i in persone) {
console.log( persone[i]?.indirizzo?.via?.numero);
}

```

Se uno degli elementi della chain è `undefined`, la sequenza restituisce `undefined` , altrimenti se la sequenza intera lo resitituisce allora runtime error.

## Operatore spread

`...` permette di spalmare i singoli elemetni di un elementp strutturato dove ci si aspetterebbe di trovare i singoli elementi uno ad uno (collezione, oggetto).

- Concatenazione array
    
    ```jsx
    let a1 = [1, 2, 3]
    let a2 = [4, 5, 6]
    let a3 = [...a1, ...a2]
    ```
    
- Unire o clonare array
    
    ```jsx
    let fv = { nome: "Fabio", cognome: "Vitali"};
    let fv2 = { ...fv, prefessione="Docente"};
    let clonedFv = {...fv}
    ```
    
- Spalmare un iterabile tra gli argomenti di una funzione

let fvAsArr = ["Fabio", "Vitali"];
let fullname = (name, surname) => `$(name) $(surname)`;
let myFullName = fullName(...fvAsArr);


# Manipolazione e Navigazione del DOM

# Oggetti predefiniti del Browser

![image.png](attachment:9244dc2a-dcd8-4bcb-896c-24bdabd77ecf:image.png)

## Oggetti principali

- **Window** oggetto top-level con proprietà e i metodi della finestra principale
    - Le finestre non possono parlarsi per questioni di sicurezza, isolazione completa
    - **Posizione** `moveBy(x, y), moveTo(x, y)`
    - **Dimensioni:** `resizeBy(x, y), resizeTo(x, y)`
    - **Altre finestre:** `open("URLname", "WindowName", ["options"])`
- **Navigator** utile per sapere se il device supporta certe features (quali periferiche posso utilizzare). Contente le proprietà del client come nome, numero di versione, plug-in installati, supporto per i cookie.
- **Location** l’URL del documento corrente. Modificando questa proprietà il client accede a un nuovo URL
    - `window.location = "http://www.cs.unibo.it/"`
    - `window.location.href = "http://www.cs.unibo.it/"`
- **History** l’array degli URL acceduti durante la navigazione. Con questo oggetto è possibile
    - Proprietà: length, current, next
    - Metodi: `back(), forward(), go(int)`
- **DOM Document (document):** è un'interfaccia di programmazione che rappresenta un documento HTML o XML come un albero di oggetti. Il browser una volta parsato l’HTML lo trasforma in DOM, quindi non esiste più HTML, ma si ha solo il DOM.
    
    Inoltre **document** rappresenta l’oggetto DOMDocument del DOM del documento visualizzato.
    
    - `document.title` titolo del documento
    - `docuent.forms[0]` primo form
    - `docuent.forms[0].checkbox[0]` prima checbox del primo form
    - `docuent.forms[0].check1` l’oggetto con nome *check1* nel primo form
    - `document.myform` l’oggetto *myForm*
    - `document.images[0]` la prima immagine

```jsx
function verify() {
if (document.forms[0].elements[0].value == '') {
altert("Il nome è obbligatorio!")
document.forms[0].elements[0].focus();
return true;
}
}

<form action="" onSubmit="verify()">

<p> Name: <imput type="text" name="userName"> </p>
```

---

## Parsing di HTML5

L’importante è arrivare ad una struttura dati in memoria unica su cui costruire applicazioni. 

Per questo motivo viene costruita di una struttura dati chiamata DOM a cui sia possibile arrivare a partire da una stringa HTML e da cui si può, in seguito, generare nuovamente un altra stringa HTML. La complessità di questo processo sta nell’impostazione del documento HTML.

L’algoritmo di parsing del DOM è uniformato per permettere un parsing anche alle pagine HTML scritte male, questo lascia maggiore libertà e maggiore margine di errore agli sviluppatori.

# Document Object Model

È un’**interfaccia di programmazione** per documenti sia HTML sia XML.

Definisce la struttura logica dei documenti ed il modo in cui si accede e si manipola un documento.

Utilizzando DOM i programmatori possono costruire documenti, navigare attraverso la loro struttura e aggiungere, modificare o cancellare elementi.

Ogni componente di un documento HTML o XML può essere letto, modificato o aggiunto utilizzando il DOM.

![image.png](attachment:cac3fc26-23f7-45b8-85f4-633a8a2ff6ad:image.png)

## Oggetti del DOM

Il core del DOM definisce alcune **classi fondamentali per i documenti** HTML e XML e ne specifica proprietà e metodi.

- **DOMNode**: classe principale che è superclasse delle maggiorparte delle altre classi
- **DOMDocument:** fornisce metodi per il documento di cui si sta parlando.
- **DOMElement**: ogni singolo elemento del documento
- **DOMAttr**: ogni singolo attributo del documento
- **DOMText:** ogni singolo nodo di testo del documento
- DOMComment, DOMProcessingInstruction, DOMCDATASection, DOMDocumentType ecc.

## DOMNode

Specifica i metodi per accedere a tutti gli elementi di un nodo di un documento, incluso il nodo radice, il nodo documento, i nodi elemento, i nodi attributo, i nodi testo, eccc.

**Membri**:

- nodeName →uppercase string
- nodeType → number
- children →array
- childNodes → array
- parentNode → elementNode
- attributes → array

**Metodi**

- `insertBefore()`
- `replaceChild()`
- `appendChild()`
- `hasChildNodes()`
- `hasAttributes()`

### Dom Document

Specifica i metodi per accedere al documento principale, tutto compreso. È equivalente alla radice dell’albero (non elemento radice)

**Membri**:

- docType
- documentElement

**Metodi:**

- `createElement()`
- `createAttribute()`
- `createTextNode()`
- `getElementsByName()`
- `getElementsByTagName()`
- `getElementByID()`

---

# JS e DOM

JS implementa i metodi standard per accedere al DOM del documento.

```jsx
var c = document.getElementById(‘c35');
c.setAttribute(‘class',‘prova1');
c.removeAttribute(‘align') ;
var newP = document.createElement('p');
var text = document.createTextNode('Ciao Mamma.');
newP.appendChild(text);
c.appendChild(newP);
```

## innerHTML e outerHTML

Il DOM per HTML permette di leggere/scrivere interni elementi, trattandoli come stringhe

- **innerHTML** legge/scrive il contenuto di un sottoalbero (escluso il tag dell’elemento radice). Ovvero il contenuto interno del nodo selezionato.
- **outerHTML** legge/scrive il contenuto di un elemento (incluso il tag di un elemento radice).

Creo una parte di HTML nel nodo dell’albero che sto modificando.

```jsx
<div id="para1">
<p>Paragrafo!</p>
</div> 
// ACCESSO AI VALORI ATTUALI
let a = document.getElementById("para1")
let b = a.innerHTML;
let c = a.outerHTML;

a = "<p>Paragrafo!</p>"
b= "<div id=\"para1\">" +
"<p>Paragrafo!</p>" +
 "</div>";
 
// MODIFICA DEI VALORI ATTUALI
a.innerHTML = "<p>Paragrafo modificato</p>"
```

## Iterare sul DOM

DOM non ha metodo per navigare sull’albero del documento liberamente.

Il modo ufficiale è esplorare l’albero attraverso, l’iterazione sulla proprietà `children.`

```jsx
function getCell(tId, row, cell) {
    let items = document.body.children;
    let i = 0;

    // Cerca l'elemento con l'ID specificato
    while (i < items.length && items[i].id !== tId) {
        i++;
    }
    // Se l'elemento non esiste, esci per evitare errori
    if (!items[i]) return null;

    let j = 0;
    let parentElement = items[i];

    // Cerca il TBODY all'interno dei figli dell'elemento trovato
    while (j < parentElement.children.length && parentElement.children[j].nodeName !== 'TBODY') {
        j++;
    }

    // Se trova il TBODY, restituisce la cella specifica
    if (parentElement.children[j]) {
        let rows = parentElement.children[j].children;
        if (rows[row] && rows[row].children[cell]) {
            return rows[row].children[cell];
        }
    }

    return null;
}
```

### Selettori base HTML in DOM

I metodi base in DOM per accedere ai nodi di un documento sono

- `document.getElementByID`
- `document.getElementsByName`
- `document.getElementsByTagName` : tutti gli elementi con un nome specificato
    - `let c = document.getElementsByClassName("input")`

N.B le funzioni che restituiscono più di un elemento, restituiscono un NodeList, non un array, questo causa incongruenze che vengono risolte dalla classe Array con `Array.from(...)`

```jsx
let d = Array.from(document.getElementsByName("pippo");
```

Utilizzo i selttori css per modificare le applicazione AJAX.

### QuerySelector: Selettori avanzati

Selettori avanzati implementiati in DOM HTML che sfruttano la potenza dei selettori CSS per selezionare uno o più elementi in modo più leggibile.

- `querySelector()` → singolo elemento
- `querySelectorAll()` → gruppo di elementi

posso inserire qualsiasi sequenza di selettori CSS che sia lunga o meno.

```jsx
let a = document.querySelector("#para1");
let b = document.querySelector("[name='NameField']");
let c = document.querySelector("input");
let e = document.querySelector(".info");

// Array

let d = Array.from(document.querySelectorAll("input"))
```

Con una classe potrei avere più elementi, con `querySelectorAll()` li restituisco tutti, con `querySelector()` restituisco il primo. Valito anche per tutti gli altri selettori (a parte id ovviamente).

---

# XPath

Opera sula struttura logica del documento utilizzando una sintassi testuale (non XML) per identificare valori o riferimenti nel documento.

## Assi in XPath

Identidicano la direzione rispetto alla struttura del documento in cui si cerca l’oggetto da restituire rispetto ad un **nodo contesto**.

- `child, descendant` figlio diretto / qualsiasi livello di parentela
- `parent, ancestor` genitore diretto / qualsiasi livello di predecessore
- `descendant-or-self, ancestor-or-self` uguali inclundendo il NC
- `self, namespace` nodo contesto / il nodo namespace di NC.
- `attributi` attributi del NC.
- `precending-sibling, following-sibling`nodo allo stesso livello
- `preceding, following`nodi a qualunque livello fuori al NC, che lo precedono / seguono.

### Sintassi abbreviata

- `child::x` →`x`
- `attribute::a` →`@a`
- `descendant::x`→`//x`
    - `child::x/descendant::y` →`x//y`
    - `child::x/descendant::*attribute::k` → `x//@k`
- `self::*/` →`./`
- `parent::*/` →`../`

Esempi

**`/doc/chapter[5]/section[2]`** seconda sezione del quinto capitolo

**`chaper//para`** tutti i para discendenti aogni nodo chapert figlio di NC.

**`//para`** tutti i nodi para discendenti dalla radice del documento.

In JS si utilizza il metodo `evaluate()` per analizzare secondo la sintassi XPath.


# Javascript Server-Side

# Routing

- File System Routing
- Managed Routing

Routing server-side

Un URI esiste se esiste un un file in una directory di un server che li espone.

- Metodo della richiesta
- protocollo
- path
- query

## La libreria express

Libreria di node che mette a disposizione strutture dati che permettono …

Routing: assegnazione di script node a certe richieste HTTP.

Routes.js: elenco dei miei endpoints

- Metodi esposti (GET; POST; PATCH;…)

Una richiesta viene soddisfatto solo se esiste un metodo associato.

## Routing Client-Side

Single page application(SPA) è composto da solo un documento HTML il cui contenutomvisibile è generato da un documento Javasript che possiede all’avvio, 

- lo stack di history del browser non verrà mai cambiato.
- L’URL rimane sempre lo stesso

Ha effetti negativo per la SEO.

### Client-side rendering (CSR)

Crea URL fittizie e convince il browser che si ha navigato su pagine diverse (uso back and forward) riservo il mio bookmark che salva lo stato della mia applicazione. Decide di cambiare l’URL ogni invio di informazioni utili.

Es: Goole Maps cambia l’URL della pagina ogni volta che modifico la visualizzazione del rettangolo della mappa.

### Static Site Rendering (SSR)

Vengono preparati tutti gli HTML statici che corrispondono agli stati fondamentali della mia pagina. Quando si ha uno stato noto, si carica direttamente l’HTML corrispondente.

- Caching
- Condivisione di codice

### Location e History

Location e l’ultimo elemento di History sono lo stesso.

History API è una libreria che il browser fornisce per accedere in lettura e scrittura alla history.

- pushState()
- replaceState()

Queste funzioni permettono di 

Utilizzi pratici

## Angular Router

Libreria: RouterModule

Per ciascuna rpout creo un componente e denero un ROutingModule

Invece di href si usa routerLink

….

….

….

# Router Dinamico

Posso andare a creare il mio output sulla base di un frammento dell’URL della mia richeista.

Organizzo le rotte per famiglie (blocchi).

# Server-side generation

Sfrutto la potenza computazionale del server per creare la pagina HTML corrispondente all’esecuzione ricorsiva di tutti i componenti.

Contenuti che non dipendono dagli input (contats, about_us).

- Static Site Generation: ho creato a compiletime delle pagine HTML. Quando l’utente fa un click su un route noto→ carico la pagina statica senza usare javascript
- Server-side generation: pagine HTML generata di volta in volta

Next permette:

- Routing automatico
- Organizza tutto sul filesystem in maniera semplice e chiara.

# Binding

Collegamento di parti diverse della mia applicazione che evolvono durante l’esecuzione.

- Binding mono: esistono oggetti primari,  quando cambio all’interno del DOM questo oggetto primario, tutti quelli a lui associati vengono modificati a cascata.
- Binding bidirezionale: non esistono oggetti primari, se uno di questi viene modificato nel DOM, tutti quelli a lui associati verranno modificati.

Non esiste omogeneità nella nomenclatura.

Bisogna stare attenti alla dipendenze circolari.

### Angular

Signal: getter e setter espliciti su un oggetto osservato

10/12/2025

Across the stack: è l’insieme degli ambienti idi cui un progettista web deve tener conto per realizzare un’applicazione e dei linguiaggi di programmazione da conoscere.

Javascript:

- ASP e ASP.NET
- Google Apps Script
- MongoDB
- NodeJS

**Mean Stack:**

- MongoDB
- ExpressJS
- Angular
- NodeJs

# NodeJS

Chromium è il motore di browser su cui Google e altri browser.

V8 è l’intereprete Javascript all’interno di Chromium. Node utilizza V8 in locale e rende il codice Javascript eseguibile non solo esclusivamente dal browser.

Crea un marketplace: npm (Node Packet Manager).

Il codice eseguito da node è: Single thread e non bloccante indipendentemente dal tipo di applicazione

**Vantaggio**:

- Tempo di startup quasi nullo
- Numero di esecuzioni di script al secondo molto alto

**Svantaggio:**

- Un qualunque script che genera errore può bloccare l’esecuzione sulla macchina di tutti quanti gli script

```c
var http = require('http')

http.createServer(
function(request, response) {
reponse.writeHead()

}
)
```

## Event Loop

Node ha un event-loop cioè un **ciclo infinito che aspetta una richiesta** e la mette in una coda, poi il single thread in verrà utilizzato da ogni singola richiesta in modo mutualmente esclusivo.

La convenzione di Node.js è quella di utilizzare un **meccanismo di callback asincrono** come ultimo parametro, le quali utilizzano la sitassi error-first.

```jsx
fs.readFile('text.txt', (err, data) => {
if(err) {
console.log(`Error ${err.message}`);
return;
}
doSomething(data);
}
```

La gestione degli errori nella programmazione asincrona è complicato e un errore può occorerre in qualsiasi momento e la sintassi **error-first** permette di occuparsi quanto prima delle situazioni problematiche.

L’obiettivo è quello di liberare il single-thread il più presto possibile per garantire alle richieste successive di essere soddisfatte.

## Modularizzazione

Organizzazione in strutture indipendenti:

- Gestite da node
- Scaricati da npm
- Scritti dal programmatore in locale

sintassi: `require()` 

sintassi: `import module from module-file.js`

## NPM

Meccanismo robusto per gesitre dipendenze e versioni dei pacchetti(moduli).

Un pacchetto npm è una struttura creato attorno al file `package.json` 

Di default vengono installati nella cartella `./node_modules/` in cui vengono scaricati anche tutti i pacchetti nativi.

### Deno

- Nativo Typescript
    - Non esiste il transpiller
- Utizza la
- Meccanismo di caching interna
- Modello rigido di sicurezza

### Bun

- Basato su JavaScriptCore
- Molto rapido
- Identico a Node

# Express.js

Pacchetto node che fornisce un meccanismo per creare applicazione web serverside.

- Letturea richiesta HTTP, parametri e query string
- Autenticazione (su richiesta)
- Persistenza dati
- Processing Dati
- Generazione risposta HTTP
    - File statici (img, video, audio, css)
    - HTML, XML: contenuti pronti per la visualizzazione
    - JSON, XML, CSV: dati da processare

```c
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

Qualunque callback di evento di express ha una sintessi obbligatoria di request e reponse:

```c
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

## Routing con Express.js

Posso avere sullo stesso path header diversi

### Routing con Espressioni Regolari (regex)

Posso utilizzare delle espressioni regolari per completare delle richieste.

*ab* : tutti i percorsi che contengono ab
– abc?de: abcde oppure abde
– abc+: abc, abcc, abccce così via (almeno una c
finale)
– store$: path che termina con store

- Uri regex
- URI parametrici

Express si sposa bene con le API REST.

### Routing parametrico

```c
// save as informatica.js
const express = require('express')
const router = express.Router()
router.get('/', (req, res) => {
res.send('Home page dipartimento Informatica')
})
router.get('/about', (req, res) => {
res.send('A proposito del dipartimento')
})
module.exports = router

const info = require('./informatica.js')
// ...
app.use('/cs/', info)})
```

Posso gestire le parti generali separandole da quelle di dettaglio.

**Body della request:** può essere popolato tramite diversi formati (JSON, Plaintext, HTML ecc)

- bodyparser → legge il body dalla stringa in input, trovo il body correttamente interpretato

**Response:** 

- res.json()
- res.send()
- res.sendFile()

### Use

`app.use(<middleware<)` : aggiunge un middleware allo stack che può leggere e modificare i dati e aumenta la complessità.

### File statici in Express.js

```c
express = require("express")
app = express()
app.use("/images", express.static('images'));
app.use(express.static('public'));
```

## Autenticazione con Passport.js

Passport.js include all’interno posso gestire tutti i meccanismi di autenticazione conosciuti.

## CORS

Richieste cross-origini generalmente bloccate.

Le CORS se impostate hanno la possibilità di includere richieste da un dominio da cui sto rispondendo attreverso l’header HTTP Access-Control-Allow-Origin. 

```c
cors = require('cors');
app.use(cors())
app.options('*', cors())
```

### Dotenv

```c
Contenuto del file .env:
DB=mongodb://user:pwd@host:27017/myDB
API_KEY=abc123
PORT=3000

require("dotenv").config();
const uri = process.env.DB;
const port = process.env.PORT;
```

## Push Pull e Poll

Metodologie di progettazione di connessioni client-server

- **PULL**: client inizializzatore di ogni connessione
    - Server è in idle finché non riceve una richiesta
    - Server non conosce i suoi client
    - Funziona bene quando i dati vengono aggiornati raramente nel tempo.
    - Insufficiente quando ci sono aggiornamenti immediati
- **POLL**:
    - Client ripete una richiesta pull ogni N ms
    - Il sererv è passivo, ma viene interrogato anche se non è cambiato nulla
    - Spreco di banda, spreco di CPU, ritardo
- **PUSH**:
    - Client apre una connessione e si mette in attesa
    - Server invia dati quando succede qualcosa senza essere interogato aspetta
    - Client si attiva solo quando arriva qualcosa dal server
        - Chat
        - N

### Server-Sent Events

Server → client monodirezionale

- HTTP Standard
- Client apre una connessione e reta in ascolto
- Server invia messaggi quando ha nuovi dati

Utilizzo: log, notifiche, avanzamento processi

Non utilizzo: chat, giochi in tempo reale. (non bidirezionale, push puro)

### WebSocket

Apre un canale tra client e server e utilizza un protocollo upgrade da HTTP.

- Client e server possono scambiarsi messaggi in qualsiasi momento
- Bidirezionalità
- Bassa latena
- Non è HTTP → protrebbe venire bloccato da firewall o proxy.

## Nodemon (node monitor)

Node viene attivato via cli e si mette in ascolto su una porta 8… 

Node una volta che eseguo il mio file .js non caricherà automacamente i file appena modificato, **nodemon** tiene registrate le date di aggiornamento dei server node e stoppa il processo node se trova un aggiunto o aggiornato in una data diversa da quella dello start dell’applicazione.

---

# MongoDB e Mongoose

La persistenza dei dati è gestita dai DataBase.

Database SQL:

- Dati molto strutturati e omogenei
- Non adatto per dati intrinsicamente complicati o non omogenei

Database NoSQL:

- Soluzione alternative al modello tabellare

MongoDB è un db no-sql orientato ai documenti

Memorizza i dati in JSON

- Documenti raggruppati in collezioni che possono essere anche eterogenee, non esiste uno schema fisso per i dati
- Crea un’applicazione stand-alone ed espone una libreria per la connessione con node

## Concetti

- **Collezioni:** indica una collezione di informazion
- **Documento**: tutto ciò che devo conoscere su di una certa entità
- **Campi**: rappresenta una coppia nom-valore di una struttura di un documento.
- Schemi: non esistono schemi, ma attraverso Mogoose è possbile definire uno schema e forzare omogeneità tra i vari documenti di una collezione.

Un db è un insieme di collezioni, che sono un insieme di documenti, che sono un insieme di campi che sono coppie nome-valore.

Prendo un oggetto js → converto in json

MongoClient esegue delle istruzioni di scrittura tramite

- insertOne
- insertAll

![image.png](attachment:a534158f-485a-4a3f-9d64-14185e41331d:image.png)

## CRUD

$operatore_bool →$gt 18 trova tutti 

Utilizzo delle REGEX che posso ritrovare anche in JavaScript che sono più potenti della sintassi LIKE di sql.

![image.png](attachment:b2d9500f-a291-4e10-9c71-5e6c8b12c85b:image.png)

 

![image.png](attachment:de8c392e-f202-4752-b4a9-b49e2b9f783b:image.png)

![image.png](attachment:b45d0514-871c-4eb6-b1ee-d634cff5c3fc:image.png)

**Osservazione**: le **regex** vanno utilizzate in combo con un **metodo many**

## MongoDB Server

```c
const express = require("express");
const { MongoClient } = require("mongodb");
const app = express();
const uri = process.env.DB_URI || "mongodb://user:pwd@host:27017";
const port = process.env.PORT || 3000;
app.use(express.json());
app.get("/api/users/search", search)
app.post("/api/users/promote", promote) ;
app.listen(port, () => {
console.log("Server in ascolto su http://localhost:" + port);
})
```

```c
sync function search(req, res) {
const client = await MongoClient.connect(uri)
try {
const users = client.db("mySite").collection("users");
const body = req.body || {};
const query = { isActive: true };
if (body.city) query.city = body.city;
if (body.minScore) query.score = { $gte: body.minScore };
if (body.interest) query.interests = { $in: [ body.interest ] };
const results = await users.find(query).sort({ score: -1 }).toArray();
res.json(results);
} catch (e) {
console.error(e);
res.status(500).json({ error: "Internal server error" });
}
await client.close()
}
```

```c
async function promote(req, res) {
const client = await MongoClient.connect(uri)
try {
const users = client.db("mySite").collection("users");
const body = req.body || {};
const query = { isActive: true };
if (body.city) query.city = body.city;
if (body.minScore) query.score = { $gte: body.minScore };
const update = {
$addToSet: { tags: body.tagToAdd || "promoted" }
};
const result = await users.updateMany(query, update);
res.json({
matched: result.matchedCount,
modified: result.modifiedCount
});
} catch (e) {
console.error(e);
res.status(500).json({ error: "Internal server error" });
}
await client.close()
}
```

# Cosa deve essere Server-Side e Client-Side

### Clientside

CLient è a diretto contatto con l’umano

Client va sempre considerato come compromesso

- Manipolazione del DOM, UI, Logica di presentazione
- Gestione evnti utente
- Validazione di cortesia (feedback immediato)
- Logica utente: geolocalizzazione, notifiche, clipboard, media, ecc.
- Accesso ad API del browser: window, document ecc
- Storage locale non sensibile: localStorage

### Serverside

- Permanenza di dati e storage: db e filesystem del server
- Autenticazione utente e autorizzazioni
- Gestione di credenziale e scret key
- Business rules che non debbono essere modificate dal client (compromissione del client)
- Log applicativi affidabili e audit trail (garanzia della comunicazione con il client →informazioni legali)

### Libera scelta

- Rendering HTML
- Routing applicativo
- Validazione dei dati
- Formattazione e trasformazione
- Caching di dati non sensibili
- Parte della logica di state management


