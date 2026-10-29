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

---

## Riferimenti teorici e considerazioni d'esame

### Livello di astrazione e confronto con altri meccanismi
- Il monitor si colloca a un **livello di astrazione più alto** rispetto al semaforo: l'accesso in mutua esclusione alla sezione critica viene gestito autonomamente dal costrutto linguistico/struttura anziché essere demandato all'esplicita sequenza di lock/unlock del programmatore.
- **Potere espressivo**: meccanismi a basso livello basati su busy waiting (come gli algoritmi di Dekker, Peterson, Test&Set / spinlock) **non** hanno lo stesso potere espressivo di semafori e monitor, poiché sprecano cicli di CPU in attesa attiva e non implementano code bloccanti native.
- Rispetto al **Message Passing** (modello a memoria privata con primitive `send` e `recv`, dove la comunicazione richiede copia dati ed è potenzialmente meno efficiente), il monitor opera a memoria condivisa con overhead ridotto.

### Differenza semantica: `wait()` / `signal()` vs primitive semaforiche `P()` / `V()`
| Costrutto | Primitiva di attesa | Primitiva di rilascio / notifica | Memoria di stato |
| :--- | :--- | :--- | :--- |
| **Semaforo** | `P()` (decrementa o blocca se $\le 0$) | `V()` (incrementa o sblocca) | **Ha memoria**: una `V()` incrementa il contatore anche se nessun processo è in attesa. |
| **Monitor (condition variable)** | `wait()` (rilascia il monitor e sospende in coda) | `signal()` (risveglia subito il primo processo FIFO) | **Non ha memoria**: una `signal()` senza processi sospesi va persa senza alcun effetto. |

### Disciplina di segnalazione: Signal and Urgent
Nelle prove d'esame e negli esercizi di concorrenza si adotta la semantica classica **Signal and Urgent**:
1. Il processo segnalatore che esegue `c.signal()` cede immediatamente l'accesso esclusivo al monitor al processo risvegliato.
2. Il processo segnalatore viene sospeso in una struttura LIFO dedicata denominata **urgent stack** (stack di urgenza), avente priorità rispetto alla coda d'ingresso principale del monitor.
3. Il segnalatore riprende l'esecuzione solo quando il processo risvegliato esce dal monitor o si sospende a sua volta su una `wait()`.
4. Questa semantica realizza in modo implicito e rigoroso il pattern del **passaggio del testimone** (*baton passing*), evitando condizioni di corsa al risveglio.
