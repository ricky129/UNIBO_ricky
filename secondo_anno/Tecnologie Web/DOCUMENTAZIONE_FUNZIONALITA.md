# ArtAround - Documentazione Funzionale e Architetturale Dettagliata

Questo documento costituisce la guida tecnica e funzionale completa del progetto **ArtAround**. Per ciascuna delle 8 macro-aree vengono approfonditi: contesto d'uso, requisiti formali, logica algoritmica, endpoint API coinvolti, strutture dati e flussi di interazione tra frontend, backend e database.

---

## 1. Architettura Duale, Separazione delle Tecnologie e Containerizzazione

### 1.1 Dettaglio Implementativo dello Stack
1. **Marketplace & Back-office (`/marketplace`):**
   * **Nessun framework SPA:** L'applicazione non utilizza React, Vue o Angular. L'architettura sfrutta **Vanilla JavaScript (ES6+)**, DOM API native, Fetch API e templating server-side tramite **Handlebars** (`server-side/scripts/tpl.js`).
   * **Stile ed Eleganza:** Interfaccia basata su Bootstrap 5 personalizzata con fogli di stile dedicati (`home_marketplace.css`, `staff.css`).
1. **Navigator (`/navigator`):**
   * **Single Page Application:** Costruita con **React 18**, **TypeScript** e build system **Vite**.
   * **Componentistica Reattiva:** Suddivisione modulare in componenti dedicati: routing (`App.tsx`), home del navigatore (`NavigatorHome.tsx`), viewer delle tappe (`SlideViewer.tsx`), autenticazione (`Auth.tsx`) e portale stanze sincrone (`RoomPortal.tsx`).
3. **Backend Server-Side (`server-side`):**
   * **Ambiente Runtime:** Node.js con framework **Express**.
   * **API RESTful e Real-Time:** Rotte modulari in `/server-side/routes/` (`api.js`, `staff.js`, `ai.js`) e server WebSocket gestito con **Socket.io** (`sockets.js`).
4. **Deploy e Containerizzazione (Docker Compose):**
   * Architettura multi-container definita in `docker-compose.yml`:
     - Container applicativo Node.js (`app`) che compila il bundle Vite e serve il backend Express sulla porta standard.
     - Container database MongoDB (`mongo`) con persistenza dei volumi e autenticazione abilitata.

---

## 2. Il Marketplace e Gestione Musei (Back-office)

### 2.1 Il Marketplace: Vetrina e Ricerca Dinamica
Il **Marketplace** funge da portale di accesso principale per gli utenti, permettendo loro di scoprire e selezionare i musei disponibili prima di immergersi nella visita con il Navigator. È stato progettato per massimizzare le prestazioni e l'usabilità senza fare uso di framework SPA pesanti, puntando su velocità e SEO.
* **Caricamento Dinamico e Categorizzazione:** I dati dei musei vengono prelevati in tempo reale tramite MongoDB (`GET /api/museums`). Il frontend (`home_marketplace.js`) smista dinamicamente i dati in diverse corsie espositive in base ai filtri che sono stati assegnati ai musei nel db.
* **Filtri Rapidi (Chip):** L'interfaccia offre una serie di "pillole" (es. *Musei*, *Gallerie d'Arte*, *Parchi Archeologici*) per isolare immediatamente specifiche tipologie di istituzioni tramite un semplice click.
* **Accessibilità (A11y) e Navigazione da Tastiera:** Il progetto pone un'enfasi forte sull'inclusività digitale, permettendo l'utilizzo dell'intero portale (incluse le card personalizzate dei musei e le dashboard) senza l'ausilio del mouse:
  - **Focalizzazione (Focus Management):** Gli elementi interattivi creati custom (come le `div` delle card espositive) vengono resi nativamente focalizzabili dal browser tramite l'aggiunta dell'attributo `tabindex="0"`. Questo permette agli utenti di scorrere la pagina in modo sequenziale premendo semplicemente il tasto `Tab` (o `Shift+Tab` per tornare indietro).
  - **Feedback Visivo Intelligente (`:focus-visible`):** L'utilizzo dello pseudo-selettore `:focus-visible` nel CSS garantisce che il contorno di focus (outline) si attivi in modo evidente *solo* quando la navigazione avviene realmente tramite tastiera. Per chi usa il mouse o il touch, l'interfaccia rimane esteticamente pulita, ma per chi fa affidamento sulla tastiera viene generato un netto anello di contrasto visivo attorno all'elemento correntemente attivo.
  - **Intercettazione Comandi (Keydown Listener):** Poiché elementi strutturali come le `<div tabindex="0">` non reagiscono nativamente all'invio, il comportamento viene normalizzato tramite script centralizzati (come `keyboardNavigation.ts` nell'ambiente React e utilità analoghe lato Vanilla JS). Tali script agganciano listener globali per gli eventi `keydown`: se un elemento focalizzato riceve la pressione del tasto `Enter` o della barra spaziatrice (`Space`), il codice intercetta l'evento e invoca programmaticamente un `click()`, garantendo un'interazione fluida e accessibile identica a quella dei classici bottoni HTML.

