[[UNIBO_ricky/secondo_anno/Tecnologie Web/Appunti/Tecnologie Web|← Tecnologie Web]]

Date: February 2, 2026
Created by: Riccardo Marchesini
Last updated time: February 11, 2026 2:19 PM

- Si descriva il funzionamento dell'Event Loop in JavaScript. In particolare, si spieghi la differenza tra Macrotask (es. `setTimeout`) e Microtask (es. `Promise`), e come il browser gestisce la priorità di esecuzione tra i due.

Data la natura single-threaded del motore di JS, il codice viene eseguito seguendo l’ordine della priorità delle varie istruzioni. Le istruzioni più semplici, come esecuzione di funzioni sincrone, cicli, assegnamento di variabili e calcoli aritmetici fanno parte del call stack e vengono eseguiti subito. Istruzioni che potrebbero causare il blocco del codice, come le Promise, si chiamano Microtasks e vengono eseguite dopo aver esaurito il call stack. Istruzioni come setTimeout, azioni sul DOM, callback risolte, operazioni di I/O e richieste di rete fanno parte delle Macrotasks e vengono eseguite dopo aver esaurito le Microtasks.

- Si illustri l'evoluzione della gestione asincrona in JavaScript: dai problemi del 'Callback Hell', passando per le Promise, fino alla sintassi `async/await`. Quali vantaggi porta quest'ultima in termini di leggibilità e gestione degli errori?

Per eseguire del codice in maniera asincrona in JS ci sono vari metodi, uno dei quali sono le funzioni Callback. Con questo paradigma, una funzione accetta un’altra funzione come argomento, la quale viene eseguita in maniera asincrona rispetto alla prima.

```jsx
function GetOne(par1, (two) => {
	// codice 1
	GetTwo(par2, (three) => {
		// codice 2
		GetThree(par3, (four) => {
			// codice 3
		});
	});
});
```

In questo esempio, le funzioni vengono eseguite una dopo l’altra, il che funziona, ma il codice è poco leggibile e manutenibile. Ognuna funzione ha un callback al suo interno, che chiama il callback successivo.

Un altro paradigma sono le Promise. Questo modulo permette di comunicare al motore di esecuzione che una funzione deve essere eseguita in maniera asincrona, e permette di definire cosa fare nel caso di successo o fallimento di tale funzione. In questo modo se una lettura I/O o una richiesta di rete fallisce, il programma può non interrompere la sua esecuzione ma stampare un messaggio di errore ed eventualmente riprovare.

```jsx
let promise = new Promise((resolve, reject) => {
	if (operationSuccesfull)
		resolve("Task successful")
	else
		reject("Task unsuccessfull")
)};
```

Questo approccio è molto più facilmente leggibile e manutenibile.

Un terzo paradigma sono le chiamate `async`/`await`, le quali permettono di definire delle funzioni asincrone senza cambiare il loro corpo, rendendo la loro implementazione più facile. Le funzioni marcate con “`async`” ritornano sempre una Promise, anche se non scritto esplicitamente, caso in cui ritornano il loro normale valore di ritorno, dentro a una Promessa. In entrambi i casi, chi chiama la funzione dovrà usare `.then()` o `await` per leggere il valore di ritorno, perché il valore non è disponibile immediatamente, ma è "chiuso" dentro il contenitore Promessa. Se all’interno di una funzione `async` viene scritta una istruzione marcata con “`await`”, l’esecuzione di tale funzione si bloccherà e ritornerà alla funzione che l’ha chiamata, o comunque allo scope genitore. Questo vuol dire che la chiamata `await` farà parte delle Microtasks rispetto che al call stack. Il codice dentro la funzione `async`, dopo l’istruzione `await`, può essere considerato come dentro un blocco `.then()`, ovvero verrà eseguito solo se l’istruzione `await` avrà successo. Nel caso in cui non avrà successo, la funzione `async` ritornerà una Promessa fallita. L’uso di `async`/`await` permette anche la gestione degli errori con `try`/`catch`, gestendo eccezioni asincrone come se fossero sincrone.

```jsx
function asyncFunc() {
	return new Promise((resolve) => {
		// code
	)};
		// codice eseguito se la promessa è risolta
}

async function1(data) {
	await asyncFunc(data);
	return asyncFunc;
}
```

- “Si definisca il concetto di Closure in JavaScript e si fornisca un esempio pratico di utilizzo (es. incapsulamento o factory function). Si spieghi inoltre la differenza di scoping tra `var`, `let` e `const`.”

La Closure di una funzione è il suo ambiente di esecuzione, salvato quando termina la sua prima chiamata, il quale viene salvato per le operazioni future su quella stessa funzione.

Per esempio:

```jsx
function makeAdder(x){
	return function(x, y){
		return x+y;
	}
}

let add5 = makeAdder(5);

console.log(add5(2)); // 7
```

Il seguente codice stampa “7” perché chiamando makeAdder(5), la funzione è terminata e ha:

1. salvato il suo ambiente di esecuzione, dove x = 5, nella sua Closure;
2. ritornato il suo primo valore di ritorno, ovvero la funzione che esegue x + y.

Quando viene chiamato “add5(2)”, viene chiamata la funzione interna di makeAdder, la quale ha già x = 5 come contesto. makeAdder è una Factory function perché ritorna un’altra funzione.

Applicando quasi la stessa logica, le variabili in JS possono essere dichiarate definendo il loro scope. `var` definisce una variabile nel suo scope e anche fuori da eventuali blocchi if/for. `let`  e `const`, invece, sono definite e accessibili solo all’interno del loro scope. `const` non permette la sua riassegnazione del suo riferimento ma solo la modifica del suo valore, e.g., se nasce come booleano rimarrà un booleano, ma è permesso cambiare il suo valore tra `true` e `false`.

