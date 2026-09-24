# Notes: 🌐 Reti di Calcolatori - Formulari d'Esame

---

## Indice dei Formulari

### Capitolo 1: Routing & Spanning Tree (Algoritmi di Rete)
- [FORMULARIO 1: Algoritmo Spanning Tree (Taglio dei rami)](#-formulario-1-algoritmo-spanning-tree-taglio-dei-rami)
- [FORMULARIO 2: Algoritmo Distance Vector (Tabelle di Routing)](#-formulario-2-algoritmo-distance-vector-tabelle-di-routing)

### Capitolo 2: Addressing, Subnetting & NAT (Indirizzamento IP)
- [FORMULARIO 3: Progettazione Reti Locali e Subnetting ad Albero](#-formulario-3-progettazione-reti-locali-e-subnetting-ad-albero)
- [FORMULARIO 4: Supernetting (Aggregazione di Rotte)](#-formulario-4-supernetting-aggregazione-di-rotte)
- [FORMULARIO 5: Tabelle NAT e Tracciamento Pacchetti](#-formulario-5-tabelle-nat-e-tracciamento-pacchetti)

### Capitolo 3: Transmission, Latenz & Performance (Prestazioni del Canale)
- [FORMULARIO 6: Prestazioni del "Tubo" TCP/IP (Capacità in Volo)](#-formulario-6-prestazioni-del-tubo-tcpip-capacit%C3%A0-in-volo)
- [FORMULARIO 7: Ritardi su Nodi Multipli (Store & Forward vs Cut-Through)](#-formulario-7-ritardi-su-nodi-multipli-store--forward-vs-cut-through)
- [FORMULARIO 8: Frammentazione MAC e Ritardo di Trasmissione Puro (IEEE 802.3)](#-formulario-8-frammentazione-mac-e-ritardo-di-trasmissione-puro-ieee-8023)
- [FORMULARIO 9: Topologie di Rete e Ritardi (Con o senza ACK)](#-formulario-9-topologie-di-rete-e-ritardi-con-o-senza-ack)
- [FORMULARIO 10: Modulazioni OFDM e Calcolo del Bitrate](#-formulario-10-modulazioni-ofdm-e-calcolo-del-bitrate)

### Capitolo 4: Wireless Networks (Reti Wireless)
- [FORMULARIO 11: Link Budget Wireless, Fresnel e Interferenze](#-formulario-11-link-budget-wireless-fresnel-e-interferenze)

### Capitolo 5: Data Link & Error Control (Controllo degli Errori)
- [FORMULARIO 12: Frammentazione IPv4 (Fragmentation & Reassembly)](#-formulario-12-frammentazione-ipv4-fragmentation--reassembly)
- [FORMULARIO 13: Bit Stuffing (Protocollo HDLC)](#-formulario-13-bit-stuffing-protocollo-hdlc)
- [FORMULARIO 14: Calcolo del CRC-8 (Cyclic Redundancy Check)](#-formulario-14-calcolo-del-crc-8-cyclic-redundancy-check)
- [FORMULARIO 15: Matrice di Parità e Correzione Errori](#-formulario-15-matrice-di-parit%C3%A0-e-correzione-errori)

### Capitolo 6: Software Defined Networking (SDN) & Security
- [FORMULARIO 16: Tabelle OpenFlow (SDN)](#-formulario-16-tabelle-openflow-sdn)
- [FORMULARIO 17: Combinazioni di Crittografia](#-formulario-17-combinazioni-di-crittografia)

---

## Capitolo 1: Routing & Spanning Tree (Algoritmi di Rete)

### 🌳 FORMULARIO 1: Algoritmo Spanning Tree (Taglio dei rami)

**🔍 Come riconoscerlo:** Ti viene data una mappa con delle linee spesse (le reti LAN) collegate da dei cerchi (i Bridge, es. B1, B2). Ti viene chiesto di *"marcare con una X i rami che vengono disabilitati e giustificare la risposta"*.

Questo esercizio si risolve visivamente in 3 passi esatti, applicando due semplici regole gerarchiche.

*   **PASSO 1: L'Elezione della Radice (Root Bridge)**
    Guarda tutti i Bridge nel disegno. Quello con l'identificativo numerico più basso (es. **B1** vince sempre su B2, B3, ecc.) viene eletto "Radice". Cerchialo. La Radice non disabiliterà mai nessuna delle sue porte.
*   **PASSO 2: Trovare il Bridge Designato per ogni singola LAN**
    Prendi in esame una linea LAN alla volta (es. LAN A, LAN B...). Per ogni LAN chiediti: *"Tra tutti i bridge attaccati a questa linea, chi è il più vicino alla Radice (facendo meno salti)?"*.
    Questo bridge diventa il **Bridge Designato** per quella LAN e manterrà il collegamento attivo.
    *   **La regola dello spareggio (FONDAMENTALE):** Se due bridge collegati alla stessa LAN si trovano all'esatta identica distanza dalla Radice, vince quello con l'**ID più basso**. (Esempio: se B2 e B4 distano entrambi 1 salto dalla radice B1, sulla LAN condivisa vince B2).
*   **PASSO 3: Metti le "X" (Disabilitazione)**
    Ora taglia tutto il resto. Qualsiasi bridge che **NON** ha vinto l'elezione come "Designato" su una specifica LAN, e che **NON** sta usando quella porta come sua via personale e diretta per andare verso la radice (Root Port), viene disabilitato. Metti una **X** su quel collegamento.

**Come scrivere la giustificazione (esempio tipo da esame):**
> *"Il link viene disabilitato perché B4 su LAN A è più distante dalla radice (B1) rispetto a B2. Sulla LAN D, B5 e B3 hanno la stessa distanza dalla radice, ma B5 viene disabilitato perché ha un indice maggiore di B3."*

*(Variante rara: se il testo dice "B1 subisce un crash", semplicemente eleggi come nuova radice il B2 e riapplica i tre passi da capo!)*

---

### 🗺️ FORMULARIO 2: Algoritmo Distance Vector (Tabelle di Routing)

**🔍 Come riconoscerlo:** Ti viene dato un grafo con dei nodi (A, B, C...) collegati da linee su cui ci sono dei numeri (i "pesi" o costi dei link). Ti si chiede di compilare la Tabella Iniziale e la Tabella Finale per uno specifico nodo.

Il procedimento è puramente visivo e meccanico, ma nasconde una trappola nella colonna "Next Hop" (o "Successivo").

#### PASSO 1: La Tabella Iniziale (All'accensione del nodo)
Quando un router si accende, vede solo i nodi a cui è collegato direttamente tramite un cavo fisico. Di tutto il resto della rete non sa nulla.
Se l'esercizio ti chiede la tabella del **Nodo A**, guarda solo le linee che partono da A:
1.  **Destinazione:** Elenca tutti i nodi della rete (B, C, D, E, F, G).
2.  **Costo:** Se c'è un cavo diretto tra A e la destinazione, scrivi il numerino scritto sul cavo. Se NON c'è un cavo diretto, scrivi il simbolo dell'infinito ($\infty$).
3.  **Successivo (Next Hop):** Per i nodi collegati direttamente, il Next Hop è **il nodo stesso** (es. per andare a B, vado verso B). Per i nodi a costo $\infty$, metti un trattino "-".

#### PASSO 2: La Tabella Finale (A convergenza raggiunta)
Dopo che i router si sono scambiati le informazioni (l'algoritmo ha raggiunto la convergenza), ogni nodo conosce la mappa completa della rete. 
Per ogni destinazione della tabella, cerca visivamente sul disegno il percorso totale che fa la **somma matematica dei costi più bassa possibile**.

#### PASSO 3: La Trappola del "Next Hop" (Successivo)
Quando trovi il percorso più breve per una destinazione lontana (es. per andare da A verso G), la colonna "Costo" sarà la somma totale di tutti i passetti (es. $1+1+1 = 3$).
Ma nella colonna "Successivo" **NON devi scrivere la destinazione finale**, e **NON devi scrivere tutto il percorso**! Devi scrivere **SOLO il primissimo nodo** a cui A deve passare il pacchetto per iniziare quel percorso vincente.

#### 🛠 Esempio Pratico (Dall'esame del 28 Maggio 2014)
Il **Nodo A** ha collegamenti diretti verso D (costo 1), E (costo 1), B (costo 4) e C (costo 8).
Dobbiamo fare le tabelle per il **Nodo A**.

**TABELLA INIZIALE di A:**
*   **Verso B:** Costo **4**, Successivo **B** (vicino diretto)
*   **Verso C:** Costo **8**, Successivo **C** (vicino diretto)
*   **Verso D:** Costo **1**, Successivo **D** (vicino diretto)
*   **Verso E:** Costo **1**, Successivo **E** (vicino diretto)
*   **Verso F:** Costo $\infty$, Successivo **-**
*   **Verso G:** Costo $\infty$, Successivo **-**

**TABELLA FINALE di A:**
*   **Verso B:** Il cavo diretto costava 4. Ma se faccio A $\rightarrow$ E $\rightarrow$ B, il costo è $1+1=2$. Il costo è **2**. Il primo passo partendo da A è verso E. Quindi Successivo = **E**.
*   **Verso C:** Il cavo diretto costava 8. Ma se faccio A $\rightarrow$ E $\rightarrow$ C, il costo è $1+3=4$. Costo = **4**, Successivo = **E**.
*   **Verso D:** Il cavo diretto costa 1. Non ci sono scorciatoie. Costo = **1**, Successivo = **D**.
*   **Verso E:** Costo = **1**, Successivo = **E**.
*   **Verso F:** Il percorso più breve è A $\rightarrow$ E $\rightarrow$ F ($1+1=2$). Costo = **2**, Successivo = **E**.
*   **Verso G:** Il percorso più breve è A $\rightarrow$ E $\rightarrow$ F $\rightarrow$ G ($1+1+1=3$). Costo = **3**, Successivo = **E**. (Anche se G è lontanissimo, per iniziare il cammino A deve buttare il pacchetto verso E).

---

## Capitolo 2: Addressing, Subnetting & NAT (Indirizzamento IP)

### 📝 FORMULARIO 3: Progettazione Reti Locali e Subnetting ad Albero

#### 🥇 LE 3 REGOLE D'ORO PRELIMINARI

1.  **La regola delle potenze del 2:** Per sapere quanto deve essere "larga" una sottorete, prendi il numero di host richiesto dal testo e trova la **potenza del 2 immediatamente superiore**.
    *   *Esempio:* Se servono 44 host, la potenza superiore è $2^6 = 64$. Significa che ti servono **6 bit per gli host**.
    *   *Attenzione:* Ricorda sempre che in ogni blocco **si perdono 2 indirizzi** (il primo è l'Indirizzo di Rete, l'ultimo è il Broadcast). Se ti chiedono 63 host, $2^6=64$ non basta (64-2=62 utili), devi saltare a $2^7=128$.
2.  **Il calcolo della Netmask:** Se hai trovato che ti servono $h$ bit per gli host, la maschera di rete (in notazione CIDR) sarà sempre **/ (32 - h)**.
    *   *Esempio:* Con 6 bit per gli host, la maschera è $/26$ (cioè $32 - 6$). In decimale sarà `255.255.255.192` (perché l'ultimo byte ha i primi due bit a 1: `11000000`).
3.  **La regola del Router e del Gateway:** Nelle soluzioni del professore, l'indirizzo IP assegnato al Router di una sottorete è (salvo diverse indicazioni) **sempre l'ultimo indirizzo utile prima del Broadcast** (Broadcast - 1). Il "Default Gateway" di una sottorete, invece, è sempre l'indirizzo IP del router "Padre" che sta sopra di lei nell'albero.

#### 📝 IL PROCEDIMENTO PASSO-PASSO
L'esercizio ti presenta un albero gerarchico: c'è Internet in cima, poi la Rete N (la radice), che si divide nei rami A e B, che a loro volta si dividono in A1, A2, ecc.

1.  **Analizza la Rete Principale (N):** Il testo fornisce sempre l'IP e il CIDR di partenza (es. `Network N = 155.136.248.0 / 21`).
    *   *Netmask:* converti il `/21` in decimale (`255.255.248.0`).
    *   *Spazio totale:* $32 - 21 = 11$ bit per gli host $\rightarrow$ $2^{11} = 2048$ indirizzi totali.
    *   *Broadcast:* Metti a `1` tutti gli 11 bit di host dell'indirizzo base $\rightarrow$ `155.136.255.255`.
    *   *Router IP:* È l'indirizzo prima del broadcast $\rightarrow$ `155.136.255.254`.
2.  **Ordina i rami per grandezza (FONDAMENTALE):** Non devi assegnare gli indirizzi in ordine alfabetico, ma **partendo sempre dalla sottorete che richiede più host!** Se sullo stesso livello gerarchico la Subnet B richiede 520 host e la Subnet A ne richiede 220, **devi calcolare prima la B e poi la A** per non frammentare lo spazio.
3.  **Il metodo a Matrioska (Assegnazione a cascata):**
    *   *I figli iniziano dove inizia il padre:* Il primissimo indirizzo della prima sottorete figlia (es. A1) **coincide esattamente** con il primo indirizzo della rete padre (A).
    *   *I fratelli si accodano:* La seconda sottorete figlia (es. A2) inizierà **esattamente all'indirizzo successivo** al broadcast di A1.
    *   *Il salto al ramo successivo:* Quando hai finito di calcolare tutto ciò che sta dentro il macro-blocco A, il ramo parallelo (es. B) inizierà all'indirizzo successivo all'ultimissimo indirizzo (broadcast) dell'intero macro-blocco A.

#### 🚰 La Regola del "Salto" (Subnet con più di 256 Host)
Quando devi gestire più di 256 host, la dimensione del tuo blocco supera la capacità di un singolo byte. Questo significa che l'indirizzamento **"trabocca" (fa riporto) dal 4° byte al 3° byte** dell'indirizzo IP.
In questi casi, la scorciatoia mentale è **calcolare l'indirizzo di Broadcast lavorando sul 3° byte e poi "tornare indietro" per ricavare Router e Ultimo Host**:

1.  **Trova la potenza del due necessaria** (es. per 900 host serve un blocco da 1024).
2.  **Calcola il salto sul 3° byte:** Dividi la potenza di due per 256.
    *   Blocco da 512 $\rightarrow$ $512 / 256 =$ **2**
    *   Blocco da 1024 $\rightarrow$ $1024 / 256 =$ **4**
    *   Blocco da 2048 $\rightarrow$ $2048 / 256 =$ **8**
3.  **Calcola il Broadcast:** Prendi il 3° byte dell'Indirizzo di Rete, aggiungi il **(Salto - 1)**, e metti **.255** nel 4° byte.
4.  **Torna indietro:** Togli 1 per il Router (Broadcast - 1), togli un altro 1 per l'Ultimo Host (Router - 1).

##### Esempio 1: Blocco da 1024 host (Subnet A del compito)
*   Requisito: 999 host. Potenza del due superiore: **1024**.
*   Indirizzo di rete di partenza assegnato: `155.155.248.0 /22`.
*   *Calcolo del salto:* $1024 / 256 =$ **4**
*   *Rete:* `155.155.248.0`
*   *Primo Host:* (Rete + 1) $\rightarrow$ `155.155.248.1`
*   *Calcolo Broadcast:* Prendo il 3° byte (`248`), sommo il Salto meno uno (`4 - 1 = 3`). Diventa `251`. Metto `.255` in fondo $\rightarrow$ **`155.155.251.255`**
*   *Router:* (Broadcast - 1) $\rightarrow$ **`155.155.251.254`**
*   *Ultimo Host:* (Router - 1) $\rightarrow$ **`155.155.251.253`**

##### Esempio 2: Blocco da 512 host (Subnet A2 del compito)
*   Requisito: 331 host. Potenza del due superiore: **512**.
*   Indirizzo di rete di partenza assegnato: `122.100.180.0 /23`.
*   *Calcolo del salto:* $512 / 256 =$ **2**
*   *Rete:* `122.100.180.0`
*   *Primo Host:* (Rete + 1) $\rightarrow$ `122.100.180.1`
*   *Calcolo Broadcast:* Prendo il 3° byte (`180`), sommo il Salto meno uno (`2 - 1 = 1`). Diventa `181`. Metto `.255` in fondo $\rightarrow$ **`122.100.181.255`**
*   *Router:* (Broadcast - 1) $\rightarrow$ **`122.100.181.254`**
*   *Ultimo Host:* (Router - 1) $\rightarrow$ **`122.100.181.253`**

#### ⚡ La Regola Veloce del "(Potenza di due) - 4" (Subnet con meno di 256 Host)
Se la rete richiede meno di 256 host (ovvero finché il blocco è più piccolo di 256 indirizzi, come 8, 16, 32, 64, 128, e le operazioni avvengono tutte all'interno del 4° byte), puoi calcolare l'Ultimo Host direttamente sommando `(Dimensione del blocco) - 4` al Primo Host.
1.  Trovi la potenza del due necessaria (es. 64).
2.  **Rete:** Base (es. .0).
3.  **Primo host:** Base + 1 (es. .1).
4.  **Ultimo host:** Primo host + (64 - 4) = Primo host + 60 (es. .61).
5.  **Router:** Ultimo host + 1 (es. .62).
6.  **Broadcast:** Router + 1 (es. .63).

---

### ✂️ FORMULARIO 4: Supernetting (Aggregazione di Rotte)

**🔍 Come riconoscerlo:** Il testo ti fornisce due o più reti (o indirizzi IP) e ti chiede se è possibile fare "super-netting" per accorparle in un'unica super-rete, indicando il nuovo indirizzo IP e la nuova netmask. L'obiettivo è trovare la "radice comune" binaria più lunga tra gli indirizzi.

*   **PASSO 1: Converti in binario il byte critico**
    Guarda gli indirizzi IP forniti e individua in quale "blocco" (byte) i numeri iniziano a differire. Converti solo quel byte in binario.
    *Esempio:* Dati `55.111.11.32` e `55.112.24.97`. Il byte critico è il secondo (111 vs 112).
    *   111 = `01101111`
    *   112 = `01110000`
*   **PASSO 2: Trova il "Match" (i bit identici)**
    Metti in colonna i due byte binari e, partendo da sinistra, conta quanti bit sono esattamente uguali prima di trovare una differenza.
    *   55 . **011**01111
    *   55 . **011**10000
    I primi 3 bit del secondo byte (`011`) sono identici.
*   **PASSO 3: Calcola la nuova Netmask (/N)**
    Somma tutti i bit uguali partendo dal primo byte. Quella è la tua nuova maschera CIDR.
    *Esempio:* Il primo byte (`55`) ha 8 bit identici. Il secondo byte ha 3 bit identici.
    Nuovo CIDR: $8 + 3 = \mathbf{/11}$. In decimale, `/11` significa `255.224.0.0` (il secondo byte ha i primi 3 bit a 1, ovvero `11100000`).
*   **PASSO 4: Trova l'Indirizzo della Super-rete**
    Prendi i bit identici trovati e metti a zero tutti gli altri bit a destra.
    *   Byte 1: `55`
    *   Byte 2: `011` seguito da cinque zeri $\rightarrow$ `01100000` (che in decimale fa **96**).
    *   Byte 3 e 4: tutti zeri $\rightarrow$ `.0.0`
    L'indirizzo della Super-rete è **`55.96.0.0 / 11`**.

---

### 🎛 FORMULARIO 5: Tabelle NAT e Tracciamento Pacchetti

**🔍 Come riconoscerlo:** Ti presenta uno schema visivo con un Host in una rete privata (LAN), un Router NAT in mezzo, e un Server su Internet (WAN). Il tuo scopo è compilare la tabella interna del NAT e gli Header (Sorgente e Destinazione) dei 4 pacchetti in volo.

**La Regola d'Oro:** Il NAT modifica solo l'indirizzo e la porta del mittente in uscita verso Internet, e solo l'indirizzo e la porta del destinatario in ingresso verso la rete locale. L'indirizzo e la porta del Server Esterno **non cambiano MAI** in nessun pacchetto.

#### 🧱 I 3 ATTORI IN GIOCO
Prima di scrivere, estrai dal disegno dell'esercizio questi 3 dati:
1.  **L'Host Privato (Host A):** Trova il suo IP privato (es. `10.0.0.2`) e la sua porta generata casualmente (es. `15667`).
2.  **Il Server Esterno (Server S):** Trova il suo IP pubblico (es. `78.12.45.17`) e la sua porta di ascolto (es. `2247`).
3.  **Il Router NAT (Lato Internet):** Trova il suo IP pubblico che affaccia su Internet (es. `138.76.29.7`).

#### 📝 IL PROCEDIMENTO PASSO-PASSO

*   **PASSO 1: Il Pacchetto in Uscita sulla Rete Privata (Host $\rightarrow$ Router NAT)**
    L'host A crea il pacchetto originale.
    *   **S (Source):** IP e Porta dell'Host A.
    *   **D (Destination):** IP e Porta del Server S.
*   **PASSO 2: Compila la Tabella NAT (Translation Table)**
    Il Router riceve il pacchetto e maschera l'Host A con il proprio IP pubblico, inventandosi una nuova porta per riconoscere la conversazione. *(Se il testo non fornisce questa porta, inventane una alta, es. `5001`).*
    *   **LAN SIDE (Lato Privato):** L'IP e la Porta originali dell'Host A.
    *   **WAN SIDE (Lato Pubblico):** L'IP pubblico del Router NAT e la nuova porta inventata.
*   **PASSO 3: Il Pacchetto in Uscita su Internet (Router NAT $\rightarrow$ Server S)**
    Il router riscrive il mittente del pacchetto guardando la riga "WAN SIDE" che hai appena creato nella tabella.
    *   **S (Source):** IP pubblico del Router NAT e Nuova Porta inventata.
    *   **D (Destination):** IP e Porta del Server S (Rimangono invariati!).
*   **PASSO 4: Il Pacchetto di Risposta su Internet (Server S $\rightarrow$ Router NAT)**
    Il server S risponde invertendo Sorgente e Destinazione del pacchetto che ha appena ricevuto.
    *   **S (Source):** IP e Porta del Server S.
    *   **D (Destination):** IP pubblico del Router NAT e Nuova Porta inventata.
*   **PASSO 5: Il Pacchetto di Risposta sulla Rete Privata (Router NAT $\rightarrow$ Host A)**
    Il router riceve la risposta, guarda la Tabella NAT, riconosce la porta ed effettua il forwarding.
    *   **S (Source):** IP e Porta del Server S (Rimangono invariati!).
    *   **D (Destination):** IP e Porta dell'Host A.

##### 🛠 Esempio Pratico (Basato sull'esame di Gennaio 2021)
Host A (`10.0.0.2`, porta `15667`), Server S (`78.12.45.17`, porta `2247`), Router NAT (`138.76.29.7`). Ci inventiamo la porta NAT `5001`.

1.  **Tabella NAT:**
    *   **WAN SIDE:** `138.76.29.7, 5001`
    *   **LAN SIDE:** `10.0.0.2, 15667`
2.  **Private Network packet header (Invio $\rightarrow$):**
    *   **S:** `10.0.0.2, 15667` | **D:** `78.12.45.17, 2247`
3.  **Internet packet header (Invio $\rightarrow$):**
    *   **S:** `138.76.29.7, 5001` | **D:** `78.12.45.17, 2247`
4.  **Internet packet header (Risposta $\leftarrow$):**
    *   **S:** `78.12.45.17, 2247` | **D:** `138.76.29.7, 5001`
5.  **Private Network packet header (Risposta $\leftarrow$):**
    *   **S:** `78.12.45.17, 2247` | **D:** `10.0.0.2, 15667`

---

## Capitolo 3: Transmission, Latenz & Performance (Prestazioni del Canale)

### 🚰 FORMULARIO 6: Prestazioni del "Tubo" TCP/IP (Capacità in Volo)

**🔍 Come riconoscerlo:** Il testo recita *"Gli elaboratori A e B sono collegati da una rete con ampiezza di banda BW e RTT... Si calcoli il numero massimo $N_{IP}$ di pacchetti IP della dimensione massima che A può inviare prima di ricevere un bit di acknowledgement"*.

Questo è un esercizio matematico di calcolo della "Capacità in volo" del canale. A deve riempire il tubo di pacchetti mentre aspetta che la conferma di B (l'ACK) faccia il viaggio di ritorno.

*   **PASSO 1: Fissa la dimensione del Pacchetto Massimo ($MAX\_IP$)**
    Il protocollo IPv4 ha un limite rigido. Un datagramma completo non può superare i $65535 \text{ Byte}$ (pari a $2^{16} - 1$). Poiché la banda viene data in bit al secondo, **converti subito i Byte in bit**:
    **$MAX\_IP = 65535 \times 8 = \mathbf{524.280 \text{ bit}}$**
    Questo è il tuo "mattoncino" fisso.
*   **PASSO 2: Calcola la Capacità in Volo ($2C$)**
    Il testo fornisce il *Round Trip Time* (RTT), che è il tempo di andata e ritorno ($RTT = 2 \times \text{Ritardo } D$).
    Poiché l'ACK impiega un tempo $RTT$ totale dal momento in cui il primo bit parte, il mittente può trasmettere ininterrottamente per tutto l'intero $RTT$ prima di essere interrotto.
    Quindi, la quantità di bit totali che entrano nel tubo è:
    **$Bit\_Totali = \text{RTT (in secondi)} \times \text{Banda (in bps)}$**
    *(Esempio: se $RTT = 200 \text{ ms}$ e Banda = $1 \text{ Gbps}$ $\rightarrow$ $0,2 \text{ s} \times 10^9 \text{ bps} = 2 \times 10^8 \text{ bit}$).*
*   **PASSO 3: La Divisione (Troncata)**
    Dividi la capacità del tubo per la dimensione del mattoncino calcolato al Passo 1 per ottenere il numero di pacchetti ($N_{IP}$):
    **$N_{IP} = \lfloor \frac{\text{Bit\_Totali}}{524.280} \rfloor$**

    ⚠️ **Attenzione:** Le parentesi $\lfloor \dots \rfloor$ indicano che devi **sempre approssimare per difetto** (troncare i decimali). Se ottieni $19,07$, la risposta è **19 pacchetti**, perché il testo chiede quanti pacchetti *completi* possono essere spediti.

---

### ⚡ FORMULARIO 7: Ritardi su Nodi Multipli (Store & Forward vs Cut-Through)

**🔍 Il concetto:** Questo esercizio calcola le latenze di rete in scenari con più nodi intermedi. La chiave è distinguere se il nodo aspetta di avere in mano tutto il pacchetto prima di passarlo (Store & Forward), o se lo lancia via appena legge l'header (Cut-Through).

#### 🧱 I DATI PRELIMINARI (La tua cassetta degli attrezzi)
Indipendentemente dalla modalità, calcola questi due mattoncini base per un singolo link:
1.  **Ritardo di Trasmissione di 1 intero pacchetto ($T$):**
    $T = \frac{\text{Dimensione dell'intero pacchetto (bit)}}{\text{Banda (BW in bps)}}$
2.  **Ritardo di Propagazione ($P$):**
    Se non ti viene dato già in microsecondi ($\mu s$), lo calcoli come $P = \frac{\text{Distanza}}{\text{Velocità del segnale}}$.
3.  **Conta i Link ($N$):**
    Il numero di "salti" (link fisici) è sempre uguale al **numero di switch/router + 1**. *(Esempio: se c'è 1 switch in mezzo, i link sono 2. Se ci sono 3 switch, i link sono 4).*

#### 🐌 MODALITÀ A: "STORE & FORWARD" (Memorizza e Inoltra)
In questa modalità, lo switch riceve l'intero pacchetto bit per bit, lo salva in memoria, e solo alla fine inizia a ritrasmetterlo sul cavo successivo.
Poiché il pacchetto deve subire l'intero tempo di trasmissione su ogni singolo cavo, la latenza totale ($L$) è la somma dei ritardi di trasmissione e propagazione moltiplicata per il numero di link ($N$).
**$L_{Totale} = (N \times T) + (N \times P)$**

##### 🛠 Esempio Pratico (Dall'esame del 5 Giugno 2012):
*   *Dati:* 3 Switch (quindi **4 Link**), Banda = 1 Gbps, Pacchetto = 5000 bit, Propagazione $P$ = 10 $\mu s$ per link.
*   *Calcolo mattoncini:* $T = \frac{5000 \text{ bit}}{10^9 \text{ bps}} = 5 \times 10^{-6} \text{ s} = \mathbf{5 \ \mu s}$. $P = \mathbf{10 \ \mu s}$.
*   *Calcolo Store & Forward:* $L = (4 \times 5 \ \mu s) + (4 \times 10 \ \mu s) = 20 + 40 = \mathbf{60 \ \mu s}$.

#### ⚡ MODALITÀ B: "CUT-THROUGH" (Inoltro Rapido)
In questa modalità, lo switch non aspetta tutto il pacchetto: legge solo i primissimi bit dell'intestazione (header) e inizia a trasmettere il pacchetto sul cavo successivo mentre la coda sta ancora entrando.

1.  **Il Nuovo Mattoncino (Cut-Through Delay - $CTD$):**
    Devi calcolare quanto tempo impiega lo switch a leggere quei bit iniziali dell'header.
    **$CTD = \frac{\text{Numero di bit letti}}{\text{Banda (BW in bps)}}$**
2.  **La Formula Infallibile:**
    L'intero pacchetto subisce il ritardo di trasmissione ($T$) **una sola volta** (quella necessaria al mittente originale per metterlo sul primo cavo). Tutti i nodi successivi aggiungono solo il piccolissimo ritardo di $CTD$. La propagazione, invece, si paga su tutti i cavi.
    **$L_{Totale} = T + (N \times P) + (\text{Numero Switch} \times CTD)$**

##### 🛠 Esempio Pratico (Variante Cut-Through, 2012):
*   *Dati:* Stessa rete di prima (3 Switch, **4 Link**, $T = 5 \ \mu s$, $P = 10 \ \mu s$). Lo switch inoltra dopo aver letto **128 bit**.
*   *Calcolo CTD:* $CTD = \frac{128 \text{ bit}}{10^9 \text{ bps}} = 128 \text{ ns} = \mathbf{0,128 \ \mu s}$.
*   *Calcolo Cut-Through:*
    *   $T$ (pagato 1 volta) = $5 \ \mu s$.
    *   Propagazione totale (4 link) = $4 \times 10 \ \mu s = 40 \ \mu s$.
    *   Ritardo dei 3 switch = $3 \times 0,128 \ \mu s = 0,384 \ \mu s$.
    *   **$L = 5 + 40 + 0,384 = \mathbf{45,384 \ \mu s}$**.

---

### 📦 FORMULARIO 8: Frammentazione MAC e Ritardo di Trasmissione Puro (IEEE 802.3)

**🔍 Come riconoscerlo:** Il testo ti chiede di calcolare il Ritardo di Trasmissione ($RdT$) di un file abbastanza grande (es. 1 MB, 64 KB) su una rete Ethernet (IEEE 802.3) con una certa banda, nominandoti esplicitamente "indirizzi MAC di 6 B".

**LA REGOLA D'ORO (L'Header Ethernet):**
Quando un file viene messo sul cavo, viene spezzettato in frammenti (Payload) che possono contenere **al massimo 1500 Byte**. 
A ciascun frammento il protocollo IEEE 802.3 deve per forza "appiccicare" un'intestazione e una coda (Header + Trailer) che pesano **esattamente 26 Byte**. Devi sapere a memoria da cosa sono composti questi 26 Byte:
*   **7 B** di Preamble (Preambolo per sincronizzare il clock)
*   **1 B** di Start-of-frame (Delimitatore di inizio)
*   **6 B** di MAC Destinazione
*   **6 B** di MAC Sorgente
*   **2 B** di Lunghezza
*   **4 B** di Checksum (Controllo errori in coda)
*(Totale = 26 Byte fissi per ogni pacchetto!)*

---

#### 📝 IL PROCEDIMENTO PASSO-PASSO (Applicato al 9 Sett. 2015)

*Dati dell'esercizio: Oggetto $O = 1 \text{ MB}$, Banda = $10 \text{ Gbps}$ ($10^{10} \text{ bps}$).*

**PASSO 1: Converti l'oggetto in Byte esatti**
Non usare $1.000.000$. Nel mondo informatico, 1 MegaByte è una potenza del due!
$1 \text{ MB} = 2^{20} \text{ B} = \mathbf{1.048.576 \text{ B}}$.

**PASSO 2: Trova quanti "vagoni" pieni e il resto**
Dividi la dimensione totale per il payload massimo di 1500 B.
$1.048.576 / 1500 = \mathbf{699}$ pacchetti pieni, con un avanzo decimale.
*   Dati nei pacchetti pieni: $699 \times 1500 = 1.048.500 \text{ B}$.
*   Dati "avanzati" per l'ultimissimo pacchetto: $1.048.576 - 1.048.500 = \mathbf{76 \text{ B}}$.
*(Hai quindi 699 frame piene + 1 frame semi-vuota, per un totale di 700 frames)*.

**PASSO 3: Calcola la dimensione fisica totale dei pacchetti**
Ora aggiungi i **26 B** di overhead Ethernet a ciascuna tipologia di pacchetto.
*   **Dimensione Frame Piena:** $1500 \text{ B} + 26 \text{ B} = \mathbf{1526 \text{ B}}$.
*   **Dimensione Ultima Frame:** $76 \text{ B} + 26 \text{ B} = \mathbf{112 \text{ B}}$.
*(Nota: il campo "padding" si usa solo se il frame è minuscolo e non raggiunge i 64 B totali per la rilevazione delle collisioni, ma qui l'ultimo frame è 112 B, quindi il padding è zero)*.

**PASSO 4: Calcola i Ritardi di Trasmissione ($RdT$) in microsecondi**
Applica la formula classica $RdT = \frac{\text{Dimensione in bit}}{\text{Banda in bps}}$. Ricorda sempre di **moltiplicare per 8** per passare da Byte a bit!
*   **RdT Frame Piena:** $\frac{1526 \times 8}{10^{10}} = \frac{12208}{10^{10}} \text{ s} = 1,2208 \times 10^{-6} \text{ s} = \mathbf{1,2208 \ \mu s}$.
*   **RdT Ultima Frame:** $\frac{112 \times 8}{10^{10}} = \frac{896}{10^{10}} \text{ s} = 0,0896 \times 10^{-6} \text{ s} = \mathbf{0,0896 \ \mu s}$.

**PASSO 5: Somma Tutto**
Moltiplica il RdT della frame piena per il numero di frame piene (699) e somma l'ultimo pezzettino.
$\text{RdT Totale} = (699 \times 1,2208 \ \mu s) + 0,0896 \ \mu s = 853,3392 + 0,0896 = \mathbf{854,2352 \ \mu s}$.

---

### ⏱️ FORMULARIO 9: Topologie di Rete e Ritardi (Con o senza ACK)

**🔍 Come riconoscerlo:** L'esercizio si divide in due macrocasi a seconda che il testo chieda o meno di considerare i messaggi di conferma (ACK).

Prima di applicare le formule, scrivi sempre sul foglio le **3 conversioni obbligatorie**:
1.  **I Dati (File e Frame):** Vanno sempre in **bit** (moltiplica i Byte per 8). Fai attenzione ai prefissi: $1 \text{ KB} = 1024 \text{ Byte}$, $1 \text{ MB} = 1024 \text{ KB}$.
2.  **La Banda (Capacità):** Va sempre in **bps** (potenze del dieci). $100 \text{ Mbps} = 100 \times 10^6 \text{ bps}$.
3.  **Il Ritardo di Trasmissione ($T$):** Si calcola come $T = \frac{\text{bit da trasmettere}}{\text{bps della banda}}$.

#### I Parametri Base da calcolare sempre all'inizio
*   **$T_{tot}$:** Il tempo per trasmettere l'intero volume di dati (es. se sono 2 file da 100MB, calcola $T$ su 200MB totali).
*   **$P$:** Il tempo di propagazione sul singolo segmento (fornito dal testo, es. $1 \mu s$).
*   **$T_{frame}$:** Il tempo di trasmissione di un singolo frame MAC (dimensione in bit di 1 singolo frame diviso la Banda).
*   **$N_{frame}$:** Il numero totale di frame (dimensione totale diviso dimensione del singolo frame).

---

#### CASISTICA 1: Trasmissione CONTINUA ("Tempo minimo" / Senza ACK)
**🔍 Come riconoscerla:** Il testo chiede semplicemente il "tempo totale minimo" e **NON** fa alcuna menzione agli Acknowledgement (ACK). Si assume che l'host trasmetta tutto a raffica.

*   **A) Topologia a BUS Condiviso (o HUB unico)**
    C'è un solo canale fisico (l'Hub è un ripetitore di livello 1 e non memorizza). L'host trasmette tutti i dati, e si attende che l'ultimo bit arrivi in fondo al cavo.
    **$L = T_{tot} + P$**
*   **B) Topologia a STELLA con SWITCH CENTRALE**
    Lo Switch usa lo *Store and Forward* (Livello 2 MAC). Quando riceve l'ultimo frame del file, deve prima memorizzarlo tutto (ritardo pari a $T_{frame}$) prima di rimetterlo sul cavo uscente verso la destinazione.
    **$L = T_{tot} + P_{host \rightarrow switch} + T_{frame} + P_{switch \rightarrow dest}$**

---

#### CASISTICA 2: Trasmissione con "Ritardo indotto dagli ACK"
**🔍 Come riconoscerla:** Il testo contiene la frase: *"Trascurare la dimensione degli Ack, ma non il loro ritardo indotto"*.
Questo significa che per **ogni singolo frame**, il mittente deve aspettare che il segnale arrivi a destinazione e che l'ACK torni fisicamente indietro prima di inviare il frame successivo.

*   **A) Topologia con HUB CENTRALE (Ritardo con ACK)**
    L'Hub non trattiene i frame. Ma il segnale deve attraversare 2 segmenti per andare dal Mittente alla Destinazione (Host -> Hub -> Dest) e altri 2 segmenti per il ritorno dell'ACK. Totale: **4 viaggi** per ogni frame.
    **$L = T_{tot} + (N_{frame} \times 4P)$**
    *(Esempio: $16 \text{ s di trasmissione} + (2.000.000 \text{ frame} \times 4 \mu s) = 16 + 8 = 24 \text{ secondi}$).*
*   **B) Topologia a STELLA con SWITCH CENTRALE (Ritardo con ACK)**
    In aggiunta ai 4 viaggi fisici ($4P$), lo switch impone il suo ritardo *Store and Forward* ($T_{frame}$) per ogni frame che attraversa il centro. Poiché si trascura la dimensione degli ACK, lo switch ritarderà solo i frame dati di andata.
    **$L = T_{tot} + (N_{frame} \times 4P) + (N_{frame} \times T_{frame\_switch})$**

---

### 📊 FORMULARIO 10: Modulazioni OFDM e Calcolo del Bitrate

**🔍 Come riconoscerlo:** Esercizi sulle Modulazioni (OFDM, QPSK, QAM) e il calcolo del Bitrate. L'obiettivo è capire quanta informazione passa nel canale in base a quanto sono complessi i simboli che viaggiano nelle sub-carrier.

#### 📚 PASSO 0: Il Dizionario delle Modulazioni (Da sapere a memoria!)
Ogni codifica utilizza un certo numero di *simboli* diversi sul diagramma di fase/ampiezza. A noi interessa sapere quanti bit trasporta un singolo simbolo (calcolato come $\log_2(\text{numero di simboli})$):
*   **BPSK** (Binary PSK): 2 simboli $\rightarrow$ **1 bit/simbolo**
*   **QPSK** (Quadrature PSK): 4 simboli $\rightarrow$ **2 bit/simbolo**
*   **8-QAM**: 8 simboli $\rightarrow$ **3 bit/simbolo**
*   **16-QAM**: 16 simboli $\rightarrow$ **4 bit/simbolo**
*   **64-QAM**: 64 simboli $\rightarrow$ **6 bit/simbolo**

#### 🧮 LE 2 FORMULE FONDAMENTALI

##### FORMULA 1: Calcolo del Bitrate Nominale del canale
**$\text{Bitrate Nominale (bps)} = \text{Sub-carrier} \times \text{Symbol Rate} \times \text{Bit/Simbolo}$**
*   **Sub-carrier:** I canali paralleli. Se il testo dice *OFDM a 40 sub-carrier*, usa 40. Se dice *canale narrowband (singola frequenza)*, usa 1.
*   **Symbol Rate:** I simboli al secondo generati dal sistema (es. 500.000 Sym/sec).
*   **Bit/Simbolo:** Il valore della tabellina al Passo 0 (es. QPSK = 2).

##### FORMULA 2: Calcolo del Tempo di Trasmissione
**$T_{trasmissione} = \frac{\text{Dimensione del File (in bit!)}}{\text{Bitrate Nominale (in bps)}}$**
*   *Attenzione all'unità di misura:* Se il file è espresso in *Mbit* (Megabit, es. 16 Mbit $\rightarrow$ $16.000.000 \text{ bit}$). Se espresso in *Byte* (MB o KB), moltiplica sempre per 8 prima di dividere!

#### 🧩 LE 2 VARIANTI DELL'ESERCIZIO

##### VARIANTE A: Calcolo Diretto
*Esempio 1: Se uso una OFDM da 40 subcarrier con QPSK con 1000 simboli al secondo, a quanto ammonta il bitrate nominale?*
1.  Dati: 40 subcarrier, 1000 Sym/s. QPSK = 2 bit/simbolo.
2.  Moltiplico: $40 \times 1000 \times 2 = \mathbf{80.000 \text{ bps}}$ ($80 \text{ Kbps}$).

*Esempio 2: Trasmettere un file da 16 Mbit su canale narrowband con QPSK e Symbol Rate di 500.000 Sym/s. Quanto tempo impiega?*
1.  Narrowband = 1 subcarrier.
2.  QPSK = 2 bit/sym.
3.  Bitrate: $1 \times 500.000 \times 2 = 1.000.000 \text{ bps}$ ($1 \text{ Mbps}$).
4.  Tempo: $\frac{16.000.000 \text{ bit}}{1.000.000 \text{ bps}} = \mathbf{16 \text{ secondi}}$.

##### VARIANTE B: Progetto Inverso (Quale codifica scegliere?)
*Esempio: OFDM a 18 sub-carrier, 500.000 simboli/sec. Quale codifica usare per trasferire un file da 54 Mbit in non più di 4 secondi, massimizzando la resistenza all'errore? Quanto tempo impiegherà esattamente?*
1.  **Trova il Bitrate minimo richiesto:** $\frac{54.000.000 \text{ bit}}{4 \text{ secondi}} = 13.500.000 \text{ bps}$.
2.  **Calcola i simboli totali al secondo della rete:** $18 \text{ subcarrier} \times 500.000 \text{ Sym/s} = 9.000.000 \text{ Simboli/s}$.
3.  **Scopri quanti bit deve trasportare un simbolo:** Dividi il Bitrate minimo per i simboli totali: $\frac{13.500.000}{9.000.000} = 1,5 \text{ bit/simbolo}$.
4.  **Scegli la codifica:** Servono almeno 1,5 bit per simbolo. BPSK (1 bit) non basta. QPSK (2 bit) basta. Scegliamo **QPSK** (la più bassa possibile che soddisfi il requisito per "massimizzare la resistenza agli errori").
5.  **Ricalcola il tempo effettivo:** Con QPSK il bitrate reale è $9.000.000 \times 2 = 18.000.000 \text{ bps}$. Il tempo esatto sarà $\frac{54.000.000}{18.000.000} = \mathbf{3 \text{ secondi}}$.

---

## Capitolo 4: Wireless Networks (Reti Wireless)

### 📶 FORMULARIO 11: Link Budget Wireless, Fresnel e Interferenze

**🔍 Come riconoscerlo:** Esercizi sulle Trasmissioni Wireless (Link Budget e Antenne). Per risolverlo si applica il bilancio matematico tra potenze, attenuazione e guadagni.

#### 🧱 1. LE CONVERSIONI dBm / mW
Nelle formule del wireless, **non puoi mai sommare o sottrarre i milliwatt (mW) con i decibel (dB o dBm)**. Devi sempre convertire la potenza iniziale da `mW` a `dBm` con queste regole a mente:
*   **Punto di partenza:** $1 \text{ mW} = \mathbf{0 \text{ dBm}}$
*   **Moltiplica per 10 i mW** $\rightarrow$ Aggiungi **+10 dBm**
*   **Dividi per 10 i mW** $\rightarrow$ Sottrai **-10 dBm**
*   **Moltiplica per 2 i mW** $\rightarrow$ Aggiungi **+3 dBm**
*   **Dividi per 2 i mW** $\rightarrow$ Sottrai **-3 dBm**

**Esempi pratici:**
*   *20 mW:* $20 \text{ mW} = 1 \text{ mW} \times 10 \times 2 \rightarrow 0 \text{ dBm} + 10 + 3 = \mathbf{13 \text{ dBm}}$
*   *40 mW:* $40 \text{ mW} = 1 \text{ mW} \times 10 \times 2 \times 2 \rightarrow 0 \text{ dBm} + 10 + 3 + 3 = \mathbf{16 \text{ dBm}}$
*   *25 mW:* $25 \text{ mW} = (1 \text{ mW} \times 100) / 4 \rightarrow 0 \text{ dBm} + 20 - 3 - 3 = \mathbf{14 \text{ dBm}}$

---

#### 🧮 2. L'EQUAZIONE FONDAMENTALE (Il Link Budget)
**$P_{rx} = P_{tx} + G_{tx} + G_{rx} - \text{Loss}$**
*   **$P_{rx}$:** Potenza Ricevuta (quella che arriva a destinazione, in `dBm`).
*   **$P_{tx}$:** Potenza Trasmessa, **in `dBm`**.
*   **$G_{tx}$ e $G_{rx}$:** Guadagno delle antenne trasmittente e ricevente (in `dBi`). Se l'antenna è isotropica, il guadagno è $0$.
*   **Loss (Decadimento):** L'attenuazione del segnale data dal testo (va sempre *sottratta*).

**La Condizione di Ricezione (Fade Margin):**
Affinché la comunicazione avvenga, la potenza ricevuta ($P_{rx}$) deve essere maggiore o uguale alla sensibilità del ricevitore (Receiver Sensitivity, $RS$) sommata al margine di sicurezza:
**$P_{rx} \ge RS + \text{Fade Margin}$**
*(Se il testo dice "Considerare Fade Operating Margin pari a zero", basta che $P_{rx} \ge RS$).*

---

#### 🧩 3. LE VARIANTI DELL'ESERCIZIO

##### VARIANTE A: "Quale bitrate si riesce a sostenere?"
1.  Converti $P_{tx}$ in dBm.
2.  Calcola $P_{rx} = P_{tx} + G_{tx} + G_{rx} - Loss$.
3.  Guarda la tabella: trova il valore di $RS$ più basso (es. -87) che sia ancora *minore o uguale* al tuo $P_{rx}$.
4.  Leggi il bitrate associato.

##### VARIANTE B: "Quale guadagno devono avere le antenne?"
1.  Converti $P_{tx}$ in dBm.
2.  Dalla tabella, estrai la $RS$ necessaria per il bitrate richiesto (es. per 40 Mbps serve $RS = -86 \text{ dBm}$).
3.  Imposta l'equazione: $P_{tx} + G_{totale} - Loss \ge RS$.
4.  Risolvi per trovare $G_{totale}$.
5.  ⚠️ **TRABOCCHETTO:** Se il testo dice "se si usano due antenne **identiche**", dividi per 2: il guadagno della singola antenna sarà **$G_{totale} / 2$**.

##### VARIANTE C: "E se la distanza cambia?" (La Regola dei 6 dB)
La propagazione nello spazio libero segue la *Regola dei 6 dB*:
*   Se la distanza **raddoppia** ($\times 2$) $\rightarrow$ Il segnale perde **$-6 \text{ dB}$**.
*   Se la distanza **quadruplica** ($\times 4$) $\rightarrow$ Il segnale perde **$-12 \text{ dB}$** (due raddoppi).
*   Se la distanza **si dimezza** ($\div 2$) $\rightarrow$ Il segnale guadagna **$+6 \text{ dB}$**.
*   *Come rispondere:* Applica il malus/bonus al tuo $P_{rx}$ precedente e verifica in tabella se il nuovo valore supporta ancora il bitrate.

---

#### 👽 4. I Casi Rari (Fresnel e Rimbalzi)

**A) Il calcolo della Zona di Fresnel:**
*Domanda: A quanto ammonta il 100% del raggio della zona di Fresnel in metri?*
*   **Formula:** $R_{100\%} = 72.2 \times \sqrt{\frac{D}{4 \times F}}$
*   $D$ è la distanza obbligatoriamente in **Miglia** (se data in Km, dividi per 1.609).
*   $F$ è la frequenza obbligatoriamente in **GHz**.
*   Il risultato è in **Feet (Piedi)**. Moltiplicalo per `0.305` per ottenere la risposta in **Metri**.

**B) Interferenza e Rimbalzo (Anticipo o Ritardo di fase):**
*Domanda: Un segnale fa un percorso dritto di $X$ metri. Una copia del segnale fa un percorso a rimbalzo per un totale di $Y$ metri. Arriva in anticipo o in ritardo? Si annullano?*
1.  **Risposta 1 fissa:** Arriva in **ritardo di fase**, perché il percorso a rimbalzo è fisicamente più lungo della traiettoria diretta.
2.  **Calcolo Annullamento:**
    *   Calcola la differenza in metri tra i due percorsi ($\Delta d = Y - X$).
    *   Calcola la lunghezza d'onda ($\lambda$): **$\lambda = \frac{300.000.000 \text{ m/s}}{\text{Frequenza in Hz}}$**.
    *   Dividi la differenza in metri per $\lambda$: $\frac{\Delta d}{\lambda}$.
    *   *Risultato:* Se ottieni un numero intero (es. 1.0, 2.0), i segnali arrivano in fase (si sommano). Se ottieni un numero che termina con ".5" (es. 1.5, 2.5), **i segnali arrivano in perfetta opposizione di fase e si annullano**. In questo caso, aumentare la potenza non serve a nulla.

---

## Capitolo 5: Data Link & Error Control (Controllo degli Errori)

### 🪓 FORMULARIO 12: Frammentazione IPv4 (Fragmentation & Reassembly)

**🔍 Come riconoscerlo:** Ti viene dato un blocco di dati e la dimensione dell'header IP o TCP da trasmettere su una rete con una "Maximum Transfer Unit" (MTU) limitata. Ti viene chiesto di calcolare numero di frammenti, dimensione, FLAG e OFFSET.

#### 1. Perché l'Offset si divide per 8? (La Teoria)
Quando un router deve tagliare un pacchetto grande, crea frammenti che sono pacchetti IP indipendenti (quindi ognuno deve avere la sua copia dell'Header IP di 20 Byte). Lo spazio per il payload è `MTU - 20 Byte`.
Il campo **Fragment Offset** nell'header IP serve ad indicare la posizione in cui riattaccare quel frammento. Poiché il campo Offset nell'header è grande solo 13 bit (max valore 8191) mentre un pacchetto IP può essere lungo $65535 \text{ Byte}$, il protocollo definisce che l'Offset non indichi i singoli Byte, ma **blocchi da 8 Byte**.
Di conseguenza, **la quantità di dati inserita in ogni frammento (eccetto l'ultimo) DEVE essere un multiplo di 8**.

#### 2. Convenzione dell'Esame (Semplificazione di Bononi)
Nelle correzioni d'esame, per non complicare i conti scritti con i multipli di 8, il Prof. Bononi adotta spesso una **convenzione semplificata** dove non effettua l'arrotondamento forzato ai multipli di 8 nei calcoli intermedi, ma lavora direttamente in Byte.

##### Esempio Ufficiale (Esame 5 Giugno 2012):
2048 Byte di dati TCP (+ 20 Byte Header TCP = 2068 Byte totali da frammentare), MTU di 512 Byte, Header IP 20 Byte.
1.  **Payload utile per frammento:** $512 - 20 = 492 \text{ Byte}$. (Nota: 492 / 8 = 61.5, non è intero, ma seguiamo la convenzione dell'esame).
2.  **Numero di frammenti:** $\lceil 2068 / 492 \rceil = 5$ frammenti. I primi 4 trasportano 492 Byte di payload, l'ultimo trasporta il resto ($2068 - 4 \times 492 = 100 \text{ Byte}$).
3.  **Offset e FLAG:**
    *   **Frammento 1:** Dim = $512 \text{ B}$ (492 Dati + 20 IP) | **FLAG (MF) = 1** | **OFFSET = 0**
    *   **Frammento 2:** Dim = $512 \text{ B}$ (492 Dati + 20 IP) | **FLAG (MF) = 1** | **OFFSET = 492**
    *   **Frammento 3:** Dim = $512 \text{ B}$ (492 Dati + 20 IP) | **FLAG (MF) = 1** | **OFFSET = 984** ($492 \times 2$)
    *   **Frammento 4:** Dim = $512 \text{ B}$ (492 Dati + 20 IP) | **FLAG (MF) = 1** | **OFFSET = 1476** ($492 \times 3$)
    *   **Frammento 5:** Dim = $120 \text{ B}$ (100 Dati + 20 IP) | **FLAG (MF) = 0** | **OFFSET = 1968** ($492 \times 4$)

*Consiglio d'esame:* Se usi questo metodo, scrivi una nota a margine per far vedere che conosci la teoria: *"Indico l'Offset logico in Byte come da convenzione degli esercizi d'esame, consapevole che nell'header IP reale l'offset viene diviso per 8 (richiedendo che i payload intermedi siano arrotondati a multipli di 8, es. 488 Byte anziché 492)"*.

#### 3. Procedimento Generale (Senza Semplificazioni, es. Blocco 6144 B e MTU 1500)
1.  **Payload Utile:** $1500 - 20 = 1480 \text{ Byte}$. (Verifica divisibilità: $1480 / 8 = 185$, intero, quindi è utilizzabile direttamente!).
2.  **Numero di frammenti:** $\lceil 6144 / 1480 \rceil = 5$ frammenti.
3.  **Compilazione Campi:**
    *   **Frammento 1:** $1480 \text{ B}$ payload + $20 \text{ B}$ IP | **FLAG = 1** | **OFFSET = 0**
    *   **Frammento 2:** $1480 \text{ B}$ payload + $20 \text{ B}$ IP | **FLAG = 1** | **OFFSET = 1480**
    *   **Frammento 3:** $1480 \text{ B}$ payload + $20 \text{ B}$ IP | **FLAG = 1** | **OFFSET = 2960** ($1480 \times 2$)
    *   **Frammento 4:** $1480 \text{ B}$ payload + $20 \text{ B}$ IP | **FLAG = 1** | **OFFSET = 4440** ($1480 \times 3$)
    *   **Frammento 5:** $224 \text{ B}$ payload (resto: $6144 - 5920$) + $20 \text{ B}$ IP | **FLAG = 0** | **OFFSET = 5920** ($1480 \times 4$)

---

#### 📊 Tabella Comparativa delle Funzionalità di Rete (802.3, 802.5, IP, UDP, TCP)

| Funzionalità | 802.3 (Ethernet) | 802.5 (Token Ring) | IP | UDP | TCP |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ordinamento dei pacchetti/frames consegnati** | Sì (frame consecutive da stessa src a stessa dst consegnate in ordine di trasmissione) | Sì (pacchetti sull'anello consegnati in ordine di trasmissione) | No | No | Sì |
| **Frammentazione** | No | No | Sì | Sì (stesso di IP) | Sì |
| **Riassemblaggio** | No | No | Sì | Sì | Sì |
| **Acknowledgment alla consegna** | No | Sì | No | No | Sì |
| **Controllo di errore di trasmissione** | Sì | Sì | Sì | Sì | Sì |
| **Controllo di flusso** | No | Sì | No | No | Sì |
| **Controllo di congestione** | No | No | No | No | Sì |

---

### 🌭 FORMULARIO 13: Bit Stuffing (Protocollo HDLC)

**🔍 Come riconoscerlo:** Ti viene data una stringa binaria ricevuta da una macchina protocollo HDLC. Ti si chiede di scovare i bit di stuffing (da rimuovere) ed eventuali errori o fini del frame.

#### LA TEORIA
Nel protocollo HDLC, i pacchetti sono delimitati da una bandierina speciale: **`01111110`** (sei bit '1' consecutivi racchiusi tra due zeri). Per evitare che i dati dell'utente contengano questa sequenza, il mittente applica il **Bit Stuffing**: ogni volta che ci sono 5 bit `1` consecutivi, il mittente inserisce uno `0` aggiuntivo.

#### IL PROCEDIMENTO (La Regola del 5)
Scorri la stringa da sinistra a destra e conta i bit `1` consecutivi. Appena arrivi a contarne **cinque di fila**, fermati e guarda immediatamente il **6° bit**:

1.  **Se il 6° bit è uno `0`:** Quello è il **Bit di Stuffing!** Cancellalo (è stato aggiunto artificialmente) e ricomincia a contare gli '1' da zero.
2.  **Se il 6° bit è un `1`:** Si tratta di una sequenza di controllo. Guarda il **7° bit**:
    *   Se il 7° bit è uno **`0`** (sequenza `01111110`): Questa è la bandierina di **End of Frame** (Fine del frame).
    *   Se il 7° bit è un **`1`** (sequenza con 7 o più '1' di fila): Questo è un segnale di **Errore / Abort** (trasmissione fallata).

##### 🛠 Esempio Pratico
*Traccia in ingresso:*
`0 1 1 0 1 0 1 1 1 1 1 0 1 0 1 0 0 1 1 1 1 1 1 1 0 1 1 0 0 1 1 1 1 1 1 0`

*   `0 1 1 0 1 0` ... (meno di cinque '1', vado avanti)
*   `... 1 1 1 1 1 0 ...` $\rightarrow$ **Trovati 5 '1'!** Il sesto è `0`. È stuffing. Lo elimino.
*   `... 1 0 1 0 0` ... (vado avanti)
*   `... 1 1 1 1 1 1 1 0 ...` $\rightarrow$ **Trovati 5 '1'!** Il sesto è `1`, il settimo è `1`. Segnale di **Errore**.
*   `... 1 1 0 0` ... (vado avanti)
*   `... 1 1 1 1 1 1 0` $\rightarrow$ **Trovati 5 '1'!** Il sesto è `1`, il settimo è `0`. È la bandierina di **End of frame**.

*La risposta da scrivere sul foglio:*
Riscrivi la stringa depurata, indicando sotto ad essa gli eventi identificati:
`0 1 1 0 1 0 1 1 1 1 1 (stuffing rimosso) 1 0 1 0 0 1 1 1 1 1 1 1 (errore) 0 1 1 0 0 1 1 1 1 1 1 0 (end of frame)`

---

### 🧮 FORMULARIO 14: Calcolo del CRC-8 (Cyclic Redundancy Check)

**🔍 Come riconoscerlo:** Richiede di calcolare il messaggio da trasmettere sul cavo a partire da un messaggio sorgente e un polinomio generatore, usando l'aritmetica in modulo-2 (operatore XOR: bit uguali danno `0`, bit diversi danno `1`).

#### 📝 IL PROCEDIMENTO PASSO-PASSO (LATO MITTENTE)

1.  **Converti il Polinomio Generatore in binario ($P$):** Il testo fornisce un polinomio $P$ (es. $x^8 + x^2 + x + 1$).
    Traduci in binario scrivendo `1` per le potenze presenti e `0` per quelle assenti.
    *   $x^8 + x^2 + x^1 + x^0$ (ricorda che $1 = x^0$) $\rightarrow$ **`100000111`**.
    *   Il grado del polinomio ($K$) è la potenza massima, in questo caso **$K = 8$**.
2.  **Aggiungi gli zeri al Messaggio Originale ($T$):** Prendi il messaggio $M$ (es. `1011001001001011`) e aggiungi in coda esattamente $K$ zeri. Questo blocco allungato è $T$.
    *   $T =$ `1011001001001011` + `00000000` $\rightarrow$ **`101100100100101100000000`**.
3.  **La Divisione (XOR) per trovare il Resto ($R$):** Esegui la divisione in colonna tra $T$ e $P$.
    *   Allinea $P$ sotto i primi bit a sinistra di $T$ che iniziano per `1`.
    *   Esegui lo XOR verticalmente.
    *   Ignora gli zeri a sinistra, abbassa i bit successivi di $T$ finché la stringa provvisoria non è lunga quanto $P$ (9 bit), e ripeti lo XOR.
    *   Continua fino ad esaurire tutti i bit di $T$.
    *   Il risultato dell'ultima operazione (di lunghezza pari a $K$ bit) è il Resto $R$ (nell'esempio: **`010010011`**).
4.  **Il Messaggio da Trasmettere ($TM$):** Si ottiene concatenando il messaggio originale $M$ con il resto $R$ trovato:
    *   $TM =$ **`1011001001001011010010011`**.

#### 🕵️‍♂️ IL CONTROLLO (LATO RICEVENTE)
Se l'esercizio chiede di mostrare come il ricevente rileva un errore:
1.  Il ricevente prende il messaggio ricevuto (che conterrà un bit errato) e lo divide per il medesimo polinomio $P$ applicando lo XOR.
2.  Se il resto finale è uguale a `0`, il messaggio è integro.
3.  Se il resto finale è $\neq 0$, il ricevente rileva matematicamente la presenza dell'errore.

---

### 🎯 FORMULARIO 15: Matrice di Parità e Correzione Errori

**🔍 Come riconoscerlo:** Il testo ti presenta una griglia di bit (0 e 1) o una sequenza binaria, indicando che è basata su una "matrice di parità pari". Chiede di trovare l'errore e correggerlo.

#### 🧱 LA REGOLA D'ORO
"Parità Pari" significa che il numero di bit `1` presenti in ogni singola riga e in ogni singola colonna (incluso il bit di parità in fondo) deve essere un **numero pari** (es. 0, 2, 4, 6...). Se una riga o colonna ha un numero dispari di `1`, contiene un errore.

#### 📝 IL PROCEDIMENTO PASSO-PASSO
1.  **Somma le Righe (Orizzontale):** Conta quanti `1` ci sono in ogni riga. Segna la riga in cui la somma è dispari.
2.  **Somma le Colonne (Verticale):** Conta quanti `1` ci sono in ogni colonna. Segna la colonna in cui la somma è dispari.
3.  **L'Incrocio (Battaglia Navale):** Il bit all'incrocio tra la riga dispari e la colonna dispari è il **bit errato**.
4.  **La Correzione:** Inverti il bit identificato (se era `0` diventa `1`, se era `1` diventa `0`).

##### 🛠 Esempio Pratico
Data la matrice ricevuta:
```
1 0 0 1 0
0 0 1 0 0
0 0 0 1 1
1 1 0 1 1
0 0 1 1 0
```
1.  **Controllo Righe:**
    *   Riga 1: `1, 0, 0, 1, 0` $\rightarrow$ due '1' (Pari - OK)
    *   Riga 2: `0, 0, 1, 0, 0` $\rightarrow$ un '1' (Dispari - **ERRORE RIGA 2**)
    *   Riga 3: `0, 0, 0, 1, 1` $\rightarrow$ due '1' (Pari - OK)
2.  **Controllo Colonne:**
    *   Colonna 1: `1, 0, 0, 1, 0` $\rightarrow$ due '1' (Pari - OK)
    *   Colonna 2: `0, 0, 0, 1, 0` $\rightarrow$ un '1' (Dispari - **ERRORE COLONNA 2**)
3.  **Incrocio e Correzione:** L'errore è all'incrocio tra la **Riga 2** e la **Colonna 2**. Il valore è `0`.
    *   *Risposta:* Il bit errato si trova in riga 2, colonna 2. Avendo ricevuto uno 0, lo si corregge in 1.

##### 🚨 LA DOMANDA DI TEORIA TRABOCCHETTO
*Domanda:* "Cosa succede se i bit errati durante la trasmissione sono due anziché uno?"
*Risposta:* Se avvengono due errori sulla stessa riga (o colonna), la parità di quella riga/colonna risulterà comunque pari (poiché due inversioni si compensano). Il ricevitore si accorgerà della presenza di errori guardando le altre colonne sfasate, ma **non sarà in grado di localizzare l'incrocio esatto** e quindi non potrà correggere gli errori. La matrice di parità funge da *Error Correction* solo per errori singoli; per errori multipli si limita ad *Error Detection*.

---

## Capitolo 6: Software Defined Networking (SDN) & Security

### 🎛 FORMULARIO 16: Tabelle OpenFlow (SDN)

**🔍 Come riconoscerlo:** Ti viene mostrata una tabella con colonne (`Switch Port`, `MAC src`, `IP Src`, `TCP dport`, ecc.) e una colonna finale `Action`. Ti si chiede di spiegare a parole che tipo di gestione di traffico implementano le regole.

#### LE REGOLE DI LETTURA
1.  **L'Asterisco (`*`):** È una Wildcard (Qualsiasi valore). Se un campo contiene `*`, non influisce sul match della regola.
2.  **I Livelli ISO/OSI:**
    *   *Livello 2 (Link):* `MAC src/dst` (indirizzi fisici), `VLAN ID`.
    *   *Livello 3 (Rete):* `IP Src/Dst` (indirizzi logici IP).
    *   *Livello 4 (Trasporto):* `TCP sport` e `TCP dport` (porte sorgente/destinazione).
    *   *Porte note:* **80** (HTTP / Web), **25** (SMTP / Mail), **53** (DNS).
3.  **Le Azioni (`Action`):**
    *   `drop`: Il pacchetto viene scartato (Funzione Firewall).
    *   `portX`: Il pacchetto viene inoltrato in uscita sulla porta fisica X (Funzione Switching/Routing).
    *   `send to controller`: Il pacchetto viene inviato al controller centrale SDN.

##### 🛠 Esempio Pratico
*   **Regola 1:** `IP Src = 100.2.3.4`, `TCP dport = 80`, `Action = drop`.
    *   *Risposta:* "Blocca tutti i pacchetti provenienti dall'host IPv4 100.2.3.4 e indirizzati a un Web Server (porta 80)."
*   **Regola 2:** `VLAN ID = 12`, `IP Dst = 100.2.3.5`, `TCP dport = 25`, `Action = port3`.
    *   *Risposta:* "Inoltra sulla porta fisica 3 tutti i pacchetti appartenenti alla VLAN 12 destinati all'host IPv4 100.2.3.5 su porta SMTP (25)."
*   **Regola 3:** `MAC dst = FF:FF:FF:FF:FF:FF`, `Action = port5`.
    *   *Risposta:* "Inoltra sulla porta fisica 5 tutti i pacchetti di Broadcast di livello MAC sul segmento locale."

---

### 🔐 FORMULARIO 17: Combinazioni di Crittografia

**🔍 Come riconoscerlo:** Domande in cui Alice deve inviare un messaggio a Bob e si chiede di scrivere la combinazione di formule crittografiche per garantire privacy, integrità, non ripudio o resistenza a replay attack.

*(Premessa da inserire sempre: "Si assume che le chiavi pubbliche siano preventivamente ottenute tramite una CA fidata per evitare attacchi Man-in-the-Middle").*

#### PARTE 1: Le 4 Casistiche Base (Alice invia a Bob)
Si assume che servano sempre **Integrità**, **Garanzia del Mittente (Non ripudiabilità)** e **Non-Replay**.

*   **CASO 1: Messaggio PICCOLO, spedito IN CHIARO**
    Nessun segreto, serve solo la firma e la prevenzione del replay.
    **$m, R, K_A^-(H(m, R))$**
    *(Spiegazione: Il messaggio $m$ e il nonce $R$ viaggiano in chiaro. La firma di Alice $K_A^-$ protegge l'Hash per garantire il mittente e l'integrità. L'inserimento di $R$ nell'Hash previene il replay).*
*   **CASO 2: Messaggio GRANDE, spedito IN CHIARO**
    Un file di grandi dimensioni pubblico, ma certificato. La soluzione è identica al Caso 1, in quanto l'Hash riduce il file a un'impronta di dimensione fissa.
    **$M, R, K_A^-(H(M, R))$**
*   **CASO 3: Messaggio PICCOLO, CON PRIVACY**
    Password o dati brevi segreti. Si usa la crittografia asimmetrica (RSA) con la chiave pubblica del destinatario ($K_B^+$).
    **$K_B^+( m, R, K_A^-(H(m, R)) )$**
    *(Spiegazione: Cifrando messaggio, nonce e firma con la chiave pubblica di Bob, solo lui potrà decifrare il pacchetto con la sua chiave privata).*
*   **CASO 4: Messaggio GRANDE, CON PRIVACY**
    Trasferimento di grossi file segreti. Si usa la **cifratura ibrida**: si genera una chiave simmetrica $K_S$ (es. AES) per cifrare il file, e si cifra $K_S$ con la chiave pubblica di Bob.
    **$K_B^+(K_S) \parallel K_S( M, R, K_A^-(H(M, R)) )$**

---

#### PARTE 2: Le Casistiche Avanzate

*   **CASO 5: Dati Altamente Prevedibili (Attacco Dizionario/Forza Bruta)**
    Se il messaggio ha pochissime opzioni (es. "Sì/No"), un attaccante potrebbe cifrarle tutte con la chiave pubblica di Bob (nota a tutti) e confrontarle. Per sventare questo attacco, si inserisce un padding casuale all'interno del blocco cifrato:
    **$K_B+( m, \text{padding\_casuale}, R, K_A^-(H(m, \text{padding}, R)) )$**
*   **CASO 6: Intermediario Cieco / Notaio (Claire)**
    Alice manda un messaggio a Bob tramite Claire. Claire deve firmare per certificare il transito ma **non deve poter leggere** il contenuto.
    1.  Alice prepara il pacchetto per Bob: $P = [K_B^+(K_S), K_S(M, R_1, K_A^-(H(M, R_1)))]$.
    2.  Alice lo invia a Claire. Claire non possiede la chiave privata di Bob ($K_B^-$) e non può leggere nulla.
    3.  Claire appone il suo nonce $R_2$ e la sua firma sull'intero blocco $P$.
    4.  Claire spedisce a Bob: **$P, R_2, K_C^-(H(P, R_2))$**.
*   **CASO 7: Ricevuta di Ritorno Non Ripudiabile (ACK firmato)**
    Bob deve inviare una conferma ad Alice in modo che non possa negare di aver ricevuto esattamente quel file.
    Bob risponde includendo l'Hash del messaggio originale ricevuto e firmandolo:
    **Da Bob ad Alice: $K_A^+( ACK, H(M), R_{Bob}, K_B^-(H(ACK, H(M), R_{Bob})) )$**
*   **CASO 8: Scambio incrociato (Lo Swap)**
    Alice invia $m_1$ a Bob e $m_2$ a Charlie. Successivamente Bob e Charlie si scambiano i messaggi mantenendo la firma originale di Alice.
    1.  A invia a B: $K_B^+( m_1, K_A^-(H(m_1)) )$
    2.  A invia a C: $K_C^+( m_2, K_A^-(H(m_2)) )$
    3.  Swap da B a C: Bob decifra la busta, estrae il blocco interno $(m_1, K_A^-(H(m_1)))$, lo cifra per Charlie e glielo invia: **$K_C^+( m_1, K_A^-(H(m_1)) )$**. Charlie troverà la firma intatta di Alice.

#### 💡 IL TRUCCO MENTALE DI RIEPILOGO
1.  **$K^+$ del destinatario:** Busta esterna. Garantisce la **Privacy / Confidenzialità**.
2.  **$K^-$ del mittente:** Applicato all'Hash. Garantisce **Autenticità, Integrità e Non Ripudiabilità**.
3.  **$K_S$ (Simmetrica):** Usata per **Dati grandi + Privacy** (Cifratura Ibrida).
4.  **Nonce ($R$):** Inserito nell'Hash firmato per sventare il **Replay Attack**.
