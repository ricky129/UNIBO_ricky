[[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Reti di calcolatori|← Reti di Calcolatori]]

### GUIDA COMPLETA ALLA PROGETTAZIONE DI RETI IPv4

### Fase 1: Analisi dei requisiti e Ordinamento

La regola d'oro per non sprecare indirizzi IP, non creare "buchi" e non sovrapporre le reti è **partire sempre dalla sottorete che richiede il maggior numero di host**, scendendo via via verso quella più piccola.

- **Attenzione:** Nel calcolo degli host richiesti per ogni LAN, ricordati sempre che l'indirizzo assegnato al router della sottorete (il Default Gateway) fa parte del conteggio.

### Fase 2: Calcolo dei parametri per ogni Sottorete

Per ogni LAN, in ordine di grandezza decrescente, esegui questi tre passaggi matematici partendo rigorosamente dalla parte destra dell'indirizzo (gli host):

1. **Trovare i bit per gli host:** Trova la potenza del due ($2^n$) che sia uguale o superiore al numero di host richiesti. Ricorda che 2 indirizzi del blocco sono intoccabili (Indirizzo di Rete e Broadcast).
    - *Esempio:* Servono 120 host (router incluso). $2^6 = 64$ non basta. Serve $2^7 = 128$. I bit da "bloccare" all'estrema destra per gli host sono **7**.
2. **Calcolare la maschera CIDR:** Sottrai i bit per gli host al totale di 32.
    - *Esempio:* $32 - 7 = 25$. La tua maschera di sottorete è **`/25`**.
3. **Convertire in decimale la Netmask:** Metti a `1` i bit della maschera calcolata e il resto a `0`, poi converti byte per byte.
    - *Esempio:* `/25` significa 25 bit a `1` (`11111111.11111111.11111111.10000000`). Convertito in decimale diventa **`255.255.255.128`**.

### Fase 3: Allocazione degli Indirizzi

Una volta decisa la grandezza del blocco (es. 128 indirizzi), devi posizionarlo nello spazio a disposizione.

1. **Indirizzo di Rete/Sottorete:** È il primo indirizzo in assoluto del blocco.
    - Per la primissima rete che calcoli, coincide con l'inizio dello spazio a tua disposizione (es. `130.136.0.0`).
    - Per le reti successive, parte *immediatamente dopo* l'indirizzo di broadcast della rete precedente (se la rete A finiva a `.0.255`, la rete B partirà da `.1.0`). Questo indirizzo **non può essere assegnato a un PC**.
2. **Primo Host Indirizzabile:** Aggiungi 1 all'indirizzo di rete (es. `130.136.0.1`).
3. **Indirizzo di Broadcast:** È l'indirizzo di "fine corsa" del tuo blocco, e si trova mettendo **tutti i bit della parte host a `1`**.
    - *Esempio:* Se il blocco parte da `.1.0` ed è lungo 128 indirizzi, il broadcast sarà `.1.127`.
4. **Ultimo Host / Indirizzo del Router:** È l'indirizzo che precede immediatamente il Broadcast. Si calcola mettendo tutti i bit della parte host a `1` **tranne l'ultimo a `0`**. Applica qui la "regola non regola" del professore: assegna questo ultimo indirizzo utile alla scheda di rete del Router (il Default Gateway) di quella sottorete.

### Fase 4: Le Super-Sottoreti (Subnetting Gerarchico)

Se l'esercizio ti chiede di raggruppare più LAN in un unico grande gruppo (es. IP2 che contiene la LAN A da 140 host e la LAN B da 120 host), devi guardare il blocco dall'alto.

1. **Somma il totale degli host** (140 + 120 = 260).
2. **Trova la potenza del due necessaria a contenerli tutti:** $2^8 = 256$ non basta. Serve $2^9 = 512$.
3. **Calcola la maschera "padre":** Hai 9 bit per gli host, quindi $32 - 9 = 23$. La maschera della super-sottorete è **`/23`** (`255.255.254.0`).
4. **Indirizzi di base:** L'indirizzo di partenza della super-sottorete è identico all'indirizzo di partenza della sua prima sottorete interna. Lo spazio che avanza tra la fine delle LAN interne e la fine dei 512 indirizzi della super-sottorete costituisce il "margine di elasticità" per la crescita futura.

### Fase 5: Simulare l'Instradamento (Esercizi su AND logico)