- Si spieghi il CSS Box Model e la differenza tra `content-box` e `border-box`. Successivamente, si descrivano i vantaggi del layout Flexbox rispetto ai metodi tradizionali (float/position) per la gestione di layout monodimensionali.

Il CSS Box Model è un paradigma di design del front-end, dove ogni elemento è considerato un rettangolo composto da 4 aree concentriche: `content`, `padding`, `border`, e `margin`. Con la proprietà `border-box` la `width` di un elemento comprende `padding`, `border` e `margin`. Con la proprietà `content-box`, il default, il valore `width` si applica solo al content, rendendo difficile la gestione di più elementi tra di loro.
Il vantaggio di `Flexbox` risiede nella capacità di gestire con facilità le sue varie proprietà, soprattutto in relazione ad altri elementi. Si possono ordinare più elementi tramite la proprietà `order`, senza modificare l’HTML; si può modificare lo spazio massimo che può occupare, tramite `flex-grow`; si può gestire il suo allineamento con il resto del codice tramite `align-items` e il suo contenuto interno (`content`) con `justify-content`.

- Qual è il ruolo del Virtual DOM in React e come contribuisce alle performance dell'applicazione? Si descriva brevemente il processo di *Reconciliation* (Diffing).

Il ruolo del Virtual DOM è quello di eseguire operazioni di diffing, ovvero di rilevazione dei cambiamenti dei componenti dell’applicazione, ma molto più velocemente che facendo multiple query per interrogare il DOM reale dell’applicazione. Questo permette a React di sapere velocemente quali componenti aggiornare e quali no.

- Si spieghi la motivazione che ha portato all'introduzione degli Hooks in React (rispetto ai Class Components). Si descriva il funzionamento di `useEffect` e come questo sostituisca i metodi del ciclo di vita come `componentDidMount` e `componentDidUpdate`.

Gli Hooks in React permettono di creare dei componenti usando una sintassi più semplice, evitando di chiamare i lifecycle-methods come `componentDidMount` e `componentDidUpdate`, ma chiamando `useEffect()` per gestire tutte le proprietà e i cambiamenti di un componente, ed è eseguita dopo ogni render. L’array di dipendenze `[]` decide se simulare il mount, update o unmount. Gli Hooks definiscono i componenti tramite le funzioni di JS senza dover usare le classi come i Class Components e permettono di definire dei componenti riutilizzabili. 

- In un'applicazione React, cos'è il Prop Drilling e quali soluzioni architetturali (es. Context API, Redux) possono essere adottate per risolvere questo problema? Si descriva il concetto di 'Single Source of Truth'.

In un’applicazione React, il Prop Drilling è un fenomeno che si verifica quando uno stato dev’essere passato da un componente genitore a un figlio, attraverso multipli gradi di parentela. Questo causa una sintassi “annidata”, difficile da leggere e codice lento, come succede per il callback hell. La Context API permette di definire un contesto comune a tutto il modulo JSX, in modo che il componente che deve ricevere lo stato lo possa leggere come un valore “globale”.

- Si definisca il concetto di Middleware in Express.js. Qual è la firma tipica di una funzione middleware e qual è il ruolo fondamentale della funzione `next()`? Si fornisca un esempio di utilizzo (es. gestione errori o autenticazione).

Un middleware in Express.js è un modulo che fa parte della middleware-chain, ovvero la sequenza di moduli che interagiscono con la richiesta passata dal client, per eventualmente ritornargli un valore o effettuare una modifica allo stato del server/database.

```jsx
app.use('/cs', (req, res, next) => {
	// codice del middleware
	.next() // passaggio della richiesta al middleware successivo per il prossimo step dell'eleaborazione
};
```

Nel primo parametro del middleware è specificata la route a cui deve rispondere, ovvero a quale richiesta del client, tra quelle disponibili, deve rispondere. Per definire una funzione di gestione errori in una middleware-chain, va definita con 4 parametri, il primo dei quali è “err”.

```jsx
app.use((err, req, res, next) => {
	// code
)};
```

Questa funzione risponderà alle eccezioni sollevate dagli altri middleware.

- Si confrontino i database Relazionali (SQL) con quelli Documentali (NoSQL come MongoDB). Si discutano i concetti di Schema-less, Scalabilità Orizzontale vs Verticale e il Teorema CAP (in relazione a MongoDB).

In un database relazionale i dati devono essere omogenei rispetto alla tabella in cui risiedono, ovvero tutti i record devono avere gli stessi campi e preferibilmente niente campi vuoti. Questo permette una gestione molto strutturata e prevedibile dei dati, la quale permette di effettuare query complicate e inter-tabellari (join) molto facilmente, in quanto il database sa perfettamente cosa sta andando a leggere. Richiedere certi dati da due tabelle separate automaticamente crea una terza tabella con i dati accumulati, la quale a sua volta ha una forma standard ed è facilmente traversabile. I database non relazionali, come MongoDB, usano l’approccio Schema-less, in quanto i dati all’interno di un database non seguono uno schema predefinito ma possono avere campi tutti diversi. Questo approccio è utile quando i dati che gestiamo sono molto eterogenei e mutabili fra di loro, ad esempio un post su un social network può essere un sondaggio, un’immagine, un testo, o una combinazione. Inoltre, può avere più o meno commenti e altre proprietà. Gestire questa eterogeneità in un database relazionale vorrebbe dire avere decine di tabelle solo per la gestione dei post, tutte necessariamente collegate tra di loro e la quasi certezza di avere un sacco di campi vuoti. In un database non relazionale, un post può essere salvato così come, con il suo contenuto e numero di commenti che può essere completamente diverso dagli elementi che ha accanto. Le “tabelle” in MongoDB, per esempio, sono chiamate “collezioni”, e definiscono dei parametri generali sugli elementi che vi appartengono, come la gestione degli identificativi univoci. Query inter-tabellari in un database non relazionale sono molto lente perché richiedono di gestire una grande quantità di dati eterogenei e poco prevedibili, spesso dovendo generare elementi nuovi solo per accorparne due diversi, quando in un database relazionale si sarebbe creata una sola tabella di join contenente tutti i dati richiesti. Un database non relazionale è più facilmente scalabile orizzontalmente perché i dati non dipendono tra di loro così tanto come in un database relazionale. Un post può risiedere in una collezione/database con tutte le proprietà che gli servono, come i suoi commenti, già accorpati dentro quello stesso elemento. In un database relazionale questo avrebbe richiesto una sub-query al db dei commenti, il quale si potrebbe trovare molto lontano dal db dei post.

