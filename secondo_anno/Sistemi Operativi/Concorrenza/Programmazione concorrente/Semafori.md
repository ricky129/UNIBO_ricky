# Descrizione informale

Un **semaforo** è una variabile intera non negativa che gestisce l’accesso a risorse condivise. Le due operazioni fondamentali sono:

*   **P (wait)**: attende che il valore del semaforo sia positivo e lo decrementa.
*   **V (signal)**: incrementa il valore del semaforo.

Entrambe le operazioni sono atomiche, garantendo l'assenza di interferenze tra processi concorrenti.

# Invariante del semaforo

Siano:
*   $n_p$ il numero di operazioni `P` completate,
*   $n_v$ il numero di operazioni `V` completate,
*   $\text{init}$ il valore iniziale del semaforo.

Allora vale l'invariante:
$$n_p \le n_v + \text{init}$$

Il valore corrente del semaforo è:
$$\text{valore} = n_v + \text{init} - n_p \ge 0$$

# Casi d'uso

| Tipo | init | Significato |
| :--- | :--- | :--- |
| **Eventi** | $0$ | Il semaforo conta eventi; il valore non può superare il numero di eventi prodotti. |
| **Risorse** | $>0$ | Il semaforo conta risorse disponibili; il valore indica quante risorse sono libere. |

# Implementazione pratica

## Semaforo che conta eventi (init = 0)

Quando il semaforo è inizializzato a $0$ viene usato per la sincronizzazione su un evento. Il valore indica quanti eventi si sono verificati e non sono ancora stati gestiti, evitando che il numero di eventi consegnati superi quelli prodotti.

*   `V()`: incrementa il semaforo per segnalare che l'evento è avvenuto.
*   `P()`: attende l'evento; se il valore è $0$ il processo si blocca finché un altro processo non invoca `V()`.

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

## Semaforo che conta risorse disponibili (init = K > 0)

Con un valore iniziale positivo $K$, il semaforo rappresenta il numero corrente di risorse libere.

*   `P()` (wait): decrementa il contatore prima di accedere alla risorsa; se il valore è $0$ il processo si blocca in attesa di una risorsa.
*   `V()` (signal): incrementa il contatore al rilascio della risorsa.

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

Le librerie di sistema come POSIX o le API dei linguaggi costruiscono i semafori contatori generali, le variabili di condizione e le code di sincronizzazione combinando primitive binarie di basso livello con strutture dati in memoria (come `int value` e code FIFO).

*   Si usa un semaforo binario `mutex(1)` per la mutua esclusione sulle variabili interne `value` e `queue`.
*   Ogni processo che deve bloccarsi alloca dinamicamente un semaforo binario privato inizializzato a 0: `S = new BinarySemaphore(0)`, lo inserisce in una coda ed esegue `S.P()`. Un altro processo lo risveglierà chiamando `S.V()`. Qui il semaforo binario `S` serve esclusivamente come meccanismo di sospensione/risveglio individuale.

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

*   Se `value > 0`, ci sono risorse libere; `P()` decrementa `value--` senza creare semafori privati.
*   Se `value == 0`, le risorse sono esaurite; `P()` crea un semaforo privato, lo inserisce in coda e sospende il processo.
*   In `V()`, se la coda è vuota, si incrementa `value++`; altrimenti la risorsa viene trasferita direttamente al processo sbloccato tramite `s.V()`, senza modificare `value`.

**Codice di riferimento:**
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

## Passaggio del testimone (Passing the Baton)

Nelle sincronizzazioni avanzate a semafori, un insieme di semafori binari più il mutex rispetta la proprietà:
$$\sum \text{sem}_i + \text{mutex} \le 1$$

Quando un processo modifica lo stato e risveglia un processo in attesa su `sem[i]`, esegue `sem[i].V()` **senza rilasciare prima il mutex**; il diritto di mutua esclusione viene trasferito direttamente al processo risvegliato (passaggio del testimone). Se nessuna condizione è soddisfatta, si esegue `mutex.V()`.

---

# Casi d'uso dei semafori nelle prove d'esame

## Pattern 1 – Barriere e sincronizzazione a gruppi

### wait4 (2023-01-18)

**Testo:** Usando semafori, scrivere una funzione `wait4` che faccia proseguire i processi a gruppi di quattro. Il primo, il secondo e il terzo processo che chiamano `wait4` devono fermarsi; il quarto deve far proseguire tutti e quattro. Analogamente, l'ottavo processo deve risvegliare anche il quinto, il sesto e il settimo.

L'implementazione non deve usare code o altre strutture dati, ma solo contatori e semafori. Deve inoltre usare il *passaggio del testimone* per garantire che vengano riattivati i processi corretti e non altri.
**Spiegazione:** Usiamo una variabile contatore protetta da un `mutex`. I primi 3 incrementano e si bloccano su un semaforo di attesa `okToGo`. Il quarto non si blocca, ma innesca una reazione a catena (cascata) sfruttando il passaggio del testimone.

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