### 2.2 Flusso di Onboarding Iniziale (Creazione Nuovo Museo)
Quando un utente con privilegi elevati, il proprietario accede all'area staff senza un museo associato, il sistema presenta la procedura di **Onboarding**:
1. **Upload del File JSON di Configurazione:**
   - Il curatore carica un file conforme al template `museum_config_template.json`.
   - Il backend effettua la validazione e l'estrazione automatica di:
     - Dati anagrafici (nome, descrizione, indirizzo, contatti, coordinate GPS lat/lng).
     - Sale espositive e piano di appartenenza.
     - Punti logistici di interesse (bagni, uscite di sicurezza, ascensori, scale, bar, gift shop).
     - Informazioni su biglietti e tariffe.
2. **Upload Mappe Multipiano:**
   - La procedura richiede l'inserimento del numero di piano (`floor_number_X`) e l'upload del corrispondente file grafico (PNG, JPG, SVG).
   - I file vengono memorizzati sul filesystem server e referenziati nel documento MongoDB del museo nell'array `mappe_piani`.

### 2.3 Gestione Anagrafica e Orari Settimanali Strutturati
Una volta completato l'onboarding, il museo entra in modalità **Modifica** (`formMuseum`):
* **Interfaccia Dinamica degli Orari:**
  - Il container `#orari-strutturati-container` viene popolato da JavaScript al caricamento del DOM leggendo i dati serializzati dal server.
  - Vengono renderizzate 7 righe (da Lunedì a Domenica) con toggle switch "Aperto/Chiuso" e due input di tipo `time` (`dalle` e `alle`).
  - La disattivazione dello switch disabilita visivamente i campi orari, impostando la giornata come turno di chiusura.
* **Salvataggio sul Backend:**
  - Al submit del form, una scansione ciclica recupera lo stato dei 7 giorni, li converte in un array JSON e li invia tramite `FormData` all'endpoint `/api/museum/upload-config`, aggiornando la collezione `museums`.

### 2.4 Struttura Logica dei Dati (Modellazione MongoDB) e Relazioni
A differenza di un database relazionale tradizionale (SQL) con tabelle rigide e vincoli di chiave esterna formali, ArtAround sfrutta un **database documentale NoSQL (MongoDB)** strutturato su 4 collezioni principali, utilizzando un modello ibrido tra *referencing* (riferimenti per ID) ed *embedding* (oggetti e array annidati).

#### A. Collezione `museums` (Struttura Dati Museo)
Rappresenta l'entità espositiva globale. Ogni documento adotta una struttura a doppio livello (`root` + `details`) per garantire compatibilità sia con viste compatte sia con anagrafiche complete:
```json
{
  "_id": "ObjectId(...)",
  "id": "Q182955",                 // Identificativo univoco allineato a Wikidata
  "museo_id": "Q182955",
  "slug": "musei-vaticani",         // Identificatore leggibile per URL semantici
  "name": "Musei Vaticani",
  "city": "Città del Vaticano",
  "category": "Museo",
  "visits": "6.8M",
  "filters": ["Musei", "Accessibile", "Aperto ora"],
  "details": {
    "descrizione": "...",
    "indirizzo": "Viale Vaticano, 00165 Roma RM",
    "coordinate": { "lat": 41.9065, "lng": 12.4536 },
    "orari_strutturati": [
      { "giorno": 0, "aperto": false, "dalle": "", "alle": "" },
      { "giorno": 1, "aperto": true, "dalle": "08:00", "alle": "20:00" }
    ],
    "sale": [
      { "id": "sala-sistina", "nome": "Cappella Sistina", "piano": 1, "coordinate_mappa": { "x": 83.5, "y": 48.0 } }
    ],
    "luoghi_logistici": [
      { "tipo": "bagno", "piano": 1, "coordinate_mappa": { "x": 12.4, "y": 90.1 } }
    ],
    "mappe_piani": [
      { "floor": 1, "url": "/uploads/mappe/vaticani_p1.png" }
    ]
  }
}
```

