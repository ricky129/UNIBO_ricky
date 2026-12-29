# Descrizione informale
Un **semaforo** è una variabile intera non negativa che gestisce l’accesso a risorse condivise. Le due operazioni fondamentali sono:
* **P (wait)**: attende che il valore del semaforo sia positivo e lo decrementa.
* **V (signal)**: incrementa il valore del semaforo.
Entrambe le operazioni sono atomiche, garantendo l'assenza di interferenze tra processi concorrenti.
# Invariante del semaforo
Siano:
* $n_p$ il numero di operazioni `P` completate,
* $n_v$ il numero di operazioni `V` completate,
* $\text{init}$ il valore iniziale del semaforo.
Allora vale l'invariante:
$$
n_p \le n_v + \text{init}
$$
Il valore corrente del semaforo è:

$$
n_v + \text{init} - n_p \ge 0
$$
# Casi d'uso

| Tipo        | init | Significato                                                                         |     |
| ----------- | ---- | ----------------------------------------------------------------------------------- | --- |
| **Eventi**  | $0$  | Il semaforo conta eventi; il valore non può superare il numero di eventi prodotti.  |     |
| **Risorse** | $>0$ | Il semaforo conta risorse disponibili; il valore indica quante risorse sono libere. |     |

# Implementazione pratica
## Semaforo che conta eventi: init = 0
Quando il semaforo è inizializzato a $0$ viene usato per la sincronizzazione su un evento. Il valore indica quanti eventi si sono verificati e non sono ancora stati gestiti, evitando che il numero di eventi consegnati superi quelli prodotti.
* `V()`: incrementa il semaforo per segnalare che l'evento è avvenuto.
* `P()`: attende l'evento; se il valore è $0$ il processo si blocca finché un altro processo non invoca `V()`.
**Esempio – segnalazione dell'evento "elemento disponibile" (full):**
```c
Semaphore full = new Semaphore(0); // conta gli eventi di produzione

process Producer {
    while (true) {
        Object item = produce();
        write_to_buffer(item);
        full.V(); // segnala l'inserimento di un nuovo dato
    }
}

process Consumer {
    while (true) {
        full.P(); // attende che un dato sia disponibile
        Object item = read_from_buffer();
        consume(item);
    }
}
```

## Semaforo che conta risorse disponibili: init = K > 0
Con un valore iniziale positivo $K$, il semaforo rappresenta il numero corrente di risorse libere.
* `P()` (wait): decrementa il contatore prima di accedere alla risorsa; se il valore è $0$ il processo si blocca in attesa di una risorsa.
* `V()` (signal): incrementa il contatore al rilascio della risorsa.
**Esempio – gestione dei posti liberi in un buffer limitato (empty):**

```c
#define SIZE 5
Semaphore empty = new Semaphore(SIZE); // 5 posti liberi nel buffer

process Producer {
    while (true) {
        Object item = produce();
        empty.P(); // richiede un posto libero
        put_in_buffer(item);
    }
}

process Consumer {
    while (true) {
        get_from_buffer();
        empty.V(); // libera il posto
    }
}
```

