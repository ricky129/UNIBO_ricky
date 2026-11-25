[[Indice|← Sistemi Operativi]]

# Sicurezza e controllo degli accessi nei sistemi operativi
> [!NOTE] Obiettivo didattico e d'esame
> Comprendere i principi di autenticazione e autorizzazione nel SO, la protezione delle password con funzioni one-way e salt, le matrici degli accessi, il confronto tra ACL e capability con il problema della revoca, e i meccanismi di cifratura simmetrica a blocchi basati su rete di Feistel e DES.

## Crittografia simmetrica: la funzione DES
Nelle architetture di sicurezza, il DES, o Data Encryption Standard, è un riferimento classico per i cifrari a blocchi basati su rete di Feistel.

### Proprietà e struttura
- Il DES è un algoritmo simmetrico a blocchi con blocco di testo in chiaro da 64 bit e chiave effettiva da 56 bit più 8 bit di parità.
- Sfrutta una **One-Way Function**, o OWF, all'interno di una **rete di Feistel**: questa architettura consente di eseguire sia la cifratura sia la decifratura con lo stesso circuito o la stessa logica di calcolo, invertendo unicamente l'ordine di applicazione delle sottochiavi.

### Meccanica dei round di Feistel
Il blocco di input a ogni round $i$ viene diviso in due metà uguali di 32 bit: parte sinistra $L$ e parte destra $R$.
Per ogni round $i = 1 \dots 16$:
$$
\begin{aligned}
L_i &= R_{i-1} \\
R_i &= L_{i-1} \oplus \text{OWF}(K_i, R_{i-1})
\end{aligned}
$$
dove $\oplus$ indica l'operazione di **XOR**.

### Proprietà di inversione e decifratura
Poiché l'operazione di XOR gode della proprietà $A \oplus B \oplus B = A$:
$$
L_{i-1} = R_i \oplus \text{OWF}(K_i, L_i) \quad \text{e} \quad R_{i-1} = L_i
$$
Questo processo viene ripetuto per **16 round** per ottenere il testo cifrato $L_{16}$ e $R_{16}$, oppure per decifrare il testo cifrato nel messaggio originale.

