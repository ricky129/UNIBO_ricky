# Produttori e consumatori
## Definizione
 esiste un processo "produttore" Producer che genera valori
(record, caratteri, oggetti, etc.) e vuole trasferirli a un processo
"consumatore" Consumer che prende i valori generati e li
"consuma"
 la comunicazione avviene attraverso una singola variabile
condivisa
## Proprietà da garantire
 Producer non deve scrivere nuovamente l'area di memoria
condivisa prima che Consumer abbia effettivamente utilizzato
il valore precedente
 Consumer non deve leggere due volte lo stesso valore, ma
deve attendere che Producer abbia generato il successivo
 assenza di deadlock
## Codice
``` c
shared Object buffer;

Semaphore empty = new Semaphore(1);
Semaphore full = new Semaphore(0);

process Producer {
    while (true) {
        Object val = produce();
        empty.P();
        buffer = val;
        full.V();
    }
}

process Consumer {
    while (true) {
        full.P();
        Object val = buffer;
        empty.V();
        consume(val);
    }
}
```
# Produttori e consumatori con buffer limitato
## Definizione
 è simile al problema del produttore / consumatore
 in questo caso, però, lo scambio tra produttore e
consumatore non avviene tramite un singolo elemento, ma
tramite un buffer di dimensione limitata, i.e. un vettore di
elementi
## Proprietà da garantire
 Producer non deve sovrascrivere elementi del buffer prima
che Consumer abbia effettivamente utilizzato i relativi valori
 Consumer non deve leggere due volte lo stesso valore, ma
deve attendere che Producer abbia generato il successivo
 assenza di deadlock
 assenza di starvation
## Codice
``` c
Queue q(maxsize = SIZE);

Semaphore empty =
    new Semaphore(SIZE);
Semaphore full =
    new Semaphore(0);
Semaphore mutex =
    new Semaphore(1);

process Producer {
    while (true) {
        Object val = produce();
        empty.P();
        mutex.P();
        q.enqueue(val);
        mutex.V();
        full.V();
    }
}

process Consumer {
    while (true) {
        Object val;
        full.P();
        mutex.P();
        val = q.dequeue();
        mutex.V();
        empty.V();
        consume(val);
    }
}
```
# Filosofi a cena
## Descrizione
 cinque filosofi passano la loro vita a
pensare
e a mangiare (alternativamente)
 per mangiare fanno uso di una tavola
rotonda con 5 sedie, 5 piatti e 5 posate
fra i piatti
 per mangiare, un filosofo ha bisogno di
entrambe le posate (destra/sinistra)
 per pensare, un filosofo lascia le posate
dove le ha prese
Definizioni
 upi il numero di volte che la bacchetta i viene preso dal
tavolo
 downi il numero di volte che la bacchetta i viene rilasciata sul
tavolo
 Invariante
 downi ≤ upi ≤ downi + 1
 Per comodità:
 si può definire chopstick[i] = 1 - (upi-downi)
(può essere pensato come un semaforo binario)
## Codice
```c
Semaphore chopsticks =
{ new Semaphore(1), ..., new Semaphore(1) };
process Philo[i] { /* i = 0...3 */      process Philo[4] {
while (true) {                      while (true) {
think                                                think
chopstick[i].P();                   chopstick[e].P();
chopstick[i+1].P();                 chopstick[4].P();
eat                                                   eat
chopstick[i].V();                   chopstick[0].V();
chopstick[i+1].V();                 chopstick[4].V();
}                                   }
}                                     }
```
E' sufficiente che uno dei filosofi sia mancino:
 cioè che prenda prima la bacchetta opposta rispetto a tutti i
colleghi, perché il problema venga risolto.
# Lettori e scrittori
Descrizione
 un database è condiviso tra un certo numero di processi
 esistono due tipi di processi
 gli scrittori accedono in mutua esclusione al database per aggiornarne il
contenuto
se nessuno scrittore sta accedendo al database, un numero
arbitrario di lettori può accedere al database in lettura
Invariante
 sia nr il numero dei lettori che stanno accendo al database
 sia nw il numero di scrittori che stanno accedendo al database
 l'invariante è il seguente:
(nr >= 0 && nw0) || (nr == 0 && nw == 1)
 Note
 il controllo può passare dai lettori agli scrittori o viceversa quando:
nr == 0 && nw == 0
```c
process Reader {
    while (true) {
        mutex.P();
        if (nw > 0 || waitingw > 0)
        { waitingr++; mutex.V();
          semr.P(); waitingr--; }
        nr++;
        if (waitingr > 0)
            semr.V();
        else
            mutex.V();
        read the database
        mutex.P();
        nr--;
        if (nr == 0 && waitingw > 0)
            semw.V();
        else
            mutex.V();
    }
}

process Writer {
    while (true) {
        mutex.P();
        if (nr > 0 || nw > 0) {
            waitingw++; mutex.V();
            semw.P(); waitingw--;
        }
        nw++;
        mutex.V();
        write the database
        mutex.P();
        nw--;
        if (waitingr > 0)
            semr.V();
        else if (waitingw > 0)
            semw.V();
        else
            mutex.V();
    }
}
```
in questo caso l'accesso alla risorsa condivisa è gestito da `semw` e `semr`, mentre l'accesso alle variabili di gestione delle code, `nw` e `nr`, è gestito da `mutex`.
