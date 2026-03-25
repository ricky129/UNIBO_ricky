# HTTP

HTTP è un protocollo per la comunicazione **client-server** generico e **stateless**, utilizzato per lo scambio di documenti sul web e nelle applicazioni distribuite.

- **Client-server**: il client attiva la connessione richiede dei servizi. Il server accetta la connessioni e nel caso in cui il client rispecchia diversi criteri, verrà riconosciuto dal server, il quale risponderà alla richiesta, al termine di questa so chiude la connessione.
- **Generico**: HTTP è indipendente dal formato dati con cui vengono trasmesse le risorse. Può funzionare per documenti HTML come per vinari, eseguibili o altre strutture meno complesse.
- **Stateless**: il server non è tenuto a tenere traccia delle informazioni tra una connessone e la successiva. Il client è tenuto a ricreare da zero il contesto necessario al server per rispondere.

# Connessione HTTP

Una connessione HTTP è compost da una seie di **richeste** e le corrispondenti **risposte**.

Le connessioni sono persistenti grazie a :

- **Pipelining**: trasmissione di più richieste senza attendere l’arrivo della risposta alle richieste precedenti. Ma le risposte sono restituite nello stesso ordine delle richieste.
- **Multiplexing**: nella stessa connessione è possbile avere richieste e riposte multiple, resituite anche in ordine diverso rispetto alle richieste e ricostruite dal client.

HTTP/2 ha introddotto molte novità per migliorarne le performance tra cui

- Operazioni PUSH: server anticipa le richieste successive del client.
- Compressione degli header: dati non trasmessi in chiaro, ma vangono compressi e trasmessi in parello.

![image.png](attachment:f003ee83-7619-4536-a730-98530f5281e3:image.png)

---

## Richiesta HTTP

![image.png](attachment:ce01f676-6c24-4894-97bd-3ba13f6147b6:image.png)

- **Method:** azione che il client richiede al server di eseguire
- **URI**: identificativo della risorsa locale al server richiesta
- **Version**: versione di HTTP
- **Header**: linee RFC822 divise in:
    - header generali
    - header di entità
    - header di richiesta
- **Body**: Messaggio di tipo MIME

```
GET /beta.html HTTP/1.1
Referer: http://www.alpha.com/alpha.html
Connection: Keep-Alive
User-Agent: Mozilla/4.61 (Macintosh; I; PPC)
Host: www.alpha.com:80
Accept: image/gif, image/jpeg, image/png, */*
Accept-Encoding: gzip
Accept-Language: en
Accept-Charset: iso-8859-1,*,utf-8 
```

# Metodi di HTTP

I metodi HTTP indicano l’azione che il client richiede al server sulla copia di rappresentazione della risorsa che verrà trasmessa.

Un uso corretto dei metodi HTTP aiuta a creare applicazioni interoperabili e in grado di sfruttare al meglio i meccanismi di caching di HTTP.

- **Sicurezza:** Un metodo è sicuro se non genera cambiamenti allo stato interno del server e se può essere seseguito da un nodo intermedio senza effetti negativi.
- **Idempotenza**: un metodo è idempotente se l’effetto sul server di più richieste identiche è lo stesso di quello di una sola richiesta. Un metodo idempotente può essere ri-eseguito da più agenti o in più tempi diversi senza effetti negativi.

### Metodo GET

Si occupa di richiedere una risorsa al server.

- Sicuro
- Idempotente

`GET /courses/tw.html` 

`GET /students/123456` 

`GET /students/123456/exams/` 

### Metodo HEAD

Simile a GET, il server risponde solo con gli header relativi, senza il body.

Utilizzato per verificare validità, accessibilità e coerenza in cache di un URI.

- Sicuro
- Idempotente

`HEAD /courses/tw.html` 

### Metodo POST

Sever per trasmette informazione dal client al server relative alla risorsa identificata nell’URI. Utilizzato anche per la creazione di nuove risorse e per la spedizione dei dati di un form. 

- Non idempotente
- Non sicuro

`POST /courses/1678
{
"titolo":"Tecnologie Web",
"descrizione":"Il corso..bla..bla.."
}`

### Metodo PUT

Serve per trasmettere delle informazioni dal client al server, creando o sostituendo la risorsa specificata. L’argomento della PUT è la risorsa che ci si aspetta di ottenere facendo una GET in seguito con lo stesso nome.

- No controllo di accessi o locking
- Idempotente
- Non sicuro

`PUT /courses/1678
{
"id":1678,
"titolo":"Tecnologie Web",
}`

### Metodo PATCH

