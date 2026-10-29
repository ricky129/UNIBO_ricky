# Problemi classici di sincronizzazione

## Produttore‑consumatore
### Definizione
Un processo **produttore** genera valori (record, caratteri, oggetti, …) e li trasferisce a un processo **consumatore** che li legge e li elabora.

### Proprietà da garantire
- Il produttore non deve sovrascrivere una zona di memoria condivisa prima che il consumatore abbia consumato il valore precedente.
- Il consumatore non deve leggere due volte lo stesso valore; deve attendere che il produttore ne generi uno nuovo.
- Assenza di deadlock.

### Codice (buffer di dimensione 1)
```c
shared Object buffer;
Semaphore empty = new Semaphore(1);   // buffer vuoto
Semaphore full  = new Semaphore(0);   // buffer pieno

process Producer {
    while (true) {
        Object val = produce();
        empty.P();               // attende slot libero
        buffer = val;            // scrive nel buffer
        full.V();                // segnala dati disponibili
    }
}

process Consumer {
    while (true) {
        full.P();                // attende dati
        Object val = buffer;     // legge dal buffer
        empty.V();               // libera lo slot
        consume(val);
    }
}
```

---

## Produttore‑consumatore con buffer limitato
### Definizione
Il produttore e il consumatore scambiano dati tramite un *buffer* di capacità `SIZE` (vettore di elementi).

### Proprietà da garantire
- Il produttore non deve sovrascrivere elementi del buffer finché il consumatore non li ha letti.
- Il consumatore non deve leggere due volte lo stesso elemento.
- Assenza di deadlock e di *starvation* (nessun processo resta indefinitamente bloccato).

### Codice (buffer circolare)
```c
Queue q(maxsize = SIZE);
Semaphore empty = new Semaphore(SIZE); // slot liberi
Semaphore full  = new Semaphore(0);    // elementi disponibili
Semaphore mutex = new Semaphore(1);    // mutua esclusione su q

process Producer {
    while (true) {
        Object val = produce();
        empty.P();                // attende spazio libero
        mutex.P();                // zona critica
        q.enqueue(val);
        mutex.V();
        full.V();                 // segna elemento disponibile
    }
}

process Consumer {
    while (true) {
        full.P();                // attende elemento
        mutex.P();
        Object val = q.dequeue();
        mutex.V();
        empty.V();                // libera spazio
        consume(val);
    }
}
```

---

## Filosofi a cena (Dining Philosophers)
### Descrizione
Cinque filosofi si alternano tra *pensare* e *mangiare*. Per mangiare ogni filosofo ha bisogno di due bacchette (sinistra e destra) poste su un tavolo rotondo.

### Notazione
- `up_i` – numero di volte che il filosofo `i` prende la bacchetta sinistra.
- `down_i` – numero di volte che la rilascia.

### Invariante
```math
down_i \le up_i \le down_i + 1
```
Il valore `chopstick[i] = 1 - (up_i - down_i)` può essere visto come un semaforo binario (0 = presa, 1 = libera).

### Codice (soluzione con un filosofo mancino)
```c
Semaphore chopsticks[5] = {1,1,1,1,1}; // 1 = libera
process Philosopher(int i) {
    while (true) {
        think();
        // filosofo mancino prende prima la bacchetta destra
        int left  = i;
        int right = (i+1) % 5;
        chopsticks[right].P();   // prima la destra
        chopsticks[left].P();    // poi la sinistra
        eat();
        chopsticks[left].V();    // rilascia sinistra
        chopsticks[right].V();   // rilascia destra
    }
}
```

---

## Lettori‑scrittori
### Descrizione
Un database è condiviso da due tipologie di processi:
- **Scrittori** accedono in mutua esclusione per aggiornare il contenuto.
- **Lettori** possono accedere contemporaneamente purché nessuno scriva.

### Invariante
Sia `nr` il numero di lettori attivi, `nw` il numero di scrittori attivi (0 o 1).
```math
(nr > 0 \land nw = 0) \;\lor\; (nr = 0 \land nw \le 1)
```

### Implementazione in C (soluzione con mutex e code di attesa)
```c
Semaphore mutex = new Semaphore(1);      // protegge nr, nw, code
Semaphore semr  = new Semaphore(0);      // coda lettori
Semaphore semw  = new Semaphore(0);      // coda scrittori
int nr = 0;      // lettori attivi
int nw = 0;      // scrittori attivi
int waitingr = 0, waitingw = 0; // in coda

process Reader {
    while (true) {
        mutex.P();
        if (nw > 0 || waitingw > 0) {
            waitingr++; mutex.V();
            semr.P(); waitingr--;
        }
        nr++;                     // entra in lettura
        if (waitingr > 0) semr.V(); else mutex.V();
        // ----- sezione critica di lettura -----
        read_database();
        // -------------------------------------
        mutex.P();
        nr--;
        if (nr == 0 && waitingw > 0) semw.V();
        else mutex.V();
    }
}

process Writer {
    while (true) {
        mutex.P();
        if (nr > 0 || nw > 0) {
            waitingw++; mutex.V();
            semw.P(); waitingw--;
        }
        nw++;                     // entra in scrittura
        mutex.V();
        // ----- sezione critica di scrittura -----
        write_database();
        // ---------------------------------------
        mutex.P();
        nw--;
        if (waitingr > 0) semr.V();
        else if (waitingw > 0) semw.V();
        else mutex.V();
    }
}
```

> **Nota**: `mutex` protegge le variabili di stato e le code, mentre `semr`/`semw` gestiscono le attese dei lettori e scrittori.
