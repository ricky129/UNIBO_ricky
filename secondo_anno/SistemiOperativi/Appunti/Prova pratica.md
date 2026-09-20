Date: September 7, 2026
Created by: Riccardo Marchesini
Last updated time: September 7, 2026 5:49 PM

# C

## `fork()`
*(Codice C di test: [[secondo_anno/SistemiOperativi/C/Davoli/20251022/fork.c|fork.c]])*

`fork()` crea un sottoprocesso del processo che l’ha chiamata, il quale continua a eseguire le righe del file C successive a quella in cui è stata chiamata fork, e termina quando termina il padre ovvero alla fine del file C.

<aside>
💡

- **Al padre**: ritorna il **PID del figlio** appena creato (un valore positivo diverso da zero).
- **Al figlio**: ritorna **0**.
- In caso di errore, ritorna **`1`**.
</aside>

Dunque, in un codice in cui `fork()` viene chiamata all’interno di un if, il figlio eseguirà l’`else` mentre il padre il `then`, come succede qua:

```c
#include <stdio.h>
#include <unistd.h>

int main() {
	printf("pre %d(%d)\n", getpid(), getppid());
	if (fork())
		printf("parent %d\n", getpid());
	else
		printf("child %d (%d)\n", getpid(), getppid());
	printf("post %d\n", getpid());
}
```

> 
> 
> 
> myserver@myserver:~/D/U/S/C/D/20251022 > ./fork
> pre 762348(743572) // stampato dal processo padre
> parent 762348 // stampato dal processo padre
> post 762348 //stampato dal processo padre
> child 762349 (762348) //stampato dal processo figlio (ritorna 0 al figlio → else)
> post 762349 //stampato dal processo figlio
> myserver@myserver:~/D/U/S/C/D/20251022 >
> 

## **`_exit(status)` e `wait(&status)`**
*(Codice C di test: [[secondo_anno/SistemiOperativi/C/Davoli/20251022/exit.c|exit.c]])*

Lo `status` rappresenta lo "status" di terminazione attivamente deciso dal processo figlio nel preciso momento in cui sceglie di morire (ad esempio **`_exit(0)`** per indicare un completamento con successo o **`_exit(42)`** per segnalare un errore specifico alla shell).

L'uso di **`_exit(status)`** è **obbligatorio** nei processi figli generati da **`fork()`** che continuano l'esecuzione all'interno dello stesso codice del padre (ovvero non fanno sostituzione di immagine con `exec()` e non sono `pthread()` del processo padre). Essendo una chiamata diretta al kernel, essa termina il figlio all'istante senza attivare gli handler di pulizia della libreria standard C e senza svuotare i buffer di I/O.

Quando un processo figlio termina, il suo status di uscita viene registrato e conservato dal kernel. Se il padre non si cura di raccogliere queste informazioni, si creano disallineamenti di risorse nel sistema:

- **Processo Zombie**: Si verifica quando il figlio termina ma il padre non ha ancora chiamato la **`wait()`** per raccoglierne lo stato. Lo "zombie" è un processo morto che continua a occupare inutilmente una riga nella tabella dei processi del kernel finché il padre non esegue la pulizia (*reaping*).
- **Processo Orfano (o Detached)**: Si verifica se il padre muore prima del figlio. In questo scenario, il figlio viene adottato dal processo **`init`** (PID 1), che si occuperà di raccoglierne lo stato al momento della sua terminazione.

Per sincronizzarsi, il padre si blocca utilizzando la chiamata **wait(&status)**: il figlio continua a eseguire normalmente le sue istruzioni senza essere in alcun modo influenzato, e quando termina libera il padre che raccoglie lo stato del figlio.

Quando chiami `wait(&status)`, il kernel non scrive in `status` solo il numero che hai passato a `exit()`.

Quell'intero è un **campo di bit composito a 16/32 bit** che contiene diverse informazioni:

- Se il processo è terminato normalmente (con `exit` o `return`).
- Quale codice ha restituito (solo gli 8 bit meno significativi, da 0 a 255).
- Se è stato ucciso da un **segnale** (es. `SIGKILL`, `SIGSEGV` per segmentation fault; per la gestione e cattura dei segnali in C vedi: [[secondo_anno/SistemiOperativi/studio/cattura_segnali.c|cattura_segnali.c]], [[secondo_anno/SistemiOperativi/studio/pingpong_signals.c|pingpong_signals.c]] e [[secondo_anno/SistemiOperativi/studio/mio_kill.c|mio_kill.c]]).
- Se ha generato un core dump.

Se stampi direttamente la variabile `status` senza macro, ottieni un numero apparentemente "senza senso" (ad esempio, se il figlio fa `exit(1)`, `status` potrebbe valere `256` perché il codice di uscita è memorizzato nei bit alti).

## I due pattern di gerarchia

All'esame ti verrà chiesto di generare strutture di processi ben precise. Memorizza questi due schemi logici:

### A. La Griglia o Stella (Fan of Processes)

*Il padre genera* $N$ *figli paralleli e li attende tutti alla fine.*

```c
for (int i = 0; i < N; i++) {
    pid_t pid = fork();
    if (pid == 0) {
        // Codice del figlio i-esimo
        _exit(i); // Termina subito il figlio
    }
}
// Solo il padre arriva qui e attende N volte
for (int i = 0; i < N; i++) {
    wait(NULL);
}
```

### B. La Catena (Chain of Processes)
*(Implementazione pratica completa in C: [[secondo_anno/SistemiOperativi/studio/gerarchia.c|gerarchia.c]])*

*Il padre crea un figlio, il figlio crea un nipote, il nipote crea un pronipote, e così via.*

```c
for (int i = 0; i < N; i++) {
    pid_t pid = fork();
    if (pid > 0) {
        // Il genitore corrente si ferma qui, aspetta il proprio figlio diretto ed esce
        wait(NULL);
        _exit(0);
    }
    // Il figlio corrente (pid == 0) prosegue il ciclo for per generare il livello successivo
}
```

### C. L'Albero Binario di Processi
*(Implementazione pratica completa con fork ricorsiva ed execv: [[secondo_anno/SistemiOperativi/studio/albero_binario.c|albero_binario.c]])*