#### B. Collezione `items` (Catalogo delle Opere)
Rappresenta i singoli manufatti artistici o punti di interesse culturale conservati all'interno di un museo:
```json
{
  "_id": "ObjectId(...)",
  "item_id": "opera-giudizio-universale",
  "museo_id": "Q182955",            // Chiave logica di collegamento al museo
  "titolo": "Giudizio Universale",
  "autore": "Michelangelo Buonarroti",
  "anno": "1536-1541",
  "stile": "Rinascimento",
  "sala_id": "sala-sistina",        // Collegamento alla sala definita nel museo
  "piano": 1,
  "coordinate_mappa": { "x": 84.1, "y": 47.9 }, // Posizione percentuale sulla mappa del piano
  "immagine": "/uploads/opere/giudizio.jpg",
  "descrizioni": [
    {
      "registro": "semplice",       // "infantile" | "semplice" | "medio" | "avanzato"
      "lunghezza": "15s",           // "3s" | "15s" | "40s"
      "testo": "Affresco monumentale che rappresenta la seconda venuta di Cristo...",
      "generato_da_ai": false
    }
  ],
  "curiosità": [
    "Michelangelo dipinse il proprio autoritratto nella pelle scuoiata di San Bartolomeo."
  ]
}
```

#### C. Come Vengono Usate e Collegate le Collezioni:
1. **Join Reattivo tramite Aggregation Pipeline (`$lookup`):**
   - Quando il Navigator o l'API delle visite deve servire un percorso (`server-side/scripts/mongo.js`, `getVisitById`), MongoDB esegue una pipeline di aggregazione con lo stage `$lookup`:
     ```javascript
     {
       $lookup: {
         from: 'items',
         localField: 'tappe.item_id',
         foreignField: 'item_id',
         as: 'item_details'
       }
     }
     ```
     Questa operazione "fonde" a runtime i metadati completi dell'opera (titolo, autore, immagini, descrizioni multiregistro e coordinate percentuali) all'interno dell'array `tappe` della visita con una singola chiamata al database, evitando il problema delle $N+1$ query.
2. **Coerenza Geografica e Multipiano:**
   - La planimetria mostrata nel Navigator non è associata alla singola opera ma al museo (`museums.details.mappe_piani`). L'opera dichiara solo a quale `piano` appartiene e le proprie coordinate `(x, y)`. Quando il visitatore seleziona un'opera, il client legge il `piano` dall'item e preleva automaticamente dal museo la mappa corrispondente a quel numero.
3. **Indici di Ricerca (`Indexes`):**
   - Vengono creati indici composti `{ museo_id: 1, item_id: 1 }` e indici testuali su `titolo` e `autore` per garantire ricerche istantanee in cataloghi contenenti centinaia o migliaia di opere d'arte.

---

## 3. Gestione e Authoring dei Percorsi (Visite)

### 3.1 Anatomia di una Visita Guidata
Una visita (`visits`) è una struttura dati complessa composta da:
* Titolo, descrizione generale, immagine di copertina e identificativo del museo associato.
* Sequenza ordinata di tappe (`tappe`): ogni tappa memorizza l'ID dell'opera, l'ordine sequenziale, un tempo consigliato e le **indicazioni logistiche** specifiche per muoversi dalla tappa precedente a quella attuale.

### 3.2 Euristiche di Calcolo: Durata e Difficoltà
Per facilitare il lavoro del curatore e garantire coerenza nei metadati:
1. **Durata Stimata (`durata_stimata_minuti`):**
   - Se il curatore specifica un valore numerico nel form, questo ha la precedenza.
   - In caso di valore vuoto, il server esegue il calcolo euristico:
     $$\text{Durata} = \text{Numero Tappe} \times 15 \text{ minuti}$$
   - Se la visita non ha tappe, il valore di fallback standard è impostato a 60 minuti.
2. **Difficoltà Automatica (`difficolta`):**
   - Qualora non venga selezionata esplicitamente dal menu a tendina (*Facile*, *Media*, *Difficile*), il sistema la deduce in base alla durata:
     - $\text{Durata} < 60 \text{ min} \rightarrow \text{facile}$
     - $60 \le \text{Durata} \le 120 \text{ min} \rightarrow \text{media}$
     - $\text{Durata} > 120 \text{ min} \rightarrow \text{avanzata}$

### 3.3 Validazione e Algoritmo Anti-Duplicati
Per prevenire percorsi ridondanti o inserimenti accidentali:
* Prima di ogni scrittura su database (creazione o salvataggio da form/importazione JSON), il server estrae l'elenco ordinato degli ID delle opere e la durata stimata.
* Se nel database esiste già un'altra visita appartenente allo stesso museo che presenta **la medesima sequenza di opere e la stessa identica durata**, l'operazione viene respinta con codice HTTP 400 e un messaggio esplicativo di errore.

### 3.4 Modello Economico e Marketplace
* **Gratuito vs A Pagamento:** Ogni percorso ha un flag di prezzo. Le visite a pagamento richiedono una transazione simulata che registra l'ID visita nell'array `visite_acquistate` del profilo utente.
* **Preferiti:** I visitatori possono contrassegnare visite con un "cuore", memorizzandole in tempo reale su MongoDB.

