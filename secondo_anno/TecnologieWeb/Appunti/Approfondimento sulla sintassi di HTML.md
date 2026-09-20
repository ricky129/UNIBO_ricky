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