MongoDB si posiziona nel Teorema CAP principalmente come un sistema CP. In una configurazione standard con i Replica Set, MongoDB garantisce la Strong Consistency (consistenza forte) effettuando tutte le letture e le scritture sul nodo Primary.

La Availability viene sacrificata in caso di partizione di rete o guasto del nodo Primary: in questo scenario, il sistema diventa temporaneamente indisponibile per le operazioni di scrittura finché i nodi rimanenti non completano l'elezione di un nuovo Primary.

Se invece lo sviluppatore sceglie esplicitamente di abilitare le letture dai nodi Secondary, il sistema passa a un modello di Eventual Consistency, privilegiando la velocità di lettura e la disponibiltà a scapito della consistenza immediata del dato.

- Si spieghi cos'è la Aggregation Pipeline in MongoDB. Si descrivano almeno tre stadi comuni (es. `$match`, `$group`, `$lookup`, `$project`) e il loro scopo nell'elaborazione dei dati.

L’Aggregation Pipeline di MongoDB è la sequenza di operazioni presenti all’interno di una query, effettuate lato server sui dati richiesti. Questo approccio è simile ai middleware di Express, dove l’utente esegue una semplice richiesta a una route, e il server fa passare i dati tra vari middleware/operazioni della query fino a che non si ottiene il risultato ottenuto. `$match` permette di filtrare i dati inizialmente, simile a `WHERE` in SQL. Questo riduce i dati con cui si sta lavorando. `$group` permette di raggruppare i dati tramite delle proprietà per poi eseguire delle operazioni su questo gruppo, simile al `GROUP BY` in SQL. `$lookup` permette di eseguire una join con un’altra collezione, e `$project` di rimuovere dei campi tra quelli che verranno passati all’operazione successiva.

- Si elenchino e si descrivano brevemente i vincoli fondamentali dell'architettura REST (es. Client-Server, Stateless, Cacheable, Uniform Interface). Perché il vincolo 'Stateless' è cruciale per la scalabilità?

In un architettura client-server REST, il server è state-less, ovvero non mantiene lo stato del client tra le sue varie richieste. Ogni richiesta deve essere fatta ex-novo, con tutti i parametri di autenticazione/autorizzazione ripetuti. Questo permette un’architettura distribuita lato server in cui non è necessario mantenere lo stesso stato per tutti gli utenti tra i vari server, un’operazione che potrebbe essere molto costosa e lenta. Questo approccio vincola l’utente e i server a definire un linguaggio comune con cui parlare, perché l’utente potrebbe non parlare due volte con lo stesso server (tranne che se uso la proprietà sticky session). Alcuni degli standard comuni sono: HTTP per la formattazione delle richieste, MIME per la definizione dei tipi di contenuto, URI per l’identificazione delle risorse.

- Si descriva la semantica dei principali metodi HTTP (GET, POST, PUT, PATCH, DELETE). In particolare, si definiscano i concetti di Idempotenza e Sicurezza (Safety) e si classifichino i metodi citati in base a queste proprietà.

Questi metodi sono i vari tipi di richiesta HTTP che può essere fatta da un client verso un server. Essi possono essere sicuri e/o idempotenti. Un metodo sicuro cambia lo stato del server, mentre un metodo è idempotente se la stessa richiesta effettuata più volte non altera lo stato del server. Tutti i metodi sicuri sono anche idempotenti.
Tra quelli menzionati, i metodi idempotenti sono: GET, PUT e DELETE. I metodi non idempotenti sono: POST e PATCH, i quali non sono neanche sicuri.

- Qual è la limitazione principale di RDF/RDFS che ha reso necessaria l'introduzione di OWL? Si forniscano esempi di costrutti logici presenti in OWL (es. disgiunzione, transitività, restrizioni di cardinalità) che non sono esprimibili in RDFS.

OWL introduce una gestione più granulare delle risorse che non è disponibile in RDF/RDFS. La disgiunzione permette di definire due classi i cui elementi possono appartenere a solo una di loro. La transitività permette di definire tre classi con proprietà transitiva: se A è una sottoclasse di B e B è una sottoclasse di C, A è una sottoclasse di C. Le restrizioni di cardinalità permette di limitare il numero di elementi di una classe a un certo numero.

- Si spieghino i principi dei Linked Data. Qual è il ruolo degli URI e dei vocabolari standard (come FOAF o Dublin Core) nell'interoperabilità semantica del Web?

Il termine Linked Data definisce un insieme di best practices per pubblicare contenuti strutturati sul web. Questi principi sono:

- Usare URIs come nomi e identificatori per le risorse;
- Usare HTTP URIs in modo che si usi una gerarchia standardizzata per la loro risoluzione;
- Gli URIs dovrebbero ritornare informazioni utili;
- Includere collegamenti ad altri URIs in modo che le persone possano scoprirle.