# Implementazione dei semafori generali mediante semafori binari
Le librerie di sistema come POSIX o le API dei linguaggi costruiscono i semafori contatori generali, le variabili di condizione e le code di sincronizzazione combinando primitive binarie di basso livello con strutture dati in memoria.
* Si usa un semaforo binario `mutex(1)` per la mutua esclusione sulle variabili interne `value` e `queue`.
* Ogni processo che deve bloccarsi alloca dinamicamente un semaforo binario privato inizializzato a 0: `S = new BinarySemaphore(0)`, lo inserisce in una coda ed esegue `S.P()`. Un altro processo lo risveglierà chiamando `S.V()`. Qui il semaforo binario `S` serve esclusivamente come meccanismo di sospensione/risveglio individuale.
## Come funziona la coda di semafori binari privati?
La coda `queue` contiene i riferimenti ai semafori binari privati creati dinamicamente dai processi che devono sospendersi.
**Flusso in `P()`:**
1. Se `value == 0`, il processo crea un nuovo semaforo binario privato `S = new BinarySemaphore(0)`.
2. Inserisce `S` nella coda condivisa.
3. Rilascia `mutex` tramite `mutex.V()` per consentire l’accesso ad altri processi.
4. Si sospende su `S.P()`.
5. Quando viene risvegliato, libera la memoria con `free(S)`.
**Flusso in `V()`:**
1. Il processo acquisisce `mutex` e controlla la coda.
2. Se la coda non è vuota, estrae il semaforo in testa `s` garantendo l’ordine FIFO.
3. Esegue `s.V()` per risvegliare il processo sospeso su `s.P()`.
## Necessità di una variabile per contare le risorse
Un semaforo binario assume solo i valori $0$ o $1$; pertanto è necessaria una variabile intera per tenere traccia del numero di risorse libere, in modo da avere "memoria" delle `V()` effettuate quando nessuno è in attesa.
`P()`:
* Se `value > 0`, ci sono risorse libere: `P()`decrementa `value--` senza creare semafori privati.
* Se `value == 0`, le risorse sono esaurite: `P()`crea un semaforo privato `s = new BinarySemaphore(0)`, lo inserisce in coda `queue.enqueue(s)` e sospende il processo `mutex.V(); s.P();`.
`V()`:
* Se la coda è vuota, si incrementa `value++`; altrimenti la risorsa viene trasferita direttamente al processo sbloccato tramite `s.V()` senza modificare `value`.
**Codice di riferimento:**
## Codice
```c
class Semaphore {
    private BinarySemaphore mutex(1);
    int value;
    QueueOfBinSem queue = new QueueOfBinSem();

    Semaphore(int v) { value = v; }

    void P() {
        mutex.P();
        if (value > 0) {
            value--;
            mutex.V();
        } else {
            BinarySemaphore S = new BinarySemaphore(0);
            queue.enqueue(S);
            mutex.V();
            S.P();
            free(S);
        }
    }

    void V() {
        mutex.P();
        if (queue.empty()) {
            value++;
        } else {
            BinarySemaphore s = queue.dequeue();
            s.V();
        }
        mutex.V();
    }
}
```
# Casi d'uso dei semafori nelle prove d'esame
## Pattern 1: Barriere e sincronizzazione a gruppi
### 1. wait4 (2023-01-18)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2023-01-18/c2_wait4.c|2023-01-18/c2_wait4.c]]
**Testo:**
> *Facendo uso di semafori scrivere un funzione wait4 che faccia proseguire i processi a blocchi di quattro: il primo processo che chiama la wait4 si deve fermare, così come il secondo e il terzo. Il quarto processo deve far proseguire tutti e quattro i processi. In uguale modo l'ottavo processo che chiama wait4 risveglierà anche il quinto, il sesto e il settimo.*
> *Si chiede:*
> *\* che l'implementazione non faccia uso di code o di altre strutture dati ma solamente di contatori (e ovviamente semafori)*
> *\* che la soluzione faccia uso del passaggio del testimone per garantire che vengano riattivati i processi corretti e non altri.*

**Codice:**
```c
int count = 0;
semaphore mutex = 1, okToGo = 0;

void wait4(void) {
    mutex.P();
    count++;
    if (count < 4) {
        mutex.V();
        okToGo.P();
    }
    
    // Quando arrivo qui, o sono il 4° processo, oppure
    // sono stato svegliato e ho ricevuto il testimone (mutex implicito)
    count--;
    
    if (count > 0)
        okToGo.V(); // Risveglio il prossimo compagno (passo il testimone)
    else
        mutex.V();  // Ultimo a uscire libera il mutex per il prossimo gruppo
}
```

### 2. Sezione Acritica Unificante - SAU (2019-05-18)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2019-05-18/c2_SAU.c|2019-05-18/c2_SAU.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto-2019-05-18 (c.2)]]
**Testo:**
> *Una sezione-acritica-unificante (SAU) è una sequenza di istruzioni che può essere eseguita contemporaneamente da processi, ma i processi possono uscirne solo quando tutti i processi che stanno eseguendo la SAU ne completano l'esecuzione. Ogni processo chiama:*
> `SAU_enter(); ... codice SAU; SAU_exit();`
> *Scrivere le funzioni SAU_enter e SAU_exit mediante l'uso di semafori.*

