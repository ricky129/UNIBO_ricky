[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: January 29, 2026 3:02 PM

# Javascript

Bloccante e single threaded.

Le espressioni regolari sono pattern che consentono di cercare, abbinare e manipolare testo in modo efficiente.

## Client-side: eventi

- Ogni elemento del documento ha alcuni eventi associati (`click`, `mouseover`, …) e degli atributi `on+evento` associati → event-oriented programming;
    - inserendo istruzioni JavaScript nel valore dell’attributo si crea una chiamata callback;
    - Due eventi principali: `load` e `DOMContentLoaded`.

## Server-side: routing

- I servizi server-side sono associati a URI, da cui vengono invocati tramite una richiesta;
- Node (Express.js) fornisce un meccanismo per associare una funzione JS (callback) a ogni tipo di URI.

## Sincronia e asincronia

L’esecuzione JS in-line è sincrona e bloccante. Per eseguire JS in modo asincrono posso associare il codice a un evento sul documento. In Ajax le operazioni vengono gestite tramite callback, funzioni eseguite appena la richiesta HTTP asincrona è completata e i dati sono stati ricevuti.

## Variabili

- `var pippo='ciao'` definisce una variabile nello scope della funzione o del file in cui si trova;
- `let pippo='ciao'` definisce una variabile nello scope del blocco parentetico o della riga in cui si trova;
- `const pippo='ciao'` definisce una variabile non ulteriormente modificabile.

![image.png](Introduzione%20Javascript/image.png)

I parametri formali sono tipati, i parametri attuali non lo sono.

## Javascript client-side

Quando runna nel browser ha due oggetti in più: `Navigator` e `Window`.

`Window` rappresenta la finestra di visualizzazione del browser. E’ usato come strumento di hacking, facendo passare del codice da una finestra all’altra ⇒ è importante fare in modo che siano isolate completamente, che non si parlino.

`Document` è l’oggetto più importante, di primo livello, è il punto di accesso alla parte del documento che in questo momento è visualizzato sullo schermo.

`Netscape Navigator` dovrebbe identificare il browser ma nella maggior parte dei casi non funziona, è utile per sapere se il device supporta certe features come gps, camera, ecc… .

## Document

Il `DOM Object Model` (DOM) è una struttura dati API che viene da XML ed è stato portato a HTML Javascript. Definisce la struttura logica dei documenti e il modo in cui si accede e manipola un documento. Rende il tag `<html>` inutile perché il browser lavora solo sul DOM, non direttamente sul documento HTML.

![image.png](Introduzione%20Javascript/7f0322af-7b29-470b-a548-626010830acc.png)

---

Nel modello del DOM, la struttura di una pagina web viene scomposta in diversi tipi di oggetti chiamati nodi. I due tipi più comuni e importanti da distinguere sono l'**Element Node** e il **Text Node**.

### L'Element Node

L'**Element Node** rappresenta un tag HTML fisico all'interno del documento, come ad esempio `<div>`, `<body>` o `<span>`. Questi nodi fungono da "scheletro" della pagina e hanno la capacità di contenere altri nodi al loro interno, chiamati **nodi figli**. Una caratteristica fondamentale dell'Element Node è la gestione degli **attributi** (come `class`, `id` o `href`), che possono essere letti o modificati tramite JavaScript. Essendo nodi strutturali, possiedono metodi per manipolare il layout e lo stile CSS dell'elemento stesso.

### Il Text Node

Il **Text Node** rappresenta invece il contenuto testuale effettivo racchiuso tra i tag. A differenza degli elementi, il Text Node è un **nodo foglia**, il che significa che non può avere nodi figli né può possedere attributi. La sua unica funzione è contenere i dati testuali, accessibili tramite la proprietà **nodeValue** o **data**. Ogni volta che scrivi del testo tra un tag di apertura e uno di chiusura, il browser genera un Text Node figlio per quell'elemento. Anche gli spazi vuoti e gli "a capo" nel codice HTML vengono spesso interpretati dal browser come Text Node separati.

### Relazione e Navigazione

Se consideriamo il frammento `<div>Buongiorno</div>`, il tag `<div>` è l'**Element Node**, mentre la stringa "Buongiorno" è il **Text Node** che ne costituisce il figlio. Quando utilizzi proprietà JavaScript come `element.childNodes`, riceverai un elenco che include entrambi i tipi di nodi. Al contrario, utilizzando `element.children`, il browser filtrerà l'elenco restituendo esclusivamente gli Element Node, ignorando i frammenti di testo e rendendo più semplice la manipolazione della sola struttura logica della pagina.

### Caratteristiche principali del Text Node

- **nodeValue / data**: rappresenta il contenuto testuale del nodo;
- **length**: indica il numero di caratteri presenti nel nodo;
- **Isolamento**: essendo un nodo "foglia", non può avere nodi figli.

Gli **Element Node** hanno una collezione di attributi, accessibile tramite:

- La proprietà **attributes**: che restituisce una `NamedNodeMap` di nodi `Attr`;
- Metodi specifici: come `getAttribute(name)` o `setAttribute(name, value)`.

L'interfaccia **Node** (spesso indicata come DOMNode) funge da classe base o "genitore" nell'architettura del DOM. Sia l'**Element Node** che il **Text Node**
 sono dei discendenti diretti o indiretti di questa interfaccia, il che 
garantisce loro l'accesso a un set comune di proprietà e metodi, come la
 capacità di avere un genitore (`parentNode`) o di essere navigati tramite fratelli (`nextSibling`).

`DOMNode` è una classe astratta da cui si istanziano:

![image.png](Introduzione%20Javascript/image%201.png)

Children e child nodes non sono propriamente arrays sono oggetti scalari con indice da 0 a n a cui mancano tutti i vantaggi degli array di JS.

DOMNode specifica i metodi per accedere a tutti gli elementi di un nodo di un documento, inclusi il nodo radice, il nodo documento, i nodi elemento, i nodi attributo, i nodi testo, ecc. Semplificando:

![image.png](Introduzione%20Javascript/image%202.png)

DOMDocument è la radice (non elemento radice) che è padre di tutti e permette di aggiungere, rimuovere e modificare i suoi figli (tutti gli elementi sulla pagina).

## Codice

### Creazione elementi

```jsx
var c = document.getElementById(‘c35');
c.setAttribute(‘class',‘prova1');
c.removeAttribute(‘align') ;
var newP = document.createElement('p');
var text = document.createTextNode('Ciao Mamma.');
newP.appendChild(text);
c.appendChild(newP);
```

Il comportamento di `querySelector` e la natura dei nodi nel DOM possono essere chiariti come segue:

- **Ambito di `querySelector`**: quando invocato su `document`, la ricerca avviene nell'intera pagina; se invocato su un elemento specifico (es. `c.querySelector("...")`), la ricerca è limitata esclusivamente ai suoi discendenti, ovvero al suo sottoalbero;
- **Proprietà `.value` vs `TextNode`**: la proprietà `.value` di un elemento `input` restituisce una stringa semplice, non un oggetto `TextNode`. Un `TextNode` è un oggetto specifico del DOM che rappresenta il testo contenuto tra i tag di un elemento (come un `<div>` o uno `<span>`) ed è un nodo a tutti gli effetti, mentre `.value` è solo un attributo dinamico dei campi modulo;
- **Elementi come nodi**: la variabile `c` contiene un riferimento a un oggetto di tipo `Element`. Pur non essendo un "sottoalbero" in sé, l'elemento funge da nodo radice per tutti i nodi figli in esso contenuti;
- **Accesso al contenuto di un `<div>`**: per accedere al contenuto di un `<div>`, `innerHTML` è necessario solo se si vuole manipolare il codice HTML interno. Se occorre recuperare o modificare solo il testo visibile, è più corretto e sicuro utilizzare `textContent` o `innerText`;
- **Selezione di classi**: `document.querySelector(".info")` restituisce solo il primo elemento che corrisponde alla classe specificata, ignorando eventuali occorrenze successive.

### Creazione di liste

```jsx
// Creazione elementi singoli
Olist = document.createElement("ol");
voce1 = document.createElement("li");
voce2 = document.createElement("li");
testo1 = document.createTextNode(“un po’ di testo");
testo2 = document.createTextNode(“altro testo – item 2");
// Creazione lista completa
voce1.appendChild(testo1);
voce2.appendChild(testo2);
Olist.appendChild(voce1);
Olist.appendChild(voce2);
// Inserimenti lista in una data posizione
div = document.getElementById("lista");
body = document.getElementsByTagName("body").item(0);
body.insertBefore(Olist,div);
```

## innerHTML e outerHTML

Sono entrambi usabili in lettura e scrittura. Manipolando questi due elementi distruggo l’albero e lo ricreo, se avevo dei callback associati a certi elementi di quel sottoalbero.

`t.innerHTML += ...` converte i nodi che c’erano prima in stringa e ci appende quelli nuovi. Come alternativa posso usare `appendChild` .

- `innerHTML`: linearizza in stringa il contenuto di un sottoalbero (escluso il tag dell’elemento radice). E’ una stringa, non più un `DOMNode`;
- `outerHTML`: linearizza in stringa il contenuto di un elemento (incluso il tag dell’elemento radice).

## Navigare sul DOM

Nel DOM originario, senza JS, per navigare devo traversare l’array children.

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

Posso usare i selettori CSS per navigare in JS dentro il documento: `ClassName, Id, Name...` .

Ajax usa `querySelector`, accetta un qualunque selettore CSS e restituisce il primo elemento trovato. Qualunque cosa che posso fare con CSS la posso fare anche con `JQuery`.

```jsx
let a = document.querySelector("#para1");
let b = document.querySelector("[name='NameField']");
let c = document.querySelector("input");
let e = document.querySelector(".info"); // visto che info è una classe, 'e' restituisce il primo (perché non è All)
```

Tutti i selettori si applicano o a tutto il `document` o ai singoli elementi. In questo caso c sarà un .element e avrà un suo `querySelector`. Quando io userò quel `querySelector` a partire da quell’elemento, cercherò solo a partire da il suo sottoalbero. `.value` è un `TextNode` e `.element` è un sottoalbero. Se devo accedere a un `<div>` devo usare `innerHTML`.

## Callbacks

```jsx
<script language="JavaScript">
	window.onkeypress= pressed;
	window.document.onclick = clicked;
	function pressed(e) { alert("Key pressed: " + e.which);}
	function clicked() { alert(“Mouse Click! "); }
</script>
...
<body>
	<p id=“mypara”>Puoi
	<a href="test.htm" onClick="alert(‘Link!');">
		cliccare qui
	</a>
		oppure qui.
	</p>
</body>
```

Quando faccio click su un albero di elementi, il click verrà dato al figlio più basso in quel sottoalbero.

### null, undefined e NaN

Posso assegnarli a una variabile.

`undefined`  è il valore che assume qualunque struttura del linguaggio che non sia stata esplicitamente definita da qualche parte.

`null` indica assenza di valore, utile per la comunicazione con altri linguaggi che non hanno `undefined`. `===` controlla anche il tipo ma non fa il casting.

`NaN` indica l’insuccesso di un’operazione di casting o operazione algebrica.

### Falsy e truthy

In JS controllo se i booleani hanno senso o non hanno senso, non se sono propriamente veri o falsi. Tutti i tipi possono essere valutati come booleani, senza casting. `Falsy` e `truthy` sono dei meta-tipi che definiscono se una variabile può essere considerata vera o falsa. `Falsy` sono `null` , `undefined` , `NaN` , … . `Truthy` sono tutti gli altri.

## File di codice sorgente collegati

> [!example] Script ed esercizi pratici in JavaScript
> ### Serie di Fibonacci (javascript/fibonacci)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/fibonacci/fibonacci1.js|fibonacci1.js]] — Algoritmo iterativo di Fibonacci
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/fibonacci/fibonacci2.js|fibonacci2.js]] — Algoritmo ricorsivo di Fibonacci
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/fibonacci/fibonacci.html|fibonacci.html]] — Interfaccia web per l'esecuzione degli script di Fibonacci
> 
> ### Esercizi DOM e Giochi Interattivi (javascript/gspinaci)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/script.js|gspinaci/script.js]] — Script di interazione con elementi DOM
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/Dicee Challenge - Completed/dicee.html|Dicee Challenge/dicee.html]] — Struttura HTML del gioco dei dadi
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/Dicee Challenge - Completed/index.js|Dicee Challenge/index.js]] — Logica JavaScript: generazione numeri casuali e aggiornamento immagini
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/Dicee Challenge - Completed/styles.css|Dicee Challenge/styles.css]] — Fogli di stile CSS per Dicee Challenge
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/giorno2/posizionaPezzi.js|giorno2/posizionaPezzi.js]] — Posizionamento e manipolazione pezzi sul DOM
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/giorno2/spostaPezzo.js|giorno2/spostaPezzo.js]] — Gestione eventi per lo spostamento dei pezzi
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/javascript/gspinaci/giorno2/nomiPezzi.js|giorno2/nomiPezzi.js]] — Dati e strutture per pezzi di gioco
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/tema/javascript.html|0001244051/tema/javascript.html]] — Pagina tematica su sintassi e costrutti JavaScript