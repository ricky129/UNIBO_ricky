[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: February 2, 2026 3:54 PM

## Namespaces

**Namespace pollution**: ogni linguaggio riserva dei nomi che non posso usare per delle variabili, e.g., for, while,… . Anche funzioni matematiche sono riservate (cos, random, …). In JS la keyword length è libera ma il membro .length di un array è riservato per la funzione vera. Stessa cosa con indexOf, pop, push, random, … . Un array può essere una pila o una coda in base a se uso pop e push o shift e unshift.

 join(”, “) genera un array usando il separatore che ho definito, in questo caso una stringa. 

```jsx
function getCell(tId,row,cell) {
	let items = document.body.children;
	let i = 0;
	do while (items[i].id !== tId) { i++ } ;
	let j = 0;
	do while (items[i].children[j].nodeName !== 'TBODY') {j++}
	let rows = items[i].children[j].children
	return rows[row].children[cell]
}
```

# Funzioni in JS

In JS le funzioni possono essere passate come variabili, parametri, objects, elementi di array e a differenza di questi tipi, può essere eseguita con le `()`: il nome semplice è una variabile, se si aggiungono le parentesi diventa un’invocazione e la funzione viene eseguita.

```jsx
if (e.sum) { // controllo l'esistenza del campo sum
	let c = e.sum() // invoco ed eseguo la funzione sum()
}
```

Quando assegno una funzione a una variabile, passa da **function statement** a **function expression**:

```jsx
let potenza = function(a,b) {
	return Math.pow(a,b);
}
let c = potenza(5,3)
```

```jsx
Si possono restituire funzioni come risultato di altre funzioni:
let expGenerator = function(e) {
	return function(b) {
		return Math.pow(b,e)
	}
} // restituisce function(b)

Posso creare delle funzioni in serie chiamando il generatore:
let quadrato = expGenerator(2);
let cubo = expGenerator(3);
E queste sono vere funzioni:
let c = quadrato(5); // c vale 25
let d = cubo(5); // d vale 125
```

## Funzioni anonime

Funzioni senza nome, chiamate e definite, per esempio, all’interno di un parametro di un’altra funzione. Posso passargli dei parametri con `bind()`.

```jsx
let msg = document.getElementById('msg');
msg.innerHTML = '<p>via!</p>';
for (let i=1; i<=3; i++) {
	window.setTimeout(
		function(n) {
			this.innerHTML += '<p>'+n+' secondi sono passati';
		}.bind(msg,i),
		i*1000
	);
}
```

E’ necessario passare `i` con `bind()` perché i scompare dopo che comincia il timer di `setTimeout()`, perché la funzione viene salvata per dopo e le variabili locali cancellate. Se non ci fosse `setTimeout()` potremmo passarglielo accanto a `n`: `function (n, i) { ... }`. 

## Funzioni filtro su array

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20avanzato/image.png)

`largerthan100`, `best` e `byCognome` prendono il parametro `i` dal contesto dove vengono chiamate.

## Prototipi

Non avendo le classi, i **prototipi** sono il costrutto con cui definisco delle apposite funzioni che restituiscono oggetti simili tra loro (costruttori).

```jsx
function Persona(nome,altezza,nascita){ // Costruttore
	this.nome = nome
	this.altezza = altezza
	this.nascita = nascita
	this.saluta = function() { return 'ciao!' }
}
let mario = new Persona(“Mario”, 185, new Date(2002,3,14));
let alice = new Persona(“Alice”, 168);
```

Il costruttore in JS definisce un punto di partenza, gli oggetti creati non sono dipendenti dalla loro definizione. I parametri lasciati vuoti sono `undefined`. Ho duplicazione del codice: la funzione `saluta()` non sarà ottimizzata dal compilatore per creare una singola istanza per ogni oggetto, come in altri linguaggi; risolvibile con i prototipi.

