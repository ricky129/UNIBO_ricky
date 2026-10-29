# Monitor

Un **monitor** è un modulo software che racchiude:
- Dati locali (variabili private).
- Una procedura di inizializzazione.
- Una o più *procedure* (metodi) che operano sui dati.

## Caratteristiche principali
- **Mutua esclusione**: solo un processo può essere all'interno del monitor alla volta; gli altri vengono sospesi fino a quando il monitor diventa disponibile.
- **Accesso controllato**: i dati locali sono accessibili esclusivamente dalle procedure del monitor.

## Operazioni di sincronizzazione `wait` e `signal`
### `wait`
- Rilascia la mutua esclusione.
- Il processo che chiama `wait` viene inserito in una coda d’attesa associata alla condizione.
- È sempre bloccante.

### `signal`
- Risveglia il primo processo in attesa nella coda della condizione (politica FIFO).
- Il processo risvegliato ottiene subito la mutua esclusione.

## Stack di urgenza (Urgent Stack)
- Il chiamante di `signal` resta in attesa finché il processo risvegliato non rilascia la mutua esclusione.
- Se non ci sono processi in attesa, la chiamata a `signal` non ha effetto.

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

### Come funziona lo *urgent stack* in `endWrite()`
Il codice dà priorità ai lettori: `okToRead.signal()` risveglia il primo lettore in coda FIFO; quel lettore, a sua volta, può risvegliare il successivo con `okToRead.signal()` alla fine di `endRead()`. Il processo scrittore che ha iniziato la catena resta bloccato finché tutti i lettori non hanno terminato e hanno chiamato `okToRead.signal()` su una coda vuota. Solo allora viene eseguita `okToWrite.signal()` per risvegliare il prossimo scrittore.
