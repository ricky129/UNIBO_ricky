[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```c
/*
 * Questo file contiene uno pseudocodice per un problema di
 * sincronizzazione tra processi.
 *
 * L'idea è di avere N processi che eseguono un ciclo infinito.
 * Ogni processo deve entrare in una sezione critica, elaborare
 * per 3 secondi e poi uscire.
 *
 * Le variabili globali sono:
 * - wcount: contatore dei processi in attesa di entrare nella
 *   sezione critica.
 * - waiting1: non utilizzato in questo pseudocodice.
 * - processing: contatore dei processi attualmente nella sezione
 *   critica.
 * - mutex: semaforo per la mutua esclusione nell'accesso alle
 *   variabili condivise.
 * - waiting: semaforo per bloccare i processi in attesa.
 *
 * La funzione enter() gestisce l'ingresso nella sezione critica.
 * Un processo può entrare solo se ci sono almeno 3 processi in
 * attesa e nessun processo è attualmente in elaborazione.
 */
proc Pn;

int main () {
while true {
	enter();
	elabora in 3;
	exit();
}

int wcount;
int waiting1;
int processig;
sem mutex(1);
sem waiting(0)

enter() {
	mutex.P()
	wcount++
	if !(wcount >= 3 && processing == 0)

}

```
