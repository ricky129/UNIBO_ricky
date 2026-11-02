# Descrizione
Un **monitor** è un modulo software che racchiude:
- Dati locali (variabili private).
- Una procedura di inizializzazione.
- Una o più *procedure* (metodi) che operano sui dati.

# Caratteristiche principali
- **Mutua esclusione**: solo un processo può essere all'interno del monitor alla volta, ovvero **aver superato la** `mutex.P()` **iniziale senza aver ancora eseguito la** `mutex.V()` **di uscita o il rilascio durante una** `c.wait()`, quando il processo sospende la propria esecuzione e **rilascia la mutua esclusione del monitor**.
- **Accesso controllato**: i dati locali sono accessibili esclusivamente dalle procedure del monitor.

# Operazioni di sincronizzazione `wait()` e `signal()`
## `wait()`
- Rilascia la mutua esclusione.
- Il processo che chiama `wait()` viene inserito in una coda d’attesa associata alla condizione.
- È sempre bloccante.

## `signal()`
- Risveglia il primo processo in attesa nella coda della condizione (politica FIFO).
- Il processo risvegliato ottiene subito la mutua esclusione.

# Urgent stack
- Il chiamante di `signal()` resta in attesa finché il processo risvegliato non rilascia la mutua esclusione.
- Se non ci sono processi in attesa, la chiamata a `signal()` non ha effetto.

## Esempio: Lettori‑Scrittori con priorità ai lettori
```c
monitor RWController {
    int nr = 0;               // numero di lettori attivi
    int nw = 0;               // numero di scrittori attivi (0 o 1)
    condition okToRead;       // coda lettori
    condition okToWrite;      // coda scrittori

    procedure entry void startRead() {
        if (nw > 0) {
            okToRead.wait();   // attende se c'è uno scrittore attivo
        }
        nr++;
        okToRead.signal();      // risveglia il prossimo lettore
    }

    procedure entry void endRead() {
        nr--;
        if (nr == 0) {
            okToWrite.signal(); // l'ultimo lettore risveglia uno scrittore
        }
    }

    procedure entry void startWrite() {
        if (nr > 0 || nw > 0) {
            okToWrite.wait();   // attende se ci sono lettori o scrittori attivi
        }
        nw++;
    }

    procedure entry void endWrite() {
        nw--;
        okToRead.signal();       // sblocca prima i lettori
        if (nr == 0) {
            okToWrite.signal(); // se nessun lettore, sblocca uno scrittore
        }
    }
}
```

## Come funziona lo *urgent stack* in `endWrite()`
Il codice dà priorità ai lettori: `okToRead.signal()` risveglia il primo lettore in coda FIFO; quel lettore, a sua volta, può risvegliare il successivo con `okToRead.signal()` alla fine di `endRead()`. Il processo scrittore che ha iniziato la catena resta bloccato finché tutti i lettori non hanno terminato e hanno chiamato `okToRead.signal()` su una coda vuota. Solo allora viene eseguita `okToWrite.signal()` per risvegliare il prossimo scrittore.

---
## Confronto con altri meccanismi di sincronizzazione
| Meccanismo      | Mutua esclusione       | Attesa bloccante | FIFO      | Passaggio del testimone |
| --------------- | ---------------------- | ---------------- | --------- | ----------------------- |
| Monitor         | ✔️ (condizione)        | ✔️ (`wait`)      | ✔️        | ✔️                      |
| Semaforo        | ✔️ (contatore)         | ✔️ (`P`)         | opzionale | ✖️                      |
| Message passing | ✖️ (memoria condivisa) | ✔️ (receive)     | dipende   | ✖️                      |

## Diagramma di flusso del monitor
```mermaid
flowchart TD
    Start[Inizio] --> Wait{wait?}
    Wait -->|true| Release[Release mutex]
    Release --> Queue[Enqueue in condition queue]
    Queue --> Suspend[Suspend process]
    Suspend --> Signal{signal?}
    Signal -->|true| Dequeue[Dequeue from queue]
    Dequeue --> Transfer[Transfer mutex]
    Transfer --> Resume[Resume process]
    Signal -.->|false| End[End]
```

