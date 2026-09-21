[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: September 7, 2026
Created by: Riccardo Marchesini
Last updated time: September 7, 2026 5:49 PM

# C

## `fork()`
*(Codice C di test: [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251022/fork.c|fork.c]])*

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
*(Codice C di test: [[UNIBO_ricky/secondo_anno/SistemiOperativi/C/Davoli/20251022/exit.c|exit.c]])*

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
- Se è stato ucciso da un **segnale** (es. `SIGKILL`, `SIGSEGV` per segmentation fault; per la gestione e cattura dei segnali in C vedi: [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/cattura_segnali.c|cattura_segnali.c]], [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/pingpong_signals.c|pingpong_signals.c]] e [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/mio_kill.c|mio_kill.c]]).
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
*(Implementazione pratica completa in C: [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/gerarchia.c|gerarchia.c]])*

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
*(Implementazione pratica completa con fork ricorsiva ed execv: [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/albero_binario.c|albero_binario.c]])*

## Archivio Prove Pratiche d'Esame Risolte

> [!example] Soluzioni C delle Prove d'Esame Passate (prove2 ed esami)
> ### Appelli 2026
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2026-02-09/1.c|2026-02-09 / 1.c]] — Esercizio su segnali e IPC con sigqueue
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/esame17settembre26/es1.c|esame17settembre26 / es1.c]] — Esercizio 1 appello 17 settembre 2026
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/esame17settembre26/es2.c|esame17settembre26 / es2.c]] — Esercizio 2 appello 17 settembre 2026
> 
> ### Appelli 2025
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-06-13/c1_redblack.c|2025-06-13 / c1_redblack.c]] — Sincronizzazione rosso-nera tra processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-06-13/c2_nbl.c|2025-06-13 / c2_nbl.c]] — Message passing non bloccante
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-02-11/c1_swap.c|2025-02-11 / c1_swap.c]] — Scambio atomico di dati tra thread
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-02-11/c2_potereespress.c|2025-02-11 / c2_potereespress.c]] — Valutazione del potere espressivo di semafori
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2025-01-15/c2_brdcst.c|2025-01-15 / c2_brdcst.c]] — Trasmissione messaggi a diffusione broadcast
> 
> ### Appelli 2024
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2024-06-25/c1_choicesem.c|2024-06-25 / c1_choicesem.c]] — Semaforo a scelta di ramo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2024-06-25/c2_256b.c|2024-06-25 / c2_256b.c]] — Gestione buffer a 256 byte
> 
> ### Appelli 2023
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-02-15/c1_rb.c|2023-02-15 / c1_rb.c]] — Ring buffer circolare concorrente
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-02-15/c2_camess.c|2023-02-15 / c2_camess.c]] — Message passing completamente asincrono
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-01-18/c1_synmsg.c|2023-01-18 / c1_synmsg.c]] — Scambio sincrono di messaggi con monitor
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2023-01-18/c2_wait4.c|2023-01-18 / c2_wait4.c]] — Monitor con attesa sincronizzata a 4 vie
> 
> ### Appelli 2022
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-09-06/c1_bitcond.c|2022-09-06 / c1_bitcond.c]] — Monitor con condition variable a bit
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-09-06/c2_sumgo.c|2022-09-06 / c2_sumgo.c]] — Sincronizzazione a barriera di somma
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-07-20/c2_tsend.c|2022-07-20 / c2_tsend.c]] — Invio a tempo con timeout
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-06-21/c1_assume.c|2022-06-21 / c1_assume.c]] — Verifica di precondizioni concorrenti
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-06-21/c2_dispatcher.c|2022-06-21 / c2_dispatcher.c]] — Dispatcher tra code di messaggi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-01-17/c1_multibuf.c|2022-01-17 / c1_multibuf.c]] — Monitor con buffer multipli
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2022-01-17/c2_sasend.c|2022-01-17 / c2_sasend.c]] — Asynchronous send con acknowledgment
> 
> ### Appelli 2021
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-09-15/c1_alrv.c|2021-09-15 / c1_alrv.c]] — Rendez-vous alternato
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-09-15/c2_chained.c|2021-09-15 / c2_chained.c]] — Pipeline concatenata di processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-07-21/c2_wrongsem.c|2021-07-21 / c2_wrongsem.c]] — Correzione e analisi semaforo errato
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-06-23/c1_delayvalue.c|2021-06-23 / c1_delayvalue.c]] — Buffer a ritardo di valore
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-06-23/c2_PLP.c|2021-06-23 / c2_PLP.c]] — Protocollo PLP per risorse condivise
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-05-26/c1_stramp.c|2021-05-26 / c1_stramp.c]] — Amplificazione di stream di dati
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2021-05-26/c2_samp.c|2021-05-26 / c2_samp.c]] — Message passing campionario
> 
> ### Appelli 2020
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2020-02-20/c1_delay.c|2020-02-20 / c1_delay.c]] — Canale con ritardo temporizzato
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2020-02-20/c2_mulsend.c|2020-02-20 / c2_mulsend.c]] — Send multipla atomica
> 
> ### Appelli 2019
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-09-13/c1_mbuf.c|2019-09-13 / c1_mbuf.c]] — Gestione memoria buffer condivisa
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-09-13/c2_bohm.c|2019-09-13 / c2_bohm.c]] — Calcolo concorrente basato su Bohm
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-07-15/c1_pairbuf.c|2019-07-15 / c1_pairbuf.c]] — Buffer di accoppiamento a coppie
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-06-18/c1_unocent.c|2019-06-18 / c1_unocent.c]] — Sincronizzazione su 100 processi
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-05-18/c1_storage.c|2019-05-18 / c1_storage.c]] — Storage condiviso per dati
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-05-18/c2_SAU.c|2019-05-18 / c2_SAU.c]] — Sistema di sincronizzazione asincrona
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-02-14/c1_monobin.c|2019-02-14 / c1_monobin.c]] — Semaforo binario implementato con monitor
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/prove2/2019-02-14/c2_pssend.c|2019-02-14 / c2_pssend.c]] — Pseudo-send concorrente

