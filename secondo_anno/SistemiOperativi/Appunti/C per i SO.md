Date: November 13, 2025
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: November 27, 2025 2:03 PM

# C per i sistemi operativi

I tipi di dato hanno dimensioni dinamiche in base all’architettura in cui viene eseguito il codice:

- 32 bit: int e long sono entrambe 4B;
- 64 bit: int sono 4B e long sono 8B.

Esistono i tipi “moderni” di <stdint.h> con dimensione garantita, con differenza tra signed e unsigned.

Strutture dati che cambiano dimensione, overflow inattesi, formati di stampa non portabili.

## Soluzione portabilità

Usare <stdint.h>: tipi a larghezza fissa, per l’I/O <inttypes.h>, evitare assunzioni implicite su dimensioni dei tipi. Ricordare size_t per dimensioni/memoria, ptrdiff_t per differenze tra puntatori, off_t per offset su file. Per i floating point, considerare gli errori di approssimazione. Le variabili diventano tutte int una volta che sono tradotte in linguaggio macchina (vedi codice ed esercizi su tipi e struct/union: [[secondo_anno/SistemiOperativi/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es1.c|es1.c]], [[secondo_anno/SistemiOperativi/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es2.c|es2.c]] e [[secondo_anno/SistemiOperativi/C/structUnion.c|structUnion.c]]).

# Risc e Cisc

Siccome le macchine RISC compiono un’operazione per ciclo di clock, per i semafori implementano l’operazione `load-linked`/`store-conditional`.

# Le system calls

Tutte le system calls restituiscono un valore intero, se è intero e positivo va tutto bene. Se è `-1` la sysc è fallita. La pagina `man` di un programma definisce i suoi previsti `RETURN VALUE`(s).

Quando un processo muore, rimane “zombie” fino a che il padre non chiede il suo stato di uscita.

Durante l’avvio un sistema UNIX avvia il primo processo `init` e chiama lo scheduler. Sarà questo processo a creare tutti gli altri. Init adotta tutti i processi orfani, per cui quando un processo padre crea un processo figlio, e il padre termina, quando il figlio termina il suo valore di ritorno viene dato a `init`. 

La shell per lanciare un programma crea un processo figlio con `fork()`, avvia il programma con `exec()` e il padre farà poi la `wait()`.

Ci sono due scenari principali:

- Il figlio è ancora in esecuzione: Se il processo padre chiama `wait()` mentre il figlio sta ancora eseguendo il suo codice, il processo padre si blocca. La sua esecuzione viene sospesa dal sistema operativo e non continuerà finché il processo figlio non avrà terminato.
- Il figlio ha già terminato: Se il figlio termina prima che il padre chiami `wait()`, il figlio diventa un processo "**zombie**". È terminato, ma occupa ancora una voce nella tabella dei processi del sistema perché il suo codice di uscita non è ancora stato letto dal padre. Quando il padre finalmente chiama `wait()`, la chiamata ritorna immediatamente senza bloccare il padre, accoglie lo stato di uscita del figlio (questa operazione è detta "**reaping**") e permette al sistema di rimuovere del tutto il processo zombie.

In sintesi, `wait()` è uno **strumento di sincronizzazione**: il padre lo usa per attendere la fine del lavoro del figlio e per fare pulizia delle risorse che quest'ultimo occupava.

`fseek` syscall per la gestione dei permessi 

# Ereditarietà e equivalenza dei comandi

Quando eseguo una fork vengono ereditati tutti i registri CPU tranne il valore di ritorno della fork. Non vengono ereditati PID e PPID.

![image.png](C%20per%20i%20SO/image.png)

In UNIX un file deve avere un nome ma può averne più di uno attraverso gli hard links. Il file esiste fino a che ha almeno un nome.