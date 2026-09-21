[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 13, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: January 12, 2026 10:51 AM

## Livelock e deadlock

Livelock è quando due processi continuano a scambiarsi la risorsa, entrambi prima di compiere i calcoli che devono compiere, quindi non finiscono mai.

deadlock è quando due processi vanno in stallo e non riescono più ad accedere a una risorsa.

## Interrupt

I processi utente non possono accedere agli interrupt ma solo il kernel, il quale viene acceduto tramite system calls.

## Test&Set

Spinlock: sezioni critiche fatte mediante test&set e sistemi simili.

## Semafori

Costrutto condiviso tra due processi, valori V e P per sincronizzare l’accesso. Le busy waiting avvengono raramente e la sezione critica non è mai quasi occupata. Le busy waiting e le sezioni critiche sono nel codice di gestione di P e V.

![image.png](Semafori/image.png)

## Invariante

**init**: valore iniziale del semaforo

**Invariante**: $n_p ≤ n_v + init$

**valore del semaforo**: $n_v + init - n_p$

## Difetti dei semafori

- Sono costrutti di basso livello;
- piena responsabilità del programmatore;
- problemi di leggibilità;
- per rendere tutto più astratto si usano i monitor.

### Eventi

`init = 0`: il numero di eventi consegnati deve essere superiore al numero di volte che l’evento si è verificato.

### Risorse

`init > 0`: il numero di risorse soddisfatte non deve essere superiore al numero iniziale di risorse + il numero di risorse restituite.

## Semaforo FIFO/fair

Il processo che è stato sospeso più a lungo viene svegliato per primo, sorpassando gli altri, evita la starvation.

## Semaforo binario

Può assumere solo valori 0 e 1. Non hanno i vantaggi dei semafori che possono assumere valori discreti, e.g. > 0 per le risorse.

## Invariante dei semafori binari

$0≤n_v + init - n_p ≤ 1$ oppure $0≤s.value≤1$.

# Codice

```c
/*I semafori ennari possono assumere i valori 0,...,N-1 e
hanno la seguente interfaccia:
class ensem:
 void __init__(int N, int init); //costruttore
 void P(void)
 void V(void)
L'invariante dei semafori ennari è:
0 <= nV + init <= nP + N - 1
dove nP è il numero di operazioni P completate, nV il
numero delle operazioni V completate e init è il valore
iniziale del semaforo. Semafori ennari e semafori ordinari
hanno lo stesso potere espressivo?*/

// sem ennario implementato tramite sem ordinario
int N; // limite superiore del mio semaforo ennario
int valore;
sem okToP;
sem okToV;
int sospesiV;
int sospesiP;
sem mutex;

void init(int newN, int init)
{
    valore = init;
    // inizializzo il mio sem con il limite superiore dato
    N = newN;
}

void P()
{
    mutex.P();
    if (valore == 0)
    {
        sospesiP++;
        mutex.V();
        okToP.P();
        /*sono stato svegliato da un processo che ha
        chiamato V(), quindi so che c'è almeno una
        risorsa libera.*/
        mutex.P();
        sospesiP--;
    }
    valore--;

    /* ho abbassato il valore, quindi se qualcuno vuole
    alzarlo può. So che non si è abbassato fino a zero
    perché ho ancora il mutex, quindi nessuno può averlo
    abbassato tra valore--; e okToV.V();.
    mutex è un semaforo statico: non dipende direttamente 
    dal processo che la sta usando. In questo punto del
    codice ho ancora la mutex, ma visto che attivo/sblocco
    uno specifico processo, sarà libero di andare, e nessun
    altro avrà eseguito del codice/acquisito il mutex nel
    frattempo*/
    if (sospesiV > 0)
        okToV.V();
    else
        mutex.V();
}

void V()
{
    mutex.P();
    if (valore == N - 1)
    {
        sospesiV++;
        mutex.V();
        // Mi blocco perché ho raggiunto il limite N-1
        okToV.P();
        /*A livello logico il semaforo è già bloccato,
        quindi non avrei bisogno di chiamare mutex.P(),
        ma si scrive comunque per chiarezza, ovvero per 
        dire a chi legge il codice che il processo attuale
        ha la mutex. In realtà ce l'ha intrinsecamente per
        via del passaggio del testimone: P non ha sbloccato
        il semaforo globale quando ha svegliato questo proc,
        quindi quando si risveglia è ancora bloccato.*/
        mutex.P();
        sospesiV--;
    }
    valore++;
    /* Se c'era qualcuno bloccato sulla P perché il 
    semaforo era a 0, ora che ho fatto valore++ c'è una
    risorsa, quindi lo sveglio. */
    if (sospesiP > 0)
        okToP.V();
    else
        mutex.V();
}

/*quindi il passaggio del testimone "sovrascrive" la mutex,
nel senso che anche se mutex è in P(), un processo può 
comunque svegliarsi ed eseguire del codice sse viene 
svegliato tramite okTo.*/
```

## File di codice sorgente collegati

> [!example] Race condition, algoritmi di Dekker, Peterson e semafori
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251001/race.c|race.c]] — Esempio introduttivo di corsa critica (race condition) tra thread/processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/race.c|dekker_peterson_race/race.c]] — Race condition su variabile condivisa
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/racefork.c|dekker_peterson_race/racefork.c]] — Race condition con fork e memoria condivisa
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/dekker.c|dekker.c]] — Algoritmo di Dekker per la mutua esclusione
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/dekker1.c|dekker1.c]] — Algoritmo di Dekker - tentativo 1 (alternanza stretta)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/dekker2.c|dekker2.c]] — Algoritmo di Dekker - tentativo 2
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/dekker3.c|dekker3.c]] — Algoritmo di Dekker - tentativo 3
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/dekker4.c|dekker4.c]] — Algoritmo di Dekker - tentativo 4
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/peterson.c|peterson.c]] — Algoritmo di Peterson a 2 processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251009/dekker_peterson_race/peterson_multi.c|peterson_multi.c]] — Algoritmo di Peterson esteso a $N$ processi