Se l'esercizio ti chiede come fa un router o un host a capire se deve spedire il pacchetto localmente o inviarlo su Internet, applica questa logica standard usata dalle macchine:

1. Fai l'operazione bit a bit di **AND** tra l'Indirizzo IP della Destinazione e la Maschera di Rete. Ottieni il "Valore A".
2. Fai l'operazione di **AND** tra l'Indirizzo IP del Router (o del mittente) e la Maschera di Rete. Ottieni il "Valore B".
3. **Test: Se A == B**, mittente e destinatario sono nella stessa sottorete. Il pacchetto viene spedito direttamente nella rete locale.
4. **Test: Se A != B**, il destinatario è fuori. Il pacchetto viene consegnato al Default Gateway (Padre) che deciderà la strada guardando la sua tabella di instradamento (Routing table).

### Fase 5.1: se l’esercizio non fornisce alcuna maschera di rete

Se l'esercizio non ti fornisce esplicitamente la maschera di rete scritta per esteso (es. `255.255.224.0`), significa che ti ha sicuramente fornito gli indizi per **calcolartela da solo**. In informatica, un host o un router deve *sempre* poter conoscere la propria maschera di rete per funzionare.

Ecco i quattro modi in cui un esercizio può nascondere o farti dedurre la tua maschera di rete locale (che tu poi userai in modo fisso per il test `A == B`):

**1. Tramite la notazione CIDR (es. `/18`)**
Spesso l'esercizio affianca all'indirizzo IP un numero preceduto da una barra, ad esempio `142.136.192.0 /18`. Questo numero ti dice in modo diretto quanti bit a `1` formano la maschera. Nel caso di `/18`, scrivi 18 bit a uno e il resto a zero, ottenendo esattamente la tua maschera `255.255.192.0`.

**2. Tramite il numero di host richiesti per la LAN**
Se il testo ti chiede di progettare una sottorete capace di ospitare, ad esempio, 140 host, applichi il procedimento visto nella nostra guida: calcoli la potenza del due necessaria a contenerli ($2^8 = 256$) scoprendo che ti servono 8 bit per gli host. La maschera di rete si calcola per differenza: $32 - 8 = 24$ bit (ovvero una maschera `/24` che equivale a `255.255.255.0`).

**3. Tramite il numero di sottoreti in cui è divisa la rete**
Se il testo ti dice solo "Una rete di Classe A divisa in 8 sottoreti", devi calcolare i bit "rubati". Per avere 8 sottoreti servono 3 bit rubati ($2^3 = 8$). Sapendo che una Classe A parte di base con 8 bit di rete, aggiungi i 3 bit rubati e ottieni la tua maschera: $8 + 3 = 11$ bit (una maschera `/11`, che equivale a `255.224.0.0`).

**4. Tramite la Maschera Implicita di Classe**
Se l'esercizio ti dà solo l'indirizzo IP (es. `142.136.0.0`) senza parlarti né di host né di sottoreti, allora si tratta di una rete semplice "di default". Il primo numero dell'indirizzo IP ti svela la "classe" di appartenenza e la sua maschera di base:

- **Classe A (da 1 a 126):** Maschera implicita a 8 bit (`/8` o `255.0.0.0`).
- **Classe B (da 128 a 191):** Maschera implicita a 16 bit (`/16` o `255.255.0.0`), come nel caso del `142.x.x.x`.
- **Classe C (da 192 a 223):** Maschera implicita a 24 bit (`/24` o `255.255.255.0`).

Se il testo ti fornisce esclusivamente un indirizzo completo come **`142.136.50.24`** e non ti dà nessun altro indizio (come il numero di host, il numero di sottoreti o una barra CIDR tipo **`/18`**), **è matematicamente impossibile indovinare se e come quell'indirizzo sia stato frammentato in sottoreti**. Un indirizzo IP, infatti, è di per sé solo una sequenza di 32 bit.

Di conseguenza, l'unica operazione logica e corretta che puoi fare è esattamente quella che hai descritto:

1. **Guardi solo il primo byte** (**`142`**).
2. Essendo compreso tra 128 e 191, deduci che l'indirizzo appartiene a una rete di **Classe B**.
3. Poiché non hai informazioni sul subnetting, assumi che si tratti di una rete "piatta" e applichi la **maschera di rete implicita o di default** della Classe B, in cui la parte di rete occupa i primi due byte e la parte host gli ultimi due.
4. Assegni quindi la maschera di default **255.255.0.0** (ovvero **`/16`**).