Usato per aggiornare parzialmente la risorsa identificata dall’URI. Usato per indicare modifiche incrementali e non sovrascrivere risorse al server, come nel caso di PUT.

- Non sicuro
- Non idempotente

`PATCH /courses/1678
{
"op" : "update"
"cfu":"6"
}`

### Metodo DELETE

Serve per rimuovere le informazioni connesse ad una risorsa. Dopo l’esecuzione di un DELETE, la risorsa cessa di esistere e ogni richiesta di GET risultera un errore con status code *404 Not Found*.

Il metodo DELETE utilizzato su di una risorsa non esistente non genera alcun errore ed è tranquillamente possibile.

- Idempotente
- Non sicuro

### Metodo Options

Usato per verificare ozioni, requisiti e servizio di un server, senza implicare che seguirà poi un’altra richiesta. Usato nel problema delle CORS.

---

## Status code

Numero a tre cifre, di cui la prima indica la **classe della risposta** e le altre due la risposta specifica.

Classi:

- **1xx Informational**: la richiesta è in svoglimento e viene inviata una risposta informativa temporanea
- **2xx Successful**: il server ha ricevuto, compreso e accettato la richiesta.
- **3xx Redirection**: richiesta corretta, ma sono necessarie altre azioni da parte del client per portare a termine la richiesta.
- **4xx Client error**: la richiesta del client non può essere soddisfatta per un errore da parte del client
- **5xx Server error**: la richeista può anche essere corretta, ma il server non riesce a soddisfarla.

**Note:**

- Il client non ha necessità di leggere il body della risposta, ma già dallo status code può conoscere la buona riuscita della richiesta.
- Permette alle entità coinvolta nella connessione di conoscere cosa succede e sfrutttare cosi i meccanismi di caching e redirezione di HTTP.

---

## Header HTTP

Sono righe di testo RFC822 che specificano informazioni aggiuntive. Sono presenti sia nelle richieste che nelle risposte e ne descrivono diversi aspetti

- **Header Generali**: che forniscono informazioni sulla trasmissione
- **Header di Entità**: che forniscono informazioni sulla risorsa e i dati trasmessi
- **Header di Richiesta**: che forniscono informazioni sulla richiesta effettuata
- **Header di Risposta**: che forniscono informazioni sulla risposta generata

I primi due sono comuni sia ai pacchetti di risposta che a quelli di richiesta.

### Header di Entità

Gli header dell’entità danno informazioni sul body del messaggio, oppure, se quest’ultimo non esiste, sulla risorsa specificata.

- **Content-type:** il tipo MIME dell’entità nel body. (obbligatorio per ogni messaggio che contiene il body)
- **Content-length:** la lunghezza in byte del body. (obbligatorio soprattutto per una connessione persistente)
- **Content-encoding, Content-Language, Content-location, Content-MD5, Content-range:** la codifica, il linguaggio, l’URL della risorsa specifica, il valore digest MD5 e il range richiesto dalla risorsa.

### Header della Richiesta

Gli header della richiesta sono posti dal client per specificare informazioni sulla richiesta e su sè stesso al server.

- **User-agent:** una stringa che descrive il client che origina la richiesta: tipo, versione e S.O.
- **Referer:** l’URL della pagina mostrata all’utente mentre richiede il nuovo URL
- **Host:** il nome di dominio e la porta a cuin viene fatta la connessione

Altri header della richiesta sono utilizzati per la gestione della cache e i meccanismi di autenticazione.

### Header della Risposta

Gli header della richeista sono posti dal **server** per specfificare informazioni sulla **risposta** e su se stesso al client.

- **Server:** stringfa che descrive il server: tipo, S.O., versione
- **WWW-Authenitcate:** challenge utilizzata per i meccanismi di autenticazione.

### Content-type

Tra gli header della risposte sono particolarmente utili le informazioni che definiscono il tipo di dato contenuto nella risposta.

Queste informazioni permettono al client di rpocessare correttamente la rappresentazione di una risorsa.

Se viene fornita una’entità in risposta, infatti, gli header `content-type` e `content-length` sono obbligatori.

- È solo grazie al content type che lo user agent sa come visualizzare l’oggetto ricevuto.
- È solo grazie al content length che lo user agent sa che ha ricevuto tutto l’oggetto richiesto.

---

# Nuove versioni di HTTP

21/11/2025

# HTTP/2

HTTP/2 in: troduce importanti novità per migliorare le performance:

- **Multiplexing:** nella stessa connessione è possibile avere richieste e risposte multiple, restituite anche in ordine diverso rispetto alle richieste e *ricostruite* nel client
- Supporto per operazioni **PUSH**: il server può spedire dati al client di quelli richiesti anticipando richieste successive nella stessa connessione.

![image.png](attachment:6a9d26e0-af23-4b5a-a465-c359fc713b74:image.png)

- Oltre a permettere il multiplexing, HTTP/2 implementa un nuovo modo di comprimere gli header tramite il **binary framing**. Che è un protocollo binario in cui i messaggi non sono più plaintext, ma codificati in binario in maniera compressa. Separando il blocco degli **header** dal blocco dei **payload**. Ogni stram è suddivisa in frame separati e identificati che viaggiano possbilmente sovrapposti (multiplexing)
- **Riduzione della ripetizione degli header.** Le richieste HTTP implementano header impliciti compressi tramite l’algoritmo HPACK: tutto ciò che è ridondante rispetto alla richiesta precedente non viene riportato nell’header della richiesta successiva. Questo mantiene lo stesso *significato* dell’header HTTP, ma permette di trasferire mediamente molte meno informazioni.
    
    ![image.png](attachment:e576d0a6-e281-474e-ba76-a9be0d60d57d:image.png)
    

# HTTP/3

Utilizza un protocollo chiamato QUIC che è un’estensione di UDP. Viene utilizzato sempre per il caricamento delle pagine. QUIC unisce a UDP uno strato di crittografia, più veloce di TCP/IP.

Quindi HTTP/3 non si basa su TCP/IP, ma mantiene le retro compatibilità del protocollo alle versioni precedenti.

---

# I cookies

HTTP è stateless perché oltre alla connessione, non esistono strutture che permettano al server di salvarsi le connessioni precedenti. Nativamente HTTP non lo permette, ma necessetiamo che ci sia un collegamento tra più coppie di richieste e risposte. I cookies risolvono questi problemi.

I **cookies** sono una **struttura dati** che pemette di **trasferire informazioni tra server e client** di tipo sessione, presentazione, personalizzazione e monitoraggio.

In genere il server utilizza il contenuto dei cookie HTTP per determinare se richieste diverse provegono dallo stesso user-agent/utente quindi replicherà con una risposta personalizzata o generica a seconda dei casi.

**Esempio classico**

1. L'utente invia le credenziali di accesso al server, ad esempio tramite l'invio di un form.
2. Se le credenziali sono corrette, il server aggiorna l'interfaccia utente per indicare che l'utente ha effettuato l'accesso e risponde con un cookie contenente un ID di sessione che registra il suo stato di accesso sul browser.
3. In un secondo momento, l'utente passa a una pagina diversa sullo stesso sito. Il browser invia il cookie contenente l'ID di sessione insieme alla richiesta corrispondente per indicare che ritiene ancora che l'utente abbia effettuato l'accesso.
4. Il server controlla l'ID della sessione e, se è ancora valido, invia all'utente una versione personalizzata della nuova pagina. Se non è valido, l'ID di sessione viene eliminato e all'utente viene mostrata una versione generica della pagina (o forse gli viene mostrato un messaggio di "accesso negato" e gli viene chiesto di accedere nuovamente).

## Architettura dei cookie

I cookies usano due header, uno per la risposta ed uno per le richieste successive.

- **set-cookie**: header della risposta spedito dal server, il client può memorizzarlo e rispedirlo alla prossima richiesta.
- **cookie**: header della richiesta. Il client decide se spedirlo sulla base del nome del documento, dell’indirizzo IP del server e dell’età del cookie.

Formato tramite coppie chiave-valore 

- Domain
- Path
- Max-Age/Expire
- Secure
- Version

## Uso dei cookies

- **Cookie persistenti**: hanno una valitdità temporanea prolungata, o addirittura infinita e sono utilizzati di mantenere informazioni semi(permanenti) come login, preferenze ecc.
- **Cookie di sessione**: permette di identificare una sessione di lavoro tramite un session ID. Ha una expire date ridotta rispetto a quelli persistenti. Quando chiudo la sessione, i cookies di sessione vengono eliminati.
- **Cookie di terze parti**: si caratterizzano dal fatto che appartengono ad un dominio diverso rispetto a quello della pagina in cui sono caricati. Usati ad esempio per banner pubblicitari, permettono di ricostruire la navigazione degli utenti e possono essere usati in modo improprio. Le impostazioni dei browser permettono infatti di disattivarli.

---

# Autenticazione e Autorizzazione