I vocabolari standard nel semantic web permettono di standardizzare i predicati in un’espressione, per esempio, RDF, nel semantic web. Usando un riferimento a uno standard comune di cosa vuol dire “scrivere”, non si creano ambiguità durante la lettura e interoperabilità di tale espressione RDF.

- Si analizzi il seguente frammento di codice React e si spieghi perché non funziona come atteso o quale bug potrebbe presentare.
    
    ```jsx
    function Counter() {
      const [count, setCount] = useState(0);
    
      const handleClick = () => {
        setCount(count + 1);
        setCount(count + 1);
        setCount(count + 1);
        console.log(count); // Cosa stampa qui?
      };
    
      return <button onClick={handleClick}>{count}</button>;
    }
    ```
    

Il problema di questo snippet di codice è l’uso di `setCount()`, il quale è asincrono per cui tutto il blocco di chiamate verrà eseguito alla fine del codice, rendendo l’output alla fine imprevedibile. `console.log()` ritornerà il valore iniziale. 

- Si spieghi il vincolo HATEOAS nell'architettura REST. In che modo l'invio di controlli ipermediali (link) nella risposta del server contribuisce a ridurre l'accoppiamento (*loose coupling*) tra client e server?

Il vincolo HATEOAS impone che il client scopra le azioni possibili tramite link ipermediali contenuti nella risposta JSON/XML. Questo permette al client di essere più indipendente dal server, e poter seguire la propria logica piuttosto che dipendere da quella del server e incorrere in errori di compatibilità.

- Si descriva la differenza semantica tra i metodi HTTP `PUT` e `PATCH`. Si discuta inoltre l'impatto di questa scelta sull'idempotenza della richiesta e sull'efficienza del trasferimento dati in caso di risorse di grandi dimensioni.

PUT sostituisce l’intera risorsa, mentre PATCH definsice dei campi specifici da sostituire. Quest’ultimo permette di risparmiare risorse durante il trasferimento, ma non è idempotente come PUT, per via del fatto che i campi potrebbero essere cambiati dall’ultimo metodo PATCH chiamato.

- Si spieghi il funzionamento del meccanismo di Event Delegation in JavaScript. In che modo sfrutta la fase di *Bubbling* degli eventi e quali sono i vantaggi in termini di prestazioni e gestione dinamica del DOM rispetto all'assegnazione di listener singoli?

L’event delegation in JS è un paradigma per cui quando si ha una serie di elementi figli di un unico elemento genitore, se si deve collegare una funzione listener ai figli, la si può collegare all’elemento genitore. Per un listener di click, si può identificare l’elemento figlio clickato con “event.target”. Il componente figlio cattura ancora l’evento, ma lo trasmette all’elemento genitore che possiede la logica della funzione. La funzione viene eseguita e il risultato è ri-passato all’elemento figlio che è stato originariamente clickato. Questo permette di semplificare il codice e risparmiare memoria, anche aggiungendo figli all’elemento genitore.

- Si descriva il concetto di Temporal Dead Zone in relazione alle variabili dichiarate con `let` e `const`. Si confronti questo comportamento con l'Hoisting delle variabili `var` e si spieghi come questa differenza aiuti a scrivere codice più robusto.

In JS, le dichiarazioni di variabili `let` e `const` vengono spostate all’inizio del loro scope tramite un processo chiamato hoisintg, per permettere un’esecuzione più coerente del codice. Se cerco di leggere una variabile non ancora inizializzata, riceverò un errore. Sulle variabili `var` viene fatto l’hoisting ma vengono inizializzate con `undefined`. Accedervi non ritornerà un errore per sé, ma `undefined`. E’ preferibile ricevere un errore perché dà più informazioni sul contesto del codice, mentre `undefined` potrebbe essere causato da altri bug.

- Si illustri il processo di Reconciliation in React. Perché l'algoritmo di *diffing* si basa sull'assunzione che elementi di tipo diverso producano alberi diversi e qual è l'utilità pratica della prop `key` nella gestione delle liste?

In React, se un componente cambia tipo, non viene incluso nell’operazione di diffing ma viene semplicemente sostituito completamente. Due elementi diversi non avranno quasi mai contenuto uguale.
La prop `key` è utile nella gestione delle liste per evitare di usare gli indici come identificativo dei componenti, i quali sono soggetti al cambiamento dell’ordine della lista.

- In React si preferisce quasi sempre la composizione rispetto all'ereditarietà. Si descriva come i 'Children' e i 'Fragment' permettano di costruire interfacce modulari e si spieghi perché l'ereditarietà classica dei componenti è considerata una pratica sconsigliata.

`props.children` permette a un componente di funzionare da “contenitore” generico senza dover conoscere in anticipo cosa conterrà. Questo facilita la creazione di layout che possono ospitare qualsiasi tipo di contenuto, rendendo il componente riutilizzabile.
`Fragment <>...</>` permette di restituire a un componente più elementi HTML, senza doverli includere in un elemento genitore, come un div, risparmiando memoria e complessità.
L’ereditarietà è sconsigliata perché rende i figli troppo dipendenti dai padri: una modifica al padre può modificare gli attributi del figlio rompendo il codice.

- Si descriva come il browser risolve i conflitti tra regole CSS contrastanti attraverso la Cascata. Si spieghi in particolare la gerarchia tra l'origine degli stili (UA, Autore, Utente), la specificità dei selettori e l'ordine di dichiarazione.

Senza ripetere quello che ho già detto prima sul punteggio dei selettori, si dice “Cascata” perché le proprietà CSS di un elemento HTML derivano (anche) “a cascata” dai suoi elementi genitori. Inoltre, lo stile in linea vince sempre sullo stile separato.