---
# Differenza semantica: `wait()` / `signal()` vs primitive semaforiche `P()` / `V()`
| Costrutto | Primitiva di attesa | Primitiva di rilascio / notifica | Memoria di stato |
|-----------|---------------------|----------------------------------|------------------|
| **Semaforo** | `P()` (decrementa o blocca se $\le 0$) | `V()` (incrementa o sblocca) | **Ha memoria**: una `V()` incrementa il contatore anche senza processi in attesa |
| **Monitor (condition variable)** | `wait()` (rilascia il monitor e sospende in coda) | `signal()` (risveglia subito il primo FIFO) | **Non ha memoria**: una `signal()` senza processi sospesi va persa |

## Punti chiave per l'esame
- Il monitor garantisce mutua esclusione e sincronizzazione mediante `wait`/`signal`.
- Le variabili locali sono accessibili solo all'interno del monitor.
- L'*urgent stack* trasferisce immediatamente la mutua esclusione al processo risvegliato.
- `signal` senza processi in attesa è un'operazione senza effetto.
- Le code di attesa sono FIFO per garantire fairness.

## Domande tipiche d'esame
**Q:** Qual è la differenza tra `wait` e `signal` in un monitor?
**A:** `wait` rilascia il monitor e sospende il processo in una coda di condizioni; `signal` risveglia il primo processo in attesa e trasferisce immediatamente la mutua esclusione.

**Q:** Come funziona l'*urgent stack* nel monitor?
**A:** Il processo che esegue `signal` resta in attesa nell'*urgent stack* finché il processo risvegliato termina o si sospende, garantendo che la notifica non venga persa.

---
# Casi d'uso dei monitor nelle prove d'esame

## Pattern 1 – Semaforo personalizzato con monitor

### Semaforo monobinario (2019-02-14)
**Testo:** Definiamo col nome di semaforo monobinario un semaforo che può assumere solamente i valori zero e uno. Come un semaforo binario ordinario, un'operazione `monoP` quando il semaforo ha valore zero deve bloccare il processo chiamante, altrimenti porta il valore del semaforo da 1 a 0. Quando il valore del semaforo è zero, un'operazione `monoV` sblocca il primo processo bloccato, se ve ne sono, altrimenti porta il valore da 0 a 1. Un'operazione `monoV` su un semaforo monobinario che ha valore 1 non produce alcun effetto.
**Spiegazione:** Il monitor modella internamente lo stato del semaforo con una variabile intera. Se la `monoP` trova `0`, si sospende su una condition. Se la `monoV` trova processi in attesa li risveglia con `signal`, altrimenti imposta il contatore a `1`.
```c
condition c;
int sem = 0, wp = 0;

void monoP() {
    if (sem == 0) {
        wp++;
        c.wait();
        wp--;
    } else {
        sem = 0;
    }
}

void monoV() {
    if (wp > 0)
        c.signal();
    else
        sem = 1;
}
```
**Punti critici d'esame:** 
- Tenere traccia del numero di processi bloccati (`wp`) per evitare di perdere la condizione.
- L'assenza di un ciclo `while` sulla `c.wait()` è giustificata dal passaggio del testimone.

### Semaforo con scelta (2024-06-25)
**Testo:** Scrivere il monitor `choicesem` che implementa un semaforo con scelta `P()`, `V(int n)`. Il semaforo soddisfa l'invariante ma i processi non vengono riattivati in ordine FIFO. La funzione `V(n)` se vi sono in attesa al più `n` processi riattiva il primo, altrimenti viene riattivato quello in posizione `n + 1` nella sequenza di attesa.
**Spiegazione:** Si aggira la restrizione FIFO delle condition classiche istanziando una condition separata (o array) per permettere alla `V` di decidere esattamente chi sbloccare mediante `signal()` mirati.
```c
int value = 0;
condition q[];

void P(void) {
    if (value == 0) {
        c = new condition();
        q.append(c); // Pseudo-codice per aggiungere in coda
        c.wait();
    }
    value--;
}

void V(int n) {
    value++;
    if (q.count() <= n) {
        q[0].signal();
    } else {
        q[n + 1].signal();
    }
}
```
Nello sviluppo standard di un monitor, quando si desidera servire i processi in semplice ordine FIFO, si utilizza un'unica variabile di condizione condivisa. In quel caso, il sistema operativo o il runtime del monitor gestisce la coda e risveglia automaticamente il primo processo in attesa a ogni `signal()`. In questo esercizio si crea una `condition` per ogni processo esclusivamente per via della richiesta dell'esercizio di **risvegliare un processo in una posizione arbitraria** all'interno della sequenza di attesa.
**Punti critici d'esame:**
- Gestione dinamica delle code di condizione per scavalcare il FIFO imposto dal costrutto base del monitor.

