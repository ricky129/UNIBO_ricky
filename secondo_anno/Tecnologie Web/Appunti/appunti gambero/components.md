[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# Modularizzazione, Template e Componenti

# Modularizzazione

Per Node l’esistenza dei moduli è indispensabile, npm crea un maccanismo di modularizzazione per evitare conflitti tra i nomi.

Ci sono due possibili sintassi per la gestione dei moduli.

- Separare gli ambiti
- Load on demand: ovvero aggiungi solo le parti del codice che ti servono
- **Scope di modulo**:
    - Variabili locali alla funzione all’interno del modulo
    - lo scope di modulo è globale all’interno del modulo ed visibile globalmente solo all’interno di esso
    - Variabili esportate dal modulo, visibile anche al di fuori
- Ogni modulo utilizza due istruzioni speciali:
- `export` e  `import` →WHATWG
- `module.exports`  e `require` → ServerSide

Funzionano entrambe correttamente.

## Moduli di Node.js

Le esigenze di velocità e di brevità hanno la precedenza su Node, perché deve funzionare in maniera molto rapida perché è **bloccante**.

I moduli in NodeJS sono moduli installati con npm (node packet manager), e vengono aggiunti ad una cartella `node-modules/` che è importante non aggiungere nelle repo o generalmente effettuare trasferimenti, perché generalmente contiene file molto pesanti.

Il meccanismo di caricamento dei moduli:

- Ogni modulo è un file .js
- Quando si richiede un modulo, esso viene cercato localmente o globalmente secondo un modello preciso.

---

# Interpolazione e template HTML

Siti web non presentano inizialmnte un HTML già impostato, ma un **template vuoto** chiamato *placeholder* e dati che sono risultato di una computazione.

N.B. i **placeholder** non sono HTML.

I placeholer non sono HTML.

## Interpolazione: Problemi

Nel nostro caso utilizzeremo un’applicazione JavaScript per generare codice HTML.

Quindi partendo da delle stringhe di JavaScript, tramite apposite funzioni, ricostruiremo le pagine HTML. Questo causa 2 problemi principali.

- Ritorni a capo interni
- Il linguaggio ospite cone java e c utilizza  le **virgolette** come **delimitatore di stringa** (debugging complicato), che è lo stesso utilizzato da HTML per gli attributi.

## Interpolazione di variabili

- Costruzione della stringa tramite le virgolette standard
    - Possibile utilizzo di **escaping** `\` per rimuovere l’intepretazione come delimitatore di stringa del carattere `"` o `'`
- Nascondere i template dentro l’HTML, ma inerte e inattivo e quando serve prenderle e inserirlo nel DOM nella parte visibile
- Tag `template` server-side che garantisce essere inerte (stringa pura).

## Tag `<template>`

Nell’HTML living standard è previsto il tag `<template>` ,il cui contenuto è inerte e non fa parte del contenuto:

- Immagini non vengono caricate
- Script non vengono eseguiti
- Contenuto non occupa spazio del layout

```html
<template id = "tpl1">
<p>Testo</p>
<img src="">
</template>
```

```jsx
let tpl = document.querySelector("#tpl1").content;
let img = tpl.getElementsByTagName('IMG')[0];
img.src = 'fig1.gif';
let newContent = document.importNode(tpl, true);
documento.querySelector('#output').appendChild(newContent);
```

# Interpolazione

## Template literals

Tramite l’utilizzo di una funzionalità già inclusa in JavaScript, ho la possibilità di fare l’interpolazione multilinea, aggiungendo anche le variabili.

- ``` → delimitatori
- `${varname}` →interpolatore
- newline fa parte della stringa.

```jsx
<template id="tpl1">
 <p class="$classe">$testo</p>
</template>
<template id="tpl2">
 <button onclick='showDataFrom("$uri")'>$testo</button>
</template>
...
let data = {classe:"importante", testo:"p con testo vario"};
const out = document.getElementById('out');
const template1 = document.getElementById('tpl1').innerHTML;
const template2 = document.getElementById('tpl2').innerHTML;
out.innerHTML += template1.tpl(data);
out.innerHTML += template2.tpl({
uri:"data.json",
testo:"clicca qui per vedere i dati"
});
```

## Librerie per L’interpolazone

**Mustache.js** utilizza una sintassi a doppia graffa `{{}}` (disuso)

**Handlebars.js**  utilizza una sintassi molto simile a Mustache, ma permete di accedere agli **oggetti annidati** dentro alle variabili da interpolare e di ottenere l’**effetto di cicli** e di **istruzioni condizionali** usando blocchi contestuali

```jsx
<div>
 <h1>{{title}}</h1>
 <h2>by
 {{#each authors}}
 <b>{{#if title}}{{title}}{{/if}}
 {{name}} {{surname}}
 </b>{{#unless @last}},{{/unless}}
 {{/each}}
 </h2>
 <div 
```

Oppure esistono dei framework appositi

- Angular
- ReactJS
- VueJS

Creano applicazioni web specifiche con interpolazione a livello client. 

---

# Componenti

Attualmente le disposizioni dei linguaggi di markup definite da WHATWG sono strette per la crescente richiesta di modifiche al linguaggio per via della complessità che le diverse parti delle applicazioni web a livello client richiedono.

Attualmente i componenti complessi devono essere costruiti attraverso combinazioni di HTML, CSS e JavaScript lunghi e complessi da leggere.

Si crea una programmazione organizzata per oggetti ricchi e complessi.

HTML è sempre meno un linguaggio per la gestione di documenti di e testo e sempre di più un linguaggio che descrive interfacce complesse es tab, finestre a scomparsa ecc.

**Componente:** insieme di codice autonomo, dotato di senso compiuto, autosufficiente e incapsulato. Nel nuovo modello di web, le appllicazioni sono agglomerati di molteplici compontenti idipendenti che scambiano tra loro informaizoni.

Ogni compomenente gestisce:

- **Visualizzazione**: frammenti di HTML e frammenti di CSS
- **Modello di interazione con l’utente**: definizione di eventi e callback.
- **Interazione e scambio dati con altri componenti:** i componenti devono comuincare tra loro e l’ambiente che gli circonda. Devono fornire strutture dati, manipolare il markup e permettere ad altri componenti di inserire la loro visualizzazione al proprio interno.

## Termini comuni nei framework a componenti

### Custom element

Estensioni di HTML che possono contenere sia elementi che attributi speciali che inseriscono in una posizione del DOM un componente.

### Template

Un frammento HTML che viene sostituito al custom element in fase di rendering. Il quale può contenere altri custom element e sostituirli ricorsivamente lanciando altre render.

### Virtual DOM

Durante la fase di rendering il processo anche laborioso di navigazione ricorsiva tra template è realizzato su una copia in memoria del DOM. Questo non viene mostrato all’utente fino a che il rendering non è completo. 

### Slot e Interpolazione

Punti di collegamento tra componenti diversi in cui il template ospite fa spazio ai template si altri componenti (slot) o alla visualizzazione di dati che provengono dall’interpolazione. Area in cui l’interpolazione avviene ricorsivamente.

### Binding

Sistema di collegamento attivo tra dato dell’application logic e visualizazioni perché alcuni elementi possono cambiare in corso d’opera. Collegamento utile per ottenere un aggiornamento automatico della visualizzazione non appena viene calcolato un nuovo valore.

 Diverse soluzioni (non molto eleganti) argomento molto in discussione.

- **Monodirezionale**: cambio un oggetto in un punto e tutti gli altri connessi ad esso vengono modificati (propagazione)
- **Bidirezionale**:  vari punti di modifica e ognuno

---

1/12/2025

[Node, NPM, Esercizi API](https://www.notion.so/Node-NPM-Esercizi-API-2bcb26648d55808c9f9bc77a2ea512e8?pvs=21) 

---

02/12/2025

# Angular.js e Angular

## Angular.js

Open Source, supportato (ormai non più) da Google

Modello concettuale per la creazione di applicazioni complesse JavaScript.

Alla base c’è il pattern Model-View-Controller (il rouolo del controller non eras suffcientemente specificato), dal che nasce Model-View-ViewModel, una variante specifica di MVC.

### MVC - Model View Controller

- Model: struttura dati (espressa in JSON) che può esistere nella pagina web, essetre carticata dinamicamente via Ajax o essere calcolata a seguito di una computazione client-side.
- View è un frammento HTML nella pagina principale, che viene decorato con speciali attribiìuti (inziano non ng-) e placeholder con la sintassi moustache {{nome}}.
- Controller: codice carica via AJax un codice in JSON
