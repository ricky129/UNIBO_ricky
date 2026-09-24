[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

# Tipografia

## Font

Un font è una collezione di forme di caratteri integrate per le necessità di un documento di stampa. Tipicamente contiene forme per le lettere dell’alfabeto, i numeri, punteggiatura e altri caratteri.

Un **type face** (o font-family) è un stile unico di caratteri che viene espanso in molti font di dimensione, peso e stili diversi.

Le famiglie di font sono classificate in diverse categorie:

- serif e sans-serif
- Romani, blackletter, script, handwritten, decorative, dingbats

## Tipometria

La tipometria racchiude tutte le misure fondamentali dei tipi, dei blocchi e delle pagine

### Unità assolute

- **Point** (pt): definito come 1/72 di un pollice: 0.35 o 0.37 mm
- **Pica** (pc): definito come 12 punt o 1/6 di pollice: 4.21mm
- **Millimetri**
- **Inch** (in): 1 pollice: 25.4 mm

### Unità relative

- **Em:** dimensione del carattere attuale. (se la dimensione del carattere corrente è 12pt, allora 1 em = 12pt).
- **En:** Metà di 1em.
- **Ex:** la distanza tra la baseline e la altezza mediana, ovvero l’altezza di una x minuscola.

## Spazi di colore

Lo stimolo visivo viene interpretato come la composizione lineare di stimoli separati di ciascuna dimensione e ciascun colore come una combinazione lineare di 3-4 componenti. Questo spazio lineare non è né omogeneo né cubico, perché la nostra percezione dei colori è più complessa. La nostra percezione del colore si distingue con due spazi lineari: **spazio colore additivo** e **spazio colore sottrattivo**.

### Spazi di colore additivi

Ogni colore è definito come la somma del contributo di ciascuno dei colori primari coinvolti.

- Nero → assenza di contributi
- Bianco → contributo massimo

I device ad emissione di luce utilizzano un pattern a 3 colori RGB.

**RGB**

È uno spazio colore additivo basato sull’identificazione di Rosso, Verde e Blu come colori primari essendo che l’occhio umano è sensibile separatamente alle frequenze di ciascuno di quei colori.

RGB è device-dependent, ovvero basato su quanto è scuro il device a riposo, quanto brillante può il dispositivo al picco di luminosità. Ogni schermo dunque reagisce e mostra i colori RGB in tinte e brillantezze diverse, il white point di un defice è definito come la brillantezza associata al bianco del sistema.

Il modell più comune di RGB si chiama RGB24 e usa 24 bit(3 byte) ovvero 256 livelli di contributo da parte di ciascuno dei colori primari.

**Esempio**

- `RGB(0, 0, 0) =  nero`
- `RGB(255, 255, 255) =  bianco`
- `RGB(255, 0, 0) =  rosso`

Una variante di **RGB** è **RGBA** ovvero una versione con aggiunta l’opacità chiamata canale alpha

### Spazi di colore sottrattivi

In uno spazio colore sottrattivo, ogni colore è definito come lo spettro residuo della luce ambientale riflessa da una composizione di pigmenti di colori primari che bloccano parzialmente tale riflesso. Secondo questi modello il **bianco** è intrpretato come assenza di contributi e il **nero** è il colore raggiunto coprendo completamente la sorgente riflettente con pigmenti. Le stampanti a colori per carta bianca definiscono i colori usando un spazio sottrattibo di 3-4 dimensioni. I più comuni sono **CMY** (Cyan, Magenta; Yello) e **CMYK** (Cyan, Magenta, Yellow, Key o Black).

---

# CSS: le basi sintattiche

HTML aveva inizialmente una scala di valori del tipo:

- Contenuto
- Struttura
- Linking
- Semantica
- Presentazione

In cui la parte **presentazionale** era l’ultima della scala d’importanza.

Con il successo del web, entrano a far parte della catena dello sviluppo web anche i grafici che necessitavano di centralizzare il proprio lavoro sulla parte presentazionale, quindi i tag presentazionali come i vari `<font>` e `<center>` diventano meno utilizzati.

Nasce così **CSS**, un linguaggio che permette la **creazione di fogli di stile multipli** che **possono convivere anche su una stessa pagina di HTML** ogniuna indipendente tra loro e indipendente soprattutto dalla pagina HTML.

## Integrazione di CSS in HTML

HTML prevede l’integrazione di CSS con 3 diversi metodi:

1. posizionato presso il tag di riferimento: `<body **style**="background-color:yellow;">`
2. posizionato nel tag `<style>`  → inline
3. indicato dal tag `<link>` → esterno

## Lo stile a cascata

Gli **attributi** di un **elemento** vengono **composti dinamicamente** sulla base del contributo di tutti i fogli di stile a cascata, non c’è un ordine.

```css
p { font-family: Arial; font-size: 12pt;}
p { color:red; font-size: 11pt; }
p { margin-left: 15pt; color:green; }
||
||
p {
 font-family: Arial; 
 font-size: 11pt;
   margin-left: 15pt;
   color:green; 
   }
```

Nell’esempio possiamo notare che vengono utilizzati tutte le attribuzioni di stile, quelle definite per ultime (a parita’ di selettore) sovrascrivono quelle definite in precedenza.

---

# Selettori CSS

HTML permette di assegnare a tutti gli elementi di un certo tipo lo stile:

- **name**
- **class**
- **id**

**Id** assume un valore univoco su tutto il documento, così da identificare quel determinato elemento in tutto il documento.

**Class** assume un valore qualunque:

- Più elementi possono condividere uno stesso valore, in modo da assegnare gli elementi a diverse categorie che si riferiscono a differenti semantiche.
- Si possono specificare più classi per uno stesso elemento, separandole attraverso uno spazio

**Name:** viene utilizzato per dare un nome ad un blocco, qualunque blocco con quel determinato nome assume lo stile specificato

### Proprietà e statement

Una **proprietà** è una caratteristica di stile assegnabile ad un elemento, una **statement** è una indicazione di una proprietà CSS.

**Sintassi:** `proprietà = valore` 

## Regole e selettori

Un selettore permette di specificare un elemento o una classe di elementi nell’albero HTML al fine di associarvi caratteristiche CSS.

- Esempi
    - `h1`
    - `#p1`
    - `.codice`
    - `p.codice`
    - `img[alt]`

Una **regola** è un **blocco di statement** associati ad un elemento attraverso l’uso di un selettore

- Sintassi della regola in CSS

```css
selettore {
statement; statement;
}
```

- Esempio

```css
h1 {
color: white;
background-color: black;
}
```

Il selettore oltre al suo scopo principe, ovvero quello di attribuire lo stile ad un elemento in HTML, ha altri utilizzi, ad esempio per le `querySelector()` di elementi del **DOM** in JavaScript e in tante altre occasioni.

## Pseudo-elementi

Ogni elemento di HTML ha delle pseudo-proprieta’ a cui possiamo affidare uno stile

Esempio:

- `p::first-letter`
- `button::hover`

## Prossimita’

Si puo’ specificare anche stile per elementi discendenti o per prossimita’ di un elemento **E** rispetto ad un elemento **F**.

| **pattern** | **significato** | **esempio** |
| --- | --- | --- |
| E F | Elemento F discendete di un elemento E | `table th` |
| E > F | Elemento F figlio di un elemento E | `tr > th` |
| E + F | elemento F successivo diretto di un elemento E | `label + input` |
| E ~ F | Elemento F successivo di un elemento E | `h ~ p` |

## Attributi

E’ possibile affidare uno stile filtrando per tutti gli elementi che hanno un determinato attributo con un determinato contenuto.

| **pattern** | **significato** | **esempio** |
| --- | --- | --- |
| E[foo] | Elemento E con attributo foo | `img[alt]` |
| E[foo=”bar”] | Elemento E con attributo foo il cui valore e’ esattamente “bar” | `table border=”1”` |
| E[foo~=”bar”] | Elemento E con un attributo foo che contiene la parola “bar” | `p[class~="codice"]` |
| E[foo^=”bar”] | Elemento E con un attributi foo il cui valore inizia con “bar” | `p[class^="cod"]` |

## Pseudo-classi strutturali

Ogni elemento di HTML che e’ contenuto in una box ha la possibilita’ di tenere traccia della propria posizione come figlio all’interno degli elementi del padre.

| **pattern** | **significato** | **esempio** |
| --- | --- | --- |
| E:nth-child(n) | Elemento E che e’ l’**n-esimo** figlio di suo padre | `p:nth-child(odd)` |
| E:nth-last-child | Elemento E che e’ n-simo figlio di suo apdre apartendo dall’ultimo | `p:nth-last-chld(1)` |
| E:nth-oftype(n) | Elemento E che e’ l’n-esimo figlio di suo padre di quel tipo | `p:nth-od-type(even)` |
| E:firstChild | Elemento E che e’ il primo figlio di suo padre | `h1:first-child` |

## Pseudo-classi

| **pattern** | **significato** | **esempio** |
| --- | --- | --- |
| E:active | Elemento e e’ attivato dall’utente (click) | `a:active`  |
| E:hover | Elemento E ha sopra il puntatore | `a:hover`  |
| E:enabled | Elemento E di tipo **interfaccia** e’ abilitato | `input:enabled`  |
| E:checked | Elemento E di tipo **interfaccia** e’ “checked” | `input:checked` |

## Selettori di ricerca

| **pattern** | **significato** | **esempio** |
| --- | --- | --- |
| E:has() | Seleziona un elemento che contiene un determinato pattern | `.card:has(.example)` |
| E:is() | unione di selettori invece di dover ripetere anche quelli contenitori. Priorita: massima | `nav:is(a, button)` |
| E:where() | unione di selettori invece di dover ripetere anche quelli contenitori. Priorita: minima | `form: where(input, select`  |

## Nesting (&)

Per leggibilita’ e riusabilita’ e’ satto introdotto anche il selettore `&` , utile quando devo annidare dei selettori all’interno di un contenitore. 

A volte posso omettere il `&`  quando il selettore annidato inizia con class, ide, pseudo-classe, combinatore

Non posso molettorlo quando inzia con tipo, * o [attributo]

Utile per la leggibilta’ solamente per annidamenti di massimo 2 nodi, non di piu’.

**Esempio senza nesting**

```css
.card {...}
.card h2 {  ...}

.card p {  ...}

.card .btn { ...}

.card .btn:hover {  ...}

```

**Esempio con nesting**

```css
.card {
  background-color: white;
  border-radius: 8px;
  padding: 1.5rem;

  h2 {
    font-size: 1.4rem;
    margin-bottom: 1rem;
  }

  p {
    color: #555;
    margin-bottom: 1.5rem;
  }

  .btn {
    display: inline-block;
    padding: 0.75rem 1.2rem;
    background-color: #0077cc;
    color: white;
    text-decoration: none;
    border-radius: 6px;

    &:hover {
      background-color: #005fa3;
    }
  }
}

```

## Le precedenze dei selettori

L’ordine con cui vengono conderate le varie regole non e’ dato solo dall’ordine con cui sono posti nei fogli di stile. Infatti viene aplluicato un **algoritmo di ordinamento** sulle dichiarazioni secondo alcuni principi:

- **media-type** (print, screen, speech ecc.) a cui si riferisce una dichiarazione
- **importanza** di una dichiarazione (!important)
- **origine** di una dichiarazione
    - dichiartazioni dello user agent (browser)
    - dichiarazioni dell’utente
    - dichiarazioni normali dell’autore
    - dichiarazooni importanti dell’autore
    - dichiarazioni importanti del’utente
- **specificita’** del selettore della dichiarazione
- **ordine** in cui si trovano le dichiarazioni

A ciascun tipo di selettore si associa una classe di appartenenza dal piu’ specifico al meno appartenenti alla seguente tupla `(a, b, c ,d)` .

Per semplicita’ si associano dei **valori numerici** ai selettori di diversa classe per permettere all’umano di comprendere la **precedenza** che hanno delle **regole** **rispetto ad altre** definite in selettori che sono **meno generali**.

### Tabella dei valori di specificita’

| **Inline (A)** | **Id(B)** | **Class, attributes, pseudo-class** | **Element, pesudo-element (D)** |
| --- | --- | --- | --- |
| 1000 | 100 | 10 | 1 |

Come abbiamo potuto notare all’interno di una box possono essere contenute ulteriori box che rappresentano un livello di specificita’ ulteriore a cui potrebbe essere necessario un’attribuzione di stile piu’ specifica.

Per calcolare la specificita’ di una box si **sommano i valori di specificita’** di ogni classe presente all’interno del selettore.

### Eccezione della cascata `!important`

La specificita’ tipica dello stile a cascata  puo’ variare se affianco ad uno statement e’ presente la keyword `!important`  che marca l’importanza di una determinata regola che non dovra’ cambiare neanche in presenza di selettori piu’ specifici.

### Ulteriori regole di specificita’

- **La specificità non si somma “a caso”,** e’ una **comparazione gerarchica**, non matematica
- Le pseudo-classi = **classi**
- I pseudo-elementi = **elementi**
- `!important` batte tutto **tranne** un altro `!important` di origine superiore
- A parità di tutto → **vince l’ultima regola nel CSS**

---

# Tipi di dato in CSS

- **Interi** e **floating**: rappresentano numeri assoluti
- **URI:** `url(http://www.site.com)`
- **Stringa**: una stringa tra virgolette semplici o doppie
- **Lunghezze:** misure numeriche espresse sempre con **unità di misura**.
    - **Lunghezze assolute:**
        - `cm, mm, in`  centimentri, millimentri, pollici
        - `pt` 1/72 di pollice (point)
        - `pc` 12 points (pica)
        - `px` 1 CSS pixel
    - **Lunghezze relative:**
        - `em` dimesione del **font attuale**
        - `ex` altezza della x (carattere più piccolo) del font **attuale**
        - `ch` larghezza dello 0
        - `lh` altezza della riga
        - `vh, vx` percentuale dell’**altezza** o della **larghezza** della **viewport**
        - `rem` dimensione del font definita nel body
        - `fr` unità frazionara sulla base del conenitore
- **Percentuale:** una misura relativa rispetto al contesto circostante (esempio il suo contenitore)
- **Colori:**
    - HTML: `#XXYYZZ`
    - `rgb(x, y, z)`
    - `rgba(x, y, z, alpha)` alpha è un numero

## Device pixel vs CSS pixel

Il **device pixel** è la **più piccola unità dello schermo** attivabile indipendentemente (espressa in DPI o PPI) e questa densità varia moltissimo.

CSS ha dunque definito il **CSS pixel**, unità di misura astratta **pari a 1/96 di pollice**.

N.B. device pixel e CSS èixel non hanno mai un rapporto intero, quindi c’è sempre un arrotondamento, sensibile per basse densità e meno per densità di pixel più elevate.

---

# Proprietà di CSS

La visualizzazione di un documento con CSS avviene identificando lo spazio di visualizzazione di cascun elemnto. **Ogni elemento** è presentato da una scatola (**box**) che ne tiene il contenuto. Le box sono in relazione tra di loro e sono caratterizzate da un flusso e dalla posizione.

## Elementi della box

Una box e’ il **rettangolo più piccolo** che contiene il contenuto dell’elemento, ogni box e il suo contenuto sono indirettamente anche cotenuto della box genitore.

Questi sono gli elementi caratteristici di una box in CSS:

- **Margin**: regione che separa una box dall’altra.
- **Border**: Regione in cui si visualizza il bordo della box
- **Padding**: distanza tra il contenuto e il bordo
- **Content**: regione in cui visualizziamo il contenuto della box.
- **Flusso** (proprietà display):
    - **Flusso blocco:** box poste una sopra l’altra in verticale
    - **Flusso inline:** box poste una affianco all’altra (orizzontale)
    - **Flusso float:** le box sono poste all’interno del contenitore e poi spostate all’estrema sinistra o destra della box padre, lasciando che le restanti le fluttino intorno.

**NB:** gli elementi di HTML hanno nativamente una proprieta’ display settata, bisogna specificarla se si vuole cambiarla. 

Lo utilizzo su div (default: display-block) e span(display-inline).

### Proprieta’ della box

- `padding`→ lenght
- `margin` → lenght
- `color` → color
- `background-color` → color
- `border` → length, type, color
- `box-shadow` → h-distance, v-distance, color

---

# CSS e Page Layout

### Orientamento

- Portrait: verticale
- Landscape: orizzontale

Risoluzione: densità degli elementi visuali in una unità

DPI: dot per inches

PPI: pixel per inches

### Canvas

Il **canvas** e’ l’area virtuale di posizionemanto degli elementi all’inTerno del **DOM** via CSS ed e’ rappresentato da un piano cartesiano con l’asse delle **x** da sx a dx e l’asse **y** dall’alto al basso.

### Viewport

Il **viewport** e’ la parte del canvas che e’ visibile attualmente attraverso lo schermo, dipende dalla dimensione dello schermo o finestra e si muove solo sulle **coordinate positive** del canvas.

La misura principale utilizzata da HTL e CSS e’ il pixel (CSS pixel) e per progettare interfacce responsive utilizzabili anche su dispoitivi mobile utilizzando 

**`<meta name ="viewport" content="width=XXX, intial-scale=YYY">`** 

non sono la misurazione piu’ indicata perche’ rimangono una dimensione fissa che non dipende dalle **modifiche** che puo’ subire la **viewport**.

Quindi e’ sempre consigliabile utilizzare il tag 

**`<meta name ="viewport" content="width=device-width, intial-scale=1.0">`** e misure che non siano in pixel.

### Cosa usare al posto di pixel

- **viewport width (vw):** 1% della dimensione in pixel della larghezza
- **viewport height (vh):** 1% della dimensione in pixel della altezza
- **vmin**: minimo tra **vw** e **vh**
- **vmax**: massima tra **vw** e **vh**

Importante utilizzarlo per creare interfacce responsive che si adattano alla modifica della pagina.

Ultimamente e’ risultato anche il problema della **barra degli indirizzi** che spunta all’interno della visualizzazione del browser nei dispositivi mobile, restringendo l’area di viewport.

Quindi nascono anche le seguenti unita’ di misura

- **svh:** small viewport height
- **lvh:** large viewport height
- **dvh**: dynamic viewport height → dimensione variabile, soluzione ottimale

### Unita’ flex

Lunghezza flessibile (flex) misurata con **fr** che rappresenta una **frazione dello spazio rimasto** nel contenitore.

Una volta escluse dallo spazio del contenitore le componenti con dimensioni non flessibili, si sommano le unita’ fr, si **divide lo spazio rimasto** rispetto a tale somma e si **distribuisce lo spazio rimasto** alle varie componenti in proporzione alla loro frazione.

## Posizione della scatola

- **Posizionamento statico**: default → finisce esattamente nella posizione di flusso
- **Posizionamento assoluto**: setto in maniera arbitraria la box nella posizione specificata (coordinate) indipendentemente dal flusso
- **Posizionamento relativo**: differenza rispetto ad un delta dalla sua posizione naturale
- **Posizionamento fisso**: posta in una posizione fissa indipendentemente dallo scorrimento
- **Posizionamento sticky**: la box viene posta nella sua posizione naturale all’interno del suo cotnenitore, ma durante lo scrolling, questa rimane fussa rispetto al viewport fino a che il contenitore non esce dalla vista.

**Float:** fa slittare la box a sinistra (`left`), destra (`right`), muovendo le altre prensenti nel contenitore per farle posto.

**Top, bottom, left, right:** coordinate della scatola

**Z-index:** posizione della pila di box, quella che ha il valore maggiore e’ posta al di sopra di tutte quelle che hanno un valore inferiore. (per default il background delle box e’ trasparente)

### Colonne

C’e’ anche la possibilita’ di gestire colonne multiple, il contenuto prosegue naturalmente da una colonna all’altra e il numero delle colonne puo’ variare automaticamente a seconda della viewport.

---

# Layout

Il layout e’ l’organizzazione spaziali de;;e componenti di struttura all’interno della pagina.

Layout di pagina standardizzato basato sul concetto di griglia: divido l’area a disposizione in un numero fisso di righe e colonne.

## Proprietà display:

Questa proprietà viene tipicamente modificata negli elementi modellabili come `span` e `div`

Gestisce l’organizzazione della box rispetto a contesto (esterno) e contenuto (interno). Ogni elemento HTML ha un valore di default per la proprieta’ `display` che lo caratterizza. Lo cambiamo solo quando e’ necessario:

- display `block`
- display `inline`
- display `table`
- display `table-row`
- display `table-cell`
- display `list-item`

Il layout di html di defaut 

- display **`grid`**
- display **`flex`**

## Layout float

Utilizzo le proprietà float sugli oggetti che debbono muoversi orizzontalmente. Possible sono fino a tre scatole diverse

```css
#left {
background: red;
float: left;
margin-right: 10px;
}

#center {
width: 100%
}

#right {
background: blue;
float: right;
}
```

## Layout positioning

Posizione in maniera **assoluta** le box nella loro posizione voluta. Possibile, ma complesso usare dei valori proporzionali all’intenro dello spazio disponibile

```css
#first{
position: absolute;
width: 100%
top: 0px;
height: 30px;
background: yellow;
margin-top: 10px;
padding: 10px;
}

#first{
position: absolute;
width: 100%
top: 370px;
height: 30px;
background: yellow;
margin-top: 10px;
padding: 10px;
}

#left {
position: absolute;
top: 60px;
background: red;
margin-right: 10px;
}

#center {
position: absolute;
top: 60px;
left: 27%;
width: 48%;
}

#right {
position: absolute;
top: 60px;
left: 76%;
background: blue;
}
```

## Layout grid

Con `display: grid` si assegna ad un elemento un’organizzazione visuale a griglia, organizzazione per righe e colonne di altezza e larghezza controllabili.

i **figli** di un elemento a cui è assegnato `display: grid` possono essere assegnati ad una o più elementi della griglia in maniera libera ed indipendente dal document order. 

Possono assegnare diverse **altezze** ad ogni **riga** con la proprietà `grid-template-rows` e assegnare **larghezze** diverse as ogni **colonna** con la proprietà `grid-template-columns` . Posso creare spazio tra righe e colonne con la proprietà `gap` .

Ogni figlio dell’elemento grid identifica quali righe e colonne occupa per **posizione:** (`grid-row`  e `grid-coloumn` ) oppure per **nome** `grid-area`).

