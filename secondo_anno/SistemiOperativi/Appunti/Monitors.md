[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 13, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: January 13, 2026 4:59 PM

# Monitors

Forniscono un approccio più strutturato (rispetto ai [[Semafori]]) alla programmazione concorrente. La definizione è paragonabile a quella di una classe perché le altre strutture implementano i suoi metodi ma non sanno intrinsecamente come funzionano. Solo un processo alla volta può accedere al monitor, gli altri processi che invocano il monitor sono sospesi → automatica mutua esclusione. 

```c
monitor name {
	variable declarations... /// varaibili private dei monitor
	procedure entry type procedurename1 (args...) {
		... // procedure visibili all'esterno
	}

	type procedurename2 (args...) {
		... // procedure private
	}
	
	name (args) {
		... // inizializzazione
	}
}
```

Non esistono attributi pubblici, sono tutti privati.

## Meccanismi di sincronizzazione

```c
condition c;
c.wait(); // attende il verificarsi della condizione
c.signal(); // segnala che la condizione è vera
```

### wait()

Viene rilasciata la mutua esclusione e il processo che lo chiama viene sospeso in una coda di attesa della condizione c. sempre bloccante. P ha memoria, funziona solo se il valore del semaforo è 0. `wait()` è sempre bloccante.

### signal()

Causa la riattivazione immediata di un processo in attesa seguendo la politica FIFO; se non c’è nessun processo in coda di attesa non fa niente. Chi aspetta la condizione viene riattivato subito, e chi ha mandato la signal viene sospeso su una struttura diversa chiamata `urgent stack`. Il processo sospeso sullo `urgent stack` viene riattivato quando il processo che ha riattivato ha finito. A differenza di `V`, non deve attendere che il semaforo sia vuoto per andare avanti, ma il processo viene riattivato e procede immediatamente. I monitor implementano la funzione del **passaggio del testimone** dei semafori. Useremo la `signal urgent`: politica classica di signal e quella che useremo in questo corso, no `signal wait`, `signal and return`, `signal and continue`.

![image.png](Monitors/image.png)

## Codice

### Monitor - implementazione dei semafori

```c
monitor Semaphore {
	int value;
	condition c; // value > 0
	procedure entry void P() {
		if (value == 0)
			c.wait();
		value--;
	}
	procedure entry void V() {
		value++;
		c.signal(); // 1)
	}
	Semaphore(int init) {
		value = init;
	}
}
```

1. questa signal viene fatta senza nessuna condizione perché siamo sicuri che non ci sia nessuno in concorrenza. 

## R/W tramite Monitor

```c
process Reader {
	while (true) {
		rwController.startRead();
		read the database
		rwController.endRead();
	}
}
process Writer {
	while (true) {
		rwController.startWrite();
		write the database
		rwController.endWrite();
	}
}
```

`startRead()` e `startWrite()` possono essere bloccanti se non ci sono le condizioni necessarie per cominciare l’operazione.

```c
monitor RWController
	int nr; /* number of readers */
	int nw; /* number of writers */
	condition okToRead; /* nw == 0 */
	condition okToWrite; /* nr == 0 && nw == 0 */
	procedure entry void startRead() {
			if (nw != 0)
				okToRead.wait();
			nr++;
			if (nw == 0) /* always true */
				okToRead.signal();
			if (nw == 0 && nr == 0) /* always false */
				okToWrite.signal();
}
```

## R/W tramite Monitor - no starvation

```c
procedure entry void startRead() {
	if (nw > 0 || ww > 0)
		okToRead.wait();
	nr++;
	okToRead.signal();
}
procedure entry void endRead() {
	nr--;
	if (nr == 0)
		okToWrite.signal();
}
procedure entry void startWrite() {
	if (nr > 0 || nw > 0) {
		ww++;
		okToWrite.wait();
		ww--;
	}
	nw++;
}
procedure entry void endWrite() {
	nw--;
	okToRead.signal();
	if (nr == 0)
		okToWrite.signal();
}
```

Aggiungiamo una variabile chiamata `ww` che sono i processi in attesa di scrivere. Subito prima della wait viene messo ++ e dopo viene messo - - per contare i processi in attesa su quella condizione.

Uno scrittore per leggere ha anche bisogno che non ci siano scrittori in attesa.

**Ordine di acceso**: tutti i lettori → uno scrittore → tutti i lettori che si sono messi in attesa prima → uno scrittore…

## Produttore/consumatore tramite Monitor

```c
process Producer {
		Object x;
		while (true) {
			x = produce();
			pcController.write(x);
		}
}
process Consumer {
	Object x;
	while (true) {
		x = pcController.read();
		consume(x);
	}
}
monitor PCController {
	Object buffer;
	condition empty;
	condition full;
	boolean isFull;
	PCController() {
		isFull=false;
	}
	procedure entry Object read() {
		if (!isFull)
			full.wait();
		int retvalue = buffer; //1)
		isFull = false;
		empty.signal();
		return retvalue;
	}
	procedure entry void write(int val) {
	if (isFull)
		empty.wait();
	buffer = val;
	isFull = true;
	full.signal();
	}
}
```

1. importante perché in quel momento lì so che buffer contiene il valore da leggere ma se lancio una `write()` posso scrivere un valore inaspettato.

## Buffer limitato tramite Monitor

```c
monitor PCController {
	QueueOfObj q;
	int maxsz
	condition okRead; //q.size > 0.
	condition okWrite;//q.size < maxsz
	PCController(int size) {
		maxsz = size;
	}
	procedure entry void write(Obj val)	{
		if (q.size() >= maxsz)
			okWrite.wait();
		q.enqueue(val);
		okRead.signal();
	}
	procedure entry Object read() {
		if (q.size() == 0)
			okRead.wait();
		Obj retval = q.dequeue();
		okWrite.signal();
		return retval;
	}
}
```

## Filosofi a cena

```c
process Philo[i] {
	while (true) {
		think
		dpController.startEating();
		eat
		dpController.finishEating();
	}
}

monitor DPController {
	condition oktoeat[5];
	boolean eating[5];
	procedure entry void startEating(int i) {
	if (eating[(i+1)%5] || eating[(i+4)%5])
		oktoeat[i].wait();
	eating[i] = true;
	}
	procedure entry void finishEating(int i) {
		eating[i] = false;
		if (!eating[(i+2)%5])
			oktoeat[(i+1)%5].signal();
		if (!eating[(i+3)%5])
			oktoeat[(i+4)%5].signal();
	}
	DPcontroller() {
		for(int i=0; i<5; i++)
			eating[i] = false;
	}
}
```

Rappresento lo stato del sistema tramite la variabili booleane eating, che rappresentano i filosofi che mangiano. la condizione `oktoeat` è descrive che sia il filosofo a destra e a sinistra non stanno mangiando. Se uno dei due sta mangiando, devo aspettare. Non c’è deadlock (tutti prendono la bacchetta di sinistra ma la bacchetta di destra è occupata dal vicino) perché c’è mutua esclusione; ma c’è starvation perché due filosofi di fronte si alternano le bacchette, non lasciandole agli altri.

### Spiegazione `finishEating()`:

eating[i] (consideriamolo eating[0]), ha intorno (sempre eating[…]) 4 e 1, quindi controlla quelli ai loro rispettivi altri lati. Quindi considerando un cerchio, 4 avrà accanto 0 e 3, mentre 1 avrà accanto 0 e 2. Visto che 0 ha finito di mangiare, perché è dentro `finishEating()`, 4 potrà mangiare solo se anche 3 è libero, perché ha bisogno di entrambi i lati liberi. Stessa cosa per 1.

## Filosofi a cena - no deadlock

```c
monitor DPController {
 condition unusedchopstick[5];
 boolean chopstick[5];
 procedure entry void startEating(int i) {
	 if (chopstick[MIN(i,(i+1)%5)])
		 unusedchopstick[MIN(i,(i+1)%5)].wait();
	 chopstick[MIN(i,(i+1)%5)] = true;
	 if (chopstick[MAX(i,(i+1)%5)])
		 unusedchopstick[MAX(i,(i+1)%5)].wait();
	 chopstick[MAX(i,(i+1)%5)] = true;
 }
 procedure entry void finishEating(int i) {
	 chopstick[i] = false;
	 chopstick[(i+1)%5] = false;
	 unusedchopstick[i].signal();
	 unusedchopstick[(i+1)%5].signal();
 }
}

monitor DPController {
 condition unusedchopstick[5];
 boolean chopstick[5];
 procedure entry void startEating(int i) {
	 if (chopstick[i])
		 unusedchopstick[i].wait();
	 chopstick[i] = true;
	 if (chopstick[(i+1)%5])
		 unusedchopstick[(i+1)%5].wait();
	 chopstick[(i+1)%5] = true;
 }
 procedure entry void finishEating(int i) {
	 chopstick[i] = false;
	 chopstick[(i+1)%5] = false;
	 unusedchopstick[i].signal();
	 unusedchopstick[(i+1)%5].signal();
 }
}
```

---

# Implementazione del monitor tramite semafori

![image.png](Monitors/image%201.png)

![image.png](Monitors/image%202.png)

**P** e **V** nel kernel Linux si chiamano Down (-1) e Up (+1). 

## Spiegazione di Gemini

Certamente. Ecco un riassunto dei concetti chiave relativi all'implementazione del **Monitor con Semafori** (politica Signal and Urgent Wait, simile allo stile Hoare), che include la spiegazione dei tuoi dubbi.

L'implementazione mostrata utilizza due tipi di semafori per gestire la sincronizzazione all'interno di un Monitor:

- **`mutex`**: Il semaforo per la **mutua esclusione** (il lock del Monitor).
- **`ws` (wait semaphore)**: I semafori privati creati per bloccare i thread in attesa di una **condizione**.

### 2. La Differenza tra `mutex.P()` e `ws.P()`

Entrambe sono chiamate `P()` (Wait) che bloccano il thread, ma lo fanno per motivi e in contesti diversi:

| **Chiamata** | **Ruolo** | **Contesto nel Monitor** | **Logica (Analogia Mensa)** |
| --- | --- | --- | --- |
| **`mutex.P()`** | Richiede il **lock di accesso** al Monitor (sezione critica). | `Entrata nel monitor` | "Aspetto fuori dalla mensa finché la porta non si apre." |
| **`ws.P()`** | Sospende il thread in attesa di una **specifica condizione interna** che diventi vera. | `Wait su cond_i` (dopo aver rilasciato il lock). | "Sono dentro, ma non posso agire. Mi blocco accanto al buffet finché non c'è cibo/spazio." |

In sintesi, `mutex.P()` controlla **chi entra** nel Monitor; `ws.P()` controlla **cosa fa** chi è già entrato.

### 3. Il Blocco del Signaler: `s_C.P()`

Hai chiesto perché il thread **C** (il *signaler*, che ha appena segnalato un altro thread **P**) deve bloccarsi sul proprio semaforo urgente **`s_C.P()`**, invece di limitarsi a uscire.

**Motivo:** Questo blocco è necessario per implementare la semantica **Signal and Urgent Wait** (o trasferimento immediato del controllo), garantendo due principi fondamentali:

### A. Garanzia di Esclusività Immediata

- Quando C esegue `ws_P.V()`, **P viene risvegliato e ottiene il controllo del Monitor** (il lock).;
- **Se C non si bloccasse immediatamente** (su `s_C.P()`), sia C che P sarebbero simultaneamente attivi nel Monitor, **violando l'esclusività**.
- **Conseguenza:** `s_C.P()` funge da "pausa forzata" per **C**, per completare il **trasferimento del lock a P**.

### B. Garanzia della Condizione (Stile Hoare)

- Nello stile Hoare/Urgent, quando C fa `signal`, C **garantisce** a P che la condizione è vera;
- Per mantenere questa garanzia, **P deve agire immediatamente** (prima che qualsiasi altro thread possa entrare e invalidare la condizione).
- **Se C uscisse** (`mutex.V()`), il lock verrebbe rilasciato e un **terzo thread** (non P) potrebbe entrare prima di P, potenzialmente annullando la condizione (es. riempire il buffer prima che P possa consumare).
- **Conseguenza:** Bloccandosi su `s_C.P()`, C si assicura che **P** sia il **prossimo ed esclusivo** esecutore nel Monitor.

---

## 4. L'Uscita Definitiva di C

Hai chiesto se, una volta sbloccato, C esce dal codice.

**Risposta:** **Sì, C esce definitivamente.**

Il processo è:

1. **P** (il thread risvegliato) finisce il suo lavoro nel Monitor e chiama **Uscita dal monitor**;
2. **P** vede che la coda `urgent` contiene `s_C`;
3. **P** estrae `s_C` ed esegue **`s_C.V()`**;
4. **C viene risvegliato** da $s_C.P()$ e riprende l'esecuzione subito dopo;
5. Il codice di C finisce l'operazione di `signal` (libera `s_C`) e, non avendo altro codice nel Monitor, **esce definitivamente** dalla sezione critica.

Il blocco era quindi solo una **misura di sincronizzazione** temporanea per facilitare il passaggio del controllo del lock a P.

# Variabili contatore

Per capire se servono variabili contatore (come `int n_waiting`, `int resources`, `int wp/wc`), devi analizzare il testo cercando questi indizi specifici:

### 1. Conoscenza dello stato della sincronizzazione

Se il comportamento di un processo dipende dalla **presenza o assenza di altri processi**, hai bisogno di un contatore.

- **Esempio:** "Il mittente si blocca solo se non c'è un ricevente già pronto";
- In questo caso, non puoi sapere se un ricevente è pronto solo guardando la variabile condition, quindi usi `wc` (waiting consumers) per tenerne traccia;
- Se `wc == 0` il mittente si mette in attesa, se `wc > 0` il mittente procede.

### 2. Gestione di risorse limitate

Se il testo menziona un numero finito di "posti" o "risorse", serve un contatore per gestire la disponibilità.

- **Esempio:** "Un ponte può ospitare al massimo 5 auto";
- Ti serve `int auto_sul_ponte` per bloccare la sesta auto con un `if (auto_sul_ponte == 5) cond.wait()`.

### 3. Vincoli di precedenza o priorità

Se il testo dice che una categoria di processi ha la precedenza, devi contare quanti processi di quella categoria sono in attesa.

- **Esempio:** "Gli scrittori hanno precedenza sui lettori";
- Ti serve `int num_scrittori_attesa` per impedire ai lettori di entrare se c'è almeno uno scrittore fermo alla porta.

### 4. Assenza di memoria interna nelle Condition Variables

Ricorda che le `condition` in un monitor **non hanno memoria**. Se chiami `signal()` e non c'è nessuno in `wait()`, il segnale va perduto.

- Se l'esercizio dice "il primo che arriva aspetta il secondo", devi avere una variabile che indichi se il primo è già arrivato;
- Senza un contatore, il secondo processo non saprebbe che il primo è già passato e ha già chiamato `wait()`.

---

### Tabella riassuntiva degli indizi

| **Frase nel testo** | **Variabile necessaria** |
| --- | --- |
| "Al massimo N processi..." | `int count = 0;` |
| "Se non c'è nessuno in attesa..." | `int waiting = 0;` |
| "Solo se entrambi sono presenti..." | `int p1 = 0, p2 = 0;` |
| "In ordine FIFO..." | `Queue q;` (il contatore è implicito nella dimensione della coda) |

### Quando NON servono (o sono opzionali)

- Se usi una **Coda di Condition Variables** (come nell'esercizio dei bit): la coda stessa ti dice se c'è qualcuno in attesa tramite `q.empty()`;
- Se il problema è puramente di mutua esclusione e non di sincronizzazione condizionale (molto raro negli esercizi d'esame).

## Approfondimento

Approfondiamo queste tre casistiche fondamentali con degli esempi pratici. Il concetto chiave è che la **Condition Variable** è solo un "citofono" (serve per dare l'allarme), mentre la **variabile di stato** (il predicato) è la "porta" (indica se puoi effettivamente passare).

Ecco i dettagli:

### 1. Risvegli Spuri (Spurious Wakeups)

Per ottimizzazioni a basso livello nel kernel, un thread dormiente su una `wait` può essere svegliato dal sistema operativo anche se nessuno ha chiamato `signal`.

- **Senza `while` (Errore):**
    
    ```c
    if (!pronto)
        pthread_cond_wait(&cond, &mutex);
    // Il sistema mi sveglia per errore, pronto è ancora FALSE.
    procedi_a_leggere_dati(); // CRASH o dati inconsistenti!
    ```
    
- **Con `while` (Corretto):**
    
    ```c
    while (!pronto)
        pthread_cond_wait(&cond, &mutex);
    // Se il risveglio è spurio, il ciclo ricomincia e mi rimette a dormire.
    ```
    

### 2. Perdita del Segnale (Lost Wakeup)

Immagina un sistema di messaggistica senza una variabile booleana `nuovo_messaggio`, ma basato solo sulla Condition Variable.

- **Scenario:**
    1. Il Mittente invia un messaggio e chiama `signal()`. In questo momento il Ricevente è impegnato in un'altra operazione e **non è ancora** in `wait()`.
    2. Poiché la Condition Variable non ha memoria, il segnale svanisce nel nulla.
    3. Il Ricevente finisce la sua operazione e chiama `wait()`.
    4. **Risultato:** Il Ricevente dormirà per sempre, anche se il messaggio è lì pronto, perché aspetta un segnale che è già passato.
- **Soluzione:** Usando la variabile di stato `pronto`, il ricevente farà `while(!pronto)`. Vedendo che `pronto == true`, non chiamerà nemmeno la `wait()` e procederà subito.

### 3. Race Condition tra più Riceventi (Il problema del "Terzo Incomodo")

Questo accade spesso nei sistemi Produttore/Consumatore con più consumatori.

- **Esempio:** Abbiamo una coda con **1 solo elemento** e due thread consumatori (A e B) in attesa.
    1. Il Produttore inserisce un elemento e chiama `broadcast()`.
    2. Sia A che B vengono svegliati.
    3. **Thread A** ottiene il Mutex per primo, esce dalla `wait`, preleva l'elemento e imposta la variabile a "vuoto". Poi rilascia il Mutex.
    4. **Thread B** ora ottiene il Mutex ed esce dalla `wait`.
- **Se B usasse un `if`:** Penserebbe che l'elemento sia ancora lì (perché è stato svegliato) e proverebbe a prelevare dal vuoto, causando un errore.
- **Se B usa il `while`:** Appena sveglio, ricontrolla la variabile, vede che la coda è di nuovo vuota e si rimette correttamente a dormire.

### Riassunto visivo della logica

```c
pthread_mutex_lock(&m);

while (!condizione_logica) // 1. Protegge dai risvegli spuri
                           // 2. Protegge se qualcuno ha già rubato la risorsa (Race)
    pthread_cond_wait(&c, &m); 

// Se arrivo qui, la condizione_logica è SICURAMENTE vera
fai_qualcosa();

pthread_mutex_unlock(&m);
```

---

# synmsg()

Scrivere il monitor synmsg che consenta uno scambio di
messaggi fra due processi in maniera sincrona. Il processo
produttore esegue il seguente codice.*/
producer: process:
while True: 
    msg_t msg = produce_new_msg()
    synmsg.send(&msg) 

producer: process: 
while True: 
    msg_t msg 
    synmsg.recv(&msg)
    consume_msg(&msg)
/*Come si vede le procedure entry hanno come parametro
l'indirizzo del messaggio: procedure entry void send(msg_t
*msg) procedure entry void recv(msg_t *msg) Il monitor
deve trasferire il contenuto del messaggio direttamente
fra i processi usando la funzione: void copymsg(msg_t
*src, msg_t *dest) (Il monitor non deve avere buffer di
tipo msg_t ma solo variabili di tipo puntatore a msg_t.)*/

```c

int ww = 0, wr = 0;
condition okToEnd, okToRead;
msg_t *receiveBuf, *sendBuf;

void Producer(msg_t *msg)
{
    while (1)
    {
        msg_t msg = produce_new_msg();
        synmsg.send(&msg);
    }
}
void Consumer(msg_t *msg)
{
    while (1)
    {
        msg_t msg;
        synmsg.recv(&msg);
        consume_msg(&msg);
    }
}

void send(msg_t *msg)
{
    if (wr == 0){
        ww++;
        okToWrite.wait();
        ww--;
        /*Non c'è nessun processo che sta aspettando il
        mio messaggio, copio il mio messaggio dentro il
        suo.*/
        copymsg(msg, receiveBuf);
    } else {
        /*C'è un processo bloccato su okToRead.wait(),
        copio il mio messaggio dentro al suo.*/
        sendBuf = msg;
        okToRead.signal();
    }
}

void recv(msg_t *msg)
{
    if (ww == 0){
        wr++;
        okToRead.wait();
        wr--;
        copymsg(sendBuf, msg);
    } else {
        receiveBuf = msg;
        okToWrite.signal();
    }
}

```

In questo monitor, che implementa uno **scambio sincrono (rendez-vous)**, la differenza tra i due buffer non è legata a una "coda" di messaggi, ma alla **direzione dello scambio** a seconda di chi arriva per primo.

Poiché lo scambio è sincrono, il messaggio deve passare direttamente da un thread all'altro. Il monitor usa due puntatori/buffer d'appoggio per gestire i due scenari possibili:

### 1. `msg_t *sendBuf` (Il Mittente arriva per secondo)

Questo buffer viene usato quando il **Ricevente è già in attesa**.

- Se il ricevente arriva e non trova nessuno (`wp == 0`), si mette in `ok2recv.wait()`;
- Quando il mittente arriva dopo, entra nel ramo `else` di `send`;
- Il mittente deposita l'indirizzo del suo messaggio in **`sendBuf`**;
- Il mittente sveglia il ricevente (`ok2recv.signal()`), il quale copierà il messaggio da `sendBuf` verso la propria destinazione finale.

### 2. `msg_t *recvBuf` (Il Ricevente arriva per secondo)

Questo buffer viene usato quando il **Mittente è già in attesa**.

- Se il mittente arriva e non trova nessuno (`wc == 0`), si mette in `ok2send.wait()`;
- Quando il ricevente arriva dopo, entra nel ramo `else` di `recv`;
- Il ricevente deposita l'indirizzo della propria area di memoria (dove vuole ricevere) in **`recvBuf`**;
- Il ricevente sveglia il mittente (`ok2send.signal()`), il quale copierà il proprio messaggio direttamente in `recvBuf`.

---

### Tabella Comparativa

| **Scenario** | **Chi aspetta?** | **Buffer Usato** | **Chi effettua la copia (copymsg)?** |
| --- | --- | --- | --- |
| **Mittente in anticipo** | Mittente (`ok2send`) | `recvBuf` | Il Mittente (appena svegliato); |
| **Ricevente in anticipo** | Ricevente (`ok2recv`) | `sendBuf` | Il Ricevente (appena svegliato). |

### Perché questa struttura?

In un sistema sincrono puro, non c'è un buffer interno permanente. I due puntatori servono solo a "presentare" l'area di memoria dell'uno all'altro:

- `sendBuf` dice: "Ecco dove ho messo i dati, prendili";
- `recvBuf` dice: "Ecco il secchio vuoto, versaci dentro i dati".

**Nota importante**: In questo codice specifico, l'uso di `if` invece di `while` suggerisce che il monitor utilizzi una semantica di segnalazione di tipo **Signal-and-Urgent** (o comunque una gestione dove il risveglio è garantito e immediato), altrimenti ricadresti nel problema dei risvegli spuri discusso precedentemente.

Ti è chiaro il motivo per cui il mittente a volte scrive e a volte "aspetta di scrivere"?

## File di codice sorgente collegati

> [!example] Implementazioni ed esercizi di Monitor e Sincronizzazione
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251023/dp.c|Davoli/dp.c]] — Risoluzione del problema dei filosofi a cena (Dining Philosophers) tramite monitor in C
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-01-18/c1_synmsg.c|c1_synmsg.c]] — Esercizio d'esame: monitor synmsg per scambio sincrono di messaggi (rendez-vous)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-02-14/c1_monobin.c|c1_monobin.c]] — Esercizio d'esame: semaforo binario implementato tramite monitor
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-09-06/c1_bitcond.c|c1_bitcond.c]] — Esercizio d'esame: monitor con coda di condition variables
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2024-06-25/c1_choicesem.c|c1_choicesem.c]] — Monitor/semaforo per selezione di condizioni