### Sezione Acritica Unificante - SAU (2019-05-18)

**Testo:** Una sezione-acritica-unificante (SAU) è una sequenza di istruzioni che può essere eseguita contemporaneamente da più processi, ma i processi possono uscirne solo quando tutti quelli che stanno eseguendo la SAU ne hanno completato l'esecuzione. Ogni processo esegue:

```c
SAU_enter();
/* codice della SAU */
SAU_exit();
```

Scrivere le funzioni `SAU_enter` e `SAU_exit` usando semafori.
**Spiegazione:** Servono due contatori: `es` per chi è dentro e `we` per chi è bloccato all'uscita. L'ultimo processo che termina l'esecuzione (cioè porta `es` a $0$) è responsabile di sbloccare la barriera all'uscita per tutti.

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
    // abbiamo la certezza che dal blocco precedente al prossimo non sia cambiato `es` perché ho ancora il mutex
    // Passaggio del testimone
    if (we > 0)
        s.V();
    else
        mutex.V();
}
```

### Somma e sblocco con sumgo (2022-09-06)

**Testo:** Usando i semafori, implementare un servizio che preveda le funzioni:

```c
void sumstop(int v);
int sumgo(void);
```

`sumstop` deve mettere in attesa il processo chiamante. `sumgo` deve sbloccare tutti i processi messi in attesa con `sumstop` e restituire la somma algebrica dei valori passati come parametro dai processi sbloccati. Se `sumgo` viene chiamata quando non ci sono processi bloccati, deve restituire zero.
**Spiegazione:** `sumstop` incrementa in mutua esclusione la somma e si blocca su un semaforo contatore. `sumgo` cattura la somma, la resetta, e poi esegue tante `V()` quanti sono i processi bloccati (noti tramite il contatore `count`).
s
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

## Pattern 2 – Traduzione e costrutti potenziati

### Errata implementazione (wrongsem) (2021-07-21)

**Testo:** La seguente dovrebbe essere un'implementazione di un semaforo *unfair* inizializzato a zero, ma è errata. Mostrare un caso in cui il valore del semaforo (`value`) non venga mantenuto correttamente. Correggere il codice usando il passaggio del testimone (*passing the baton*).
**Spiegazione:** Se non si usa il passaggio del testimone, un processo sbloccato compete col mutex rischiando che un terzo processo "rubi" la risorsa nel frattempo. Nel passaggio del testimone il processo sbloccato eredita direttamente la mutua esclusione.

```c
class wrongsem {
    int value = 0, count = 0;
    semaphore mutex = 1, s = 0;

    void wV() {
        mutex.P();
        if (count > 0)
            s.V(); // Sblocco diretto: il ricevente ha GIA' il mutex
        else {
            value++; // Nessuno aspetta, incremento e rilascio
            mutex.V();
        }
    }

    void wP() {
        mutex.P();
        if (value == 0) {
            count++;
            mutex.V(); // Rilascio temporaneo per bloccarmi
            s.P();
            // Risvegliato: NON faccio mutex.P(), ho già il testimone!
            count--; 
        } else {
            value--;
        }
        mutex.V();
    }
}
```

### Semaforo con priorità - PLP/PLV (2021-06-23)

**Testo:** Usando semafori ordinari (*fair*, FIFO), implementare un servizio di semafori a priorità LIFO che fornisca le primitive:

```c
void PLP(int prio);
void PLV();
```

`PLP` e `PLV` devono comportarsi rispettivamente come `P` e `V`. Quando `PLV` deve riattivare un processo, sceglie fra quelli in attesa quello con priorità massima. Se più processi in attesa hanno la priorità massima, sceglie quello in attesa da meno tempo.
**Spiegazione:** È la classica implementazione di "code custom" viste all'inizio. Per garantire di sbloccare il processo corretto, a ogni `PLP` il processo alloca un semaforo privato che incapsula nella struttura dati di attesa assieme alla sua priorità.

```c
int value = 0;
semaphore mutex = 1;
// Coda immaginaria che supporta ricerca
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
        // Trova l'indice del processo con la priorità massima
        int i_ret = find_max_prio_index(q);
        semaphore sem_to_signal = q.extract(i_ret).s;
        
        // Passa il testimone implicitamente o esplicitamente
        sem_to_signal.V(); 
        // NOTA: il processo svegliato si presume prosegua senza richiedere 
        // la risorsa 'value', che gli è stata "passata". 
        // Il mutex viene rilasciato da chi esegue la V
        mutex.V(); // A meno che non si applichi un passing the baton rigoroso.
    }
}
```

**Punti critici d'esame:**
* Quando si costruiscono primitive complesse con i semafori, è vitale decidere se il processo sbloccato riceverà la risorsa "in regalo" (senza decrementare lui stesso i contatori) o se dovrà ri-competere. Il passaggio di `value` in questo esercizio è implicito nella `V` privata.