```css
.container {
width: 100%;
heigth: 400px;
display: grid;
grid-template-areas: "head head head"
 "left center right"
 "foot foot foot";
grid-template-rows: 50px 1fr 50px;
grid-template-colums: 1fr 2fr 1fr; 
}

#first {
grid-area: head;
background: yellow;
padding: 10px;
margin: 0;
}

#last{
grid-area: foot;
background: yellow;
paffing 10px;
margin: 0px;
}

#left {
grid-area: left;
background-color: red;
}

#center {
grid-area: center
}

#right {
grid-area: right;
background-color: blue;
}
```

## Layout flexbox

Con `display: flex` si può assegnare ad un elemewnto un’roganizzazione visuale a contenuti flessibili e che si distribuiscono armonicamente nello spazio disponibile.

L’elemento con `display: flex` impone che i **figli** siano:

- Organizzati per righe o per colonne con `flex-direction` .
- Disposti su più righe o colonne separate oppure forzate su una sola con `flex-wrap` .
- Disposti fianco a fianco oppure distribuiti per occupare tutto lo spazio in maniera omogenea con `justify-content` .

Ogni figlio dell’elemento con `display: flex` :

- Si esapande o restringe quanto srve per occuèare in maniera controllata lo spazio disponibilie con `flex-shrink`  e `flex-grow` .
- Può cambiare di posizioe rispetto al documento con `order` .