**Codice:**
```c
semaphore mutex = 1, s = 0;
int es = 0, we = 0; 

void SAU_enter() {
    mutex.P();
    es++;
    mutex.V();
}

void SAU_exit() {
    mutex.P();
    es--;
    if (es > 0) {
        we++;
        mutex.V();
        s.P();
        we--; // Mi sveglio con il testimone
    }
    // Passaggio a cascata (testimone)
    if (we > 0)
        s.V();
    else
        mutex.V();
}
```

### 3. Somma e sblocco con sumgo (2022-09-06)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2022-09-06/c2_sumgo.c|2022-09-06/c2_sumgo.c]]
**Testo:**
> *Usando i semafori implementare un servizio che preveda due funzioni:*
> `void sumstop(int v)`
> `int sumgo(void)`
> *La funzione sumstop deve mettere il processo chiamante in attesa.*
> *La funzione sumgo deve sbloccare tutti i processi messi in attesa con la sumstop e restituire la somma algebrica dei valori passati come parametro alla sumstop dai processi che sono stati sbloccati (zero se la sumgo viene richiamata quando non c'è nessun processo bloccato).*

**Codice:**
```c
semaphore mutex = 1, blocked = 0;
int sum = 0, count = 0;

void sumstop(int v) {
    mutex.P();
    count++;
    sum += v;
    mutex.V();
    blocked.P();
}

int sumgo(void) {
    mutex.P();
    int ret = sum;
    sum = 0;
    while (count > 0) {
        blocked.V();
        count--;
    }
    mutex.V();
    return ret;
}
```

## Pattern 2: Emulazione costrutti e semafori personalizzati
### 4. Semaforo a priorità LIFO - PLP/PLV (2021-06-23)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2021-06-23/c2_PLP.c|2021-06-23/c2_PLP.c]]
**Testo:**
> *Implementare usando semafori ordinari (fair, fifo) un servizio di semafori a priorità lifo che fornisca le seguenti primitive:*
> `void PLP(int prio);`
> `void PLV();`
> *PLP e PLV si devono comportare rispettivamente come P e V. Quando la PLV deve riattivare un processo sceglie fra quelli in attesa quello a priorità massima, nel caso siano presenti più processi a priorità massima sceglie quello in attesa da meno tempo.*

**Codice:**
```c
int value = 0;
semaphore mutex = 1;
Queue<struct {int prio; semaphore s}> q; 

void PLP(int prio) {
    mutex.P();
    if (value == 0) {
        semaphore sem = new semaphore(0);
        q.enqueue({prio, sem});
        mutex.V();
        sem.P(); // Si blocca sul SUO semaforo privato
    } else {
        value--;
        mutex.V();
    }
}

void PLV() {
    mutex.P();
    if (q.isEmpty()) {
        value++;
        mutex.V();
    } else {
        int i_ret = find_max_prio_index(q);
        semaphore sem_to_signal = q.extract(i_ret).s;
        sem_to_signal.V(); 
        mutex.V();
    }
}
```

### Semaforo pesato - wsem (2019-01-15)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto-2019-01-15 (c.1)]]
**Testo:** Un semaforo pesato è una struttura di sincronizzazione con due primitive `P(w)` e `V(w)`, oltre al costruttore di inizializzazione. Il parametro di ciascuna operazione è il suo peso. L'invariante richiede che la somma dei pesi delle operazioni `P` completate sia sempre minore o uguale alla somma dei pesi delle operazioni `V` completate più il valore iniziale. Scrivere il monitor `wsem` che implementi un semaforo pesato *fair*: i processi che si bloccano perché una `P` invaliderebbe l'invariante devono essere riattivati nell'ordine in cui sono stati sospesi, cioè FIFO.
**Codice**:
```c
int val;
typedef struct {
 int w;
 condition c; 
 } req;
Queue q;

procedure entry void P(int w) {
    if (!q.empty() || val < w) {
        req r = { w, new condition() };
        q.enqueue(r);
        r.c.wait();
        q.dequeue();
    }
    val -= w;
    if (!q.empty() && val >= q.head().w) {
        q.head().c.signal();
    }
}

procedure entry void V(int w) {
    val += w;
    if (!q.empty() && val >= q.head().w) {
        q.head().c.signal();
    }
}

wsem(int init) {
    val = init;
}
```
### Semaforo con timeout - semtimeout (2020-01-15)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (c.1)]]
**Testo:** Il monitor `semtimeout`, che implementa l'invariante dei semafori generali, deve fornire tre procedure d'ingresso:
```c
void V(void);
boolean P(unsigned int timeout);
void tick(void);
```
La funzione `tick` viene chiamata ogni millisecondo. Un processo bloccato a causa di `P` attende al massimo il numero di millisecondi indicato dal parametro `timeout`. Se viene riattivato per timeout, `P` restituisce `true`; altrimenti restituisce `false`. Le operazioni `V` devono riattivare i processi in attesa in ordine FIFO. Scrivere `semtimeout`.
**Codice:**
```c
monitor semtimeout {
    int value = 0;

    typedef struct {
        unsigned int timeout;
        boolean expired;
        condition c;
    } waiter_t;

    Queue<waiter_t*> q;

    procedure entry boolean P(unsigned int timeout) {
        // Caso 1: risorsa subito disponibile
        if (value > 0) {
            value--;
            return false;
        }

        // Caso 2: risorsa non disponibile, occorre bloccarsi
        waiter_t w;
        w.timeout = timeout;
        w.expired = false;
        q.enqueue(&w);

        w.c.wait();

        // Al risveglio verifichiamo il flag expired
        return w.expired;
    }

    procedure entry void V(void) {
        if (q.isEmpty()) {
            value++;
        } else {
            // Risveglio in ordine FIFO del primo processo in attesa
            waiter_t *w = q.dequeue();
            w->expired = false;
            w->c.signal();
        }
    }

    procedure entry void tick(void) {
        int n = q.size();
        for (int i = 0; i < n; i++) {
            waiter_t *w = q.get(i);
            if (w->timeout > 0) {
                w->timeout--;
                if (w->timeout == 0) {
                    w->expired = true;
                    q.remove(i);
                    i--;
                    n--;
                    w->c.signal();
                }
            }
        }
    }
}
```
### 5. Semafori Ennari - ensem (2025-02-11)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2025-02-11/c2_potereespress.c|2025-02-11/c2_potereespress.c]]
**Testo:**
> *I semafori ennari possono assumere i valori 0,...,N-1 e hanno la seguente interfaccia:*
> `class ensem:`
> `void __init__(int N, int init); //costruttore`
> `void P(void)`
> `void V(void)`
> *L'invariante dei semafori ennari è `0 <= nV + init <= nP + N - 1` dove nP è il numero di operazioni P completate, nV il numero delle operazioni V completate e init è il valore iniziale del semaforo. Semafori ennari e semafori ordinari hanno lo stesso potere espressivo?*

**Risposta:** Sì, assumendo il modello usuale in cui l'implementazione può usare variabili intere e strutture dati condivise.
Due primitive hanno lo stesso potere espressivo se ciascuna può implementare l'altra. Mostriamo entrambe le implementazioni.
#### Semaforo ennario tramite semafori ordinari
Per un semaforo ennario con parametri `N` e `init`, si mantiene `valore` nell'intervallo $[0, N-1]$. `wp` e `wv` contano i processi sospesi rispettivamente in `P()` e `V()`. Il mutex protegge lo stato condiviso; `okToP` e `okToV` sospendono i processi in attesa.
**Codice:**
```c
int valore = init;
int N_max = N - 1;
int wp = 0, wv = 0;
semaphore mutex = 1, okToP = 0, okToV = 0;

void P() {
    mutex.P();
    if (valore == 0) {
        wp++;
        mutex.V();
        okToP.P();
        wp--;
    }
    valore--;
    if (wv > 0)
        okToV.V();
    else
        mutex.V();
}

void V() {
    mutex.P();
    if (valore == N_max) {
        wv++;
        mutex.V();
        okToV.P();
        wv--;
    }
    valore++;
    if (wp > 0)
        okToP.V();
    else
        mutex.V();
}
```

Il risveglio passa il mutex al processo sbloccato: per questo, dopo `okToP.P()` o `okToV.P()`, il processo non acquisisce nuovamente `mutex`.
#### Semaforo ordinario con semaforo ennario
Un semaforo ordinario può essere implementato usando un semaforo ennario binario, cioè con `N = 2`, come mutex e per sospendere individualmente i processi. Un contatore intero, protetto dal mutex, memorizza il numero di risorse disponibili; una coda conserva i semafori privati dei processi bloccati. Così `V()` non è limitata dalla capacità finita di un singolo semaforo ennario.
**Codice:**
```c
int valore = init;
ensem mutex(2, 1);
Queue<ensem*> coda;

void P() {
    mutex.P();
    if (valore > 0) {
        valore--;
        mutex.V();
    } else {
        ensem* attesa = new ensem(2, 0);
        coda.enqueue(attesa);
        mutex.V();
        attesa->P();
        delete attesa;
    }
}

void V() {
    mutex.P();
    if (coda.empty())
        valore++;
    else {
        ensem* attesa = coda.dequeue();
        attesa->V();
    }
    mutex.V();
}
```

Le due simulazioni mostrano che, nel modello indicato, i semafori ennari e quelli ordinari hanno lo stesso potere espressivo.
### Semaforo ternario (2018-01-22)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto-2018-01-22 (c.2)]]
**Testo:** Facendo uso di semafori ordinari implementare semafori ternari che possano assumere valori -1, 0, +1. L'invariante dei semafori ternari di questo esercizio è:

> `nP - 1 <= nV + init <= nP + 1`

> dove nP è il numero di operazioni P completate, nV il numero delle operazioni V completate e init è il valore iniziale del semaforo.

**Codice:**
```c
int value = init, waitingP = 0, waitingV = 0;
semaphore mutex = 1, okP = 0, okV = 0;

void P() {
    mutex.P();
    if (value == -1) {
        waitingP++;
        mutex.V();
        okP.P();
        waitingP--;
    }
    value--;
    if (waitingV > 0)
        okV.V();
    else
        mutex.V();
}

void V() {
    mutex.P();
    if (value == 1) {
        waitingV++;
        mutex.V();
        okV.P();
        waitingV--;
    }
    value++;
    if (waitingP > 0)
        okP.V();
    else
        mutex.V();
}
```

### Semaforo a limite intero (2018-06-21)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto-2018-06-21 (c.2)]]
**Testo:** Facendo uso di semafori ordinari implementare semafori a limite intero N che possano assumere valori -N, -N+1, ..., 1, 0, 1, ..., N-1, N. L'invariante dei semafori a limite intero di questo esercizio è:

> `nP - N <= nV + init <= nP + N`

> dove nP è il numero di operazioni P completate, nV il numero delle operazioni V completate e init è il valore iniziale del semaforo.

**Codice:**
```c
int value = init, waitingP = 0, waitingV = 0;
semaphore mutex = 1, okP = 0, okV = 0;

void P() {
    mutex.P();
    if (value == -N) {
        waitingP++;
        mutex.V();
        okP.P();
        waitingP--;
    }
    value--;
    if (waitingV > 0)
        okV.V();
    else
        mutex.V();
}

void V() {
    mutex.P();
    if (value == N) {
        waitingV++;
        mutex.V();
        okV.P();
        waitingV--;
    }
    value++;
    if (waitingP > 0)
        okP.V();
    else
        mutex.V();
}
```

Per ottenere il semaforo ternario basta Sapere che si hanno $N$ produttori ed $M$ consumatori anziché un singolo produttore e un singolo consumatore impostare `N = 1`.
### Buffer illimitato LIFO (2018-07-17)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto-2018-07-17 (c.2)]]
**Testo:**
> Facendo uso di semafori, scrivere il codice di un servizio di buffer illimitato LIFO (con molteplici produttori e consumatori)

```text
producer: process[1,...,N]       consumer: process[1,...,M]
    while True:                      while True:
        value = produce()                value = lifobuf.pop()
        lifobuf.push(value)              process(value)
```

**Codice:**
```c
Stack<T> values;
semaphore mutex = 1, items = 0;

void push(T value) {
    mutex.P();
    values.push(value);
    mutex.V();
    items.V();
}

T pop() {
    items.P();
    mutex.P();
    T value = values.pop();
    mutex.V();
    return value;
}
```

#### Perché `items` sostituisce un contatore esplicito
`items`, inizializzato a zero, conta gli elementi disponibili nella pila. Dopo aver inserito un elemento, `push` esegue `items.V()`; prima di rimuoverne uno, `pop` esegue `items.P()`. Quest'ultima operazione attende se non ci sono elementi e, quando può proseguire, consuma atomicamente un permesso. Non serve quindi controllare `count > 0` o `q.isEmpty()` e poi gestire a mano l'attesa. Il `mutex` resta necessario per proteggere le operazioni sulla pila. Poiché `items.P()` avviene prima di acquisire il mutex, un consumatore bloccato non impedisce ai produttori di inserire elementi.
Lo stesso schema si applica al buffer limitato: `full` conta gli elementi presenti e `empty` i posti liberi. Entrambi sono semafori contatori; il mutex protegge la coda.
**Codice:**
```c
#define SIZE 10
Queue<T> q;
semaphore mutex = 1, empty = SIZE, full = 0 // semaforo ennario;

void produce_item(T value) {
    empty.P();
    mutex.P();
    q.enqueue(value);
    mutex.V();
    full.V();
}

T consume_item() {
    full.P();
    mutex.P();
    T value = q.dequeue();
    mutex.V();
    empty.V();
    return value;
}
```

I semafori contatori sono adatti quando si contano permessi o risorse intercambiabili, come elementi, posti liberi o unità di un pool. Non descrivono da soli condizioni più articolate: per esempio, richieste che dipendono da più variabili, gruppi di dimensione precisa o la scelta di un processo secondo una priorità richiedono anche stato condiviso e una politica di risveglio.
## Pattern 3: Traduzione Monitor ↔ Semafori (Passing the Baton)
### 7. Traduzione bohm -> bohs (2019-09-13)
**Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2019-09-13/c2_bohm.c|2019-09-13/c2_bohm.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto-2019-09-13 (c.2)]]
**Testo:** Scopo di questo esercizio & di studiare il comportamento del programma composto dai processi bohm e dal monitor m nella colonna di sinistra e di completare il programma sulla destra in modo che abbia lo stesso comportamento ma usi i semafori al posto del monitor e che sia minimale in termini di numero di istruzioni e di variabili utilizzate.
**Codice:**
```c
process bohm[i, i=0,1] {
    for (;;) {
        m.pre(i);
        print(i);
        m.post(i);
    }
}

monitor m:
    condition ok[2];
    state = 0;

    procedure entry pre(int n) {
        if (state != n)
            ok[n].wait();
    }

    procedure entry post(int n) {
        state = 1 - state;
        ok[state].signal();
        ...
    }
```