## Pattern 2 – Buffer limitato / illimitato

### Buffer ad accoppiamento (2019-07-15)
**Testo:** Scrivere un monitor `pairbuf` ad accoppiamento con `put(T x)` e `T get(void)`. Sia `get` sia `put` sono bloccanti. Solo quando il numero di scrittori in `put` è uguale a quello dei lettori in `get` tutti i processi vengono sbloccati. Chi ha chiamato la `get` riceve i dati in FIFO dagli scrittori.
**Spiegazione:** Produttori e consumatori procedono a braccetto. Si usano contatori e una condizione di appuntamento (`ng != np`). Il dato va inserito in coda *prima* della wait per evitare di perdere l'ordine in caso di risvegli asimmetrici.
```c
T buf[];
condition ok;
int np = 0, ng = 0;

void put(T x) {
    buf.enqueue(x);
    np++;
    if (ng != np)
        ok.wait();
    np--;
    ok.signal();
}

T get() {
    ng++;
    if (ng != np)
        ok.wait();
    ng--;
    ok.signal();
    return buf.dequeue();
}
```

### Buffer con molteplicità (2019-09-13)
**Testo:** Scrivere un monitor `mbuf` per la gestione di un buffer limitato con capacità massima pari a `MAXELEM` slot, in cui ciascun elemento è salvato con una relativa molteplicità di lettura.
Il monitor deve fornire le seguenti procedure d'ingresso:
- **void add(type data, int n)**: inserisce nel buffer una singola voce contenente il valore `data` e la sua molteplicità `n`. Ogni inserimento occupa **un solo slot** nel buffer, indipendentemente dalla grandezza di `n`. Se il buffer contiene già `MAXELEM` elementi, il processo produttore si blocca in attesa di uno slot libero.
- **type get(void)**: preleva i dati dal buffer rispettando l'ordine **FIFO**. L'elemento in testa al buffer, avente molteplicità `n`, può essere rimosso solo quando **n** **processi consumatori** si sono messi in attesa invocando la `get()`. Raggiunta questa soglia di `n` processi sincronizzati, il valore `data` viene restituito a tutti gli `n` chiamanti e lo slot nel buffer viene liberato per successive operazioni di inserimento.
**Spiegazione:** Serve tenere traccia di chi aspetta (`wg`). L'ultimo lettore della molteplicità fa scattare l'effettiva rimozione dal buffer o concede un posto ai produttori bloccati.
```c
#define MAXELEM 10
typedef struct { int n; type data; condition c; } entry;
int wa = 0, wg = 0;
condition okToAdd, okToGet;
Queue<entry> q;

void add(type data, int n) {
    if (q.size() >= MAXELEM)
        okToAdd.wait();
    q.enqueue({n, data});
    if (wg >= q.peek().n)
        okToGet.signal();
}

type get() {
    if (q.size() == 0 || wg <= q.peek().n) {
        wg++;
        okToGet.wait();
        wg--;
    }
    type ret = q.peek().data;
    q.peek().n--;
    if (q.peek().n > 0)
        okToGet.signal();
    else
        okToAdd.signal();
    return ret;
}
```

### Multi-buffer (2022-01-17)
**Testo:** Monitor `multibuf` limitato con `add(int n, T objects[])` e `get(int n, T objects[])`. `add` inserisce `n` elementi, `get` estrae i primi `n`. Non sono ammesse esecuzioni parziali. Devono attendere le condizioni adeguate.

**Spiegazione:** Il risveglio non può far superare i limiti. Verifiche cicliche (`while`) o controllo rigoroso dello spazio/dati disponibili prevengono i deadlock.
```c
#define MAX 10
T buf[MAX];
condition okToAdd, okToGet;
int size = 0, len = 0;

void add(int n, T objects[]) {
    while (size - len < n) // Spazio libero non sufficiente
        okToAdd.wait();
    // Copia oggetti...
    size += n;
    okToGet.signal();
    okToAdd.signal();
}

void get(int n, T objects[]) {
    while (size < n) // Dati non sufficienti
        okToGet.wait();
    // Estrazione oggetti...
    size -= n;
    okToGet.signal();
    okToAdd.signal();
}
```