```css
.container {
diplay: flex;
flex-direction: row;
flex-wrap: nowrap;
justify-content: space-between;
width: 100%;
}
```

---

# Trasformazioni e Animazioni in CSS

Trasformazioni gewmotriche sulla box una volta che e’ sata completamente definita e generata. Si usa la sintassi `transform:function(paramters);` 

esempi di funzioni

- `translate(), translate3d()` : sposta la scatola
- `scale(), scale3d()` : allarga/rimpicciolisce la scatola
- `rotate(), rotate3d()` : ruot a la scatola
- `skew()` : inclina la scatola

---

# At rules

Le regole precedute da **`@`** , servono per specificare ambiti o meta-regole del foglio di stile.

- **`@import`** permette di importare regole da altri stili.
- **`@charset`** serve per secificare l’encoding.
- **`@namespace`** permette di definire namespace all’intenro di un CSS ed usarli nei selettori.
- **`@page`** serve per definire caratteristiche di margine dell'intera pagina.
- **`@font-face`** permette di specificare i font customizzati da utilizzare .
- **`@media`** descrive il media-type di destinazione per cui un insieme di statement devono essere applicati.
- **`@keyframes`** descrive gli stati di un’animazione.
- **`@layer`** permette di mdoficare l’ordine della cascata.
- **`@container`** fa dipendere le dimensioni degli elementi da quelle dei loro contenitori.