---

## 4. Ruoli, Permessi e Controllo degli Accessi

### 4.1 Modello Utenza e Autenticazione
* **Meccanismo:** Autenticazione basata su stateless token **JWT (JSON Web Token)** generati con chiave segreta e con scadenza temporale.
* **Sicurezza Credenziali:** Le password non vengono mai salvate in chiaro; prima dell'inserimento nella collezione `users` subiscono un processo di hashing crittografico unidirezionale tramite `bcryptjs` con salt rounds elevati.

### 4.2 Matrice dei Privilegi di Accesso
| Azione / Sezione | Visitatore Anonimo | Visitatore Autenticato | Staff del Museo | Proprietario / Admin |
| :--- | :---: | :---: | :---: | :---: |
| Esplorazione Marketplace & Navigator | ✅ | ✅ | ✅ | ✅ |
| Acquisto visite / Salvataggio preferiti | ❌ | ✅ | ✅ | ✅ |
| Accesso a Sessioni Sincrone (Studente) | ✅ | ✅ | ✅ | ✅ |
| Avvio Sessioni Sincrone (Docente/Guida) | ❌ | ✅ | ✅ | ✅ |
| Modifica Opere e Visite di un museo | ❌ | ❌ | ✅ (Solo proprio museo) | ✅ (Tutti i musei) |
| Creazione Nuovo Museo (Onboarding) | ❌ | ❌ | ❌ | ✅ |

### 4.3 Protezione API e Middleware
Tutti gli endpoint di modifica verificano l'header `Authorization: Bearer <token>`. I middleware estraggono il payload e controllano che il `museo_id` dichiarato nel token coincida strettamente con il museo della risorsa che si tenta di modificare (`checkStaffForMuseum`).

---

## 5. Il Navigator: Esperienza di Visita, TTS e Accessibilità

### 5.1 Adattamento Dinamico (Goal-Oriented Design)
Per ogni opera espositiva (Item), il sistema memorizza o sintetizza testi secondo due assi ortogonali:
1. **Registro Linguistico (Target Utente):**
   * *Infantile:* Vocabolario semplice, metafore comprensibili, tono narrativo e coinvolgente.
   * *Semplice:* Frasi lineari, termini tecnici spiegati, fruibile da visitatori casuali o con poco background culturale.
   * *Medio:* Linguaggio equilibrato, con cenni storici, artistici e biografici standard.
   * *Avanzato / Specialistico:* Analisi iconografica dettagliata, riferimenti filologici, termini tecnici di critica d'arte.
2. **Profondità Temporale:**
   * *3 Secondi:* Identificazione lampo (autore e soggetto).
   * *15 Secondi:* Descrizione essenziale e punto focale dell'opera.
   * *40+ Secondi:* Spiegazione approfondita del contesto e del significato artistico.

### 5.2 Sintesi Vocale (Text-To-Speech)
* Il Navigator sfrutta le **Web Speech API** del browser (`window.speechSynthesis`).
* Quando una nuova tappa si apre o l'utente tocca l'icona di riproduzione, il componente estrae il testo corrispondente al tono/tempo selezionato e lo riproduce in cuffia, gestendo code vocali, pause e arresti puliti in caso di cambio pagina.

### 5.3 Comandi Vocali Controllati e Accessibilità a Bottoni
* Implementato tramite **Web Speech Recognition**. Il sistema ascolta i comandi vocali dell'utente confrontandoli con un vocabolario controllato:
  - Navigazione: *"Avanti"*, *"Indietro"*, *"Prossimo"*, *"Precedente"*.
  - Richieste di contenuto: *"Dimmi di più"*, *"Più semplice"*, *"Chi è l'autore?"*, *"In che stile è?"*.
  - Logistica: *"Dov'è il bagno?"*, *"Dov'è l'uscita?"*, *"Ascensore"*.
* **Principio di Equivalenza Accessibile:** Per ciascun comando vocale esiste un pulsante visivo corrispondente nell'interfaccia grafica. In questo modo gli utenti impossibilitati a parlare o in ambienti rumorosi mantengono il 100% dell'interattività.

---

## 6. Geolocalizzazione, Mappe Indoor, Posizionamento Opere e Teletrasporto

### 6.1 Sistema di Coordinate e Posizionamento Relativo delle Opere
Per garantire che le planimetrie siano pienamente responsive su smartphone di qualsiasi dimensione, risoluzione e aspect ratio (evitando lo sfasamento tipico delle coordinate fisse in pixel):
* **Sistema Percentuale Normalizzato $(X, Y) \in [0, 100]$:**
  - Nel database MongoDB, ciascuna opera (`item`) o punto logistico memorizza la proprietà:
    ```json
    "coordinate_mappa": {
      "x": 42.5,
      "y": 68.2
    },
    "piano": 1
    ```
  - I valori `x` e `y` rappresentano le percentuali relative rispetto alle dimensioni naturali dell'immagine della planimetria (`0% = estremo sinistro/superiore`, `100% = estremo destro/inferiore`).
  - La funzione di estrazione `getItemMapPosition(item)` recupera dinamicamente le coordinate normalizzando numeri interi, decimali o campi annidati in `details`.