- Si spieghi il principio della URI Opacity. Per quale motivo un client non dovrebbe tentare di interpretare la struttura interna di un URI per dedurre informazioni sull'organizzazione dei dati nel server?

Perché l’URI non è affidabile, potrebbe essere stato riscritto tramite URI rewriting, o potrebbe essere stato accorciato tramite un URI shortener, o potrebbe cambiare se non è un URI permanente.

- Si descriva cosa accade quando si tenta di accedere a una proprietà su un primitivo (es. `"test".length`) e come il motore JavaScript gestisce temporaneamente questa operazione.

La variabile di cui si è tentato di accedere alla proprietà viene temporaneamente convertita a un oggetto del tipo relativo alla proprietà richiesta, ovvero uno tra String, Boolean o Number. La variabile viene riportata al suo stato primitivo dopo la chiamata del metodo.

- Si illustri il funzionamento del sistema di moduli CommonJS utilizzato in Node.js. In particolare, si spieghi il ruolo dell'oggetto `module.exports`.

Il sistema di moduli CommonJS permette di esportare specifiche variabili e/o funzioni da un modulo, in modo che quando verrà importato da un altro modulo, sarà visibile solo ciò che è stato esportato e non l’intera logica.

- Si descriva la struttura fondamentale di una tripla RDF. Quali sono i tre elementi che la compongono e quali tipi di nodi (URI, letterali o blank nodes) possono occupare la posizione di "Soggetto", "Predicato" e "Oggetto"?

Oggetto può essere solo un blank node o letterale, il Predicato deve essere solo un URI e il Soggetto può essere URI o un blank node.

- Si spieghi come il browser risolve i conflitti tra regole basandosi sull'origine dello stile (User Agent, Autore, Utente) e sull'ordine di dichiarazione nel codice.

Se due regole hanno la stessa specificità, entrano in gioco l’origine dello stile e l’ordine di dichiarazione. In ordine da quello con più priorità: Autore (il nostro codice CSS), l’utente (estensioni, font personalizzati) e user agent (stili predefiniti del browser). Se due regole hanno anche la stessa origine, viene selezionata l’ultima regola dichiarata.

- Si spieghi il ruolo fondamentale della funzione `next()` all'interno di una catena di middleware in Express. Cosa accade se un middleware non termina la richiesta (es. con `res.send`) e non chiama la funzione `next()`?

`next()` invia la richiesta al middleware successivo, a patto che ce ne sia uno. Se la richiesta non è terminata e non viene chiamato il middleware successivo, la richiesta va in timeout.

- Si descriva la differenza tra le proprietà FunctionalProperty e InverseFunctionalProperty in OWL. Si fornisca un esempio logico per spiegare come il Reasoner utilizzi queste definizioni per identificare due risorse come la stessa entità.

Una FunctionalProperty definisce una proprietà che per un dato soggetto può essere assegnata a un solo oggetto. Una InverseFunctionalProperty agisce come chiave unica dall’oggetto al soggetto.
e.g., se le risorse A e B hanno la stessa InverseFunctionalProperty, sono la stessa risorsa/entità.

- Si descriva cosa accade durante il processo di Reconciliation in React quando il framework rileva che un elemento ha cambiato tipo (ad esempio da un `<div>` a un `<p>`). Qual è l'impatto sull'intero sotto-albero di componenti sottostante?

Se un elemento genitore ha cambiato tipo, React ricarica tutto il sottoalbero sottostante, smontando e rimontando tutti gli elementi. Non si preoccupa di controllare le differenze perché sarebbe troppo costoso e, nel caso di cambio di tipo, è molto probabile che dei cambiamenti nel sottoalbero siano stati effettuati. Tutti i componenti vengono riportati al loro stato iniziale, definito durante la loro dichiarazione.

- Si spieghi la distinzione tra Shadow DOM e Light DOM nel contesto dei Web Components. In che modo lo Shadow DOM permette di risolvere il problema dei conflitti di stile CSS globali all'interno di una pagina complessa?

Usando uno Shadow DOM, lo stile e markup di ogni componente è inaccessibile dall’esterno, rendendo il componente indipendente e il suo comportamento/aspetto più prevedibile. Usando un Light DOM, il markup e lo stile di ogni componente è accessibile da fuori, il che permette di avere più controllo sullo stile globale del documento e traversare il documento tramite comandi come querySelector.

- Si descriva la differenza concettuale tra URI e URL. Qual è il ruolo dello *scheme* e dell'*authority* all'interno della struttura di un identificatore di risorsa?

L'URI è un identificatore generico di una risorsa; l'URL è un sottoinsieme che identifica la risorsa tramite il suo meccanismo di accesso (posizione). Il parametro scheme in un URL definisce il protocollo che si sta usando, come `HTTPS` o `FTP`. L’authority definisce il dominio di gerarchia del percorso che stiamo leggendo.

- Si spieghi cosa accade quando il parser HTML incontra un tag `<script>` senza attributi `async` o `defer`. In che modo l'esecuzione sincrona di JavaScript influenza il caricamento e il rendering della pagina da parte del browser?

Un tag `<script>` senza attributi `async` o `defer` rende sincrono il codice all’interno dello script, eseguendolo ancora prima che il DOM sia caricato. Invece con `async` viene interrotto il parsing per eseguirlo appena è pronto, mentre con `defer` viene eseguito quando il caricamento è terminato (DOMContentLoaded). Con `async` l’ordine di esecuzione non è garantito mentre con `defer` sì.

- Si spieghi la differenza tra un elemento con `display: block` e uno con `display: inline`. Come cambia il comportamento di questi elementi in termini di interruzioni di riga e di applicazione delle proprietà di larghezza (*width*) e altezza (*height*)?