### @font-face

```css
@font-face {
font-family: MyFont;
src: url("https://www.esempio.com")
}

h1 {
font-family: MyFont, sans-serif;
}
```

### @media

```css
@media screeen, projection {
html {
background: #fffe0;
color: #300;
}

body {
max-width; 35em;
margin: 15px;
}
}

@media print {
html {
background: #fff;
color: #000;
}
body {
padding: 1in;
border: 0.5 ppt solid #666; 
}
}
```

## Media queries

Le **media queries** servono per specificare delle regole particolari che vengono attivate nel caso in cui il rapporto usato per visualizzare la pagina web soddisfa particolari vincoli. Tra le varie espressioni utilizzabili, quelle piu’ comuni permettono di realizzare dei **vincoli sulla lunghezza, altezza e colore** supportati da dispositivo.

Tramite il loro uso, si puo’ adottare la presentazione di una pagina web a device differenti senza cambiare il contenuto della pagina.

```css

@media query {
selettore {
statement;
statement;
}
}
```

I linguaggio per fare media queries e’ complesso ed e’ composto di regole separate, collegate da operatori come `and`, `not`, `only` ecc.

- `print and screen`
- `only screen and (max-widthg: 600px)`
- `not speech`

Ci sono piu’ di 30 features usabili nelle media queries, tra cui:

- any-pinter
- aspect-ratio
- color, monochrome
- height, width
- hover
- mex-height, max-width
- min-height, min-width
- orientation
- resolution

# Animazione in CSS

`@keyframes` e’ un blocco di regole per specificare lo stato iniziale, eventuali stati intermedi e lo stato finale di una o piu’ proprieta’ numeriche CSS.

e proprieta’ piu’ importanti dell’animazione:

- `animaton-name`: blocco keyframe da utilizzare
- `animation-delay`: ritardo di partenza
- `animation-duration`: durata dell’animazione
- `animation-iteration-count`: numero di ripetizioni
- `animation-timing-function`: curva di accelerazione

La proprieta’ **animation** accorpa tutte quante le proprieta’.

```css
div {
padding: 25px;
font-size: 130%;
position: relative;
animation-name: mymove;
animation-duration: 2000ms;
animation-iteration: 2;
animation-fill-mode: forwards;
}

@keyframes mymove {
from {
left: 0%;
backfground-color: #FF4444;
}
to {
left: 75%;
backfgound-color: #0044FF;
}
}

#div1 { animation-functiont: linear;}
#div2 { animation-functiont: ease-in;}
#div3 { animation-functiont: ease-out;}

```

### @layer

Organizza le priorita’ tra gruppi di regole (es. components, utilities)  e stabilisce l’ordine tra loro. L’ordine dei layer dipende dalla dichairazione iniziale `@layer components, utilities` 