### Magazzino componenti (2019-05-18)
**Testo:** Magazzino gestisce vettori di 16 componenti. `add(components)` aggiunge disponibilità. `get(components)` ritira i necessari, se mancano blocca. Evasione richieste in FIFO.
**Spiegazione:** Simile alla `get` di un array di risorse, un `while` loop permette di rimettersi in `wait()` qualora, venendo sbloccati, un altro processo avesse già attinto alle risorse sufficienti.
```c
monitor Storage {
    int mag[3] = {0};

    struct Request {
        int components[3];
        condition c;
    };

    Queue<Request*> q;

    bool canSatisfy(int comp[]) {
        for (int i = 0; i < 16; i++) {
            if (mag[i] < comp[i]) return false;
        }

        return true;
    }

    procedure entry void add(int components[]) {
        // 1. Produzione: aggiunta dei nuovi pezzi al magazzino
        for (int i = 0; i < 16; i++) {
            mag[i] += components[i];
        }

        // 2. Notifica: se il consumatore in testa ha risorse sufficienti, lo risveglia
        if (!q.empty() && canSatisfy(q.peek()->components)) {
            q.peek()->c.signal();
        }
    }

    procedure entry void get(int components[]) {
        // Se la coda non è vuota oppure le risorse non bastano, ci si sospende
        if (!q.empty() || !canSatisfy(components)) {
            Request req;
            for (int i = 0; i < 16; i++) {
                req.components[i] = components[i];
            }

            q.enqueue(&req);
            req.c.wait();

            // Risveglio: la get si rimuove dalla coda ed entra in sezione critica
            q.dequeue();
        }

        // Consumo: la get decrementa le proprie risorse in autonomia
        for (int i = 0; i < 16; i++) {
            mag[i] -= components[i];
        }

        // Cascata: controlla se le risorse residue bastano per il prossimo consumatore FIFO
        if (!q.empty() && canSatisfy(q.peek()->components)) {
            q.peek()->c.signal();
        }
    }
}
```

## Pattern 3 – Rendezvous / Scambio sincrono

### Scambio sincrono di messaggi (2023-01-18)
**Testo:** Monitor `synmsg` con `send(msg_t *msg)` e `recv(msg_t *msg)`. Scambio sincrono senza buffer interni (solo copia diretta).
**Spiegazione:** Implementazione del rendez-vous. Chi arriva per primo aspetta, chi arriva per secondo esegue la `copymsg` tramite i puntatori precedentemente salvati dal primo e lo sblocca.
```c
msg_t *sendBuf, *recvBuf;
int ws = 0, wr = 0;
condition okToSend, okToRecv;

void copymsg(msg_t *src, msg_t *dest) { *dest = *src; }

void send(msg_t *msg) {
    if (wr == 0) {
        ws++;
        okToSend.wait();
        ws--;
        copymsg(recvBuf, msg);
    } else {
        sendBuf = msg;
        okToRecv.signal();
    }
}

void recv(msg_t *msg) {
    if (ws == 0) {
        wr++;
        okToRecv.wait();
        wr--;
        copymsg(sendBuf, msg);
    } else {
        recvBuf = msg;
        okToSend.signal();
    }
}
```

### Swap bidirezionale (2025-02-11)
**Testo:** Processi A chiamano `swapa(in, out)`, processi B chiamano `swapb(in, out)`. Copiano vicendevolmente in FIFO. 
**Spiegazione:** È un rendez-vous esteso: entrambi espongono i loro dati di scambio, chi arriva ultimo copia i dati del primo nel proprio output e sblocca l'altro, il quale copierà.
```c
int wa = 0, wb = 0;
obj_t *a_in, *a_out, *b_in, *b_out;
condition okToA, okToB;

void swapa(obj_t *in, obj_t *out) {
    if (wb == 0) {
        wa++;
        a_in = in;
        a_out = out;
        okToA.wait();
        wa--;
    } else {
        b_in = out;
        in = b_out;
        okToB.signal();
    }
}
// swapb è speculare
```