Un elemento `display: block` può cambiare `height` e `width` mentre un elemento `display: inline` non può. Gli elementi `display: block` non possono stare uno accanto all’altro in una riga, ma verranno riportati nella riga sottostante.

- Si descriva la differenza tra il passaggio di variabili per valore e per riferimento in JavaScript. Cosa succede se si assegna un oggetto esistente a una nuova variabile e si modifica una sua proprietà?

Il passaggio di variabile per riferimento assegna alla nuova variabile, appunto, un riferimento alla “vecchia” variabile passata. Questo comporta che ogni cambiamento alla nuova variabile verrà eseguito anche sulla vecchia. Passare una variabile per valore copia semplicemente il valore da una variabile a un’altra. Di solito tipi primitivi sono passati per valore e gli oggetti sono passati per riferimento.

- Si descriva il ciclo di vita di un modulo caricato tramite `require` in Node.js. Per quale motivo, se un modulo viene richiesto più volte all'interno della stessa applicazione, il codice al suo interno viene eseguito una sola volta?

Se un modulo viene richiesto più volte all'interno della stessa applicazione, il codice al suo interno viene eseguito una sola volta perché il modulo caricato tramite `require` in Node.js è caricato in modo statico e salvato nella cache `require.cache`, quindi ogni modulo che ne avrà bisogno accederà alla stessa istanza. Questo permette di salvare memoria e computazione. Il modulo viene salvato in una funzione wrapper che permette la consistenza delle variabili da un utilizzo a un altro. 

- Si descriva la struttura di un'applicazione Express basata su Middleware. Come viene garantito l'ordine di esecuzione delle funzioni e quali sono le differenze tra un middleware applicato globalmente (`app.use`) e uno applicato a una rotta specifica?

La struttura di un'applicazione Express basata su Middleware comprende diverse rotte, definite in base al metodo HTTP e alla richiesta specifica. Un middleware definito con un metodo HTTP specifico si chiama route/rotta. Ad esempio, una rotta definita con `app.get` risponderà solo alle richieste GET della rotta specifica, come GET ‘/users’. Una rotta definita con `app.use` risponderà a qualsiasi metodo HTTP usato per chiamare la rotta specificata. Quando un client interroga una rotta, diversi middleware possono elaborare la risposta, inoltre a quello che ha direttamente interrogato. Questo permette una divisione più granulare e organizzata e indipendente della logica server-side dell’applicazione. Posso definire un middleware che non risponde a nessuna rotta, non specificando una rotta nella sua firma. Quest’ultimo potrà essere chiamato solo tramite next(). Stessa cosa per i middleware di gestione degli errori, definiti con 4 parametri e nessuna rotta.

- Si descriva il ruolo del Reasoner (ragionatore) nel contesto del Web Semantico. In che modo le regole definite in RDFS (come la gerarchia delle classi) permettono di derivare nuove triple RDF che non erano state inserite esplicitamente nel dataset originale?

Il Reasoner permette di, appunto, ragionare, sulle proprietà degli elementi del database, per andare oltre la semplice proprietà principale. Per esempio, se faccio una query chiedendo tutte le macchine, e ho delle macchine che fanno parte di “macchine sportive”, sotto-classe di “macchine”, il reasoner sarà in grado di restituire anche le macchine sportive, mentre una semplice query RDF è limitata agli elementi che appartengono direttamente alla classe “macchine”.

- Si illustri l'utilità del tag `<template>` nel contesto dei Web Components. Per quale motivo il contenuto all'interno di un template è considerato "inerte" fino a quando non viene clonato e inserito nel DOM?

Il tag `<template>` permette di definire una struttura predefinita per i miei componenti, in modo da rendere prevedibili e immutabile i loro campi. Dato che il template è comune per più componenti, quelli che vengono inizializzati con esso sono dei semplici scheletri fino a che non gli viene dato un valore iniziale, come definire un oggetto: quando viene dichiarato ha tutti i campi necessari, ma finché non lo inizializzo, questi campi sono vuoti/valori spazzatura.

- Descrivi le differenze strutturali tra markup interno ed esterno, spiegando come il markup esterno utilizzi l'indirezione per collegarsi al contenuto.

Il markup interno deve applicarsi agli elementi tramite tag incorporati nel documento, i quali spesso diventano difficili da leggere e gestire. Il markup esterno si collega agli elementi tramite puntatori, come i selettori di CSS, rendendo la gestione dello stile più leggibile/gerarchica e facilmente organizzabile.

- Definisci il concetto di metamarkup e spiega come permetta di fornire regole di interpretazione o estendere il significato del markup stesso.

Il metamarkup è un linguaggio di "alto livello" il cui scopo non è marcare direttamente un testo, ma definire le regole, la sintassi e i vincoli di altri linguaggi di markup. In sostanza, è un linguaggio per costruire linguaggi. Il metamarkup fornisce lo schema logico che stabilisce come i tag debbano essere interpretati e organizzati. Senza di esso, un parser non saprebbe se un tag `<titolo>` è valido o se può stare dentro un tag `<paragrafo>`. Un esempio di un linguaggio di metamarkup è SGML.

- Spiega la differenza fisica tra lo spazio colore additivo (RGB) e quello sottrattivo (CMYK), specificando come vengono interpretati i contributi di colore per ottenere il bianco e il nero in entrambi i modelli.

In uno spazio colore additivo, usato negli schermi, i colori vengono sommati a partire da zero (bianco) dando più o meno energia a dei led dei 3 colori principali (RGB); mentre in uno spazio sottrattivo, spesso usato per la stampa e i coloranti, i colori vengono sottratti a partire dal valore massimo (nero), spesso usando dei filtri che catturano certe frequenze di colore.

- Definisci l'unità di misura "CSS Pixel" e spiega perché non esiste un rapporto intero costante con i pixel fisici del dispositivo (Device Pixel).

