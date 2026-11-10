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

# Cosa cambia passando dai semafori ai monitor

## Il passaggio del testimone con Signal-Urgent

Nel modello **Signal-Urgent** usato in questi appunti, il trasferimento della mutua esclusione è gestito dal monitor. Quando un processo chiama `signal()` e c'è un processo in attesa, il segnalante si sospende nello *urgent stack* e il processo risvegliato entra subito nel monitor. Non serve quindi rilasciare manualmente un mutex prima della segnalazione, come si fa nelle implementazioni a semafori.

## Stato esplicito e segnali senza memoria

Una variabile di condizione non accumula notifiche. Se `signal()` viene chiamata quando nessun processo è in attesa, il segnale non produce effetti. Per ricordare la disponibilità di risorse o lo stato di una struttura dati, il monitor deve quindi mantenere variabili di stato, per esempio un contatore degli elementi disponibili. La procedura controlla tale stato e chiama `wait()` solo quando la condizione richiesta non è soddisfatta.

## Mutua esclusione e inizializzazione

Il monitor garantisce automaticamente la mutua esclusione all'ingresso delle sue procedure: non occorre acquisire e rilasciare esplicitamente un `mutex` come nelle soluzioni con semafori. Le variabili di stato e le variabili di condizione sono dati interni del monitor. I valori iniziali, compresi quelli dipendenti da parametri come la capacità di un buffer, vengono impostati durante la sua inizializzazione o nel costruttore previsto dal modello.

## Code di attesa e priorità

Una variabile di condizione condivisa risveglia un processo secondo la politica prevista dal modello, spesso in FIFO; non permette da sola di scegliere un'attesa arbitraria. Per applicare priorità o selezionare un processo specifico si può associare una condition a ogni richiesta, oppure conservare le richieste in una struttura dati che includa la relativa condition. Il monitor seleziona la richiesta desiderata e chiama `signal()` sulla condition associata.

## Punti chiave per l'esame
- Il monitor garantisce mutua esclusione e sincronizzazione mediante `wait`/`signal`.
- Le variabili locali sono accessibili solo all'interno del monitor.
- L'*urgent stack* trasferisce immediatamente la mutua esclusione al processo risvegliato.
- `signal` senza processi in attesa è un'operazione senza effetto.
- Le code di attesa sono FIFO per garantire fairness.
---
# Casi d'uso dei monitor nelle prove d'esame

## Pattern 1 – Semaforo personalizzato con monitor

### Semaforo monobinario (2019-02-14)
**Testo:** Definiamo semaforo monobinario un semaforo che può assumere solamente i valori zero e uno. Come un semaforo binario ordinario, un'operazione `monoP`, quando il semaforo ha valore zero, deve bloccare il processo chiamante; altrimenti porta il valore del semaforo da 1 a 0. Quando il valore del semaforo è zero, un'operazione `monoV` sblocca il primo processo bloccato, se ve ne sono, altrimenti porta il valore da 0 a 1. Un'operazione `monoV` su un semaforo monobinario che ha valore 1 non produce alcun effetto. Scrivere il monitor `monobinarysem` che implementi i metodi `monoP` e `monoV`.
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
- L'assenza di un ciclo `while` sulla `c.wait()` e la presenza delle operazioni sui semafori effettuate **all'interno degli else** sono giustificate dal passaggio del testimone.

### Semaforo con scelta (2024-06-25)
**Testo:** Scrivere il monitor `choicesem` che implementa un semaforo con scelta e fornisce le procedure d'ingresso:

```c
void P(void);
void V(int n);
```

Il semaforo con scelta soddisfa l'invariante dei semafori, ma i processi non vengono riattivati in ordine FIFO. Se vi sono processi in attesa, `V(n)` riattiva il primo quando il loro numero è al più `n`; altrimenti riattiva il processo in posizione `n + 1` nella sequenza d'attesa. Per esempio, se sono in attesa i processi A, B e C, `V(0)` attiva A, `V(1)` attiva B e `V(2)` attiva C; per tutti i valori del parametro maggiori di 2 viene riattivato A.
**Spiegazione:** "**Il semaforo con scelta soddisfa l'invariante dei semafori**", ovvero si sta creando un semaforo generale. Si aggira la restrizione FIFO delle condition classiche istanziando una condition separata (o array) per permettere alla `V` di decidere esattamente chi sbloccare mediante `signal()` mirati.
```c
int value = 0;
condition q[];

procedure entry void P(void) {
    if (value == 0) {
        c = new condition();
        q.append(c);
        c.wait();
        // Al risveglio il testimone è stato già ricevuto: non si decrementa value
    } else {
        value--;
    }
}

procedure entry void V(int n) {
    if (q.isEmpty()) {
        value++;
    } else {
        // Passaggio diretto del testimone al processo selezionato
        if (q.count() <= n) {
            q[0].signal();
        } else {
            q[n + 1].signal();
        }
    }
}
```

Nello sviluppo standard di un monitor, quando si desidera servire i processi in semplice ordine FIFO, si utilizza un'unica variabile di condizione condivisa. In quel caso, il sistema operativo o il runtime del monitor gestisce la coda e risveglia automaticamente il primo processo in attesa a ogni `signal()`. In questo esercizio si crea una `condition` per ogni processo esclusivamente per via della richiesta dell'esercizio di **risvegliare un processo in una posizione arbitraria** all'interno della sequenza di attesa.
**Punti critici d'esame:**
- Gestione dinamica delle code di condizione per scavalcare il FIFO imposto dal costrutto base del monitor.

### Semaforo pesato fair (2019-01-15)
**Testo:**
> Un semaforo pesato è una struttura di sincronizzazione con due primitive P(w) e V(w) (oltre al costruttore di inizializzazione). I parametri delle operazioni P e V sono i pesi dell'operazione. L'invariante dei semafori pesati richiede che la somma dei pesi delle operazioni P completate sia sempre inferiore o uguale alla somma dei pesi delle operazioni V completate più il valore di inizializzazione. Scrivere il monitor wsem in grado di implementare un semaforo pesato fair: i processi che si bloccano a causa di una P che invaliderebbe l'invariante devono essere riattivati nell'ordine in cui sono stati sospesi (FIFO).