### Media red-black con una sola condition (2025-06-13)
**Testo:** Processi neri `meanblack` e rossi `meanred`. Restituiscono media. Sincronizzazione a coppie. Se mancano richieste dell'altro colore attendono in FIFO. Usare 1 sola condition variable e tipi base.
**Spiegazione:** Si mantengono counter separati. Poiché si usa una sola `condition c`, il risveglio non è mirato per colore: si usa un check per stabilire se i partner ci sono, e si scambia il parametro `float f` salvato nell'unica variabile d'appoggio `other`.
```c
float other, result;
int nr = 0, nb = 0;
condition c;

float meanblack(float f) {
    if (nr == 0) {
        nb++;
        other = f;
        c.wait();
        nb--;
        return result;
    }
    result = (other + f) / 2;
    c.signal();
    return result;
}
// meanred è speculare
```

## Pattern 4 – Sincronizzazione a gruppi / Barriere

### Buffer sincrono strampalato (2021-05-26)
**Testo:** Monitor `bss` con `put(T value)` e `get()`. Se mancano `get`, le `put` si bloccano; una `get` raccoglie tutti i valori dalle `put` sbloccandole. Viceversa, le `get` si bloccano finché una `put` le sblocca tutte dando lo stesso singolo valore inserito.
**Spiegazione:** Notifiche a cascata (`for(i=0; i<wait_count; i++) c.signal()`). Necessario pulire i container prima che il processo esca, passandosi i dati.
```c
condition c;
int wp = 0, wg = 0;
Queue<T> values;
T single;

void put(T value) {
    if (wg == 0) {
        wp++;
        values.append(value);
        c.wait();
        wp--;
    } else {
        for (int i = 0; i < wg; i++) c.signal();
        single = value;
    }
}

list of T get(void) {
    if (values.isEmpty()) {
        wg++;
        c.wait();
        wg--;
        return single;
    }
    for (int i = 0; i < wp; i++) c.signal();
    T ret[] = values;
    values.clear();
    return ret;
}
```

### Delay pool a N costanti (2021-06-23)
**Testo:** `delay(int value)` sospende i primi `NDELAY` processi. Le chiamate successive mantengono `NDELAY` processi bloccati: svegliano il più vecchio e si sospendono al suo posto restituendo il parametro che le ha sbloccate.
**Spiegazione:** Un passaggio del testimone a staffetta.
```c
#define NDELAY 2
condition q; // Array/Queue di condition
int ret, count = 0;

int delay(int value) {
    int to_return;
    if (count < NDELAY) {
        count++;
        q.wait();
    } else {
        ret = value;
        q.signal(); // sveglia il primo
        q.wait();   // prende il suo posto
    }
    to_return = ret;
    return ret;
}
```

### At-least rendez-vous (2021-09-15)
**Testo:** `at_least(n)` sincronizza chi la chiama con un insieme di almeno `n` processi totali. 
**Spiegazione:** L'attesa è indicizzata sul parametro `n`. Si scansiona l'array per vedere se si raggiunge la massa critica; se si, si scatenano `signal` per tutta la barriera raggiunta.
```c
#define MAX 100
int w[MAX];
condition c[MAX];

void at_least(int n) {
    int processi_liberabili = 1;
    int m_max = 0;
    
    // Controlla il raggiungimento della soglia cumulativa
    for (int m = 1; m < MAX; m++) {
        processi_liberabili += w[m];
        if (processi_liberabili >= m) m_max = m;
    }
    
    if (n <= m_max) {
        for (int i = 1; i <= m_max; i++)
            if (w[i] > 0) c[i].signal();
    } else {
        w[n]++;
        c[n].wait();
        w[n]--;
        // Cascading signal per svuotare la condition
        if (w[n] > 0) c[n].signal();
    }
}
```

## Pattern 5 – Alternanza e scheduling

### Red-Black alternato (2023-02-15)
**Testo:** `rb(color, value)` deve alternare esecuzioni rosse e nere. Valore di ritorno: la media della chiamata corrente e di quella bloccata corrispondente dell'altro colore.
**Spiegazione:** Semplice controllo di stato `last == color`. Un processo si blocca se l'ultimo entrato era del suo stesso colore. In uscita dà `signal` alla condition del colore opposto.
```c
int last = -1;
double sum[2];
int count[2];
condition okToGo[2];

double rb(int color, double value) {
    if (last == color)
        okToGo[color].wait();
    last = color;
    sum[color] += value;
    count[color]++;
    okToGo[1-color].signal();
    return sum[color] / count[color];
}
```