* **Rendering nel DOM:**
  I pin grafici (`map-artwork-pin`) vengono renderizzati in CSS con posizionamento assoluto calcolato al volo:
  ```css
  left: `${hotspot.x}%`;
  top: `${hotspot.y}%`;
  transform: translate(-50%, -50%);
  ```
  Questo assicura che il punto di ancoraggio del pin corrisponda esattamente al baricentro dell'opera indipendentemente dallo zoom del canvas o dal ridimensionamento della finestra.

---

### 6.2 Algoritmo di Raggruppamento e Clustering (`groupItemsIntoHotspots`)
Nei musei reali, molte opere (o teche con più reperti) si trovano a distanza ravvicinata o sulla stessa parete. Disegnare pin individuali causerebbe sovrapposizioni visive illeggibili. Il componente React adotta un algoritmo geometrico di clustering:
1. **Soglia di Prossimità Euclidea ($\text{threshold} = 1.8\%$):**
   - L'algoritmo ordina preliminarmente gli elementi in modo deterministico (in base al numero di tappa o all'ID univoco).
   - Per ogni opera presente sul piano corrente, calcola la distanza euclidea rispetto agli hotspot già esistenti:
     $$\text{distanza} = \sqrt{(x_{\text{hotspot}} - x_{\text{opera}})^2 + (y_{\text{hotspot}} - y_{\text{opera}})^2}$$
2. **Fusione e Ricalcolo del Baricentro (Centroid):**
   - Se la distanza è $\le 1.8\%$, l'opera viene annessa all'hotspot esistente.
   - Le coordinate del pin vengono istantaneamente ricalcolate come media aritmetica (baricentro) di tutte le opere aggregate nel gruppo.
1. **Interazione Dinamica con Hotspot Multipli:**
   - Se l'hotspot contiene una singola opera: il click seleziona direttamente l'opera aprendone la scheda descrittiva.
   - Se l'hotspot aggrega più opere: sul pin compare un badge numerico (es. `2`, `3+`). Al tocco si apre un popover/drawer (`hotspot-menu-card`) che mostra l'anteprima delle miniature, i titoli e i numeri di tappa di tutte le opere di quella sala, consentendo al visitatore di scegliere quale esaminare.

---

### 6.3 Gestione Multipiano e Navigazione Indoor
* **Sincronizzazione Automatica del Piano:**
  - Il sistema monitora costantemente la tappa attiva. Quando la visita passa a un'opera situata su un piano differente, il componente `FullscreenMapModal` carica istantaneamente l'immagine della mappa corretta (`mappe_piani` corrispondente al `piano` attivo).
* **Navigazione Manuale tra Piani:**
  - Una barra di chip interattivi (`fullscreen-map-floors-nav`) in alto permette di esplorare liberamente anche gli altri piani dell'edificio, filtrando in tempo reale solo i pin appartenenti al piano selezionato.
* **Canvas Interattivo con Pan & Zoom:**
  - Supporto per doppio tocco (double tap), pinch-to-zoom (su mobile con eventi touch a 2 dita) e trascinamento (drag & pan con pointer capture) con limiti di scrolling che impediscono alla mappa di finire fuori dallo schermo.
  - Gli stili CSS dei pin ridimensionano proporzionalmente i bordi (`--pin-border-width`) e i badge (`--badge-scale`) al variare dello zoom, garantendo leggibilità sia a scala $1\times$ che a ingrandimenti elevati.

---

### 6.4 Rilevamento Presenza, QR Code e Modulo Teletrasporto
1. **Scansione QR Code:**
   - Tramite la fotocamera integrata (libreria `@yudiel/react-qr-scanner`), il visitatore inquadra il codice QR posizionato fisicamente accanto al manufatto. Il software estrae l'ID univoco dell'opera, apre la scheda descrittiva e illumina il relativo pin sulla mappa.
2. **Sensori e Orientamento:**
   - Sfrutta le API bussola/giroscopio per ruotare l'indicatore di direzione e facilitare l'orientamento tra i corridoi.
3. **Modulo Teletrasporto (Specifica di Progetto):**
   - Progettato specificamente per consentire alla commissione d'esame di testare l'intera applicazione da remoto:
     - Un menu dedicato elenca tutte le sale e tutte le opere del museo selezionato.
     - Cliccando su un'opera o sala, il sistema forza virtualmente la posizione dell'utente: la mappa passa automaticamente al piano corrispondente, il canvas si centra sul punto esatto e viene avviata la spiegazione audio dell'opera come se il visitatore si trovasse fisicamente lì davanti.

