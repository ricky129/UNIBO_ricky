[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# HTML

HTML nel corso degli anni ha cambiato il suo utilizzo, dalla nascita in cui e’ stato adotta come **linguaggio di markup per documenti ipertestuali e multimediali**, attualmente e’ diventato un vero e proprio **linguaggio per applicazioni**. Il WWW sta spostando la sua attenzione su interattivita’, dinamicita’ e manipoliazione sofisticata client-side, aumentando la complessita’ delle applicazioni e rendendo i **browser** non solo degli strumenti di lettura di pagine web, ma veri e propri **launcher** di **applicazioni web-based**.

WHATWG ha stabilito uno standard per il parsing delle applicazioni HTML perche’ i browser hanno stabilito ogniuno una modalita’ di parsing differente.

Quindi sono state applicate 2 politiche di renderinge delle pagine:

- **Quirks mode**: assicura compatibilita’ con gli standard proprietari di ciascun browser.
- **Strict mode**: non permette eccezioni, segue in modo stretto lo standard di parsing approvato da WHATWG.

## XHTML

E’ una riformulazine di HTML come un’applicazione XML 1.0. Non vengono cambiate l’elenco e la semantica di elementi e attributi non cambia rispetto ad HTML4. Vengono introdotte anche ulteriori restrizioni per rendere il linguaggio piu rigido come:

- nomi elementi e attributi minuscoili
- Tag finale e’ obbligatorio per elementi non vuoti
- Elementi vuoti seguono la sintassi di XML
- I valori degli attributi devono sempre avere le `""`

## HTML5: Living standard

WHATWG stabilisce nel 2011 che HTML verrà gestito come living standard, quindi aggiornato e costantemente e in continuo rinnovamento, linguaggio che verra’ successivamente adottato anche da W3C per incompatibilita’ tra le versioni da loro introdotte e da quelle accettate dai browser.

### Peculiarita’ di HTML living strandard

- Vengono introdotti **elementi piu’ specifici** per usi consolidati.
    - `<nav> <section> <article>` invece di `<div>` , `<audio>, <video>`  invece di `<object>` .
- L’uso di **script** per la modifica dinamica in memory del documento (DOM editing) e’ diventata parte integrante del linguaggio,e  ne cosituisce un elemento prevalente rispetto alla scrittura classica di una pagina HTML con markup.
- Resta la filosofia SGML e XML, ma il doctype viene abbandonato.
- Definisce delle **API** per un uso complesso del DOM.
- XHTML e’ una linearizzazione facoltativa di HTML basata sulla sintassi XML ed ha poche, ma importanti differenze con HTML.

---

# Elementi classici di HTML

```html
<!DOCTYPE HTML>
<HTML>
<head>
<title>Document title</title>
</head>
<body>
<p>Text of a paragraph</p>
</body>
</HTML>
```

**HTML:** la radice dell’albero.

**HEAD**: informazioni globali sul documento.

**BODY**: il contenuto del documento.

## Elementi inline

Non spezzano il blocco e si includono liberamente un dentro l’altro, possono essere di  tipo **fontstyle** e **phrase**.

### Fontstyle

- **TT:** teletype
- **i:** corsivo
- **B:** grassetto
- **U:** sottolineato
- **S:** testo sbarrato
- **BIG, SMALL:** testo piu’ grande o piu’ piccolo
- **sup, sub:** superscript e subscript

### Phrase

- **EM:** enfasi → corsivo
- **STRONG:** maggiore enfasi → grassetto
- **DFN:** definition → corsivo
- **CODE:** frammento di programma
- **KBD**: testo immesso dall’utente
- **VAR**: variabile del programma
- **ABBR**: abbreviazione o acroninomo
- **SPAN**: elemento inline generico
- **CITE**: citazione breve
- **Q**: citazione lunga

## Elementi di blocco

Gli elementi di blocco definiscono l’esistenza di blocchi di testo che contengono elementi inline.

- `<p>`  paragrafo
- `<div>`  blocco generico
- `<pre>`  blocco preformattato
- `<address>`  autore della pagina
- `<blockquote>`  citazione lunga

Blocco con ruolo strutturale

- `<h1..6>`

## Elementi di lista

Le liste sono contenitori di elementi omogenei:

- `<ul>` lista non ordinata
    - elementi: `<li>`
    - Attributi: `type="disc", "square", "circle"`
- `<ol>`  lista ordinata
    - Elementi: `<li>`
    - Attributi: `type="1", "a", "A","i", "I"`
- `<dl>` lista di definizioni
    - Elementi: `<dt>` definition term, `<dd>`  definition data.

## Elementi generici

Gli elementi blocco `<div>`  e inline `<span>` sono elementi generici privi di caratteristiche semantiche o presentazionali predefinite, ma assumono quelle desiderate con gli attributi **style, class, lang**.

## Effetti grafici basici in HTML

- `<hr>` horizontal rule: riga orizzontale attraverso lo schermo di cui si possono controlalre larghezza e spessore con gli appositi attributi.
- `<br>` break: a capo, cambio riga.

## Elementi strutturali

**HTML4** fornisce pochi elementi strutturali come gli **headers** e il **div**, i quali non forniscono però caratteristiche semantiche o presentazionali specifiche. Con HTML5 vengono implementati **nuovi elementi** con una **semantica precisa**, in modo tale da **organizzare il documento in contenitori** che possono essere manipolati più semplicemente.

- `<main>` parte della pagina principale: contenitore di testo o di sottosezioni che rappresenta la parte più importante della pagina
    - `<section>` si trova all’interno di main e rappresenta un generico contenitore annidabile
    - `<article>` una parte del documento self-contained e pensata per essere ri-usata e distribuita come unità atomica (es. post di un blog, news, feed)
- `<aside>` una sezione collegata al testo, ma separata dal flusso principale (nota a margine)
- `<header>, <footer>` elementi utilizzati per contenuti ripetuti sia per contenuti solitamente visualizzati all’inizio o alla fine di una sezione, sottosezione articolo ecc.
    - **header**: contiene l’intestazione della sezione corrente o dell’intera pagina ed è solitamente usato per tabelle di contenuti, indici, form di ricerca e intestatzioni
    - **footer**: contiene il pie-di-pagina della sezione corrente o dell’intera pagina. È usato principalmente per mostrare informazioni testuali sugli autori della pagina, copiright, produzione, licenze
- `<nav>` viene spesso utilizzanto in combinazione con **header** e **footer** e rappresentano delle liste di navigazione. Molto utili per l’accessibilità, possono essere facilemtne accedute da utenti disabili. Possono essere usate per attivare/disattivare funzionalità di navigazione in base allo user-agent che sta accendendo alla pagina.

---

# Aspetti complessi di HTML

## Link e Ancore

I link sono definiti con degli elementi ancora `<a>` , l’unica limitazione è che gli elementi `<a>` non si possono annidare.

**Attributi**:

- **href:** specifica l’URI della destinazione.
- **name:** specifica un nome che può essere usato come ancora di destinazione di un link.

## Immagini

Le immagini inline sono definite con il tag vuoto `<img>` che viene completamente definito dai suoi **attributi**:

- **src:** URL della risorsa contenente l’immagine
- **alt:** testo alternativo se l’immagine non è mostrata
- **width:** forza una larghezza in pixel per l’immagine
- **height:** forza un’altezza in pixel per l’immagine

### Immagini responsive

Attraverso l’attributo **srcset** è possibile indicare più risorse per la stessa immagine da usare alternativamente. A seconda dello user agent utilizziamo immagini a risoluzione differente, ma non im modo algoritmico, in questo caso si utilizza il metodo statico. 

**Attributi**

- **srcset:** quali risorse usare e la dimensione reale di ciascuna risorsa
- **sizes:** quali tipi di schermo associare a ciascuna risorsa.
- **src:** fallback nel caso che il browser non riconosca srcset

## Figure: il blocco per immagini

Blocco complesso con didascalia `<figcaption>` e marginatura controllabile.

# Embedding

Oltre a `<img>` , molto simili sono gli elementi per fare embedding file multimediali.

- `<video>` embedding di video
- `<audio>` embedding di audio
- `<embed>` elemento generico pe rfare embedding di oggetti multimediali (disuso)
- `<object>` embedding di oggeti multimediali
- `<iframe>` embedding di pagine **HTML**.

# Tabelle

Vengono specificate riga per riga di ogni riga si possono precisare gli elementi che sono intestazioni o celle normali. Una tabella può anche avere una didascalia, un’intestazione ed una sezione conclusiva. È possible descrivere insieme le caratteristiche visive delle colonne.

# Form - Valori processabili server-side

Coi form si utilizzano le pagine HTML per **inserire valori che vengono poi elaborati sul server**.

Il browser raccoglie i dati dell’utente con un form, crea una connessione **HTTP** con il server specificando una action, cioè un’applicazione che funga da destinatario, a cui fare arrivare i dati.

Il destinatario riceve i dati, li elabora e genera un documento di risposta, che viene spedito, tramite il server HTTP, al browser.

I controlli tipati e nominati vengono usati per l’inserimento dei dati nei form: cambi di inserimento dati, pulsanti, radio button, checkbox, liste a scomparsa ecc.

## Elementi del form

- `<form>` contenitore dei widget del form
    
    **Attributi:**
    
    - `method` : il metodo HTTP da usare (GET, POST)
    - `action` : URI dell’applicazione server-side da chiamare
- `<input>,<select>, <textarea>` : widget del form
    
    **Attributi:**
    
    - `name` : nome del widget usato dall’applicazione server-side
    - `type` : tipo di widget: input, checkbox, radio, submit, reset (N.B. tutti i radio button e le checkboxes cher sono dello stesso gruppo hanno lo stesso
    - `placeholder` : contiene una riga con il testo visualizzato nel campo testuale se il focus non
    - `readonly` : elemento non modificabvile
    - `list` : il valore deve appartwenerfe ad uno
    - `<button>` : botone cliccabile (non stessa cosa di submit)
    - `<label>` : parte visibile del widget

## Input speciali

- **email** in fase di valisazione il browser verifica se il testo inserito contiene il simobolo `@`  e il dominio è sintatticamente corretto.
- **url**: si verifica che il testo inserito segue le specifiche degli URL.
- **number**: il browser presenta dei bottoni che incrementano e decrementano il valore numerico. E’ possibile specificare il valore minimo, massimo e l’unita’ di modifica in altri attributi di attributi.
- **range**: il browser visualizza uno slider per incrementare o decrementare un valore numerico.
- **date:** richiede al browser la visualizzazione di un calendario nel quale selezionare una data, esistono vari tipi collegati come **month, week, time**
- **search:** testo renderizzato in modod diverso su alcuni browser
- **color:** usato per mostrare una tavolozza di colori da cui selezionare un colore RGB

---

# Attributi globali

Gli attributi globali sono quelli che sono definiti per tutti gli elementi del linguaggio HTML.

Costituiscono attributi di qualificazione e associazione globale degli elementi, perlopiù utilizzato per CSS e link ipertestuali.

- **id:** identificativo unico su tutto il documento
- **class:** lista (separata da spazi) di nomi di classe utilizzati per attribuzione semantica e stile CSS. (la lista può essere composta anche sa solo un nome di classe)
- **style:** breve stile CSS associato al singolo elemento
- **title:** breve testo secondario associato all’elemento per accessibilità e informazioni aggiuntive.

Attributi i18n garantiscono l’internazionalizzazione del linguaggio e la coesistenza di alfabeti/

- **lang:** linguaggio umano (it, en, fr, ecc.) o a quattro caratteri (en-gb)
- **dir:** uno dei due valori `ltr` o e `rtl` per indicare la direzione di flusso secondario del testo.

Gli attributi di interattività permettono di dare istruzioni su come rendere interattivi gli elementi corrispondenti:

- **accesskey:** tasto della tastiera per focalizzare l’evento
- **autofocus:** elemento viene focalizzato all’avvio della pagina
- **tabindex:** elemento è raggiungibile via tab o dopo *n* pressioni
- **inputmode:** quale tastiera visualizzare quando l’elemento è focalizzato

Gli attributi di evento permettono di associate script a particolari azioni sul documento e sui suoi elementi. (es: onclick, ondoubleclick, onmouseover, onkeypress ecc).

## Attributi data-xxx

Attributi personalizzati che possono essere utilizzati da applicazioni e da script JS senza inquinare lo spazio dei nomi, hanno la forma `data-xxx` .

```html
<button id="first" data-bs-toggle="modal" date-bs-target="#exampleModal">
Show Modal
</button>
```

Non tutti i caratteri sono leciti, ma le maiuscole non sono approvate, i trattini vengono automaticamente in maiuscole nel dataset.

- Accettabile via CSS esattamente come scritto sotto

```css
button[data-bs-toggle] {color:blue}
```

- Accessibile via JS con l’array dichiarativo `element.dataset.xxx`

```jsx
let a = document.getElementById('first').dataset['bsToggle']
```

## Attributi Aria

La specifica WAI-ARIA (Web Accesibility Initiative - Accessivile Rich Internet Applications) fornisce tecniche per rendere accessibili pagine HTML anche ai diversamente abili.

- **role:**  per caratterizzare la semantica attesa dell’elemento
- **tabindex:** specifica la possibilità di selezionare l’elemento con la tastiera.
- **aria-xxx:** specifiche funzionalità ai vari elementi a seconda dal loro scopo

```html
<span role="button" class="button" onclick="doSomething()" tabindex="0">
Clicca
</span>
```

## Entità in HTML

HTML definisce un certo numero di entità per quei caratteri proibiti perché usati in HTML (<, >, &, “, ecc.) o proibiti perché non presenti nell’ASCII a 7 bit.

---

# Tipi di dato

## Colori

- **Codice RGB con carattere hash:** si usano due caratteri esadecimali ciascuno eper esprimere la quantità di Rosso, Verde e Blu del colore, con la possibilità di avere accesso a 16 milioni di colori diversi.
- **Codice RGB con funzione:** funziona esattamente come il metodo con hash, solamente che si utilizza una funzione css rgb(rosso,verde,blue) che prende come parametro delle cifre esadecimali.
- **Nome:** 16 nomi di colori diversi.

## Lunghezze

- **Pixel:** una dimensione di punti sullo schermo, numero assoluto
- **Percentuali:** una dimensione in proporzione alla dimensione del contenitore. È un numero seguito da `%` .
- **Multi-lunghezze:** una sequenza di valori di lunghezza. Il carattere `*`  divide la quantità restante in parti uguali. E’ una lista separata da virgole di valori numerici assoluti. La si usa ad esempio nei gruppi di colonne di una tabella.
    
    ```html
    <colgroup width=100, 25%,*,*">
    ```
    

---

# I tag di <head>

Nella pagina HTML abbiamo visto che è composta dagli elementi `<head>` e `<body>`. Abbiamo visto che gli elementi presentazionali della pagina vengono inseriti in body, ora dobbiamo capire a cosa serve **head**.

Head contiene delle informazioni che sono rilevanti per tutto il documento HTML.

- `<title>` : il titolo in formato testuale del documento
    - Visualizzato nella finestra del browser
    - Nome illustrativo della pagina dei bookmark
    - I motori di ricerca lo trattano con priorità maggiore rispetto al contenuto del body
- `<script>` : librerie di script
    - Si definiscono blocchi di codice di un linguaggio di script. A volte può esser utile questo codice in una risorsa a parte e riferirvi esplicitamente.
    
    ```jsx
    <script type="application/javascript" src="script.js"></script>
    ```
    
    - Attributi:
        - `type="module"` usa la sintassi JS dei moduli per la componentizzazione degli script js.
        - `defer` scarica lo script in parallelo ma lo esegue alla fine del caricamento
        - `async` scarica lo script in parallelo ma lo esegue appena arriva disponibile.
        
        | **Tipo di script** | **HTML Parser** | **Scripting** |
        | --- | --- | --- |
        | `<script>`  | Il fetch dello script blocca il caricamento della pagina HTML. | Bloccante, esegue non appena ne ha le possibilita’ |
        | `<script defer>`  | Termina senza interruzioni la sua esecuzioe | Fetch in parallelo, esecuzione al termine del caricamento della pagina HTML. |
        | `<script async>`  | Aspetto il termine dell’esecuzione | Utilizzo il prima possibile (appena finito il fetch), blocca il caricamento della pagina HTML. |
        | `<script type="module">`  | Caricamento di tutti i diversi moduli scripting in parallelo | Esecuzione al termine del caricamento della pagina HTML. |
        | `<script type="module" async>`  | Caricamento di tutti i moduli di scirpting in parallelo. | Esecuzione dello script non appena e’ pronto. |
- `<link>` : link di documenti a tutto il documento
    - Definisce un blocco interno di stile
    
    ```html
    <link rel="stylesheet" type"text/css" href="myStyle.css">
    ```
    
- `<style>` : librerie di stili
    - definisce un blocco esterno di stile
- `<meta>` : meta-informazioni sul documento, il tag `<meta>` serve per definire delle meta-informazioni sul documento HTML
    - Codifica di caratteri utilizzata: `<meta charset="utf-8">`
    - Intestazioni HTTP: la comunicazione HTTP fornisce informazioni sul documento trasmesso, ma il suo controllo richeide accesso al server HTTP. Con il tag meta si puo’ invece fornire informazione “stile HTTP” senza modifiche al server. (SCONSIGLIATO)
    - `<meta name ="viewport" content="width=550, initial-scale=1">`  rende le pagine non progettate per il mobile, leggibili anche su un device mobile. In modo che cosi le pagine seguano le istruzioni per presentare  correttamente la pagina HTML e quest’ultime non risultino illeggibili. Nell’eesmpio si impone di considerare la larghezza della pagina a 500px e considerare i pixel css della pagina tali e quali ai pixel dello schermo.
- `<base>` : l’URL da usare come base per gli URL relativi
    - Ogni documento HTML visualizzato in un browser ha associato un URL. Questo puo’ appartenere allo schema di naming di ftp:// o [file://](file://) Tipicamente sono schemi gerarchici. Spesso accade che esistano degli oggetti dipendenti dalla pagina che appartengono allo stesso dominio della pagina di partenza. E’ data allora possibilita’ nello specificare l’URL della risorsa secondaria di affidarsi ad un URL relativo, che si basa sull’URL del documento di partenza.

---

# Object: Embedded content

HTML5 estende notevolmente le possibilita’ di integrazione di contenuti complessi multimediali in HTML.

Esistono gli elementi con il quale e’ possibile interagire in modo avanzato. Il **modello ad eventi del DOM** e’ esteso con eventi specifici con i quali abbiamo la possbilita’ di costruire applicazioni client-side molto sofisticate. Agli eventi classici si aggiungono **API di manipolazione degli oggetti**.

In particolare

## Canvas

Permette di *disegnare* direttamente sulla pagina HTML. L’elemento `<canvas>` definisce un’area rettangolare in cui disegnare direttamente immagini bidimensionale modificare in relazioni a eventi, tramite funzioni Javascript. 

Con alcuni moduli 3d in JavaScript abbiamo la possibilita’ di creare animazioni utilizzando il canvas come render dell’animazione (es. babylonJS). 

La larghezza e l’altezza del canvas sono specificati tramite gli attributi `width` e `height` dell’elemento `<canvas>` . 

Le coordinate (0,0) corrispondono all’angolo in alto a sinistra.

### HTML Canvas 2D Contex

Gli oggetti non sono disegnati direttamente sul canvas, ma all’interno de contesto ottenuto tramite un metto JS all’interno dell’elemento `<canvas>` chiamato `getContex()` ed e’ uno solo dei metodi di una vasta libreria (canvasAPI) per disegnare e colorare forme.

## Video e Audio

HTML5 permette di includere in una pagina senza richiedere plugin esterni come Flash o QuickTime.

L’elemento video specifica un maccanismo generico per il caricamento di file e stream video, piu’ alcune proprieta’ DOM per controllarne l’esecuzione. 

Ogni elemento puo’ contenere diversi elementi `<source>` che specificano diversi file, tra i quali il browser decide quello da eseguire.

L’elemento `<audio>` e’ usato allo stesso modo per i contenuti sonori. Non esiste tuttavia una codifica universalmente accettata, ma e’ necessario codificare il video (o audio) in più formati per renderlo cross-browser.

---

# WebComponents

Prendendo ispirazione dai sistemi a componenti come Angular, React e Vue, anche la sintassi standard di HTML ha introdotto i web component.

- **Custom element:** posso estendere il vocabolario degli elementi di HTML con quelli che preferisco.
- **Shadow DOM:** posso creare un mini-DOM protetto a cui non si applicano script, stili e eventi del documento principale
- **HTML template:** posso associare ad un custom elemento un frammento HTML che va automaticamente a rimpiazzare il **custom element** di riferimento.

---
