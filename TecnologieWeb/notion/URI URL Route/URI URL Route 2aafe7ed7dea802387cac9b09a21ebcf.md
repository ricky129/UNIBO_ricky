# URI/URL/Route

Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: January 24, 2026 4:12 PM

# URI/URL

## Proprietà

### Locator e names

- **Locator (URL)**: sintassi che contiene informazioni univoche su dove trovare una risorsa, e.g., indirizzo di rete;
- **Names (URN)**: sintassi che permette una etichettatura permanente di una risorsa, indipendentemente dalla sua posizione. Può essere locator dato il giusto contesto.

### Criteri di design

- **Trascribilità**: usano pochi o nessun carattere speciale per permettere la facile trascrizione;
- **Identificazione, non interazione**: gli URL devono identificare la **risorsa** (espressa tramite un sostantivo) e non l'**azione** (verbo) che si intende compiere su di essa;;
- **Gerarchia**: spazi di nomi organizzati gerarchicamente:
    - :
    - /
    - ?
    - #
- **Sintassi**: `scheme: [// authority] path [? query] [# fragment]`.
    - `scheme:`:  identifica il **protocollo o il meccanismo** da usare per accedere alla risorsa. Esempi comuni sono `http`, `https`, `ftp`, `mailto`, `file`;
    - `//`: indica che la parte successiva dell'URI è una componente `authority` (come `www.esempio.com`). È l'authority (ad esempio, il sistema DNS per i domini web) che gestisce uno spazio dei nomi gerarchico. Se lo schema non prevede un'authority (come `mailto:`), il `//` non si usa;
    - `authority`: definisce l’organizzazione gerarchica dello spazio dei nomi a cui sono delegati i nomi (che possono essere ulteriormente delegati), divisa in: `- authority = [userinfo @] host [: port]`.
    - `path`: ciò che garantisce univocità alla risorsa all’interno dell’authority specificata;
    - `query`: ulteriore specificazione della risorsa, di solito questi sono parametri passati all’URI per specificare un risultato dinamico, tipicamente ha la forma:
    `nome1 = valore1&nome2=valore+con+molte+parole`;
    - `fragment`: indiviua una risorsa secondaria/associata/dipendente dalla risorsa primaria.
- **Caratteri ammessi**:
    - **non riservati**: alfanumerici e alcuni caratteri di punteggiatura privi di ambiguità;
    - **riservati**: caratteri che hanno un significato sintattico speciale e servono come delimitatori per separare le diverse componenti dell'URL (es. `:`, `/`, `?`, `#`, `@`, `&`, `=`);
    - **escaped**: caratteri speciali, vanno specificati con un codice: %2F → /.

## Route

### Managed route

Il server associa ogni URI ad una risorsa attraverso il file system o attraverso una computazione (framework):

```jsx
var router = require("express").Router();
function getName(req, res) {
	res.send("<p>Fabio</p>");
}
function getEmail(req, res) {
	res.send("fabio.vitali@unibo.it");
}
router.get("/name", getName);
router.get("/email", getEmail);
app.use("/css", express.static('css'))
```