---

## 7. Intelligenza Artificiale (LLM & Generative AI)

### 7.1 Architettura e Stack di Integrazione
L'interazione con l'Intelligenza Artificiale è interamente orchestrata dal server-side (`server-side/LLM/groq.js` e `server-side/routes/ai.js`) tramite il client SDK di **Groq** e **Google Gemini** (`@google/genai`).
* **Modelli Utilizzati:**
  - `openai/gpt-oss-120b` (versione avanzata per compiti complessi di sintesi e quiz).
  - `openai/gpt-oss-20b` (versione ad altissima velocità e bassa latenza per analisi semantica in tempo reale).
* **Trasparenza Totale (Requisito di Specifica - Slide 30):**
  L'utente finale **ignora completamente di interagire con un LLM**. Non esiste alcuna interfaccia di chat conversazionale né caselle di testo per l'inserimento di prompt liberi. L'IA opera come "motore invisibile" sotto il cofano, interfacciandosi unicamente tramite form strutturati, comandi vocali e pulsanti dell'applicazione, e restituendo risposte rigorosamente strutturate in JSON.
* **Ottimizzazione TTS (Sanitizzazione Asterischi):**
  Tutte le risposte generate dall'LLM vengono processate ricorsivamente da una funzione di pulizia (`rimuoviAsterischi`). Questo passaggio è cruciale per l'accessibilità vocale: rimuove caratteri markdown come `*` o `**` evitando che il sintetizzatore vocale del browser (TTS) pronunci sgradevolmente ad alta voce la parola *"asterisco"*.

---

### 7.2 Comprensione Semantica del Linguaggio e Analisi dell'Intento
Quando l'utente impartisce un comando vocale naturale (anche colloquiale o dialettale), il sistema non si limita a un matching testuale rigido, ma adotta un'architettura **Ibrida a Due Livelli**:

#### A. Livello 1: Fast-Path Deterministico (Latenza Zero)
Prima di contattare l'API remota, il server analizza la stringa dell'utente tramite espressioni regolari e corrispondenze ad alta frequenza (oltre 100 pattern pre-compilati). Se l'utente pronuncia frasi tipiche come *"dimmi di più"*, *"spiegalo a un bambino"*, *"dov'è il bagno?"*, *"chi è l'autore?"*, il sistema risponde all'istante con confidenza `1.0` senza costi computazionali o di rete.

#### B. Livello 2: Slow-Path Semantico (Classificazione LLM)
Se la frase dell'utente è complessa, metaforica o formulata in modo inconsueto (es. *"Non ci ho capito una mazza"*, *"Mi scappa da morire"*, *"Fammi un riassuntino al volo"*), la richiesta viene instradata a Groq con un prompt di classificazione stringente.
* L'LLM restituisce un oggetto JSON conforme:
  ```json
  {
    "intent": "TONO_SEMPLICE",
    "confidence": 0.96
  }
  ```
* Se l'utente richiede una traduzione o una curiosità specifica, l'LLM estrae dinamicamente i parametri di contesto:
  - Per intenti di tipo `TRADUCI`: estrae il campo `lingua` (es. `"francese"`).
  - Per intenti di tipo `CURIOSITA`: estrae il campo `argomento` (es. `"il cane"` da *"dimmi una curiosità sul cane"*).
* **Gestione Fuori-Contesto:** Se la richiesta è comprensibile ma non attiene alla visita o all'arte (es. *"chi ha vinto la partita?"*, *"che tempo fa a Roma?"*), il modello restituisce categoricamente l'intento `FUORI-CONTESTO`, permettendo all'audioguida di invitare gentilmente l'utente a concentrarsi sulle opere d'arte.

---

### 7.3 Generazione Dinamica di Contenuti e Caching su Database
Per soddisfare il principio del *Goal-Oriented Design* (Slide 16-17) senza dover redigere manualmente centinaia di varianti testuali:
1. **Generazione di Descrizioni Mancanti (`/llm/generate-content`):**
   - Se un visitatore seleziona un registro (es. *Infantile* o *Specialistico*) o una durata non ancora presenti nel database per una specifica opera, il backend invia metadati, titolo e autore all'LLM.
   - Il modello redige la descrizione calandola fedelmente nel tono e nella lunghezza (3s, 15s o 40s) richiesti.
   - **Persistenza & Caching Intelligente:** Il testo generato viene immediatamente aggiunto all'array `descrizioni` dell'opera su **MongoDB** contrassegnato con il flag `"generato_da_ai": true`. Le successive consultazioni dello stesso livello non dovranno più contattare l'LLM, riducendo i tempi di risposta a zero.
