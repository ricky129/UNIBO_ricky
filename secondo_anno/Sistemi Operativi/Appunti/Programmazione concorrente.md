# Semafori
## Descrizione informale
Un semaforo può essere visto come una variabile intera che viene inizializzata ad un valore non negativo. L'operazione **P** attende che il valore del semaforo sia positivo e decrementa il valore del semaforo, l'operazione **V** incrementa il valore del semaforo. Le operazioni **P** e **V** sono atomiche, ovvero si garantisce che l'azione non interferisca con altri processi durante la sua esecuzione.
## Invariante
Siano
+ $n_p$ il numero di operazioni P completate
+ $n_v$ il numero di operazioni V completate
+ init il valore iniziale del semaforo
Vale il seguente invariante:
+ $n_p<n_v+\text{init}$
In altre parole, detto valore del semaforo: $n_v +\text{init} - n_p$
+ il valore del semaforo deve sempre essere non negativo ($\geq 0$)
Due casi d’uso:
+ eventi ($\text{init} = 0$)
+ il numero di eventi "consegnati" deve essere non superiore al numero di
volte che I'evento si è verificato
+ risorse ($\text{init} > 0$)
+ il numero di richieste soddisfatte non deve essere superiore al numero
iniziale di risorse + il numero di risorse restituite.
## Implementazione
In un sistema uniprocessore
+ & possibile disabilitare/riabilitare gli interrupt all'inizio/fine di
PeVv
+ note:
+ & possibile farlo perché P e V sono implementate direttamente
dal sistema operativo
« l'intervallo temporale in cui gli interrupt sono disabilitati &€ molto
breve
+ ovviamente, eseguire un'operazione suspend deve comportare
anche la riabilitazione degli interrupt
In un sistema multiprocessore
+ ¢& possibile disabilitare gli interrupt?
+ No occorrono spinlock

> [!NOTE] Nota
> Utilizzando queste tecniche non abbiamo eliminato busy-waiting ma l'abbiamo limitato nelle sezioni critiche di **P** e **V**, che sono molto brevi.
![[Pasted image 20261028160511.png]]

## Semafori binari
Definizione
 variante dei semafori in cui il valore può assumere solo i valori
0 e 1
 Cosa servono?
 servono a garantire mutua esclusione, semplificando il lavoro
del programmatore
 hanno lo stesso potere espressivo dei semafori "normali"
 Invariante dei semafori binari:
 0 ≤ nV + init - nP ≤ 1, oppure
 0 ≤ s.value ≤ 1

``` c
void P() {
	mutex.P();
	if (value > 0) {
		value--;
		mutex.V();
	} else {
		S = new BinarySemaphore(0);
		queue.enqueue(S);
		mutex.V();
		S.P();
		free(S);
	}
}
```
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

