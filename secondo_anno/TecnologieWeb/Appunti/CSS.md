[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: January 29, 2026 11:20 AM

# CSS e tipografia occidentale

Posso usare l’attributo `keep-with` per imporre a un blocco di rimanere attaccato al blocco successivo, al posto che venire separato su due colonne o altro.

Da evitare vedove (righe con pagina/paragrafo vuoto dopo), orfani (opposto) o flyspeck (orfani ma una sola parola al posto che una intera riga orfana).

## Tipometria

- **Unità assolute**
    - **Point** (pt): definito come 1/72 di un pollice: 0.35 or 0.37 mm
    - **Pica** (pc): definito come 12 punti o 1/6 di un pollice: 4.21 mm
    - **Millimetri** (mm)
    - **Inch** (in): 1 pollice = 25.4 mm
- **Unità relative**
    - **Em**: la dimensione del carattere attuale. E.g., Se la dimensione corrente è
    12pt, allora 1em = 12pt. Si usa ancora per em space and em dash.
    - **En**: Metà di 1 em. Se la dimensione corrente è 12pt, allora 1en = 6pt.
    - **Ex**: la distanza tra la baseline e la altezza mediana, ovvero l'altezza
    di una x minuscola (x-height).

![image.png](CSS/image.png)

# Spazi colore

RGBA aggiunge a RGB l’opacità del colore definito. Gli spazi colore sottrattivi come CMYK funzionano sottraendo una certa percentuale di questi colori dall’intero spazio colore, per definire un nuovo colore.

## Appunti sparsi 15/09/2025

Il device pixel è definito come la minima unità dello schermo, dipende dalla densità dello schermo, non può essere usato come regola precisa.

Il CSS pixel è un'unità di misura **astratta** e **logica** che serve a rendere il layout indipendente dalla risoluzione hardware del dispositivo, garantendo che un elemento appaia della stessa dimensione visiva su schermi diversi.

### **flex**

- **box**: le box sono poste l’una sopra l’altra in successione verticale;
- **inline**: le box sono poste l’una accanto all’altra in orizzontale;
- **float**: le box sono poste all’interno del contenitore e poi spostate all’estrema sinistra o destra della box (vedi esempio: [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es1Float.html|es1Float.html]]);
- **flexbox**: layout flessibile unidimensionale (vedi esempi pratici: [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es1DisplayFlex.html|es1DisplayFlex.html]] e [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es7CardLayout.html|es7CardLayout.html]]).

Il **margine** è la distanza tra i vari elementi mentre **padding** è la distanza tra l’elemento e il bordo della pagina.

Il documento HTML viene **convertito in un DOM** prima di essere mostrato all’utente.

---

# Proprietà CSS

## Unità di misura basate su canvas e viewport

• **small viewport height (svh)**: minima altezza possibile: l'altezza dello schermo quando la barra degli indirizzi è visibile;
• **large viewport height (lvh)**: massima altezza possibile: l'altezza dello schermo quando la barra degli indirizzi è invisibile;
• **dynamic viewport height (dvh)**: altezza variabile: uguale a svh o lvh a seconda che la barra degli indirizzi sia visibile o invisibile.
• Esistono anche le versioni per larghezza ma mi sembrano meno usate: dvw, lvw, svw.
Suggerimento: usate sempre unità di viewport per creare layout responsive che si adattano alla dimensione dello schermo o della finestra.
Usate **vmin** e **vmax** per adattare il layout sia all'uso in modalità portrait sia all'uso in modalità landscape.

## Flex

Dimensione con unità fr che rappresenta una frazione dello spazio rimasto nel contenitore.

e.g. voglio una colonna larga il 20% della larghezza disponibile, una che prende i 2/3 dello spazio rimanente e una che prende 1/3 dello spazio rimanente.

```css
.mygrid {
	display: grid;
	grid-template-columns: 20% 2fr 1fr;
}
```

## Display

Gestisce come si posizionano le box una rispetto all’altra. **default per tutti i tag**, da modificare solo span e div.

- Proprietà principali:
    - display: block;
    - display: inline;
    - display: table;
    - display: table-row;
    - display: table-cell;
    - display: list-item.
- Il modo più semplice e definitivo per nascondere un elemento è:
    - display: none;
- Oppure potete fare sparire la scatola esterna tenendo quelle interne:
    - display: contents;
- O, infine, ci possiamo fare del layout complesso:
    - display: grid;
    - display: flex.

## File di codice sorgente collegati

> [!example] Esercizi pratici su CSS, Posizionamento e Flexbox
> ### Posizionamento e layout base (htmlcss/es4 e base)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es1.html|htmlcss/es1.html]] — Esercizio introduttivo su struttura e stili HTML/CSS
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es2.html|htmlcss/es2.html]] — Esercizio su selettori e regole CSS
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4.html|htmlcss/es4.html]] — Layout e box model
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es3/es4.html|htmlcss/es3/es4.html]] — Esercizio su stili e formattazione
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es1Float.html|es4/es1Float.html]] — Posizionamento tramite float e clear
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es2Relative.html|es4/es2Relative.html]] — Posizionamento relativo (position: relative)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es3Absolute.html|es4/es3Absolute.html]] — Posizionamento assoluto (position: absolute)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es4Fixed.html|es4/es4Fixed.html]] — Posizionamento fisso rispetto alla viewport (position: fixed)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es4/es5Sticky.html|es4/es5Sticky.html]] — Posizionamento ancorato allo scroll (position: sticky)
> 
> ### Flexbox e Card Layout (htmlcss/es5)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es1DisplayFlex.html|es5/es1DisplayFlex.html]] — Introduzione a Flexbox: display flex e contenitori
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es2FlexDirection.html|es5/es2FlexDirection.html]] — Direzione degli assi: flex-direction (row, column)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es3JustifyContent.html|es5/es3JustifyContent.html]] — Allineamento asse principale: justify-content
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es4AlignItems.html|es5/es4AlignItems.html]] — Allineamento asse trasversale: align-items
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es5FlexProperties.html|es5/es5FlexProperties.html]] — Proprietà avanzate flex-grow, flex-shrink e flex-basis
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es6FlexWrap.html|es5/es6FlexWrap.html]] — Gestione del wrapping su più righe: flex-wrap
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/es5/es7CardLayout.html|es5/es7CardLayout.html]] — Implementazione completa di un Card Layout responsive
> 
> ### Esercitazioni esame su CSS (0001244051)
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/css-ex1.html|0001244051/css-ex1.html]] — Esercizio CSS 1: selettori e specificità
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/css-ex2.html|0001244051/css-ex2.html]] — Esercizio CSS 2: layout a griglia e flexbox
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/css-ex3.html|0001244051/css-ex3.html]] — Esercizio CSS 3: media queries e responsive design
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/css-ex4.html|0001244051/css-ex4.html]] — Esercizio CSS 4: animazioni e transizioni
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/esercizi/css-ex5.html|0001244051/css-ex5.html]] — Esercizio CSS 5: pseudo-classi e pseudo-elementi
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/tema/css.html|0001244051/tema/css.html]] — Pagina tematica di approfondimento su CSS