2. **Generazione e Ricerca Semantica di Curiosità (`/llm/generate-curiosita`):**
   - **Il Problema della Ricerca Rigida:** Se un visitatore chiede a voce *"dimmi una curiosità sul cane"* e nel database esiste la frase *"Il segugio ai piedi della dama simboleggia la fedeltà"*, una tradizionale query regex o testuale fallirebbe poiché la parola esatta *"cane"* non è presente.
   - **L'LLM come Motore di Matching Semantico:** Invece di eseguire complesse ricerche testuali nel database, il server delega la comprensione semantica a Groq tramite la funzione `generaCuriosita(item, argomento, curiositaEsistenti)`:
     1. Il server recupera l'intero array delle curiosità già memorizzate su MongoDB per quell'opera (`item.curiosità`).
     2. Invia l'array a Groq insieme ai metadati dell'opera e all'argomento estratto (es. `"cane"`).
     3. **Logica di Verifica nel Prompt:**
        - L'LLM scansiona le curiosità già presenti: se individua una frase che tratta già in modo soddisfacente quell'argomento (riconoscendo per via semantica che *"segugio"* $\equiv$ *"cane"*), **non inventa nulla di nuovo**, evita duplicati/allucinazioni e sposta semplicemente quella frase all'ultimo posto dell'array restituito.
        - Se invece nessuna curiosità preesistente parla di quell'argomento, l'LLM genera *solo ed esclusivamente una nuova curiosità specifica* su quel tema, formattandola in puro testo privo di asterischi per il TTS.
     4. **Persistenza Automatica:** Il backend riceve la risposta e aggiorna l'array `curiosità` del documento MongoDB: in questo modo, le nuove curiosità generate dinamicamente diventano permanenti e immediatamente disponibili per tutti i visitatori futuri.

---

### 7.4 Traduzione Multilingua in Tempo Reale (`/llm/translate`)
Per visitatori internazionali o studenti di lingue straniere:
* L'utente può richiedere l'ascolto o la lettura in qualsiasi lingua (es. *"Ascolta in inglese"*, *"Traduci in spagnolo"*).
* L'endpoint invia la descrizione dell'opera all'LLM garantendo la conservazione del registro (mantiene un tono infantile se la sorgente era infantile, o accademico se era specialistica).
* Il testo tradotto viene poi riprodotto direttamente dal sintetizzatore vocale locale (TTS) nella lingua di destinazione.

---

### 7.5 Creazione Automatica di Visite Personalizzate (`/llm/generate-custom-visit`)
La specifica (Slide 30) prevede la capacità di generare al volo una visita vincolata ai bisogni dell'utente:
* Il visitatore compila una maschera indicando:
  - **Tempo a disposizione:** (es. *"Ho solo 45 minuti"*).
  - **Target / Compagnia:** (es. *"Coppia con due bambini di 6 e 8 anni"*).
  - **Esperienza artistica:** (es. *"Prima volta nel museo, visitatore curioso"*).
  - **Interessi specifici:** (es. *"Focalizzato su pittura rinascimentale ed eventi storici"*).
* Il backend recupera l'elenco completo delle opere del museo da MongoDB e lo passa all'LLM.
* L'LLM:
  1. Seleziona il sottoinsieme ottimale di opere compatibile con i minuti dichiarati.
  2. Definisce un percorso logico coerente tra le sale.
  3. Genera le indicazioni logistiche di passaggio da un'opera all'altra.
  4. Restituisce una struttura completa salvata come nuova visita (`visita_id: "custom-..."`) su MongoDB con autore `"ai-generator"`, pronta per essere navigata immediatamente.

---

### 7.6 Generazione Dinamica di Quiz per Visita (`/llm/generate-quiz`)
Utilizzato sia dal visitatore singolo nel Navigator sia dal docente nel modulo per la classe (`sockets.js`):
* L'insegnante o il sistema seleziona il percorso, il numero di quesiti (fino a 12), il livello di difficoltà (*Facile*, *Media*, *Difficile*) e il target degli studenti (*Primaria*, *Medie*, *Superiori/Universitari*).
* L'LLM analizza i titoli e le descrizioni delle sole opere inserite nelle tappe del percorso e genera:
  - Domande contestuali ed educative che stimolano l'osservazione attiva.
  - Quattro opzioni di risposta per domanda (1 corretta e 3 distrattori plausibili).
  - Spiegazione didattica del perché l'opzione corretta è quella giusta.
* Il quiz risultante viene restituito in formato JSON e agganciato alla sessione di gruppo o salvato nel database.

---

## 8. Visite Sincronizzate di Gruppo (Docente / Studente via WebSocket)

