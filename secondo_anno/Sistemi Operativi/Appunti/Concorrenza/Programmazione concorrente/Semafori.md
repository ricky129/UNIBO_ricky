
# Descrizione informale
Un semaforo è una variabile intera non negativa che gestisce l’accesso a risorse condivise. Le due operazioni fondamentali sono:
- **P (wait)**: attende che il valore del semaforo sia positivo e lo decrementa.
- **V (signal)**: incrementa il valore del semaforo.

Entrambe le operazioni sono **atomiche**, garantendo l'assenza di interferenze tra processi concorrenti.

# Invariante del semaforo
Siano:
- `n_p` il numero di operazioni **P** completate,
- `n_v` il numero di operazioni **V** completate,
- `init` il valore iniziale del semaforo.
Allora vale l'invariante:

$$
 n_p \le n_v + \text{init}
$$

Il valore corrente del semaforo è:

$$
 \text{valore} = n_v + \text{init} - n_p \ge 0
$$

# Casi d'uso
| Tipo | `init` | Significato |
|------|--------|------------|
| **Eventi** | `0` | Il semaforo conta eventi; il valore non può superare il numero di eventi prodotti. |
| **Risorse** | `>0` | Il semaforo conta risorse disponibili; il valore indica quante risorse sono libere. |

# Implementazione pratica
# Semaforo che conta **eventi** (`init = 0`)
Quando il semaforo è inizializzato a `0` viene usato per la sincronizzazione su un evento. Il valore indica quanti eventi si sono verificati e non sono ancora stati gestiti, evitando che il numero di eventi consegnati superi quelli prodotti.

- **V()**: incrementa il semaforo per segnalare che l'evento è avvenuto.
- **P()**: attende l'evento; se il valore è `0` il processo si blocca finché un altro processo non invoca `V()`.

**Esempio** – segnalazione dell'evento "elemento disponibile" (`full`):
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
---
# Semaforo che conta **risorse disponibili** (`init = K > 0`)
Con un valore iniziale positivo `K`, il semaforo rappresenta il numero corrente di risorse libere.

- **P()** (wait): decrementa il contatore prima di accedere alla risorsa; se il valore è `0` il processo si blocca in attesa di una risorsa.
- **V()** (signal): incrementa il contatore al rilascio della risorsa.

**Esempio** – gestione dei posti liberi in un buffer limitato (`empty`):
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

---

# Implementazione dei semafori generali mediante semafori binari
Le librerie di sistema come POSIX o le API dei linguaggi costruiscono i semafori contatori generali, le variabili di condizione e le code di sincronizzazione proprio combinando queste primitive binarie di basso livello con strutture dati in memoria come `int value`, code FIFO.
- Si usa un semaforo binario `mutex(1)` per la mutua esclusione sulle variabili interne `value`, `queue`.
- Ogni processo che deve bloccarsi alloca dinamica un **semaforo binario privato** inizializzato a 0 (`S = new BinarySemaphore(0)`), lo inserisce in una coda ed esegue `S.P()`. Un altro processo lo risveglierà chiamando `S.V()`. Qui il semaforo binario `S` serve esclusivamente come meccanismo di sospensione/risveglio individuale
## Come funziona la coda di semafori binari privati?
La coda `queue` di tipo `QueueOfBinSem` contiene i riferimenti ai semafori binari privati creati dinamicamente dai processi che devono sospendersi.

**Flusso in `P()`:**
1. Se `value == 0`, il processo crea un nuovo semaforo binario privato `S = new BinarySemaphore(0)`.
2. Inserisce `S` nella coda condivisa con `queue.enqueue(S)`.
3. Rilascia `mutex` tramite `mutex.V()` per consentire l’accesso ad altri processi.
4. Si sospende su `S.P()`.
5. Quando viene risvegliato, libera la memoria con `free(S)`.

**Flusso in `V()`:**
1. Il processo acquisisce `mutex` e controlla la coda.
2. Se la coda non è vuota, estrae il semaforo in testa con `BinarySemaphore s = queue.dequeue()` garantendo l’ordine FIFO.
3. Esegue `s.V()` per risvegliare il processo sospeso su `s.P()`.

## Necessità di una variabile per contare le risorse
Un semaforo binario assume solo i valori `0` o `1`; pertanto è necessaria una variabile intera `int value` per tenere traccia del numero di risorse libere.

La classe `Semaphore` contiene:
- `BinarySemaphore mutex(1)`: garantisce mutua esclusione nell'accesso alle variabili interne.
- `int value`: conta le risorse disponibili.
- `QueueOfBinSem queue`: coda dei semafori binari dei processi bloccati.

**Ruolo combinato di `value` e dei semafori binari:**
- Se `value > 0`, ci sono risorse libere; `P()` decrementa `value--` senza creare semafori privati.
- Se `value == 0`, le risorse sono esaurite; `P()` crea un semaforo privato, lo inserisce in `queue` e sospende il processo.
- In `V()`, se la coda è vuota, si incrementa `value++`; altrimenti la risorsa prodotta viene trasferita direttamente al processo sbloccato tramite `s.V()`, senza modificare `value`.

## Codice di riferimento
```cpp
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

Nelle sincronizzazioni avanzate a semafori (ad esempio nel metodo di Andrews per guardie ed espressioni `<await(B) → S>`), un insieme di semafori binari più il `mutex` rispetta la proprietà:

$$\sum \text{sem}_i + \text{mutex} \le 1$$

Quando un processo modifica lo stato e risveglia un processo in attesa su `sem[i]`, esegue `sem[i].V()` **senza** rilasciare prima il `mutex`; il diritto di mutua esclusione viene trasferito direttamente (*passaggio del testimone*). Se nessuna condizione è soddisfatta, si esegue `mutex.V()`.