Soluzione con i semafori:
**Codice:**
```c
int state = 0;
int waiting[2] = {0, 0};
semaphore mutex = 1;
semaphore sems[2] = {0, 0};

process bohs[i, i = 0, 1] {
    for (;;) {
        pre(i);
        print(i);
        post(i);
    }
}

void pre(int n) {
    mutex.P();
    if (state != n) {
        waiting[n]++;
        mutex.V();
        sems[n].P();
        waiting[n]--;
    }
}

void post(int n) {
    state = 1 - state;
    if (waiting[state] > 0)
        sems[state].V(); // Passa il testimone direttamente al processo in attesa
    else
        mutex.V(); // Rilascia il mutex al sistema se nessuno attende
}
```

Scopo di questo esercizio è di studiare il comportamento del programma composto dai processi bohm e dal monitor m nella colonna di sinistra e di completare il programma sulla destra in modo che abbia lo stesso comportamento ma usi i semafori al posto del monitor e che sia minimale in termini di numero di istruzioni e di variabili utilizzate.

## Pattern 4: correzione codice sbagliato
Questo esercizio d'esame chiede di correggere un semaforo non fair inizializzato a zero usando il passaggio del testimone.

### Il testo dell'esercizio
Si consideri la seguente classe:
```c
class wrongsem {
    int value = 0, count = 0;
    semaphore mutex init 1;
    semaphore s init 0;

    void wV() {
        mutex.P();
        if (count > 0)
            s.V();
        else
            value++;
        mutex.V();
    }

    void wP() {
        mutex.P();
        if (value == 0) {
            count++;
            mutex.V();
            s.P();
            count--;
        } else
            value--;
        mutex.V();
    }
};
```