Le regole nello stesso layer vincono su tutti i layer.

Un utilizzo tipico e’ quello che le utilities superano sempre i components senza aumentare la specificita’ via `!important` .

```css
@layer componets, utilities;

@layer components {
.btn {background: #07a; color:#fff;}
}

@layer utilit {
.btn {background: #d33;}
}
```

### @container

Rende dipendenti le dimensione degli elementi contenuti rispetto alle dimensioni del loro contenitore e non del viewport. Si dichiare un container come `container-type` (inline-seize o size) e se serve, un nome con `container-name`.

I layout sono piu’ riusabili: una card si adatta sia alla pagina di un PC che alla sidebar di un smartphon portrait. Si evitano i layer di specificita: le reogole dentro container seguno la normale cascata.

```css
.card {container-type: inline-size; display: grid;}
.card { grid-template-colums: 1fr;}
.card img {width: 100%; max-width: 240px;}

@container (min-width: 40rem) {
.card { grid-template-columns; 160px 1fr; }
.card img { width: 160px; }
}
```

---

# Variabili e Calcoli aritmetici

La **custom property** e’ una proprieta’ ad hoc con un valore qualunque, inizia sempre con `--` ed e’ usata spesso come variabile locale.

Esempi

- `--the-border: 1px;`
- `--base-color: #111111;`

