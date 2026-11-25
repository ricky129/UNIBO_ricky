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
> [!example] Caso d'esame: dimensione del salt, appello 2024-05-29
> Un salt di un solo byte può assumere al massimo $2^8 = 256$ valori possibili. Con così poche combinazioni, un attaccante potrebbe precalcolare solo 256 tabelle invece di una, mantenendo molto basso il costo computazionale dell'attacco a dizionario. Un salt robusto di almeno 8 o 16 byte casuali rende invece la precomputazione computazionalmente impossibile.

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
