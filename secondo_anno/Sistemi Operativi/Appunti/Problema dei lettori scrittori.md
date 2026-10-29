[[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 13, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: January 7, 2026 11:40 AM

# Problema dei lettori e scrittori

## Spiegazione del problema

Ho una struttura dati (qualunque) condivisa. Per avere parallelismo devo avere un sistema di controllo che permette a più lettori o a un solo scrittore di accedere contemporaneamente, nel nostro caso attraverso un’invariante:

$$
 (nr \ge 0 \land nw = 0) \lor (nr = 0 \land nw = 1)
$$

Se il numero di lettori $nr$ non diventa mai zero, continuano a lavorare sulla struttura dati e gli scrittori $nw$ non potranno mai accedere.

## definizioni utili - Andrews

- `B` condizione booleana;
- `S` statement, istruzione o blocco di;
- `<S>` esegue `S` in modo atomico;
- `<await(B)→S>` attende fino a che la condizione `B` è verificata e quindi esegue `S`.

## Soluzione

```c
process Reader {
	<await(nw == 0) -> nr++>
	read the database
	<nr-->
}

process Writer {
	<await(nr == 0 && nw == 0) -> nw++>
	write the database
	<nw-->
}
```

Con il codice attuale, quando è vera sia la condizione del read che del write, si potrebbe creare starvation.

## Codice

![image.png](UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/Problema%20dei%20lettori%20scrittori/image.png)

## Spiegazione del codice

Il sistema utilizza:

- Un [[UNIBO_ricky/secondo_anno/Sistemi Operativi/concorrenza/Appunti/Semafori|semaforo]] di mutua esclusione `mutex` (inizializzato a 1, non mostrato ma implicito);
- Un array di semafori `sem` (inizializzati a 0), uno per ogni condizione Bj, usati per bloccare i processi in attesa;
- Un array di contatori `waiting` (inizializzati a 0), per sapere quanti processi sono in attesa su ciascuna condizione.

### 1. Procedura standard `<S>`

Questa è una procedura generica del [[Monitors|monitor]] che non ha bisogno di attendere una condizione.

- `mutex.P();`: È la "porta d'ingresso" del monitor. Il processo tenta di acquisire il lock. Se un altro processo è già dentro, questo si blocca qui in attesa.
- `S;`: È il corpo della procedura, la sezione critica vera e propria dove il processo opera sui dati condivisi protetti dal monitor.
- `SIGNAL();`: Questa è la "porta d'uscita". Prima di uscire, il processo esegue la logica di `SIGNAL()` per (eventualmente) risvegliare un altro processo che era in attesa.

### 2. Procedura condizionale **`<await(B_i) -> S_i>`**

Questa è la parte più complessa. È una procedura che può essere eseguita solo se la condizione Bi è vera. Se non lo è, il processo deve attendere.

- `mutex.P();`: Come prima, il processo entra nel monitor acquisendo il lock.
- `if (!B_i)`: Controlla la condizione `Bi`. Se è **falsa** (cioè `!B_i` è vero), il processo non può continuare e deve mettersi in attesa.
    - `waiting[i]++;`: Incrementa il contatore per segnalare che c'è un processo in più in attesa della condizione i.
    - `mutex.V();`: Il processo rilascia il lock del monitor *prima* di bloccarsi. Se non lo facesse, nessun altro processo potrebbe entrare nel monitor per modificare lo stato e rendere Bi vera.
    - `sem[i].P();`: Il processo si blocca sul suo semaforo "privato" `sem[i]` (che era a 0). Rimarrà addormentato qui finché un altro processo non eseguirà `SIGNAL()` e farà una `V()` su `sem[i]`.
    - `waiting[i]--;`: Quando il processo viene risvegliato (perché `sem[i].P()` si sblocca), è di nuovo "attivo". Decrementa il contatore perché non è più in attesa. **Importante:** nello stile di monitor di Hoare (che questo codice implementa), il processo che risveglia *passa* il lock `mutex` direttamente al processo risvegliato. Quindi, da questo punto in poi, il processo risvegliato possiede il lock `mutex`.
- `S_i;`: Se la condizione Bi era vera fin dall'inizio, o se il processo si è appena risvegliato (e quindi la condizione *dovrebbe* essere vera), esegue il suo codice critico Si.
- `SIGNAL();`: Come per `<S>`, all'uscita esegue `SIGNAL()` per passare il controllo o rilasciare il monitor.

### 3. La procedura `SIGNAL()`

Questa funzione gestisce l'uscita dal monitor e il risveglio di altri processi.

- **Nota: la SIGNAL è non deterministica**: Se più condizioni (B0, B1, ecc.) sono vere e hanno processi in attesa, la `SIGNAL` ne sceglierà una da risvegliare (il simbolo `[]` è spesso usato per indicare una scelta non deterministica tra più "guardie" vere).
- `if (B_0 && waiting[0] > 0)`: Controlla se la condizione B0 è vera e se c'è almeno un processo in attesa per essa.
    - `sem[0].V();`: Se sì, risveglia *un* processo che era bloccato su `sem[0]`. Notare che **non** esegue `mutex.V()`. Il lock `mutex` viene implicitamente trasferito dal processo che esegue `SIGNAL` al processo che viene risvegliato.
- `[] (B_1 && waiting[1] > 0)`: Altrimenti, se la condizione B1 è vera e qualcuno è in attesa...
    - `sem[1].V();`: Risveglia un processo in attesa su `sem[1]` e gli passa il `mutex`.
- `...` (continua per tutte le condizioni)
- `[] ( !(B_0 && ...) ... )`: Questo blocco finale (l'equivalente di un `else`) viene eseguito se **nessuna** delle condizioni Bj era vera O se nessuno era in attesa per le condizioni vere.
    - `mutex.V();`: In questo caso, non c'è nessuno da risvegliare, quindi il processo rilascia semplicemente il lock del monitor, permettendo a un processo (nuovo o in attesa di entrare) di acquisirlo.

La `SIGNAL();` in fondo fa il passaggio del testimone (la mutua esclusione): controlla se data la nostra situazione delle variabili globali, c’è qualcuno che può proseguire: è vero ciò che aspettava la condizione `B_0` e c’è qualcuno che la attende? ⇒ va avanti la prima con `sem[0].V();` e non rilascia la mutua esclusione. è verificata la seconda e c’è qualcuno che la attende? ⇒ va avanti la seconda e non rilascia la mutua esclusione. Se sono false tutte le cose precedenti, rilascia la mutua esclusione `mutex.V();`. I quadrati indicano gli if non deterministici, la parte che il metodo di Andrews non riesce a risolvere. Non sono `if-else` perché se più di queste condizioni sono verificate non c’è nessun motivo per cui io debba attivare il `then` di un `if` rispetto che di un altro: la soluzione funziona per qualsiasi ordine di questi blocchi `if`. La scelta viene fatta arbitrariamente in base a come si vuole gestire il problema. Il semaforo binario è gestito tra i vari semafori ⇒ **Split Binary Semaphore**.

## Codice no starvation

![image.png](UNIBO_ricky/secondo_anno/Sistemi%20Operativi/Appunti/Problema%20dei%20lettori%20scrittori/image%201.png)

Quando nr == 0 viene mandato avanti uno scrittore, quando uno scrittore termina vengono mandati avanti tutti i lettori che si erano accodati. Scrittori e coda di lettori si alternano.