Vedi approfondimento in: [[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Sicurezza#Data Encryption Standard|Data Encryption Standard in Reti di Calcolatori]].

## Funzione RSA
- Vengono scelti due numeri primi molto grandi $p$ e $q$, di almeno 100 cifre.
- Si definisce $n = pq$.
- Si sceglie un valore $d$ tale che sia coprimo con $(p - 1)(q - 1)$.
- Sia $e$ l'inverso moltiplicativo di $d \bmod (p - 1)(q - 1)$, cioè $de \bmod (p - 1)(q - 1) = 1$.
- La cifratura del messaggio $m$ e la decifratura del testo cifrato $C$ sono definite come:
$$
\begin{aligned}
E(m) &= C = m^e \bmod n \\
D(C) &= m = C^d \bmod n
\end{aligned}
$$

## Autenticazione e gestione delle password: il ruolo del salt
Nei moderni sistemi operativi le credenziali degli utenti non vengono mai memorizzate in chiaro.

### Funzioni hash one-way
- La password $x$ inserita dall'utente viene passata a una funzione crittografica (deterministica) a una via, come SHA-512, bcrypt o yescrypt: $\text{hash} = H(\text{password})$. Ovvero, calcola $f(x)$. 
- All'autenticazione, il SO calcola l'hash $f(y)$ della password digitata $y$ e lo confronta con il valore memorizzato $f(x)$.

### Necessità del salt contro gli attacchi a dizionario
Un attacco diretto a una tabella di sole password hash sfrutta dizionari precalcolati e **rainbow table**, cioè tabelle di grandi dimensioni che associano milioni di hash alle rispettive password comuni. Inoltre, due utenti con la stessa password avrebbero lo stesso hash nel database.
Il sistema operativo risolve il problema introducendo una stringa casuale detta **salt**:
$$
\text{Memorizzato nel file shadow} = \text{salt} + H(\text{salt} \mathbin{\Vert} \text{password})
$$
> [!example]- Caso d'esame: dimensione del salt — Appello 2024-05-29
> **Testo:**
> Spiegare perché l'utilizzo di un *salt* della dimensione di un solo byte (8 bit) nella memorizzazione delle password non offre una protezione adeguata contro gli attacchi a dizionario precalcolato.
>
> **Soluzione:**
> Un salt di un solo byte può assumere al massimo $2^8 = 256$ valori possibili. Con così poche combinazioni, un attaccante potrebbe precalcolare solo 256 tabelle invece di una, mantenendo molto basso il costo computazionale dell'attacco a dizionario. Un salt robusto di almeno 8 o 16 byte casuali rende invece la precomputazione computazionalmente impossibile.

> [!example]- Caso d'esame: ruolo del salt e separazione tra `/etc/passwd` e `/etc/shadow` — Appelli 2017-07-17 (g.2d), 2018-05-28 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto-2017-07-17 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto-2018-05-28 (g.2c)]]
>
> **Testo:**
> - *2017-07-17 (g.2d)*: Perché il meccanismo del "sale" (`salt`) rende più complesso l'attacco di tipo dizionario alle password?
> - *2018-05-28 (g.2c)*: A cosa serve il meccanismo del sale (`salt`) nella memorizzazione delle password criptate? E se il salt funziona, perché le password criptate in Linux vengono memorizzate nel file `/etc/shadow` e non in `/etc/passwd`?
>
> **Soluzione:**
> - **Perché il salt complica l'attacco a dizionario**: concatenando un valore casuale unico per ogni utente prima dell'hashing ($H(\text{salt} \Vert \text{password})$), due utenti con la stessa password producono hash differenti e si impedisce di usare una singola *rainbow table* o dizionario precalcolato: per un salt da $b$ bit l'attaccante dovrebbe precalcolare $2^b$ varianti dell'intero dizionario.
> - **Perché serve comunque `/etc/shadow`**: il file `/etc/passwd` deve rimanere **leggibile da tutti gli utenti** (`644`) perché programmi comuni come `ls -l` o `ps` devono tradurre gli `UID` in nomi utente. Se gli hash (pur con salt) stessero lì dentro, qualunque utente locale o processo non privilegiato potrebbe leggerli ed eseguire un **attacco offline ad altissima velocità** (su GPU/ASIC) mirando a un singolo account specifico (come `root`) di cui il `salt` in chiaro è già noto. Spostando `salt + hash` in `/etc/shadow` (leggibile **solo da `root`**), nessun utente normale può accedere agli hash per tentare attacchi offline.

## Matrice degli accessi: ACL e capability
La protezione delle risorse, come file, periferiche e aree di memoria, rispetto ai soggetti, cioè utenti o processi, viene modellata formalmente tramite la **matrice degli accessi**, in cui le righe rappresentano i soggetti e le colonne gli oggetti.
Poiché la matrice è quasi interamente sparsa, i sistemi operativi reali la implementano per righe o per colonne:
```
           File A       File B
Alice      Read, Write  Read
Bob        Read         -
```

### Access Control List, o ACL: orientata agli oggetti
- A ogni risorsa viene associata una lista esplicita di soggetti con i relativi diritti permessi, ad esempio File A $\to$ `[Alice: RW, Bob: R]`.
- È il modello classico adottato nei file system Unix/POSIX e Windows NTFS.

### Capability list: orientata ai soggetti
- A ciascun soggetto o processo viene associato un insieme di titoli infalsificabili chiamati **capability**, che concedono al possessore il diritto di accedere a determinati oggetti.
- Il processo presenta la capability al sistema per accedere alla risorsa.

### Confronto critico: la revoca dei diritti
| Modello | Complessità di revoca | Meccanismo operativo |
| :--- | :--- | :--- |
| **ACL** | **Immediata e semplice** | Basta accedere all'oggetto e cancellare o modificare la voce corrispondente all'utente nella sua ACL. Tutti gli accessi successivi vengono revocati istantaneamente. |
| **Capability** | **Complessa e dispendiosa** | Poiché le capability sono distribuite presso i soggetti e possono essere duplicate o trasmesse a processi figli, ritirarle richiede meccanismi complessi: scansione globale della memoria di tutti i processi, tabelle di indirection con puntatori revocabili, timestamp di scadenza obbligatori o rigenerazione crittografica delle chiavi. |

> [!example]- Caso d'esame: quando è sconsigliato usare le ACL — Appello 2017-02-09 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto-2017-02-09 (g.2b)]]
>
> **Testo:**
> Quando è sconsigliato usare un meccanismo di protezione di accesso di tipo Access Control List?
>
> **Soluzione:**
> L'uso delle ACL è sconsigliato quando:
> - **serve delega dinamica e principio del minimo privilegio per singolo processo**: nelle ACL i diritti sono legati all'identità globale dell'utente, quindi qualsiasi programma eseguito dall'utente eredita tutti i suoi permessi (esponendo al problema del *confused deputy*), mentre le capability permettono di delegare a un sottoprocesso solo lo stretto diritto su uno specifico oggetto;
> - **il numero di soggetti è enorme, distribuito o molto dinamico**, rendendo le ACL per oggetto lunghe e costose da mantenere e verificare a ogni accesso;
> - **occorre conoscere o revocare tutti i diritti di un singolo soggetto** in modo efficiente (con ACL bisognerebbe scandire le liste di tutti gli oggetti del sistema).

> [!example]- Caso d'esame: difficoltà di revoca delle capability — Appelli 2017-05-29 (g.2d), 2020-01-15 (g.2d), 2020-02-20 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto-2017-05-29 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto-2020-02-20 (g.2d)]]
>
> **Testo:**
> Perché revocare un'autorizzazione espressa come *capability* è più difficile che revocare lo stesso diritto quando espresso come *access control list*?
>
> **Soluzione:**
> Con una **ACL** le informazioni sui permessi sono centralizzate presso l'oggetto: per revocare un accesso è sufficiente rimuovere o modificare la riga corrispondente nella lista dell'oggetto stesso. Al contrario, le **capability** sono titoli distribuiti e conservati dai soggetti (e possono essere copiate o passate ad altri processi/nodi), mentre l'oggetto non tiene traccia di chi le detiene: per revocarle occorrono strategie onerose come scansioni globali delle liste di tutti i processi, tabelle di indirezione revocabili, scadenze temporali brevi o rotazione delle chiavi di validazione.

> [!example]- Caso d'esame: crittografia necessaria per implementare le capability — Appello 2021-05-26 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto-2021-05-26 (g.2c)]]
>
> **Testo:**
> Quale tipo di crittografia è necessaria per implementare un servizio di autorizzazione basato su capability? Perché? (NB la domanda non fa riferimento alle POSIX capability).
>
> **Soluzione:**
> In un sistema distribuito o in user space (dove non è il kernel locale a custodire in modo protetto i descrittori), una capability risiede presso il soggetto e deve risultare **non falsificabile** (*unforgeable*). Non occorre necessariamente cifrare il contenuto per segretezza, bensì garantirne **integrità e autenticità**:
> - **Crittografia simmetrica / MAC (HMAC)**: sufficiente quando è il **server/gestore della risorsa stessa** (che detiene in segreto la propria chiave $K$) sia a emettere sia a verificare la capability, allegando al payload `(oggetto, diritti, scadenza)` un codice di autenticazione $\text{MAC}_K(\text{payload})$ oppure cifrando il token con chiave simmetrica nota solo al gestore.
> - **Crittografia asimmetrica (firma digitale)**: necessaria quando chi **verifica** la capability è un nodo distinto dall'autorità che l'**emette** (verifica distribuita tramite chiave pubblica dell'emittente, mentre solo l'emittente con la chiave privata può firmare nuovi titoli).

## Modello di protezione Unix standard e bit speciali
Nei sistemi Unix, il controllo accessi standard sui file adotta un modello DAC, o *Discretionary Access Control*, compatto:
- tre classi di utenti: **owner** `u`, **group** `g`, **others** `o`;
- tre permessi per ciascuna classe: **read** `r` con valore 4, **write** `w` con valore 2, **execute** `x` con valore 1.

### Bit speciali: SUID, SGID e sticky bit
- **SUID, Set User ID, ottale 4000**: quando un file binario eseguibile ha il bit SUID attivo, chiunque lo esegua assume durante l'esecuzione i privilegi del **proprietario del file** anziché quelli dell'utente chiamante. Un esempio classico è il comando `/usr/bin/passwd`, che consente a un utente normale di modificare temporaneamente il file protetto `/etc/shadow`.
- **SGID, Set Group ID, ottale 2000**: su file binari consente l'esecuzione con i privilegi del gruppo del file; su directory fa sì che qualsiasi nuovo file creato all'interno erediti automaticamente il gruppo della directory anziché il gruppo primario dell'utente creatore.
- **Sticky bit, ottale 1000**: applicato a directory condivise come `/tmp`, impedisce agli utenti di cancellare o rinominare i file altrui anche se la directory ha permessi di scrittura globali `777`. Un file può essere rimosso solo dal suo proprietario o da `root`.

# Vulnerabilità

## Buffer overflow
Un buffer overflow è una vulnerabilità causata dalla scrittura di dati oltre i limiti di memoria allocati per un buffer, dovuta a controlli assenti o insufficienti sulla lunghezza dell'input. Nel caso migliore il programma termina con un segmentation fault; nei casi peggiori un attaccante può prendere il controllo della macchina. Nell'esempio classico con `char buffer[10]` e `gets(buffer)`, la funzione legge caratteri senza verificare la capacità del buffer, permettendo di scrivere oltre i 10 byte assegnati.
Questo comportamento non implica uscire dallo spazio utente per entrare nello spazio del kernel: il buffer, lo stack e i dati adiacenti fanno già parte dello spazio di indirizzamento virtuale del processo in user space. L'overflow consiste nello sconfinare oltre i limiti di una struttura dati all'interno della memoria del processo.

### Capacità di scrittura non prevista
In condizioni normali, un programma consente di scrivere soltanto entro i confini del buffer allocato. Quando si verifica un overflow, la scrittura prosegue sulle celle di memoria contigue, ad esempio nello stack frame o nell'heap.
Ciò permette di alterare dati o strutture adiacenti, come variabili locali, flag o puntatori, modificando il comportamento del programma anche senza iniettare codice eseguibile.

### Dirottamento del controllo ed esecuzione di codice
Per eseguire codice iniettato non basta scrivere byte in memoria: occorre deviare il program counter verso l'indirizzo in cui si trovano quelle istruzioni.
- **Indirizzo di ritorno, non istruzione di ritorno:** l'istruzione di ritorno, come `ret` o `jalr`, è codice macchina nel segmento eseguibile del programma. L'indirizzo di ritorno è invece un valore salvato sullo stack che indica alla CPU a quale indirizzo riprendere l'esecuzione al termine della funzione.
- **Sovrascrittura dell'indirizzo di ritorno:** superando la fine del buffer sullo stack, l'input può raggiungere e sovrascrivere la cella contenente l'indirizzo di ritorno originale con un nuovo indirizzo.
- **Posizione del codice maligno:** i byte dello shellcode devono trovarsi in una zona accessibile e raggiungibile in memoria. Possono essere inseriti all'interno dello stesso buffer oppure in un'altra area dello spazio utente, come un altro buffer o l'heap, facendo puntare l'indirizzo di ritorno sovrascritto al punto esatto di inizio.
- **Salto ed esecuzione:** quando la funzione termina ed esegue l'istruzione di ritorno, la CPU preleva dallo stack il nuovo indirizzo e lo carica nel program counter, iniziando a interpretare ed eseguire i byte presenti a quell'indirizzo.

### Permessi di memoria e indirizzi a runtime
Affinché il salto al codice iniettato abbia successo, entrano in gioco vincoli precisi sulla memoria e sull'indirizzamento:
- **permessi di esecuzione:** la cella in cui viene sovrascritto l'indirizzo di ritorno deve essere scrivibile, mentre la pagina di memoria di destinazione verso cui salta il program counter deve avere il permesso di esecuzione. Se lo stack è marcato come non eseguibile tramite meccanismi come NX o DEP, il salto verso istruzioni collocate sullo stack viene bloccato dalla CPU;
- **indirizzi a runtime:** se il salto punta a dati iniettati in memoria, l'indirizzo reale a runtime deve essere noto o ricavabile, sia quando il codice si trova dentro il buffer sia quando si trova in un'altra zona dello spazio utente. Con ASLR attivo, gli indirizzi cambiano a ogni esecuzione, rendendo più complesso individuare il punto esatto senza un leak di informazioni.

### Prevenzione e difese
Nello sviluppo software, la prevenzione passa dall'uso di:
- **controlli a tempo di compilazione**: aggiungono verifiche sulla dimensione del buffer e sull'integrità dell'indirizzo di ritorno;
- **controlli a run-time**: verificano attivamente le dimensioni degli stack frame, anche tramite funzioni di libreria.

## Altre vulnerabilità e minacce
- **Errori tempo controllo/tempo utilizzo**: si tratta di una race condition in cui un programma verifica una risorsa, come i permessi di un file, il saldo di un conto o l'accesso di un utente, e poi agisce su di essa in una fase successiva. Se un utente malintenzionato o un altro processo modifica la risorsa in questo intervallo, il programma agisce su qualcosa che non ha mai verificato. Ad esempio, nel codice seguente il programma effettua un controllo di scrittura su `file` con esito positivo, ma subito dopo `file` viene sostituito con un file come `/etc/passwd`, su cui non verrà controllato il permesso di scrittura prima dell'apertura e della scrittura:
```c
if (access("file", W_OK) != 0) {
	exit(1);
}
fd = open("file", O_WRONLY);
write(fd, buffer, sizeof(buffer));
```
- **Trojan horse**: tipo di malware che inganna gli utenti sulle proprie intenzioni mascherandosi da programma normale. I trojan si diffondono generalmente tramite tecniche di ingegneria sociale; molte varianti moderne agiscono come backdoor, contattando un controller per ottenere accesso non autorizzato al dispositivo infetto.
- **Bombe logiche**: porzioni di codice inserite in un programma apparentemente innocuo che restano latenti fino al verificarsi di particolari condizioni di attivazione.

> [!example]- Caso d'esame: differenze tra virus e worm e difese — Appello 2018-06-21 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto-2018-06-21 (g.2c)]]
>
> **Testo:**
> Quali sono le differenze fra un virus e un worm? Come ci si difende da questi tipi di malware?
>
> **Soluzione:**
> - **Virus**: è un frammento di codice parassita che non può esistere né eseguirsi autonomamente; si inserisce in un **programma o file ospite** e si replica infettando altri file solo quando un utente o il sistema avvia il file ospite.
> - **Worm**: è un programma **indipendente e autonomo** che non necessita di un file ospite né dell'intervento umano: si propaga attivamente da una macchina all'altra attraverso la rete sfruttando vulnerabilità dei servizi esposti (es. buffer overflow su demoni di rete) o credenziali deboli.
> - **Difese principali**: mantenere aggiornati SO e servizi di rete (patch di sicurezza), applicare firewall e segmentazione di rete per limitare i servizi raggiungibili, operare secondo il principio del minimo privilegio, abilitare protezioni hardware/SO della memoria (NX/DEP, ASLR), verificare firme digitali dei pacchetti/binari ed evitare l'esecuzione di file di origine non attendibile (supportati da antivirus/EDR).