### Bit-condition FIFO (2022-09-06)
**Testo:** Lo stato del sistema è tracciato dai bit. `statuswait(bit2wait)` attende (FIFO) che tutti i bit in `bit2wait` siano veri. 
**Spiegazione:** Cascading signals su una singola queue di `condition` per rispettare l'ordine.
```c
int stato = 0;
condition q; 

void set(int bit2set) {
    stato |= bit2set;
    q.signal(); // Prova a svegliare FIFO
}

void unset(int bit2unset) { stato &= ~bit2unset; }

void statuswait(int bit2wait) {
    if (!q.empty() || (stato & bit2wait) != bit2wait) {
        q.wait();
        while ((stato & bit2wait) != bit2wait) {
            q.wait();
        }
    }
    q.signal(); // Se ce ne sono altri accodati li attiva (cascata)
}
```

### Collocamento lavoratori (2022-06-21)
**Testo:** Lavoratori attendono con `cercolavoro(nome, skill)`. Datori cercano con `assumo(skill)` e ricevono il nome.
**Spiegazione:** Array/Map di strutture condivise (hash in C). Se il datore non trova il lavoratore adatto fa `wait` nella condition della skill specifica, viceversa fa il lavoratore.

## Pattern 6 – Conversione monitor ↔ semafori

### bohm: traduzione da monitor a semafori (2019-09-13)
**Testo:** Trasformare un monitor in semafori (passaggio del testimone - *Passing the baton*).
**Spiegazione:** I monitor garantiscono mutua esclusione nativa che con i semafori deve essere emulata (`mutex.P()` in ingresso). Al posto della `signal()`, si usano `V()` su array di semafori per "passare il testimone", o si ridà il `mutex` se nessuno attende.
```c
int state = 0, waiting[2] = {0,0};
semaphore mutex(1), sems[2] = {0,0};

void pre(int n) {
    mutex.P();
    if (state != n) {
        waiting[n]++;
        mutex.V();     // Rilascia la ME per chi entrerà in post()
        sems[n].P();   // Attende (riceverà il "testimone")
        waiting[n]--;
    }
}

void post(int n) {
    // Il processo HA GIA' IL TESTIMONE / MUTEX
    state = 1 - state;
    if (waiting[state] > 0)
        sems[state].V(); // Sveglia passando il testimone (NON rilascia mutex)
    else
        mutex.V();       // Libera se non c'è nessuno
}
```
**Punti critici d'esame:** Dimostrare chiaramente l'acquisizione indiretta del lock al risveglio tramite il semaforo privato.

## Pattern 7 – Dato condiviso "uno o centomila"

### Passaggio uno-a-molti (2019-06-18)
**Testo:** `put(T dato)`: tutti i lettori in attesa ricevono il dato, oppure si attende il primo lettore. `get()` riceve i dati (FIFO degli scrittori in `put`).
**Spiegazione:** Se c'è una platea di `get()` (count `wg > 0`), il dato viene salvato, un loop sblocca tutti quanti con `signal()` ripetuti. 
```c
condition ok;
Queue<T> buf;
int wg = 0;
T ret;

void put(T dato) {
    if (wg == 0) {
        buf.enqueue(dato);
        ok.wait();
    } else {
        ret = dato;
        while (wg > 0) {
            wg--;
            ok.signal();
        }
    }
}

T get() {
    T local_ret;
    if (buf.isEmpty()) {
        wg++;
        ok.wait();
        return ret; // Dato globale per risvegli di massa
    } else {
        local_ret = buf.dequeue(); // FIFO buffer per pre-esistenti
        ok.signal();
        return local_ret;
    }
}
```

### Delay con tick (2020-02-20)
**Testo:** `delay(timeout)` blocca il chiamante per x tick. `tick()` decrementa i timer. `count()` dice chi aspetta.
**Spiegazione:** Array dinamico di strutture in `wait()`. Il `tick()` decresce e fa scattare una specifica condition.
```c
int wp = 0;
typedef struct { int timeout; condition c; } entry;
entry q[];

boolean delay(unsigned int timeout) {
    wp++;
    condition new_cond; // Condition dinamica
    q.append({timeout, new_cond});
    new_cond.wait();
    wp--;
    return true;
}

void tick() {
    for (int i = 0; i < q.len(); i++) {
        q[i].timeout--;
        if (q[i].timeout == 0) {
            q[i].c.signal();
            q[i].remove();
        }
    }
}

int count() { return wp; }