Quando cambio il prototipo di un costruttore, cambio tutte le istanze mai create da quella funzione. Utile per creare in copia singola dei metodi in più. Si accede con `__proto__` di qualunque oggetto creato attraverso un costruttore. Si può anche modificare un oggetto built-in nel linguaggio (**namespace pollution)**.

Esempio di uso dei prototipi:

```jsx
function Persona(nome,altezza){ // Costruttore
	this.nome = nome
	this.altezza = altezza
	this.nascita = nascita
}
let mario = new Persona(“Mario”, 185);
Persona[`__proto__`].welcome = function(){
	alert("Benvenuto, "+this.name+"!");
}
mario.welcome();
```

La funzione `welcome()` verrà creata in copia unica per tutti gli oggetti creati dal costrutture `Persona()`. 

## this

`this` è una keyword che si riferisce sempre ad un oggetto.

- All'interno di una classe, `this` si riferisce sempre all'istanza:
    
    ```jsx
    function Persona(n){ // Costruttore
    	this.nome = n
    }
    ```
    
- All'interno di una `callback` di un evento, `this` si riferisce sempre all'oggetto che ha ricevuto l'evento:
    
    ```jsx
    myButton.onclick = function(e) {
    	this.innerHTML = "clicked!"
    }
    ```
    
- se faccio `bind()` esplicito, `this` è l'oggetto a cui ho fatto `bind()`:
    
    ```jsx
    function f() { return this.a; }
    let g = f.bind({ a: "ciao" });
    console.log( g() );
    ```
    
- altrimenti `this` è il global `this`, ovvero `window`.

## Variabili private

La variabile `state` è accessibile anche fuori dai metodi fatti apposta:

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
var c = new Counter();
c.incrementa() ;
var m = c.incrementa();
c.state = 7;
var n = c.incrementa();
```

La variabile `state` è privata (costruzione non più necessaria da quando esiste `private`):

```jsx
Counter = function() {
	var state = 0; // privata
	return {
		incrementa: function() { return ++state },
		decrementa: function() { return --state }
	}
}
var c = new Counter();
c.incrementa();
var m = c.incrementa();
c.state = 7; // lecita ma inutile
var n = c.incrementa();
```

# IIFE

Immediately Invoked Function Expression: modo standard con cui definisco oggetti complessi, e.g., jQuery, librerie JS. Funzione anonima creata, immediatamente invocata e (dato che è anonima) persa. La assegno a una variabile.

Creo un oggetto anonimo funzione con della roba dentro eseguilo e metto il suo risultato dentro la variabile people. people è un oggetto con un campo var e uno lista. Questo garantisce che il codice venga eseguito una sola volta (per istanza).

```jsx
var people = (function() {
	var persone = [] ;
	return {
	add: function(p) { persone.push(p)},
	lista: function(){ return persone.join(', ') }
	}
})()
```

# Classi

Modo compatto per creare oggetti in maniera retro-compatibile con Java e C++, ma a runtime vengono convertiti per eseguire lo stesso codice della vecchia sintassi.

![image.png](UNIBO_ricky/secondo_anno/Tecnologie%20Web/Appunti/Javascript%20avanzato/image%201.png)

### L’operatore spread `...`

Permette di spalmare i singoli elementi di un elemento strutturato (un array, un oggetto, un iterable) dove ci si aspetterebbe di trovare i singoli elementi ad uno ad uno. Utile da usare al posto di `JSON.stringify()` per oggetti complicati, e.g., oggetti di Node.

```jsx
– concatenare array
let a1 = [1, 2, 3];
let a2 = [4, 5, 6];
let a3 = [...a1, ...a2]; a3 contiene [1, 2, 3, 4, 5, 6]
– unire o clonare oggetti
let fv = { nome: "Fabio", cognome: "Vitali" };
let fv2 = { ...fv, professione: "docente" };
let clonedfv = { ...fv };
– spalmare un iterable tra gli argomenti di una funzione
let fvAsArray = ["Fabio", "Vitali"];
let fullName = (name,surname) => name + ' ' + surname;
let myFullName = fullName(...fvAsArray);
```