**Spiegazione:** Ogni `P(w)` inserisce una richiesta in coda. Può procedere solo se è in testa e il valore disponibile è sufficiente; così una richiesta più leggera non scavalca una richiesta precedente più pesante. Dopo un prelievo, si controlla se la richiesta successiva è diventata soddisfacibile.
```c
monitor wsem {
    int risorse;

    typedef struct {
        int w;
        condition c;
    } entry;

    Queue<entry*> q;

    wsem(int init) {
        risorse = init;
    }

    procedure entry void P(int w) {
        // Se ci sono processi in coda o le risorse non bastano, ci si accoda per garantire FIFO
        if (!q.isEmpty() || risorse < w) {
            entry e;
            e.w = w;
            q.enqueue(&e);
            e.c.wait();
            // Al risveglio con Signal-Urgent le risorse sono già state scalate dalla V
        } else {
            risorse -= w;
        }
    }

    procedure entry void V(int w) {
        risorse += w;

        // Risveglia in ordine FIFO i processi il cui fabbisogno è coperto dalle risorse disponibili
        while (!q.isEmpty() && q.peek()->w <= risorse) {
            entry *e = q.dequeue();
            risorse -= e->w;
            e->c.signal(); // Il processo risvegliato trova le sue risorse già scalate
        }
    }
}
```

### Semaforo con timeout (2020-01-15)
**Testo:** Il monitor "semaforo con timeout" `semtimeout` deve fornire tre procedure entry:

```c
void V(void)
boolean P(unsigned int timeout)
void tick(void)
```

> Vale l'invariante dei semafori generali. La funzione tick viene richiamata ad ogni millisecondo. Un processo messo in attesa a causa di una P attende al massimo il numero di millisecondi indicato nel parametro. Se un processo viene riattivato per timeout la P ritorna valore vero, altrimenti falso. Le operazioni V devono riattivare i processi in attesa in ordine FIFO. Scrivere semtimeout.

**Spiegazione:** Ogni `P()` sospesa crea una richiesta con timeout residuo e condition privata. `V()` rimuove la prima richiesta dalla coda; `tick()` decrementa i timeout e rimuove quelle scadute. Il monitor serializza `V()` e `tick()`, quindi una richiesta viene completata da una sola delle due operazioni.

```c
typedef struct {
    unsigned int remaining;
    bool done = false;
    bool timedOut = false;
    condition wake;
} Request;

int value = init;
Queue<Request *> waiters;

bool P(unsigned int timeout) {
    if (value > 0) {
        value--;
        return false;
    }
    if (timeout == 0)
        return true;

    Request req = {timeout};
    waiters.enqueue(&req);
    while (!req.done)
        req.wake.wait();
    return req.timedOut;
}

void V() {
    if (waiters.empty()) {
        value++;
    } else {
        Request *req = waiters.dequeue();
        req->done = true;
        req->wake.signal();
    }
}

void tick() {
    for (int i = 0; i < waiters.size();) {
        Request *req = waiters[i];
        if (--req->remaining == 0) {
            req->done = true;
            req->timedOut = true;
            waiters.remove(i);
            req->wake.signal();
        } else {
            i++;
        }
    }
}
```

## Pattern 2 – Buffer limitato / illimitato

### Buffer ad accoppiamento (2019-07-15)
**Testo:** Scrivere un monitor `pairbuf` che implementi un buffer illimitato ad accoppiamento, con le procedure d'ingresso:

```c
void put(T x);
T get(void);
```

Gli elementi devono essere consegnati in ordine FIFO. Sia `get` sia `put` sono bloccanti. Tutti i processi in attesa vengono sbloccati solo quando il numero degli scrittori che hanno chiamato `put` è uguale a quello dei lettori che hanno chiamato `get`. Per esempio, se un solo scrittore ha chiamato `put`, quando arriva un lettore entrambi vengono sbloccati e il lettore riceve il valore passato dallo scrittore. Se ci sono 10 lettori in attesa, occorrono 10 scrittori perché tutti e 20 i processi proseguano. Chi ha chiamato `get` per primo riceve il dato passato dal primo chiamante di `put`, e così via in ordine FIFO.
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
Una volta raggiunta la parità tra `ng`e `np`, siamo sicuri che nessun processo possa irrompere nella catena di sblocchi perché **finché c'è almeno un processo in attesa urgente dentro una procedure entry, nessun altro può entrare**.  
### Buffer con molteplicità (2019-09-13)
**Testo:** Scrivere un monitor `mbuf` che realizzi un buffer limitato in cui ogni elemento viene inserito con una molteplicità. Il monitor deve fornire le seguenti procedure d'ingresso:

```c
void add(type data, int n);
type get(void);
```

`add` inserisce il dato `data` con molteplicità `n`; `get()` restituisce il primo dato disponibile. Il buffer deve contenere al più `MAXELEM` elementi, contando ogni operazione `add` come un solo elemento indipendentemente dalla molteplicità `n`. I dati devono essere consegnati in ordine FIFO. Un dato inserito con molteplicità `n` deve essere ricevuto da `n` processi: il monitor deve attendere che `n` processi chiamino o abbiano chiamato `get()`; a quel punto restituisce il dato a tutti e rimuove l'elemento dal buffer.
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
	// il fatto che sono uscito dall'if non mi assicura che wg >= q.peek().n ma me lo assicura la condizione di risveglio dentro add()
    type ret = q.peek().data;
    q.peek().n--;

    if (q.peek().n > 0) {
        okToGet.signal();
    } else {
        q.dequeue();
        okToAdd.signal();
    }

    return ret;
}
```
### Multi-buffer (2022-01-17)
**Testo:** Scrivere il monitor `multibuf` che implementi un buffer limitato di `MAX` oggetti di tipo `T` e fornisca le procedure d'ingresso:

```c
void add(int n, T objects[]);
void get(int n, T objects[]);
```

`add` deve inserire nel buffer gli `n` oggetti passati nel parametro `objects`. `get` deve prelevare dal buffer, in modalità FIFO, i primi `n` elementi e copiarli nel vettore `objects`. Entrambe le funzioni devono attendere finché non sono soddisfatte le condizioni necessarie per completarsi: devono esserci `n` posti lib+eri per `add` e `n` elementi nel buffer per `get`. Non sono ammesse esecuzioni parziali: durante l'attesa nessun elemento può essere aggiunto o rimosso dal buffer. La definizione del problema C.1 presenta casi di possibile deadlock? Quali?

**Spiegazione:** Il risveglio non può far superare i limiti. Verifiche cicliche (`while`) o controllo rigoroso dello spazio/dati disponibili prevengono i deadlock.
```c
#define MAX 10