**:root** e’ un selettore per la pseudo classe del **document element** di HTML, che ha uno scope globale e non viene mai sovrascritto

```css
:root {
--theborder: 1px;
--base-color: #111111;
}
```

**var():** accede al valore di una custom property in qualunque parte del CSS

**calc()**: permette calcoli artimetici abbastanza limitati

```css
#header {
borer-left: var(--the-border);
border-right: calc( var(--the-border) * 2 );
color: calc ( var ( --base-color) *3 );
}
```

MB: Pirche il carattere `-` e’ usato nei nomi CSS, gli operatori artimetici vanno sempre separatri dagli spazi.

---

# Framework CSS

Esitono delle librerie con regole gia’ pronte da essere integrate nel codice senza dover aggiungere quasi nulla.

- Gestione delle differenze di implementazione nei dversi browser nativamente
- Accesso facilitato ad effetti speciali ed animazioni
- Layout responsive nativo

## Twitter Bootstrap

- Suite integrata di classi CSS omogenizzata per testi, immagini, form ecc
- Gestione di layout responsive
- Feature di presentazione come tab, barre di ricerca, cards
- **Modello posizionale** delle box **basato su divisori del 12** (cosi da permettere 2, 3, 4, 6, 12 box ben disposte all’interno di un contenitore.
    - Ogni elemento occupa una porzione di 1,2,…,12 dodicesime del contenitore, qualsiasi esso sia.
    - Sono predefinite classi per le colonne `col-{szie}-{12esimi}`  ad esempio `col-xs-6` il quale occupa meta’ della largezza del cotnenitore per scermi piccoli.
- Definisce 4 classi di schermi predefiniti, anche sono naturalmente definibili altri con delle **@media_queries** apposite:
    - xs: extra small → smartphone
    - sm: small → tablet
    - md: medium → laptop
    - lg: large → schermi full HD 16/9
- Classi JS standardizzate e facilemente utilizzabili.

## Responsive web design

Si parla di progettazione web responsive quando si cerca di ottimizzare l’esperienza di utilizzo su tutti i device su cui viene presentato. Le caratteristiche ricerate sono:

- **facilita’ di lettura** della pagina web
- Minimizzazione di **ridimensionamento**, **scrolling** e **pannellazione**

Gli elementi necessari per ottenere una pagina weeeb responsive sono:

- Griglia fluida e organizzatasu quantita’ proporzionali alla dimensione dello schermo (dimensioni relative e percentuali, non fisse)
- Immagini flessibili: dimensionate dal contenitore
- uso di **@media query**: per presentare diversmente la pagina su device e display diversi.
    - Solitamente si pensa precendetentemente al mobile-first, ovvero si parte da una progettazione epr schermi piu’ p[iccoli e si utilizzano media-queries utilizzando la proprieta’ di `mix-width`

### Unita’ di misura responsive

- `%` layout fluido
- `rem` font e spaziature
- `vw / vh` hero, sezioni full-screen
- `fr` grid
- `clamp()` tipografi responsive