#### Perché questo codice è errato
In `wP`, il processo rilascia `mutex` prima di sospendersi su `s.P`. In questo modo, al risveglio non eredita la mutua esclusione.
Inoltre, `wV` aumenta `value` anche quando risveglia un processo già in attesa. In un semaforo inizializzato a zero, il comportamento dell'operazione `V` è invece il trasferimento di una unità al processo bloccato: non viene aggiunta una nuova unità disponibile.
Infine, `wP` non decrementa `value` al risveglio e modifica `count` dopo essersi riattivato. `value` e `count` possono così perdere la relazione con lo stato effettivo del semaforo.
### Correzione con il passaggio del testimone
Con il passaggio del testimone, `wV` trasferisce direttamente `mutex` al processo risvegliato. Quando esiste almeno un processo in attesa, `wV` non incrementa `value` e non esegue `mutex.V`.
Il processo risvegliato da `s.P` possiede già il testimone. Può quindi decrementare `count` e rilasciare `mutex.V` prima di uscire da `wP`.
```c
class correctedsem {
    int value = 0, count = 0;
    semaphore mutex init 1;
    semaphore s init 0;

    void wV() {
        mutex.P();
        if (count > 0) {
            s.V();
        } else {
            value++;
            mutex.V();
        }
    }

    void wP() {
        mutex.P();
        if (value == 0) {
            count++;
            mutex.V();
            s.P();
            count--;
        } else {
            value--;
        }
        mutex.V();
    }
};
```

