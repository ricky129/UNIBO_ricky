[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: November 13, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: January 7, 2026 11:17 AM

# Problema dei 3 processi

## Spiegazione del prolema

```c
proc Pn
while true {
	enter();
	elabora in 3
	exit();
}
```

Il codice può proseguire alla `exit()` solo dopo che 3 processi siano arrivati alla `enter()`. Un processo può andare ad elaborare quando ci sono almeno 3 processi in attesa e nessuno sta elaborando.

## Soluzione con i semafori

```c
proc Pn
while true {
	enter();
	elabora in 3
	exit();
}

int wcount
int waiting
int processing
sem mutex(1)
sem waiting(0)

enter() {
	mutex.P()
	wcount++
	if !(wcount >= 3 && processing == 0) {
		mutex.V()
		waiting.P()
	}
	wcount--
	processing++
	if (processing < 3)
		waiting.V()
	else
		mutex.V()
}

exit() {
	mutex.P()
	processing--
	if (processing == 0 && wcount >= 3)
		waiting.V()
	else
		mutex.V()
}
```

```c
sem mutex(1)
q queue of sem
int processing

enter() {
	mutex.P() // occupa il lock
	if !(processing == 0 && q.len() >= 2) {// se nessuno sta processando e in coda ci sono più di 2 processi... 
		sem.s(0) // vuol dire che S deve aspettare altri due processi per continuare
		q.add(s) // aggiunge s alla coda
		mutex.V() // libera il lock
		s.P()   // il processo S entra in attesa dentro la coda
	} else {  
		processing = 3 // ... vuol dire che ci sono 3 processi in azione
		s = q.get()    // libera 2 processi dalla coda e li libera/esegue
		s.V()
		s = q.get()
		s.V()
		mutex.V()
	}
}

exit() {
	mutex.P() // occupa il lock
	processing-- // rimuove un processo dal numero di processi attivi
	if (processing == 0 && q.len() => 3) // se nessuno sta processando e ci sono più di 3 processi in coda...
		s = q.get() // aggiunge 3 processi ai processi attivi
		s.V()
		s = q.get()
		s.V()
		s = q.get()
		s.V()
	mutex.V() // libera il lock
}
```

Se c'è già qualcuno in elaborazione **`processing > 0`** o se i processi in attesa sono meno di due **`q.len() < 2`**, il processo corrente si ferma e aspetta **`s.P()`** dopo essersi messo in coda **`q.add(s)`**. Questo processo diventa un membro potenziale del prossimo gruppo.

Se invece **nessuno sta elaborando** e ci sono **almeno due processi in attesa**, il processo corrente è l'**attivatore** del gruppo da tre. Imposta `processing = 3`, risveglia i **due** processi che erano in attesa, e poi prosegue anch'esso all'elaborazione, formando così il gruppo.

Quando un processo esce `exit()`, decrementa `processing`. Se il suo è l'ultimo processo a uscire `processing == 0` e ci sono **almeno tre** processi nel frattempo in attesa `q.len() >= 3`, allora **risveglia i tre processi** successivi, permettendo loro di iniziare il nuovo ciclo di elaborazione.

## File di codice sorgente collegati

> [!example] Codice sorgente collegato
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/Proc3.c|Davoli/Proc3.c]] — Sorgente C di sincronizzazione per il problema dei 3 processi