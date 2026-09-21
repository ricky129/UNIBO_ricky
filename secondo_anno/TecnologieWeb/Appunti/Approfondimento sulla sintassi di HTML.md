[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: January 24, 2026 3:35 PM

# Approfondimenti sulla sintassi di HTML

**Whitespace**: tutti i caratteri di whitespace sono collassati in un unico spazio (non si vedono). L’entità `&nbsp` permette di inserire spazi non collassabili.

Se i valori degli attributi sono **token** (parole senza spazi) possono essere posti senza virgolette.

Il **parser** aggiunge automaticamente body e html se non vengono messi (ma è meglio scriverli).

Di `p`, `li`, `option` (e altri) possono essere omessi i tag di chiusura, ma potrebbe causare dei **trailing whitespaces** che possono causare problemi nell’analisi del DOM in js.

Posso omettere i valori di certi attributi se sono uguali al nome dell’attributo: **selected=”selected” ⇒ selected.**

`<meta name=”viewport”>` proposta di Apple in corso di standardizzazione per rendere pagine non progettate per il mobile leggibili su mobile. Posso specificare delle proprietà specifiche per i cellulare come su css:
`<meta name="viewport" content="width=500, initial-scale=1">` definisce la larghezza della pagina a 500 pixel css. CSS Pixel (software pixel) is just a unit of measuring used to position elements on screen, it s uses the viewport as reference, doesn’t matter how many pixels there are per screen.

`<canvas>` permette di definire un’area facilmente disegnabile tramite **js** (video, audio, ecc).

```jsx
function draw(){
var canvas = document.getElementById(’c1');
if (canvas.getContext){
var ctx = canvas.getContext('2d');
ctx.fillStyle = "rgb(255,0,0)";
ctx.fillRect (20, 20, 65, 60);
ctx.strokeStyle = "rgb(0, 100, 20)";
ctx.strokeRect (40, 40, 65, 60);
}
}
<canvas id=”c1" onLoad="draw();"
width="175" height="175">
</canvas>
```

## Web Components

Framework che permette di creare dei **custom tags** all’interno del documento html (idea presa da Angular.js).

```jsx
Con i web component posso semplicemente scrivere:
<my-modal title="Hello world">Some content</my-modal>
il che può essere usato con un template come:
<div class="modal" tabindex="-1">
<div class="modal-header">
<h5 class="modal-title"><slot name="title"></h5>
<button type="button" class="btn-close"
aria-label="Close"></button>
</div>
<div class="modal-body"><slot></slot></div>
<div class="modal-footer">
<button type="button">Close</button>
</div>
</div>
```

`my-modal` verrà sostituito in runtime con il template definito.

## File di codice sorgente collegati

> [!example] Percorso completo delle esercitazioni pratiche d'esame (0001244051)
> ### Esercizi HTML (Sintassi, Tag e Semantica)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex1.html|ex1.html]] — Esercizio 1: Struttura base del documento HTML
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex2.html|ex2.html]] — Esercizio 2: Formattazione testo e titoli
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex3.html|ex3.html]] — Esercizio 3: Liste ordinate e non ordinate
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex4.html|ex4.html]] — Esercizio 4: Tabelle e strutturazione dati
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex5.html|ex5.html]] — Esercizio 5: Moduli e campi di input (Form)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/tema/html.html|tema/html.html]] — Pagina tematica su HTML e standard web
> 
> ### Esercizi CSS (Stile e Presentazione)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex6.html|ex6.html]] — Esercizio 6: Fogli di stile e selettori CSS
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex7.html|ex7.html]] — Esercizio 7: Box model, margini e padding
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex8.html|ex8.html]] — Esercizio 8: Layout, posizionamento e float
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex9.html|ex9.html]] — Esercizio 9: Responsive design e media queries
> 
> ### Esercizi JavaScript (Interattività e DOM)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex10.html|ex10.html]] — Esercizio 10: Introduzione alla logica JavaScript
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex11.html|ex11.html]] — Esercizio 11: Manipolazione del DOM
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex12.html|ex12.html]] — Esercizio 12: Gestione degli eventi utente
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex13.html|ex13.html]] — Esercizio 13: Validazione client-side dei form
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex14.html|ex14.html]] — Esercizio 14: Oggetti, funzioni e prototipi in JS
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex15.html|ex15.html]] — Esercizio 15: Chiamate AJAX asincrone e gestione JSON
> 
> ### Esercizi Node.js (Backend e Servizi)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex16.html|ex16.html]] — Esercizio 16: Introduzione all'ambiente runtime Node.js
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/ex17.html|ex17.html]] — Esercizio 17: Creazione di server e API REST con Express