- **Autenticazione**: processo di verifica dell’identità di un utente. Esistono meccanismi che permettono di non doversi autenticare tutte le volte.
    - **Approccio session-based**: il server memorizza un `session_id` che ha associate informazioni della sessione stessa e dell’utente che si è autenticato.
    - **Approccio token-based**: il server non ha la mappa delle sessioni, ma il client ha un **token** il quale, se mostrato, può accedere a questa risorsa.
    - **Autorizzazione**: processo di verifica dell’effetiva possibilità di un utente di proseguire un’operazione e/o accedre ad una risorsa.

### **Header WWW-authenticate**

Il client fa una richiesta → server risponde con uno status code 401 (non autorizzato). Il server aggiunge al suo header un campo `www-authenticate` in cui specifica lo schema di autenticazione.

- **Schema Basic**: in disuso perché invio le password in chiaro (no buono).

### Header Authorization

- **Schema Digest**: client spedisce nell’header authorizaztion una fingerprint della password, ovvero una password crittografata con il metodo MD5.
    
    Per evitare il reply attack il server spedisce al client anche una stringa causale (**nonce**) che viene crittografata dal client insieme alla password, il server decifra i dati ricevuti dal client e se corretti, lo autentica. Questa operazione viene ripetuta ad ogni richiesta.
    
    ![image.png](attachment:ec5641a1-fad6-463f-a42b-6d6bbe2888b1:image.png)
    

---

## **Session based authentication**

La sessione è un insieme di azioni collegate ed eseguite in un intervallo di tempo determinato alla creazione del cookie.

Dopo aver verificato l’identità dell’utentente, il server:

- Genera una **sessione** con il corrispettivo **session ID** e le info relative all’utente.
- **Memorizza le informazioni** sulla sessione.
- Spedisce al client il session ID e altre informazioni per autenticarsi.
- Il server verifica la validità di queste informazioni e restituisce evntualmente la risorsa all’user-agent.

![image.png](attachment:eb600fd6-77aa-47bb-943d-139271e56a1a:image.png)

```jsx
app.use(session({ secret: '<secret>', cookie: { maxAge: 60000}}))
```

---

## Token-based Authentication

- **Schema Bearer**: invece di inviare la password, viene inviato un bearer token che permette al client di accedere ad una risorsa.
- Non richiede di salvare all’interno del server informazioni di sessione.
- Dopo aver autenticato l’untente, il server crea un token con un segreto, lo firma con la propria chiave e lo spadisce al client.
- Il client memorizza il token e lo aggiunge negli header (solitamente `authorization`, con lo schema Bearer)
- N.B. il solo possesso da parte del client gli permette di autenticarsi. Quindi è necessario prodeggersi da eventuali falsificazioni.

### **JSON Web Token(JWT)**

- Utilizzo lo schema Bearer perché l’unica trasmissione eseguita è quella dei token.
- Stabilisce un formato JSON standard per lo scambio di token di autenticazione e più generalemente informazioni (**claims**) tra servizi web.
- Fornisce un **meccainismo generico** che permette di personalizzare i claim e di utilizzare algoritmi differenti per crittare il token.
- Garantisce una **sintassi compatta e URL-safe** perché utilizzo **Base64** che non contiene caratteri sostituibili negli URL e quindi safe.
    - Base64 è un sotto-insieme di 64 di US-ACII sicuro.
    - Ogni flusso di dati viene suddiviso in blocchi da 3 byte. A loro volta suddivisi in 4 blocchi da 6 bit ciascuno e codificati secondo una tabella prefissata a partire da uno dei 64 caratteri.
    - La decodifica di Base 64 è di tipo algoritmico, quindi non è un sistema di crittografia.

### Struttura JWT

- **Header**: specifica il tipo di token e l’algoritmo di cifratura utilzzato
- **Payload**: contiene informazioni di interscambio organizzate in *claims* che possono essere di tre tipi:
    - **Registered Claims**: utili per descrivere il tokern
        - Entità che ha generato il token (**iss**, **issuer**)
        - Timestamp della generazione del token (**iat**, **issue at**)
        - Data di scadenza del token indicata in secondi (**exp**, expiration time)
        - Data dopo la quale il token inizia a non essere valido (**nbf**, not before)
    - **Public Claims**: arbitrari, ma dichiarati nello IANA JSON Web Token Registry per evitare conflitti
    - **Private Claims**: arbitrari e personalizzabili, utili per scambiare dati tra applicazioni che si accordano sui dati da usare.

### Signature JWT

Il token, composto da header e payload in Base64, può essere firmato cpn una chiave segreta lato server in modo da poterlo verificare nelle successive richieste, e se corrotto, invalidarlo.