In `wV`, il caso `count > 0` non modifica `value`: la chiamata completa una `wP` già sospesa. Il processo svegliato è l'unico a poter usare il mutex fino al `mutex.V` finale.

### Correzione alternativa senza passaggio del testimone
Invece di trasferire il mutex, si può aggiornare `count` dentro `wV` e rilasciare normalmente il mutex. In questo modo il processo risvegliato non accede a variabili condivise.
```c
class wrongsem {
    int value = 0, count = 0;
    semaphore mutex init 1;
    semaphore s init 0;

    void wV() {
        mutex.P();
        if (count > 0) {
            count--;
            s.V();
        } else
            value++;
        mutex.V();
    }

    void wP() {
        mutex.P();
        if (value == 0) {
            count++;
            mutex.V();
            s.P();
        } else {
            value--;
            mutex.V();
        }
    }
};
```

#### Perché la soluzione alternativa funziona

- `count--` viene eseguito dentro `wV` mentre il processo che segnala possiede `mutex`.
- Il processo risvegliato da `s.P` non accede a `value` o `count`.
- `mutex.V` viene eseguito da `wV` oppure prima della sospensione in `wP`, evitando rilasci doppi.

> [!example]- Altre tracce d'esame e domande collegate in Prove
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2021-07-21/c2_wrongsem.c|2021-07-21/c2_wrongsem.c]]
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto-2017-06-19 (c.2)]]
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_concorrenza.md|domande_concorrenza.md]]