## Esercizi e frammenti di codice d'esame (tutti i file)
> [!info] Raccolta di appunti e frammenti di codice d'esame
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/1|1]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/2|2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/3|3]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/4|4]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/5|5]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/Node|Node]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/Proc3|Proc3]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/args|args]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/big_int|big_int]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/cat|cat]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/chdir|chdir]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/chdir_codiceProf|chdir_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/ci_o|ci_o]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dekker|dekker]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dekker1|dekker1]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dekker2|dekker2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dekker3|dekker3]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dekker4|dekker4]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dim_variables|dim_variables]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/dp|dp]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/due|due]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/due_codiceProf|due_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/enum|enum]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es1|es1]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es1_sh|es1_sh]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es2|es2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es2_sh|es2_sh]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es3|es3]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es3_py|es3_py]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es4|es4]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/es5|es5]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/exec0|exec0]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/exec1|exec1]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/exec2|exec2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/execerr|execerr]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/execerr_codiceProf|execerr_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/exit|exit]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/fork|fork]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/fork2|fork2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/genera_array|genera_array]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/hole|hole]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/hw|hw]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/info|info]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/input|input]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/io|io]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/link1|link1]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/link2|link2]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/link3|link3]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/link4|link4]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/lstat|lstat]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/lstat_codiceProf|lstat_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/mem|mem]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/minish|minish]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/mycp|mycp]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/mysl|mysl]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/mysl_20251127|mysl_20251127]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/nmeet|nmeet]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/notes|notes]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/os|os]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/params|params]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/path|path]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/peterson|peterson]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/peterson_multi|peterson_multi]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/pipe|pipe]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/pipe0|pipe0]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/race|race]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/racefork|racefork]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/read|read]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/saferm|saferm]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/stat|stat]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/stat_codiceProf|stat_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/structUnion|structUnion]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/subprocess|subprocess]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/swap|swap]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/tasks|tasks]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/uno|uno]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/uno_codiceProf|uno_codiceProf]]
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/tutti_i_file/zombie|zombie]]
