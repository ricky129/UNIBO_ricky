[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: November 27, 2025
Prof: Vitali
Created by: Riccardo Marchesini
Last updated time: January 30, 2026 8:31 AM

### Obiettivi

Separation of concerns, incapsulamento, intercambiabilità del codice, load on demand.

I moduli si scambiano variabili tramite `export` e `import`.

# Interpolazione e template HTML

Spesso viene usata una pagina priva di contenuti ma completa dal punto di vista grafico, in cui vengono inseriti elementi detti **placeholders**, che verrano sostituiti con i return dei metodi asincroni. Sinitassi speciale per distinguerli dal contenuto normale. Per generare codice HTML ricorro a linguaggi di programmazione classici (e.g., C, Java), che possono generare problemi di disambiguità sintattica:

- Stringhe molto lunghe e con ritorni a capo interni;
- Sovrapposizioni tra l'uso di alcuni caratteri (ad esempio, le virgolette) sia
nel linguaggio di programmazione (delimitatori di stringa) sia nel linguaggio destinazione (delimitatori di valori di attributi);
- Facilità di interpolazione (cioè di embedding di variabili della computazione in posizioni speciali del template).

Usando i **template literals**, le variabili devono essere presenti nel momento in cui le uso per l’interpolazione. Un’alternativa è cambiare il prototipo di un oggetto prima che una variabile arrivi, e assegnare a questo campo cambiato la nuova variabile.

**Handlebars.js**, estensione di Mustache.js che permette di accedere agli oggetti annidati dentro alle variabili da interpolare e creare delle strutture di codice usando blocchi testuali (if, while…).

In alternativa, posso usare dei frameworks.

# Componenti

Angular, React e Vue nascono come motori di interpolazione di variabili. 

- Un componente è un insieme anche complesso di codice dotato di senso compiuto, autonomo, autosufficiente e incapsulato;
- Il nuovo modello di web vede le applicazioni come costruzioni di molteplici componenti indipendenti che scambiano tra loro
informazioni;
- Ogni componente si preoccupa di gestire:
    - la propria visualizzazione (ad esempio, un frammento anche molto complesso di HTML e appositi frammenti di CSS);
    - Il proprio modello di interazione con l'utente (ad esempio, definendo eventi e callback in maniera appropriata);
    - Il proprio meccanismo di interazione e scambio dati con altri componenti e con l'ambiente generale dell'applicazione (ad esempio fornendo strutture dati e/o manipolando il markup e permettendo ad altri componenti di inserire la loro visualizzazione al proprio interno).

A ogni custom element associo un piccolo template che si occupa di creare la renderizzazione di questo custom element tramite l’interpolizzazione del template tramite custom element. Avviene nel **Virtual DOM**, ovvero una copia identica del DOM, faccio tutte le interpolazioni e sostituizioni dentro a questo VDOM, e quando ho finito aggiorno il DOM reale con queste modifiche. Dispendioso di memoria e computazione.

Tramite il **binding** posso collegare delle parti del DOM ad altre in modo che l’aggiornamento sia legato tra di loro. Non c’è un’opinione fissa generale su quale sia il migliore metodo di binding.