### 8.1 Architettura Real-Time con Socket.io e Strutture Dati in Memoria
Il modulo (`server-side/scripts/sockets.js` e componente `RoomPortal.tsx`) implementa la fruizione condivisa per scolaresche e gruppi guidati basandosi su due pilastri architetturali:

1. **La Struttura Dati JavaScript: `Map` (`activeRooms`):**
   - A livello server viene utilizzata una **`Map` in memoria** (`const activeRooms = new Map();`) per gestire tutte le stanze attive in modo performante in tempo $O(1)$.
   - La **chiave** è la stringa del codice univoco numerico a 6 cifre (`pin`), generato casualmente evitando collisioni con le altre stanze attive.
   - Il **valore** è un oggetto di stato (`roomData`) che memorizza:
     - `visitId` e metadati completi della visita.
     - `teacherSocketId`: l'identificativo socket della connessione del docente.
     - `currentTappaIndex`: l'indice numerico della tappa attualmente visitata.
     - `students`: array di oggetti contenente i dettagli dei partecipanti (`socketId`, `nickname`, `score`, `answers`).
     - `status`: stato corrente della sessione (`LOBBY`, `TOUR`, `QUIZ`).

2. **La Logica di "Stanza" e Canali: `socket.join()` e `io.to()`:**
   - La suddivisione selettiva dei dispositivi non richiede filtraggi manuali con cicli `for`: si appoggia al meccanismo nativo delle **Rooms di Socket.io** (canali logici di broadcast).
   - **Ingresso nel Canale:** Quando il docente crea la stanza (`create-room`) e quando ciascuno studente si connette digitando il codice (`join-room`), il server invoca:
     ```javascript
     socket.join(pin);
     ```
     Questo comando registra formalmente l'identificativo di connessione (socket ID) del dispositivo all'interno del gruppo logico associato a quel PIN.
   - **Instradamento Selettivo:** Quando deve essere inviato un comando (es. avanzamento della visita o avvio quiz), il server usa la direttiva `io.to(pin).emit(...)`. In questo modo, i pacchetti WebSocket vengono instradati **esclusivamente** ai dispositivi registrati in quella stanza, isolando totalmente il traffico tra classi o gruppi diversi anche se connessi simultaneamente allo stesso server.
2. **Navigazione Centralizzata e Meccanismo del Segnale "Avanti" (WebSocket):**
   - **Il Problema del Controllo:** Durante una visita di gruppo, agli studenti viene inibita la navigazione autonoma (i tasti "Avanti" e "Indietro" sono disabilitati o bloccati con alert per impedire che la classe si disperda). Solo il dispositivo del docente ha i comandi di controllo attivi.
   - **Flusso Tecnico dell'Evento Passo dopo Passo:**
     1. **Invio del Segnale dal Client Docente:** Quando l'insegnante tocca "Prossima Tappa" (o un indice di tappa specifico), il frontend React emette un evento socket:
        ```typescript
        socket.emit('change-slide', { pin: roomPin, tappaIndex: nuovoIndice });
        ```
     2. **Ricezione ed Elaborazione sul Server (`server-side/scripts/sockets.js`):**
        - Il server intercetta l'evento tramite `socket.on('change-slide', ...)`.
        - Recupera la sessione attiva in memoria tramite il codice `pin` (`activeRooms.get(pin)`).
        - Aggiorna lo stato della stanza (`room.currentTappaIndex = tappaIndex`).
     3. **Diffusione in Broadcast Selettivo alla Stanza:**
        - Il server sfrutta il concetto di **Room di Socket.io** per isolare il traffico: invece di inviare il segnale a tutti i client connessi al server, invia il messaggio esclusivamente ai socket associati a quel determinato `pin`:
          ```javascript
          io.to(pin).emit('slide-changed', { tappaIndex: tappaIndex });
          io.to(pin).emit('room-updated', room);
          ```
     4. **Reazione Istantanea sui Dispositivi degli Studenti:**
        - I dispositivi degli studenti (in ascolto attivo tramite `socket.on('slide-changed')`) intercettano l'evento.
        - Lo stato React locale (`currentTappaIndex`) viene aggiornato immediatamente: l'interfaccia degli studenti carica la nuova opera, centra la planimetria sulla nuova posizione e, se configurato, attiva automaticamente la riproduzione vocale TTS sincronizzata.
3. **Quiz Collettivo Finale e Report:**
   - Al termine della visita, il docente avvia il quiz per tutta la stanza con un singolo click (`socket.emit('start-selected-quiz')`).
   - Gli studenti rispondono alle domande sincronizzate sui propri schermi entro il tempo limite (`submit-answer`).
   - Il server raccoglie le risposte, calcola i punteggi e trasmette in tempo reale alla schermata del docente il tabellone riassuntivo con i voti e le statistiche di apprendimento del gruppo.