| URI della richiesta | Risorsa restituita |
| --- | --- |
| [http://www.example.com/name](http://www.example.com/name) | <p>Fabio</p> |
| [http://www.example.com/email](http://www.example.com/email) | [fabio.vitali@unibo.it](mailto:fabio.vitali@unibo.it) |
| [http://www.example.com/css/style.css](http://www.example.com/css/style.css) | contenuto del file css/style.css |

### File-system route

Il server associa la radice della parte path a una directory del file system locale, molto semplice e classico:

![image.png](URI%20URL%20Route/image.png)

### URI ref

Un **URI Reference** è un identificatore che non specifica l'intero percorso, ma si appoggia a un **Base URI** per essere risolto in un indirizzo assoluto. Generalmente, l'URI di base coincide con l'URL del documento che contiene il riferimento; pertanto, un link come `pippo.html` all'interno di `http://www.sito.com/uno/due/pluto.html` diventerà automaticamente `http://www.sito.com/uno/due/pippo.html`.

Questa astrazione garantisce una maggiore flessibilità durante lo sviluppo e la migrazione dei sistemi. Poiché il riferimento è relativo, il sito può cambiare protocollo (ad esempio nel passaggio da **HTTP** a **HTTPS**) o dominio senza che sia necessario aggiornare manualmente ogni singolo collegamento interno, a patto che la gerarchia delle risorse rimanga coerente.

![image.png](URI%20URL%20Route/image%201.png)

![image.png](URI%20URL%20Route/image%202.png)

### Lo schema FILE

Dà accesso al file system locale, del computer su cui gira il browser. Non girano applicazioni server-side, nessuna connnessione HTTP. 

- Sintassi: `file://host/path [# fragment]`, la parte `host` può essere eliminata se si tratta di `localhost`.

### Lo schema DATA

Schema non gerachico, che non fa riferimento ad una risorsa, tutti i dati della risorsa sono inseriti nell’URI vero e proprio. Non attivo una nuova connessione HTTP separata, non c’è nessun ulteriore calcolo su di esso.

- Sintassi: `data:[<media type>][;base64],<data>`.
    - `data:`: indica l’inizio dell’URI;
    - `<media type>`: media type registrato presso IANA;
    - `;base64`: codifica del dato;
    - `<data>`: contenuto dell’URI, e.g. link a un’immagine.

## Content Delivery Network (CDN)

Rete fortemente distribuita di server commerciali che collaborano tra loro per distribuire in maniera omogenea contenuti di grande successo senza inutili duplicazioni di occupazione e trasmissione di file. Sfrutta anche la cache delle macchine utente e dei nodi intermedi della rete. Viene usato anche dagli aggiornamenti di Windows, di Linux, le iso di Linux, dei file di installazione dei videogiochi, le librerie di codice, i siti web. Diverse parti dello stesso URI si trovano quasi sempre su nodi del CDN diversi. Questo è fondamentale per parlare di risorse (che sopravvivono a cambiamenti di organizzazione interna) piuttosto che di file e processi (che sono fortemente dipendenti dall’organizzazione interna del sistema).

Non posso modificare direttamente la tua pagina Notion. Tuttavia, ho preparato gli appunti richiesti estratti dalle slide, a partire da "URL permanenti" fino alla fine. Puoi copiarli e incollarli nella tua pagina.

Ecco gli appunti:

## URL Permanenti

La persistenza nel web è garantita da schemi che separano l'identità di una risorsa dalla sua posizione fisica attuale.

- **Meccanismo di Astrazione**: Gli schemi come i **PURL** (Persistent URL) agiscono come un livello intermedio; non puntano direttamente a un file su disco, ma a un database di risoluzione che "mappa" l'URI logico (permanente) sull'URL fisico (variabile). Questo permette di spostare la risorsa tra server o domini diversi senza
rompere i link esistenti;
- **Ruolo dei Resolver**: Un servizio di risoluzione (come `purl.archive.org`) riceve la richiesta e consulta una tabella di lookup per determinare la destinazione finale;
- **Dereferenziazione (Server-side)**: In questo scenario, il server agisce come un proxy. Riceve la richiesta per l'URL virtuale, recupera internamente il contenuto dall'indirizzo
fisico e lo invia al client. Il client non viene mai a conoscenza dell'indirizzo reale della risorsa, garantendo il massimo isolamento;
- **Redirezione (Client-side)**: Il server comunica al client che la risorsa si è spostata. Per i link permanenti, si dovrebbe preferire il codice **HTTP 301 (Moved Permanently)**, che indica ai motori di ricerca di aggiornare i propri indici. Il codice **302 (Found)** è invece usato per spostamenti temporanei.

---

## URI Rewriting

L'**URI Rewriting** è una tecnica lato server che consiste nel mappare un URI visibile (pubblico) su un URL fisico interno, applicando un insieme di regole di trasformazione definite nella configurazione del web server. Questo processo avviene in modo trasparente per l'utente, che continua a vedere l'indirizzo originale nella barra del browser.

> Esempio pratico: L'indirizzo http://example.com/Argomento viene trasformato internamente in http://example.com/wiki/index.php?title=Argomento per permettere allo script PHP di processare la richiesta.
> 

### Vantaggi Strategici

L'adozione del rewriting offre benefici fondamentali per la gestione a lungo termine di un sito web:

- **Occultamento dell'implementazione**: protegge l'infrastruttura nascondendo tecnologie specifiche (es. estensioni `.php`, `.jsp` o nomi di cartelle di sistema), rendendo più difficile l'individuazione di potenziali vulnerabilità;
- **Longevità degli URI**: consente di creare sistemi di nomi indipendenti dal software utilizzato; se la tecnologia sottostante cambia, le regole di rewriting vengono semplicemente aggiornate per puntare ai nuovi file, mantenendo validi i link esistenti;
- **Semantica e Struttura**: permette di esporre informazioni significative riguardanti la gerarchia del sito invece di esporre la logica tecnica, migliorando sia l'esperienza dell'utente che l'ottimizzazione per i motori di ricerca (SEO).

### **URL Template**

Definisce una sintassi per pattern di URL che utilizzano segnaposto da personalizzare via applicazione. Sono usati spesso nelle descrizioni di API e nei framework Javascript per gestire il routing.

- **Template**: `https://api.example.com/users{/id}{?q, lang}`;
- **Dati**: `{ "id": 42, "q": "bologna", "lang": "it" }`;
- **Espansione**: `https://api.example.com/users/42?q=bologna&lang=it`;
- **Funzionamento**: Non è un redirect; l'applicazione genera l'URL completo applicando direttamente le sostituzioni.

### **URI Shortener**

Servizi come bit.ly o t.co nati per creare URL molto brevi partendo da URL lunghi, particolarmente utili per piattaforme con limiti di caratteri come Twitter.

- funzionano tecnicamente come un rewriter, nello specifico tramite un redirect;
- associano un nome breve e opaco (es. `https://bit.ly/Tw2425`) all'URL esteso originale.

### **application/x-www-form-urlencoded**

È un'estensione della codifica URI applicata anche ai dati trasmessi via HTTP, come nel body di una richiesta POST.

- i codici non alfanumerici sono sostituiti dalla sequenza `%HH` (esadecimale);
- gli spazi vengono sostituiti dal carattere `+`;
- i nomi dei campi sono separati dal carattere `&`;
- il valore è separato dal nome del campo dal carattere `=`;
- viene utilizzato comunemente nella parte query di un URI o nel body di form inviati con metodo POST.

### **IRI (Internationalized Resource Identifier)**

Mentre gli URI standard utilizzano solo caratteri ASCII a 7 bit, gli IRI (RFC 3987) forniscono una sintassi per includere caratteri internazionali (UCS-4), permettendo l'uso di alfabeti non latini.

- non tutti i caratteri UCS-4 sono ammessi, ad esempio i codici di controllo sono esclusi;
- il funzionamento degli IRI è strettamente legato ai nomi di dominio internazionalizzati (IDN).

### **IDN (Internationalized Domain Name)** e Rischi di **IDNA**

Lo standard IETF (RFC 5890) permette di registrare domini in lingue diverse dall'inglese includendo caratteri non ASCII di Unicode. Tuttavia, questo espone al rischio di **attacchi via omografi**.

- molti caratteri latini sono visivamente indistinguibili da caratteri cirillici o greci (come A, B, E, O, P);
- i malintenzionati possono registrare domini visivamente identici a siti noti per fare spoofing (es. "paypal.com" con la 'a' cirillica);
- per mitigazione, molti registri non accettano domini che mescolano caratteri provenienti da script diversi.

### **CURIE (Compact URI)**

I CURIE permettono di esprimere in forma compatta famiglie di URI che condividono lo stesso prefisso, riducendo lunghezza e rischio di errori.

- utilizzano la sintassi obbligatoria `[prefix:curie]`;
- il prefisso viene associato a un URI assoluto tramite meccanismi come i namespace XML;
- il CURIE viene espanso nell'URI completo (es. `[dom:doc1]` diventa `http://www.dominio.com/doc1`).

### **Linked Data** e **Linked Open Data (LOD)**

Modello proposto da Tim Berners-Lee nel 2009 per rendere disponibili dati strutturati in rete accessibili a umani e software. Una collezione di Linked Data deve soddisfare quattro criteri:

- usare URI per identificare gli oggetti;
- usare HTTP URI affinché gli oggetti siano referenziabili;
- fornire informazioni utili (es. in formato RDF) quando l'URI è dereferenziato;
- includere link ad altri URI per migliorare la scoperta di informazioni correlate;
- i **Linked Open Data** sono rilasciati sotto licenza aperta per favorire la trasparenza e il riutilizzo.