Il CSS Pixel è un’unità di misura convenzionale, definita per rendere più prevedibile lo sviluppo di componenti su schermi di diverse dimensioni. Un CSS Pixel misurerà esattamente 1/96esimo di un pollice su qualsiasi schermo. Non esiste un rapporto intero costante con i pixel fisici del dispositivo perché la dimensione fisica di un pixel su uno schermo dipende dalla loro densità. In uno schermo con una densità di pixel più bassa un pixel sarà più grande, mentre in uno schermo con una densità più alta un pixel sarà più piccolo. 

- Illustra il vantaggio dell'utilizzo di `@container` rispetto alle classiche `@media queries`, con particolare riferimento alla riusabilità dei componenti come le "card".

`@container` è una at-rule (una regola che dice a CSS come comportarsi), la quale permette di definire delle regole CSS su dei contesti di contenimento. Le regole vengono applicate rispetto alla dimensione del genitore dell’elemento selezionato, a differenza delle media queries, le quali applicano le regola CSS in base alla dimensione del viewport dove si trova l’elemento. Permette anche di gestire più componenti alla volta, finché rispettano le condizioni definite nelle regole container, rendendo il codice più riutilizzabile come quando si devono gestire molte cards uguali, su schermi diversi.

- Definisci le tre relazioni fondamentali all'interno di un tesauro: gerarchica, preferenziale (o sinonimica) e associativa.

La gerarchia definisce il legame gerarchico lessicale tra due elementi, come “quercia” è più in basso rispetto ad “albero”. La relazione preferenziale definisce un termine unico usato per raggruppare più elementi, come “gatto” e “leone” raggruppati in “felini”. La relazione associativa indica quale termine usare tra più **sinonimi** (es. tra "finesettimana" e "weekend", ne scegli uno come "preferito").

- Spiega cos'è la reificazione in ambito RDF e come permetta di attribuire metadati (come provenienza o freschezza) a una singola tripla facendola diventare il soggetto di un'altra tripla.

La reificazione permette di trattare una tripla come se fosse una risorsa (un individuo). Invece di limitarsi ad affermare un fatto, si crea un 'nodo' che rappresenta l'intera tripla, permettendo di usarla come soggetto di altre triple per aggiungere informazioni come la provenienza, la fiducia o la freschezza del dato.

- Descrivi il funzionamento di una funzione "Generator" in JavaScript, spiegando il ruolo della parola chiave `yield` e del metodo `next()` nel controllo del flusso di esecuzione.

Le funzioni Generator in JS permettono di definire una funzione che può essere bloccata e sbloccata a comando in particolari punti, usando il comando next(). Per esempio, posso definire un contatore infinito che esegue una iterazione solo quando viene chiamato il comando next():

```jsx
function *infinite() {
	let index = 0;
	
	while (true) {
		yield index++;
	}
}

const generator = infinite();
console.log(generator.next()); // 1
console.log(generator.next()); // 2
console.log(generator.next()); // 3
```

- Elenca almeno tre responsabilità che devono essere gestite obbligatoriamente lato server (e non client) per motivi di sicurezza o integrità dei dati, come le business rules critiche o la gestione delle API key.

Le business rules critiche, la gestione delle API key e la permanenza dei dati e storage.

- Quali sono le tre parti che compongono obbligatoriamente un documento SGML e qual è la funzione della "Reference Concrete Syntax" se la dichiarazione SGML è assente?

Le tre parti che compongono obbligatoriamente un documento SGML sono: la definzione delle regole, la quale specifica quali caratteri possono essere usati, la sintassi adottata e i limiti di memoria del parser; la definizione del DOCTYPE, dove vengono stabiliti quali tag sono ammessi, la loro gerarchia e le regole di nidificazione; e la definizione dell’istanza, che rappresenta l'applicazione pratica delle regole strutturali al contenuto informativo. La funzione della Reference Concrete Syntax è fornire un set di regole “fallback” dove ricade il documento se non è definito nessun set di regole SGML personalizzato. 

- Descrivi le differenze tra markup procedurale, descrittivo e metamarkup, fornendo un esempio per ciascuna tipologia.

Un markup procedurale definisce come il codice deve interpretare il testo, definendo elementi come “a capo”, “spazio” e “nuova pagina”. Il markup descrittivo definisce il ruolo dei vari elementi come “titolo” e “descrizione”. Il metamarkup, come SGML, definisce un set di regole standard per definire un linguaggio di markup.

- Cosa rappresenta la sigla `#PCDATA` all'interno di un documento XML e perché viene definita come "Parsed" Character Data?

`#PCDATA` definisce l’effettivo testo, ovvero senza tag, metatag, eccetera, che il codice deve elaborare. Si chiama “Parsed Charachter Data” perché il codice deve scannerizzare (parse) il testo per caratteri speciali come inizio di tag o altre entità.

- Illustra come viene calcolato il punteggio di un selettore CSS tramite la tupla `(a, b, c, d)` e spiega perché una comparazione gerarchica differisce da una semplice somma matematica.

Nella tupla `(a, b, c, d)`, il valore “a” rappresenta la presenza o meno di stili inline. Se ci sono, il suo valore diventa 1 e gli elementi `b, c, d` successivi non vengono calcolati. Se il valore di `a` non è 1, si controlla `b`, il quale conta il numero di selettori ID. `c` conta il numero di selettori di classe presenti, mentre `d` conta il numero di tag elementi, come `h1`.

- Spiega come le proprietà `justify-content` e `align-items` interagiscono con l'asse principale (main axis) e l'asse trasversale (cross axis) a seconda del valore di `flex-direction`.

