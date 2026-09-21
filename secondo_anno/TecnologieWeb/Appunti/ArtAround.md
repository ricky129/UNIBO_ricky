[[UNIBO_ricky/secondo_anno/TecnologieWeb/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 26, 2025
Prof: Vitali
Created by: Riccardo Marchesini
Last updated time: April 1, 2026 5:08 PM

Il deploy va fatto sul docker delle macchine di dipartimento. Il museo deve essere capace di modificare alcune parti dell’app a proprio piacimento: dev’essere un’app dinamica che si può adattare a qualsiasi tipo di museo. Per il front-end solo vanilla js e nessun framework per i componenti. Non consegnare `node_modules/`. 

Progetto 18-27 inizialmente

Quanto scritto in nero, salvo esplicite eccezioni, deve essere considerato
requisito OBBLIGATORIO per TUTTE LE consegne.
• Le frasi scritte in arancione si riferiscono a servizi relativi alle parti di estensione del progetto, e sono obbligatorie solo per chi ritiene di partecipare ai progetti estesi.
• Le frasi in verde corrispondono a vincoli obbligatori introdotti solo per le
esigenze del progetto universitario, non necessari o opportuni in un prodotto vero per il mercato esterno.
• Le frasi in blu sono esempi, e non specifiche di progetto.

Diverso modo di spiegare i quadri in base all’utente

Google AI Studio:

[](https://aistudio.google.com/usage?project=gen-lang-client-0228193075&tab=rate-limit&timeRange=last-28-days)

apertura applicazioni diverse → scelta del museo → form.

due container diversi marketplace navigator.

# App cliente

1. scelta del museo;
2. scrive nome guida o **18-33:** crea una nuova guida;
3. form nuova guida (processato dall’AI):
    1. livello di esperienza;
    2. età;
    3. interessi,
    4. tempo…
4. comincia la guida (interfaccia diversa per prof e studente e cliente)
    - prof:
        - può vedere cosa stanno chiedendo gli studenti, il loro livello/lunghezza, può cominciare/mandare avanti/indietro/terminare;
        - swipe (click per pc) per cambiare tra propria guida e lista studenti;
        - **18-33**: mappa di dove sono gli studenti.
    - studente può solo ascoltare, chiedere, alzare la mano;
    - cliente può fare tutto.

# App staff

- login con username = nome del museo e password 1234;
- gestione delle opere sulla piantina.

# Marketplace

in old/ c'é il codice che c'era precedentemente sulla macchina, che funzionava con handlebars. la nuova pagina del marketplace, devo fare il file index, con i parametri circondati da {{ }}, poi uno script.js che carica il template a runtime, cosi: const Handlebars = require("handlebars") ;
const fs = require('fs').promises ;
const templateDir = global.rootDir + "/tpl/" ;
exports.generate = async function(template, data) { var doc = await fs.readFile(templateDir + template, 'utf8') let ready = Handlebars.compile(doc) let d = ready(data); return d } , poi un file script index.js che associa il template al file index, cosi: app.get('/', async function (reg, res) { let sitename = req.hostname.split('.')[0] res.send(await template.generate('index.html', { host: req.hostname, site: sitename
})); })
. In questo modo posso interrogare il db sui diversi musei (anche se alla fine ne popolerd solo uno come da specifiche), e caricare i dati nei segnaposto di handlebars

## File di codice sorgente collegati al progetto ArtAround

> [!example] Implementazione frontend e stili di ArtAround (matricola 0001244051)
> ### Pagine Web dell'Applicazione
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/index.html|0001244051/index.html]] — Homepage del portale museo ArtAround
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/chat.html|0001244051/chat.html]] — Interfaccia chat e guida interattiva per visitatori e studenti
> 
> ### Fogli di Stile CSS e Livelli di Esperienza
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/assets/css/base.css|assets/css/base.css]] — Foglio di stile principale e variabili globali
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/assets/css/chat.css|assets/css/chat.css]] — Stile dedicato al box di conversazione chat
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/assets/css/level1.css|assets/css/level1.css]] — Livello 1: layout semplificato per bambini/principianti
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/assets/css/level2.css|assets/css/level2.css]] — Livello 2: layout intermedio per visitatori generici
> - [[UNIBO_ricky/secondo_anno/TecnologieWeb/htmlcss/0001244051/assets/css/level3.css|assets/css/level3.css]] — Livello 3: layout avanzato/esperto per studiosi e docenti