T buf[MAX];
int size = 0;
condition okToGet, okToAdd;

void add(int n, T objects[]) {
    for (int i = 0; i < n; i++) {
        while (size == MAX) {
            okToAdd.wait();
        }
        buf[size] = objects[i];
        size++;
        okToGet.signal();
    }
}

void get(int n, T objects[]) {
    for (int i = 0; i < n; i++) {
        while (size == 0) {
            okToGet.wait();
        }
        objects[i] = buf[0];
        
        // Compattazione dell'array verso sinistra
        for (int j = 0; j < count - 1; j++) {
            buf[j] = buf[j + 1];
        }
        
        size--;
        okToAdd.signal();
    }
}
```
### Magazzino componenti (2019-05-18)
**Testo:** Una fabbrica usa 16 tipi di componenti, per esempio ruote, telaio, scocca, sellino e catena. Per costruire un prodotto occorre prelevare dal magazzino le parti necessarie: per esempio, per un go-kart serve una scocca e quattro ruote; per una bicicletta servono un telaio, un sellino, due ruote e una catena. Scrivere un monitor `storage` per gestire il magazzino, rappresentato da un vettore di 16 interi.

Quando un magazziniere riceve un carico di componenti dal fornitore, chiama `storage.add(components)`, dove `components` è un vettore di 16 elementi che indica quanti componenti di ciascun tipo vengono aggiunti al magazzino. Quando un operaio deve costruire un prodotto, chiama `storage.get(components)`, dove `components` indica quanti componenti di ciascun tipo sono necessari. Se manca qualche componente, l'operaio deve attendere che i magazzinieri ricevano e aggiungano le parti mancanti. Le richieste degli operai devono essere soddisfatte in ordine FIFO. Ci possono essere casi di deadlock o starvation? Perché?
**Spiegazione:** Simile alla `get` di un array di risorse, un `while` loop permette di rimettersi in `wait()` qualora, venendo sbloccati, un altro processo avesse già attinto alle risorse sufficienti.
```c
monitor Storage {
    int mag[16] = {0};

    struct Request {
        int components[16];
        condition c;
    };

    Queue<Request*> q;

    bool canSatisfy(int comp[]) {
        for (int i = 0; i < 16; i++) {
            if (mag[i] < comp[i])
	            return false;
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

### Struttura riempisvuota (2018-05-28)
**Testo:** La struttura di sincronizzazione `riempisvuota` ha le seguenti caratteristiche:

> -) entrano MAX processi, e fino a che non è piena nessun processo può uscire
> -) i processi devono uscire in ordine inverso rispetto all'ordine di arrivo.
>
> Quando un processo vuole usare la struttura `riempisvuota` chiama la seguente funzione:

```c
def riempisvuotasynch():
    riempisvuota.entra(getpid())
    riempisvuota.esci(getpid())
```

> Scrivere il monitor `riempisvuota`.

**Spiegazione:** Il monitor raccoglie un gruppo di `MAX` processi e non restituisce da `entra` finché il gruppo non è completo. Poi una pila impone l'ordine LIFO in uscita. Le condition `turn[pid]` permettono di risvegliare proprio il processo che si trova in cima alla pila.

```c
#define MAX 10
int count = 0;
bool draining = false;
Stack<pid_t> stack;
condition full, room;
Map<pid_t, condition> turn;

void entra(pid_t pid) {
    while (draining || count == MAX)
        room.wait();

    stack.push(pid);
    count++;
    if (count == MAX) {
        draining = true;
        full.signal();
    } else {
        full.wait();
        full.signal();
    }
}

void esci(pid_t pid) {
    while (!draining || stack.top() != pid)
        turn[pid].wait();

    stack.pop();
    count--;
    if (count == 0) {
        draining = false;
        room.signal();
    } else {
        turn[stack.top()].signal();
    }
}
```

### Delirium, spillatura di birra (2018-07-17)
**Testo:**
> A Bruxelles c'è un locale chiamato Delirium Café. Alla vigilia del FOSDEM tutti gli anni gli sviluppatori europei di software libero si ritrovano a bere birra (il locale è nel guinness dei primati con più di duemila tipi di birra). Il prossimo appuntamento è fissato per il 1 febbraio 2019 ore 20. Numerosi sono i tipi di birra alla spina. I baristi (tanti) prendono gli ordini (es. mezza pinta, 1 o 2 pinte) e riempiono i bicchieri. Quando un fusto è vuoto avvertono i magazzinieri che prendono un nuovo fusto che contiene più di cento pinte e lo sostituiscono, a questo punto il barista può completare il riempimento del bicchiere.
>
> La vita di un barista del Delirium è:

```text
while True:
    (type, quantity) = get_order()
    delirium.pour(type, quantity)
```

> La vita di un Magazziniere è:

```text
while True:
    type = delirium.isempty()
    capacity = change_keg(type)
    delirium.loaded(type, capacity)
```

> Attenzione: se il fusto (keg) è quasi vuoto il barista dovrà riempire parzialmente il bicchiere, occorrerà attivare il magazziniere che cambierà il fusto e poi il barista riempirà il bicchiere fino alla quantità richiesta dal cliente. Mentre un barista sta attendendo il cambiamento di un fusto altri baristi potrebbero ricevere ordini per lo stesso tipo di birra: gestire opportunamente questo caso. Scrivere il monitor Delirium.

**Spiegazione:** Ogni tipo di birra ha una scorta e al massimo una richiesta di sostituzione pendente. Se la quantità richiesta supera la scorta disponibile, il barista consuma ciò che resta, richiede il cambio del fusto e aspetta il caricamento prima di completare l'ordine. La coda dei cambi mantiene ordinati i magazzinieri.

```c
typedef int Beer;
int stock[BEER_TYPES];
bool changing[BEER_TYPES] = {false};
int waiting[BEER_TYPES] = {0};
Queue<Beer> changeQueue;
condition kegReady[BEER_TYPES], changeAvailable;

void requestChange(Beer type) {
    if (!changing[type]) {
        changing[type] = true;
        changeQueue.enqueue(type);
        changeAvailable.signal();
    }
}

void pour(Beer type, int quantity) {
    while (quantity > 0) {
        if (stock[type] == 0) {
            requestChange(type);
            waiting[type]++;
            kegReady[type].wait();
            waiting[type]--;
            continue;
        }

        int amount = min(stock[type], quantity);
        stock[type] -= amount;
        quantity -= amount;
        if (stock[type] == 0)
            requestChange(type);
        else if (waiting[type] > 0)
            kegReady[type].signal();
    }
}

Beer isempty() {
    while (changeQueue.empty())
        changeAvailable.wait();
    Beer type = changeQueue.dequeue();
    if (!changeQueue.empty())
        changeAvailable.signal();
    return type;
}

void loaded(Beer type, int capacity) {
    stock[type] = capacity;
    changing[type] = false;
    if (waiting[type] > 0)
        kegReady[type].signal();
}
```

### Smistamento bagagli (2018-09-19)
**Testo:**
> Scrivere il monitor di controllo per lo smistamento delle valigie all'aeroporto di Bologna. Un carrello viaggia su un binario circolare. Il carrello si ferma ad una postazione dove vengono caricate le valigie e quindi in corrispondenza a più postazioni dove vengono scaricate le valigie. Esiste una postazione corrispondente ad ogni aeroporto di destinazione.
>
> Alla postazione di caricamento un addetto scansiona dal codice a barre l'aeroporto di destinazione e il nome del proprietario della valigia.
>
> Il codice dei processi coinvolti nel problema è il seguente:

```text
int airport_codes = [BLQ, CDG, BRX, LGW, FCO, ....]

## l'elemento 0, BLQ (codice di Bologna) corrisponde alla stazione di caricamento
cart: process
    while True:
        for code in airport_codes:
            dispatch.cartat(code)  # il carrello è alla postazione code

loadingstation: process
    while True:
        dstcode, owner = read_barcode()
        dispatch.load(dstcode, owner)  # carica la valigia del viaggiatore owner diretto a dstcode

station, for dstcode in airport_codes[1:]: process
    while True:
        owner = dispatch.unload(dstcode)  # scarica dal carrello la valigia dell'utente owner
        process_luggage(owner, dstcode)
```

> Condizioni da rispettare: il carrello trasporta MAX valigie, alla stazione di caricamento il carrello si ferma fino al riempimento completo del carrello, alle altre stazioni deve sostare fino a quando tutte le valigie per la destinazione sono state scaricate.

**Spiegazione:** Il monitor conserva le valigie caricate e un conteggio per destinazione. Il carrello aspetta che sia pieno a Bologna e che tutte le valigie per la fermata corrente siano state scaricate prima di ripartire.

```c
typedef struct { Airport dest; Owner owner; } Bag;
Queue<Bag> bags;
int byDestination[AIRPORTS] = {0};
Airport stop;
bool atStop = false;
condition loaders, cartFull, unloaders[AIRPORTS], stopEmpty;

void cartat(Airport code) {
    stop = code;
    atStop = true;
    if (code == BLQ) {
        loaders.signal();
        while (bags.size() < MAX)
            cartFull.wait();
    } else {
        unloaders[code].signal();
        while (byDestination[code] > 0)
            stopEmpty.wait();
    }
    atStop = false;
}

void load(Airport dest, Owner owner) {
    while (!atStop || stop != BLQ || bags.size() == MAX)
        loaders.wait();
    bags.enqueue({dest, owner});
    byDestination[dest]++;
    if (bags.size() == MAX)
        cartFull.signal();
    else
        loaders.signal();
}

Owner unload(Airport dest) {
    while (!atStop || stop != dest || byDestination[dest] == 0)
        unloaders[dest].wait();

    Bag bag = bags.extractFirstMatching(dest);
    byDestination[dest]--;
    if (byDestination[dest] == 0)
        stopEmpty.signal();
    else
        unloaders[dest].signal();
    return bag.owner;
}
```

## Pattern 3 – Rendezvous / Scambio sincrono

### Scambio sincrono di messaggi (2023-01-18)
**Testo:** Scrivere il monitor `synmsg` per consentire uno scambio sincrono di messaggi fra due processi. Un processo produttore esegue ripetutamente `produce_new_msg()` e invia il messaggio con `synmsg.send(&msg)`; un processo consumatore riceve con `synmsg.recv(&msg)` e poi chiama `consume_msg(&msg)`.

Le procedure d'ingresso hanno come parametro l'indirizzo del messaggio:

```c
void send(msg_t *msg);
void recv(msg_t *msg);
```

Il monitor deve trasferire il contenuto del messaggio direttamente fra i processi usando `copymsg(msg_t *src, msg_t *dest)`. Non deve contenere buffer di tipo `msg_t`, ma solo variabili di tipo puntatore a `msg_t`.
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
**Testo:** I processi di tipo A chiamano `swapa`, quelli di tipo B chiamano `swapb`. In ordine FIFO, i processi che chiamano `swapa` e quelli che chiamano `swapb` si scambiano reciprocamente il valore degli oggetti passati come parametri: il primo processo che chiama `swapa` copia il valore del proprio parametro `out` nel parametro `in` del primo processo che ha chiamato `swapb`, e viceversa. Lo stesso scambio avviene fra il secondo processo che chiama `swapa` e il secondo che chiama `swapb`, e così via.
**Spiegazione:** È un rendez-vous esteso: entrambi espongono i loro dati di scambio, chi arriva ultimo copia i dati del primo nel proprio output e sblocca l'altro, il quale copierà.
```c
int wa = 0, wb = 0;
obj_t *a_in, *a_out, *b_in, *b_out;
condition okToA, okToB;

void swapa(obj_t *in, obj_t *out) {
    a_in = in;
    a_out = out;

    if (wb == 0) {
        wa++;
        okToA.wait();
        wa--;
    } else {
        okToB.signal();
    }

    *in = *b_out;
}
// swapb è speculare
```

### Media red-black con una sola condition (2025-06-13)
**Testo:** Esistono due tipi di processo: i processi neri chiamano `meanblack` e quelli rossi chiamano `meanred`. Entrambe le funzioni restituiscono la media dei valori passati come parametro da una chiamata di `meanblack` e una di `meanred`. Ogni chiamata deve sincronizzarsi con una chiamata dell'altro colore. Se la prima chiamata è `meanblack`, il processo chiamante attende; quando successivamente un processo rosso chiama `meanred`, entrambi si sbloccano e restituiscono la stessa media dei valori dei rispettivi parametri. Se non arrivano chiamate `meanred`, i processi neri che chiamano `meanblack` attendono in ordine FIFO; vale lo stesso per i processi rossi in attesa di una chiamata `meanblack`. Il monitor `rb` deve usare una sola variabile di condizione e nessuna coda, lista o array, ma solo valori scalari (`int` o `float`).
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

**Testo:** Un buffer sincrono strampalato (`bss`) ha le procedure d'ingresso:

```c
void put(T value);
list of T get(void);
```

`put` aggiunge un elemento e `get` legge tutti gli elementi disponibili. Se più processi chiamano `put` quando nessuno è in attesa di una `get`, rimangono tutti bloccati. Quando un processo chiama successivamente `get`, riceve la lista di tutti gli elementi inseriti con le chiamate a `put` e tutti i processi vengono sbloccati. Se il buffer è vuoto, tutti i processi che chiamano `get` rimangono bloccati. Quando un processo chiama successivamente `put`, tutti i processi in attesa di `get` si sbloccano e ricevono lo stesso valore di ritorno: una lista contenente il solo valore passato come parametro a `put`.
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
**Testo:** Scrivere il monitor `delayvalue` con una sola procedura d'ingresso:

```c
int delay(int value);
```

Il monitor deve sospendere i primi `NDELAY` processi che chiamano `delay`. Le chiamate successive devono mantenere costante il numero di processi sospesi: ciascuna riattiva il primo processo in attesa e poi si sospende al suo posto. La chiamata a `delay` restituisce il valore passato come parametro dal processo che ne ha riattivato l'esecuzione. Per esempio, se `NDELAY` vale 2:

```text
P1: delay(44) -> P1 si sospende
P2: delay(40) -> P2 si sospende
P3: delay(42) -> P1 si riattiva e restituisce 42, P3 si sospende
P4: delay(22) -> P2 si riattiva e restituisce 22, P4 si sospende
```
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
**Testo:** Scrivere il monitor `alrv` (*at least rendez-vous*) con una sola procedura d'ingresso:

```c
void at_least(int n);
```

Quando un processo chiama `at_least(n)`, vuole sincronizzarsi con un insieme di almeno `n` processi, incluso il chiamante. Per esempio, `at_least(1)` non blocca. Se un processo P chiama `at_least(2)`, si blocca; se poi Q chiama `at_least(2)` oppure `at_least(1)`, entrambi si sbloccano. Se P chiama `at_least(2)` e poi Q chiama `at_least(3)`, entrambi si bloccano: la richiesta di P sarebbe soddisfatta, ma Q attende almeno tre processi. Un terzo processo che chiama `at_least(x)` con `x` pari a 1, 2 o 3 li sblocca tutti.

Suggerimento: sia `w[k]` il numero di processi in attesa di essere in almeno `k`, cioè quelli che hanno chiamato `at_least(k)` e non hanno ancora completato la funzione. Sia `s[n] = Σ(k=1..n) w[k]` il numero di processi le cui richieste possono essere soddisfatte. Se esiste un indice massimo `m` tale che `s[m] ≥ m`, possono essere sbloccati tutti i processi in attesa con soglia `n ≤ m`.
**Spiegazione:** L'attesa è indicizzata sul parametro `n`. Si scansiona l'array per vedere se si raggiunge la massa critica; se sì, si scatenano `signal` per tutta la barriera raggiunta.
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

### Partita a rubabandiera (2017-05-29)
**Testo:**
> Un professore di Sistemi Operativi organizza una partita a rubabandiera ai giardini margherita come evento di fine corso. Partecipano alla gara due squadre da MAX studenti ognuna (gli studenti sono numerati da 0 a MAX-1, le squadre si chiamano A e B). Il professore può chiamare 1 studente (rubabandiera classico), 2 studenti (uno sulle spalle dell'altro), 3 studenti (seggiolino) o quattro studenti (aeroplano).
>
> Il processo professore è il seguente:

```text
A=0
B=1
process prof:
    rb.nuovapartita()
    while True:
        punteggio = rb.chiama(listarandom(MAX))  # genera una lista di 1, 2, 3 o 4 elementi
        print(punteggio[A], ":", punteggio[B])
        if max(punteggio) == 10:
            break
```

> I processi studente/studentessa sono rappresentati dal seguente codice

```text
process studente(squadra, numero):
    while True:
        if rb.pronto(squadra, numero):
            break
        rb.allabandiera(squara, numero)
```

> Regole (del modello): il prof inizia la partita con `nuovapartita` ponendo il risultato iniziale sullo 0 a 0. Durante la partita pensa la lista dei numeri ma sblocca gli studenti solo se tutti sono in `pronto`, altrimenti aspetta. Vince un punto la squadra che per prima arriva alla bandiera (tutti i componenti chiamati dal prof sono `allabandiera`). La procedure entry `chiama` restituisce il punteggio attuale. La procedure entry `pronto` restituisce 0 normalmente, un valore diverso da zero indica il termine della partita.

**Spiegazione:** Il monitor conserva i partecipanti del turno, registra quando ciascuno è pronto e attende che siano pronti tutti quelli selezionati. `allabandiera` conta gli arrivi per squadra; il primo gruppo completo assegna il punto. I partecipanti attendono la chiusura del turno prima di tornare a `pronto`.

```c
typedef struct {
    bool ready, released, atFlag;
    condition turn, roundDone;
} Student;

Student students[2][MAX];
int score[2] = {0, 0};
List<StudentRef> selected;
int readyCount = 0, exitedCount = 0, winner = -1;
bool roundFinished = false, gameOver = false;
condition allReady, roundWon, allExited;

void nuovapartita() {
    score[0] = score[1] = 0;
    gameOver = false;
}

bool pronto(int team, int id) {
    Student &s = students[team][id];
    if (gameOver)
        return true;

    if (!s.ready) {
        s.ready = true;
        if (selected.contains({team, id}) && ++readyCount == selected.size())
            allReady.signal();
    }

    while (!gameOver &&
           (!selected.contains({team, id}) || !s.released))
        s.turn.wait();
    return gameOver;
}

Score chiama(List<StudentRef> group) {
    selected = group;
    readyCount = count_if(group, ref -> students[ref.team][ref.id].ready);
    exitedCount = 0;
    winner = -1;
    roundFinished = false;
    for (StudentRef ref : selected)
        students[ref.team][ref.id].atFlag = false;

    while (readyCount < selected.size())
        allReady.wait();

    for (StudentRef ref : selected) {
        students[ref.team][ref.id].released = true;
        students[ref.team][ref.id].turn.signal();
    }

    while (winner == -1)
        roundWon.wait();
    score[winner]++;
    roundFinished = true;
    for (StudentRef ref : selected)
        students[ref.team][ref.id].roundDone.signal();
    while (exitedCount < selected.size())
        allExited.wait();

    if (score[winner] == 10) {
        gameOver = true;
        for (int t = 0; t < 2; t++)
            for (int i = 0; i < MAX; i++)
                students[t][i].turn.signal();
    }
    return score;
}

void allabandiera(int team, int id) {
    students[team][id].atFlag = true;
    if (winner == -1 &&
        all_of(selected, ref ->
            ref.team != team || students[ref.team][ref.id].atFlag)) {
        winner = team;
        roundWon.signal();
    }

    while (!roundFinished)
        students[team][id].roundDone.wait();
    students[team][id].ready = false;
    students[team][id].released = false;
    students[team][id].atFlag = false;
    if (++exitedCount == selected.size())
        allExited.signal();
}
```

### Gara di lancio del giavellotto (2017-06-19)
**Testo:**
> Una gara di lancio del giavellotto prevede che tutti gli atleti in gara facciano tre tiri. Lancia un atleta alla volta seguendo l'ordine numerico.

```text
Atleta: process i=0..NATLETI-1:
    while giav.pronto(i)
        //lancia
        giav.lanciato(i);

Giudice: process
    while (i=giav.lanciofatto()) >= 0:
        m = misuralancio()
        giav.registraechiama(i, m)
        v = giav.classifica()
```

> Il giudice di volta in volta attende in "lanciofatto" fino a quando il giocatore corrente non ha lanciato, misura la distanza del lancio e la registra, solo a quel punto il prossimo giocatore puo' lanciare. Scrivere il monitor giav.

**Spiegazione:** `current` e `round` identificano l'unico lancio autorizzato. L'atleta segnala il lancio e resta sospeso finché il giudice non registra la misura e avanza il turno.

```c
int current = 0;
bool thrown = false, finished = false;
int throws[NATLETI] = {0};
float results[NATLETI][3];
condition athleteTurn[NATLETI], judge;

bool pronto(int i) {
    while (!finished && current != i && throws[i] < 3)
        athleteTurn[i].wait();
    return !finished && throws[i] < 3;
}

void lanciato(int i) {
    int myThrow = throws[i];
    thrown = true;
    judge.signal();
    while (!finished && throws[i] == myThrow)
        athleteTurn[i].wait();
}

int lanciofatto() {
    while (!thrown && !finished)
        judge.wait();
    return finished ? -1 : current;
}

void registraechiama(int i, float distance) {
    results[i][throws[i]] = distance;
    throws[i]++;
    thrown = false;
    if (throws[i] == 3) {
        current++;
    }
    if (current == NATLETI) {
        finished = true;
        judge.signal();
    } else {
        athleteTurn[current].signal();
    }
    athleteTurn[i].signal();
}

Ranking classifica() {
    return sortByBestDistanceDescending(results);
}
```

`classifica()` restituisce la graduatoria calcolata sui risultati registrati.

### Conferenza con oratori chiamati in sequenza (2017-07-17)
**Testo:**
> In una conferenza il coordinatore decide l'ordine degli oratori e li chiama uno ad uno per poter fare il proprio intervento. Se l'oratore arriva in ritardo (non sta attendendo al momento della chiamata) perde il diritto di poter parlare.

```text
Coordinatore: process
    while True:
        chiamato = next();  //next è la funzione che restituisce il nome del prossimo oratore
        print("chiamo ora a parlare ",chiamato);
        if (conf.chiama(chiamato))
            print("ringrazio ", chiamato, " per la relazione");
        else
            print("mi dispiace che ", chiamato, " non sia presente");

Oratore[nome]: for nome in set_of_speakers
    if conf.arrivato(nome):
        //presentazione
        conf.finepresentazione(nome)
```

> Scrivere il monitor conf. La funzione chiama aspetta che il relatore chiamato abbia completato l'intervento, se presente, e restituisce vero altrimenti restituisce falso. La funzione arrivato segnala la presenza e pone il relatore in attesa del proprio turno. Se il relatore è già stato chiamato ed era assente restituisce falso.

**Spiegazione:** Per ogni oratore si distingue lo stato non ancora arrivato, presente, chiamato, assente o intervenuto. La condition personale evita che la chiamata risvegli un oratore diverso.

```c
enum State { NOT_ARRIVED, PRESENT, CALLED, ABSENT, DONE };
struct Speaker {
    State state = NOT_ARRIVED;
    condition turn, finished;
}
Map<Name, Speaker> speakers;

bool arrivato(Name name) {
    Speaker &s = speakers[name];
    if (s.state == ABSENT)
        return false;
    if (s.state == NOT_ARRIVED)
        s.state = PRESENT;
    while (s.state == PRESENT)
        s.turn.wait();
    return s.state == CALLED;
}

bool chiama(Name name) {
    Speaker &s = speakers[name];
    if (s.state != PRESENT) {
        s.state = ABSENT;
        return false;
    }
    s.state = CALLED;
    s.turn.signal();
    while (s.state != DONE)
        s.finished.wait();
    return true;
}

void finepresentazione(Name name) {
    speakers[name].state = DONE;
    speakers[name].finished.signal();
}
```

### Ponte mobile per auto e imbarcazioni (2018-01-22, 2018-02-12)
**Testo del 22 gennaio 2018:**
> L'incrocio fra una strada e un canale è regolato da un ponte mobile come quello illustrato dall'apposito segnale.
>
> Ovviamente le auto possono attraversare il ponte solo se è abbassato e si può alzare il ponte se non ci sono auto che lo stanno attraversando. Il ponte deve essere alzato per far passare le imbarcazioni.
>
> Il canale in corrispondenza del ponte ha una larghezza che consente il passaggio di una imbarcazione alla volta (indipendentemente dalla direzione di provenienza) e le imbarcazioni in attesa di attraversare il ponte non possono superarsi a vicenda (l'ordine di accesso al canale sotto al ponte è FIFO).
>
> Le auto per attraversare il ponte usano il seguente protocollo:

```text
bridge.car_enter(direction)
... attraversa il ponte
bridge.car_exit(direction)
```

> Le imbarcazioni usano il protocollo:

```text
bridge.boat_enter(direction)
... passa sotto al ponte
bridge.boat_exit(direction)
```

> dove direction vale 0 o 1 per riconoscere le due diverse direzioni delle auto o delle imbarcazioni. Occorre scrivere la soluzione in modo da evitare casi di starvation.

**Testo del 12 febbraio 2018:**
> L'incrocio fra una strada e un canale è regolato da un ponte mobile come quello illustrato dall'apposito segnale.
>
> Ovviamente le auto possono attraversare il ponte solo se è abbassato e si può alzare il ponte se non ci sono auto che lo stanno attraversando. Il ponte deve essere alzato per far passare le imbarcazioni.
>
> Il canale in corrispondenza del ponte ha la larghezza che consente il passaggio contemporaneo di due imbarcazioni, una per ogni senso di percorrenza, il ponte ha la portata massima di MAXCAR autoveicoli.
>
> Le auto per attraversare il ponte usano il seguente protocollo:

```text
bridge.car_enter(direction)
... attraversa il ponte
bridge.car_exit(direction)
```

> Le imbarcazioni usano il protocollo:

```text
bridge.boat_enter(direction)
... passa sotto al ponte
bridge.boat_exit(direction)
```

> dove direction vale 0 o 1 per riconoscere le due diverse direzioni delle auto o delle imbarcazioni. Occorre scrivere la soluzione in modo da evitare casi di starvation.

**Spiegazione:** Una coda FIFO contiene richieste con condition private. Quando il ponte è libero, si avvia un gruppo compatibile dalla testa della coda: auto nella stessa direzione fino a `MAXCAR`, oppure imbarcazioni fino a `MAXBOATS` senza duplicare la direzione. Non si aggiungono nuovi richiedenti davanti a una richiesta già accodata, così le fasi non possono essere prolungate indefinitamente. Per la prima traccia si usa `MAXBOATS = 1`, per la seconda `MAXBOATS = 2`.

```c
enum Kind { CAR, BOAT };
typedef struct {
    Kind kind;
    int direction;
    bool granted = false;
    condition ready;
} Request;

Queue<Request *> q;
int maxCars = MAXCAR, maxBoats = MAXBOATS;
int active = 0, carDirection = -1;
Kind mode;
bool boatDirection[2] = {false, false};

bool compatible(Request *r) {
    if (r->kind != mode)
        return false;
    if (mode == CAR)
        return active < maxCars && r->direction == carDirection;
    return active < maxBoats && !boatDirection[r->direction];
}

void admit(Request *r) {
    r->granted = true;
    active++;
    if (mode == BOAT)
        boatDirection[r->direction] = true;
    r->ready.signal();
}

void grantBatch() {
    if (active > 0 || q.empty())
        return;

    Request *first = q.dequeue();
    mode = first->kind;
    carDirection = first->direction;
    boatDirection[0] = boatDirection[1] = false;
    admit(first);

    while (!q.empty() && compatible(q.front()))
        admit(q.dequeue());
}

void enter(Kind kind, int direction) {
    Request req = {kind, direction};
    q.enqueue(&req);
    if (active == 0)
        grantBatch();
    else if (q.size() == 1 && compatible(&req))
        admit(q.dequeue());

    while (!req.granted)
        req.ready.wait();
}

void exit(Kind kind, int direction) {
    active--;
    if (active == 0) {
        carDirection = -1;
        boatDirection[0] = boatDirection[1] = false;
        grantBatch();
    } else if (!q.empty() && compatible(q.front())) {
        admit(q.dequeue());
    }
}

void car_enter(int direction)  { enter(CAR, direction); }
void car_exit(int direction)   { exit(CAR, direction); }
void boat_enter(int direction) { enter(BOAT, direction); }
void boat_exit(int direction)  { exit(BOAT, direction); }
```

### Traghetto con rampa singola (2018-06-21)
**Testo:**
> Per raggiungere un'isola con l'autovettura occorre un traghetto. Il traghetto di questo esercizio ha una sola rampa sulla quale può transitare una automobile alla volta.
>
> Il traghetto può imbarcare al massimo MAX automobili. Il traghetto parte solo quando è completamente carico. Occorre disimbarcare tutte le auto prima di imbarcare quelle che desiderano fare la traversata in senso contrario. Le auto possono essere sbarcate in qualsiasi ordine purché una sola alla volta passi sulla rampa.
>
> Il processo traghetto è il seguente:

```text
traghetto: process:
    while True:
        tmon.al_porto(TERRAFERMA)
        ... naviga
        tmon.al_porto(ISOLA)
        ... naviga
```

> Mentre le auto per usare il traghetto chiamano uno dei due segmenti di codice:

```text
tmon.imbarca(TERRAFERMA)         tmon.imbarca(ISOLA)
/* sulla rampa */                /* sulla rampa */
tmon.imbarcato(TERRAFERMA)       tmon.imbarcato(ISOLA)
/* sulla nave */                 /* sulla nave */
tmon.sbarca(ISOLA)               tmon.sbarca(TERRAFERMA)
/* sulla rampa */                /* sulla rampa */
tmon.sbarcato(ISOLA)             tmon.sbarcato(TERRAFERMA)
```

> Scrivere il monitor tmon.

**Spiegazione:** Il monitor distingue la fase di sbarco da quella d'imbarco. La rampa è protetta da un flag; l'ultima auto che sbarca abilita l'imbarco, mentre l'ultima auto che sale risveglia il traghetto.

```c
enum Port { TERRAFERMA, ISOLA };
enum Phase { UNLOADING, BOARDING };
Port port;
Phase phase;
bool atPort = false, rampFree = true;
int aboard = 0;
condition board[2], disembark[2], ferry;

void al_porto(Port p) {
    port = p;
    atPort = true;
    phase = aboard == 0 ? BOARDING : UNLOADING;
    if (phase == UNLOADING) {
        disembark[p].signal();
        while (aboard > 0)
            ferry.wait();
        phase = BOARDING;
        board[p].signal();
    } else {
        board[p].signal();
    }
    while (aboard < MAX)
        ferry.wait();
    atPort = false;
}

void imbarca(Port p) {
    while (!atPort || port != p || phase != BOARDING ||
           !rampFree || aboard == MAX)
        board[p].wait();
    rampFree = false;
}

void imbarcato(Port p) {
    aboard++;
    rampFree = true;
    if (aboard == MAX)
        ferry.signal();
    else
        board[p].signal();
}

void sbarca(Port p) {
    while (!atPort || port != p || phase != UNLOADING || !rampFree)
        disembark[p].wait();
    rampFree = false;
}

void sbarcato(Port p) {
    aboard--;
    rampFree = true;
    if (aboard == 0) {
        phase = BOARDING;
        ferry.signal();
        board[p].signal();
    } else {
        disembark[p].signal();
    }
}
```

## Pattern 5 – Alternanza e scheduling

### Red-Black alternato (2023-02-15)
**Testo:** Scrivere il monitor `redblack` con le procedure d'ingresso:

```c
#define red 0
#define black 1
double rb(int color, double value);
```

I processi che usano il monitor devono completare le chiamate a `rb` in modo alternato: se l'ultimo processo che ha completato `rb` era rosso, il prossimo deve essere nero, e viceversa. In altre parole, non possono proseguire consecutivamente due processi che hanno chiamato `rb` con lo stesso colore. Il valore restituito deve essere la media dei parametri `value` delle chiamate `rb` dello stesso colore che sono state sbloccate.

Esempio: `rb(red, 2)` non si blocca e restituisce 2. Successivamente `rb(red, 4)` si blocca perché l'ultima chiamata sbloccata era rossa. `rb(black, 5)` non si blocca perché l'ultima chiamata sbloccata era rossa; a questo punto può sbloccarsi anche la chiamata precedente `rb(red, 4)`, che restituisce 3, la media fra 2 e 4.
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
**Testo:** I bit di un numero intero rappresentano le condizioni di un sistema. Per esempio, se lo stato attuale è 6 (`0110`), sono vere le condizioni 2 (`0010`) e 4 (`0100`). Scrivere un monitor `bitcond` con queste procedure d'ingresso:

```c
void set(int bit2set);       // accende nello stato attuale i bit indicati
void unset(int bit2unset);   // spegne nello stato attuale i bit indicati
void statuswait(int bit2wait);
```

`statuswait` attende finché lo stato attuale soddisfa tutte le condizioni indicate da `bit2wait`, cioè finché tutti i bit richiesti sono accesi. Le richieste a `statuswait` devono essere servite in ordine FIFO: anche se le condizioni necessarie sono già presenti, un processo deve attendere se è in coda un processo che ha chiamato `statuswait` prima. Lo stato iniziale è zero, cioè nessuna risorsa è disponibile.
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
**Testo:** Scrivere il monitor di collocamento con le procedure:

```c
void cercolavoro(char *nome, char *skill);
char *assumo(char *skill);
```

`cercolavoro` riceve il nome e la capacità (`skill`) dell'aspirante, che resta bloccato finché non viene assunto. Il datore di lavoro chiama `assumo` indicando la capacità richiesta. Se esiste un aspirante con quella capacità, il datore ne riceve il nome e entrambi escono dal monitor; altrimenti il datore resta in attesa. Quando arriva un lavoratore compatibile, si sbloccano entrambi.

**Spiegazione:** Si mantiene una coda di aspiranti per ogni capacità. Per ciascuna capacità, due contatori registrano gli aspiranti e i datori in attesa. Chi arriva per primo si sospende sulla condition associata alla capacità; chi arriva dopo lo risveglia. Le chiamate di `assumo` prelevano i nomi dalla coda, mantenendo l'ordine degli aspiranti con la stessa capacità.

```c
struct SkillEntry {
    Queue<char *> candidates;
    int waitingWorkers = 0;
    int waitingEmployers = 0;
    condition matched;
}

Map<String, SkillEntry> skills;

procedure entry void cercolavoro(char *nome, char *skill) {
    SkillEntry &entry = skills.getOrCreate(skill);
    entry.candidates.enqueue(nome);

    if (entry.waitingEmployers == 0) {
        entry.waitingWorkers++;
        entry.matched.wait();
        entry.waitingWorkers--;
    } else {
        entry.matched.signal();
    }
}

procedure entry char *assumo(char *skill) {
    SkillEntry &entry = skills.getOrCreate(skill);

    if (entry.waitingWorkers == 0) {
        entry.waitingEmployers++;
        entry.matched.wait();
        entry.waitingEmployers--;
    } else {
        entry.matched.signal();
    }

    return entry.candidates.dequeue();
}
```

## Pattern 6 – Conversione monitor ↔ semafori

### bohm: traduzione da monitor a semafori (2019-09-13)
**Testo:** Si considerino i processi `bohm` e il monitor `m` mostrati qui sotto. Completare il programma equivalente, usando semafori al posto del monitor, in modo che abbia lo stesso comportamento e sia minimale nel numero di istruzioni e variabili utilizzate.

```c
process bohm[i, i = 0, 1] {
    for (;;) {
        m.pre(i);
        print(i);
        m.post(i);
    }
}

monitor m {
    condition ok[2];
    int state = 0;

    procedure entry pre(int n) {
        if (state != n)
            ok[n].wait();
    }

    procedure entry post(int n) {
        state = 1 - state;
        ok[state].signal();
    }
}
```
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
**Testo:** Scrivere un monitor per il passaggio di dati «uno o centomila, ma non nessuno», con le procedure d'ingresso:

```c
put(T dato);
T get(void);
```

Esistono due tipi di processo: gli scrittori chiamano `put` e i lettori chiamano `get`. `put` deve fare in modo che tutti i lettori in attesa, se ce ne sono, ricevano il dato passato come parametro. Se non ci sono lettori in attesa, `put` deve attendere la prima chiamata a `get` e trasferirle il dato. Se ci sono già scrittori in attesa, il nuovo scrittore si mette in coda in ordine FIFO. Se c'è uno scrittore in attesa, `get` deve restituire il dato del primo scrittore in attesa e sbloccarlo; altrimenti deve attendere la successiva chiamata a `put`. Domanda ulteriore: è possibile implementare il monitor con una sola variabile di condizione? Perché?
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
**Testo:** Il monitor `delay` deve fornire tre procedure d'ingresso:

```c
boolean delay(unsigned int timeout);
int count(void);
void tick(void);
```

`tick` viene chiamata a ogni millisecondo. Un processo sospeso da `delay` deve attendere il numero di millisecondi, o tick, indicato dal parametro. `count` deve restituire il numero di processi attualmente in attesa a causa di una chiamata a `delay`. Scrivere `delay`.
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
```