Se `flex-direction` viene definito con un valore `row` o `row-reverse`, l’asse principale di `justify-content` diventa l’asse orizzontale, delle righe. Viceversa con le proprietà `column` e `column-reverse`.

- Descrivi le differenze tra le unità `vh`, `svh`, `lvh` e `dvh`, spiegando la problematica legata alla barra degli indirizzi sui dispositivi mobili che ha portato alla loro introduzione.

vh originariamente definiva la dimensione del viewport dinamicamente in base alla visibilità dell’UI del browser. Questo causava tutti gli elementi che ne dipendevano a cambiare dimensione in base alla direzione di scrollimento dell’utente. Per risolvere questo comportamento sono stati introdotti `svh` e `lvh`. `svh` prende la dimensione del viewport quando la UI del browser è visibile, `lvh` prende la dimensione del viewport quando la dimensione del browser è invisibile. Con l’introduzione di questi nuovi attributi, `vh` è diventata semplicemente la dimensione massima del viewport, mentre `dvh` si comporta come si comportava all’inizio `vh`, ovvero dinamicamente.

- Descrivi l'architettura di un'applicazione AJAX, evidenziando come la presenza del "motore AJAX" tra client e server cambi il flusso di aggiornamento della pagina rispetto a un'applicazione web tradizionale.

AJAX, Asynchronous JSON and XML, è un paradigma di programmazione per cui il client riceve in modo asincrono e potenzialmente disordinato i dati JSON e XML che richiede al server. Questo meccanismo è applicato anche nel parziale aggiornamento delle pagine, richiedendo solo i frammenti JSON e XML necessari.

- Spiega la relazione tecnica tra `exports` e `module.exports` e chiarisci perché riassegnare direttamente la variabile `exports` (es. `exports = function...`) non esporta correttamente il contenuto del modulo.

`exports` è la keyword per importare moduli in Nodejs. E’ sincrono e importa un unico oggetto contenente le varie funzioni che il modulo ha deciso di esportare usando `module.export`. Riassegnare la variabile `exports` non esporta correttamente il modulo perché rompe il collegamento a `module.export`, e `require` sarà vuota.

`import` e `export` (senza uguale) sono le keyword dei moduli ES6, più moderni. Il processo è asincrono e si può specificare quale codice si vuole importare, contrariamente ai moduli di Nodejs. Si possono usare i moduli ES6 in Nodejs specfiicandolo nel package.json.

- Analizza la differenza semantica tra i codici di risposta `201 Created`, `204 No Content`, `401 Unauthorized` e `403 Forbidden` nel contesto di un'API RESTful.

`201` indica che la risorsa è stata creata ed è tipicamente il risultato di un’operazione di POST. `204` indica che la risorsa non c’è ma l’operazione ha avuto successo; a differenza di `404`, il quale indica che l’operazione non ha avuto successo (probabile errore di formattazione della query o è stato assunta una gerarchia/schema che non riflette quella del database del server). `401` indica che l’utente non si è ancora autenticato e includerà sempre un header www-authenticate. `403` indica che l’utente si è autenticato ma non ha l’autorizzazione necessaria ad accedere alla risorsa specificata.

- Descrivi come il sistema PICS ha introdotto il concetto di etichettatura semantica per filtrare i contenuti web e perché questo modello differisce dai sistemi di filtraggio basati su domini fissi.

Il sistema PICS permette di identificare le risorse in base al tipo di contenuti sensibili che contengono, il che porta a un filtraggio più granulare rispetto a contrassegnare l’intero dominio.

- Qual è il ruolo dell'attributo `@context` in un documento JSON-LD e come permette di mappare chiavi brevi (come "name") a URI univoci (come quelli del vocabolario FOAF)?

L'indirezione offerta da `@context` permette di trasformare una chiave breve in un URI globale e univoco. Questo avviene attraverso due meccanismi principali:

1. Dichiarazione dei prefissi: Si definisce un'abbreviazione per un intero vocabolario (es. `foaf` per `http://xmlns.com/foaf/0.1/`);
2. Mappatura dei termini: Si collega una chiave specifica a un'estensione di quel prefisso.
- Spiega a quali specifiche finalità di indicizzazione rispondono rispettivamente lo standard Dublin Core e il vocabolario SKOS (Simple Knowledge Organization System).

Lo standard Dublin Core risponde alla necessità di dare una definizione standard ai termini come Creator, Subject e Date per facilitare l’interoperabilità tra sistemi diversi. Il vocabolario SKOS si occupa di digitalizzare sistemi di organizzazione delle informazioni come tesauri tramite tuple RDF.

- In che modo Angular, React e Vue gestiscono il routing?

Angular gestisce il routing in modo nativo e centralizzato tramite `@angular/router`, un modulo integrato che definisce le rotte come oggetti di configurazione separati dalla UI. Il sistema è imperativo e basato su classi, permettendo di bloccare o autorizzare la navigazione prima che il componente venga creato grazie a guardie e resolver, gestendo così i dati e i permessi a un livello superiore rispetto ai componenti.

React non include un router nel proprio core e si affida a librerie come React Router, dove il routing è trattato in modo dichiarativo come un componente invisibile che fa parte dell'albero della UI. In questo approccio, il router monitora l'URL e decide quale componente renderizzare dinamicamente, integrandosi perfettamente con gli hook come `useEffect` per gestire i dati solo dopo che la "pagina" è stata montata.

Vue adotta una soluzione ufficiale chiamata Vue Router che funge da ponte tra la filosofia centralizzata di Angular e quella flessibile di React. Le rotte sono definite in una configurazione principale ma si integrano con la reattività dei singoli componenti, consentendo di gestire la navigazione sia tramite componenti dedicati come `<router-view>` sia tramite logiche globali che sfruttano il sistema di transizioni e i cicli di vita del framework.