- Si può utilizzare cifratura simmetrica e asimmetrica
- Il contenuto del token non è cifrato, ma solo codificato in base64, decodificabile tramite brute force in secondi, è quindi necessario NON inserire dati sensibili.

![image.png](attachment:2f94e6ad-9d83-4c82-993e-94fc9999688d:image.png)

### Autenticazione in Express.js

L’autenticazione è realizzata con appositi middleware. Il più utilizzato è **`Passport.js`** che garantisce flessibilità e modularità. Supporta diverse strategie di autenticazione tra cui HTTP basic, HTTP digest e JWT.

Per aggiungere il solo supporto JWT si può usare il pacchetto `express-jwt` .

---

# Cross-site vulnerability

Una politica dei browser è quella di rifuitare qualunque connessione Javascript ad un dominio diverso da quello della pagina ospitante. Solo gli script che originano nello stesso dominio della pagina HTML verranno eseguiti.

- Una delle possibli soluzioni si basa sull’uso del metodo `OPTION` per indicare i domini ammessi e si chiama `CORS` .

## CORS (Cross-Origin Resource Sharing)

Abilita domini cross-site ad accettare le richieste.

Si attiva solo per le connessione **Ajax** e prevede l’uso di due nuovi header:

- **Origin (richiesta):** per specificare il dominio su cui si trova il contenuto
- **Access-Control-Allow-Origin (rispsota):** per indicare gli altri domini da cui è permesso caricare contenuti.

Uso di un **preflight** (verifica preliminare) della possibilità di eseguire un comando cross-scripting, ad esempio usando il metodo `OPTIONS` o `HEAD` di HTTP.

- `OPTIONS` in caso di multidominio.

Anche in questo caso utilizziamo meccanisimi generici di HTTP per perfezionare una compunicazione client-server.

![image.png](attachment:d8c0e42d-4dc2-4433-b491-90b439247add:image.png)

## Express.js e CORS

In Express si utilizza il middelware `cors` per aggiungere gli header **Origini** e **Acess-Control-Allow-Origin** e supportare le CORS.

Permette di abilitare le successive richieste AJAX su tutti i domini o su domini specifici e di specififxare altre opzioni attraverso oggetti JS passati in input.

 

```jsx
cors = require('cors');
app.use(cors());
app.options('*', cors());
```

---

# HTTP Caching

Possibilità di **creare copie delle risorse** che permettono un più rapido utilizzo, molto utili per applicazioni **RESTFUL**.

HTTP implementa delle modalità che permettono di comprendere la validità della cache.

**Meccanismi di controllo della cache:**

- **Server-specified expiration**
    - Il server indica una delle scadenze della risorsa tramite un header `exipres` o una direttiva `max-age` in `cache-control`.
    - Se la data di scandenza è passata, la richiesta va invalidata.
    - Se la richeista accetta anche ripsoste scadute o se il server di origine non può essere raggiunto, la cache può rispondere con la risorsa scaduta e con lo status code temporaneo 110 (risposta in stallo).
    - `cache-control`
        - se specifica la direttiva *must-revalidate* la risposta non può essere rispedita e deve riacquisirla dal server. Se questo non risponde, verrà generato un errore a livello server 504 (gateway timeout).
        - Se specifica la direttiva *no-cache,* la richiesta deve sempre essere fatta all’origin server.
- **Heuristic expiration**
    - Molte pagine non contengono valori espliciti di scadenza, la cache sabilisce valori di esuristica di durata delle risorse utilizzando informazioni contenute in altri header come `last-modified time`, dopo i quali ne assume la scadenza.
    - L’algoritmo di euristica non è specificato in HTTP.
    - Queste assunzioni sono talvolta ottimistiche e risultare in certi casi scorrette
    - Se non valida con sicurezza una risposta, allora deve fornire un codice 133 (heuristic exipiration) alla risposta.

### Dopo la data di scadenza

Anche dopo la scadenza nella paggior parte dei casi una risorsa sarà ancora non modifcata, quindi la risorsa in cache rimane valida.

Verifiva con due metodi:

- `HEAD`: richiesta da parte del client, che eseguie una ferifica sull’ultima data di modifica. Questo richiede una richiesta in più.
- Richiesta condizionale: header appositi, se la risorsa è stata modificata, viene fornita la nuova risorsa normalmente, altrimenti viene fornita la risposta 304 (not modified) senza body, riducendo il numero di richieste.
    - headers appositi: *if-match, if-modified-since, if-unmodified-since*
