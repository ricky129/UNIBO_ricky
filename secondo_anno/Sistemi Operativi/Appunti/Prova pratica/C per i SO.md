[[Indice|← Sistemi Operativi]]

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

Usare <stdint.h>: tipi a larghezza fissa, per l’I/O <inttypes.h>, evitare assunzioni implicite su dimensioni dei tipi. Ricordare size_t per dimensioni/memoria, ptrdiff_t per differenze tra puntatori, off_t per offset su file. Per i floating point, considerare gli errori di approssimazione. Le variabili diventano tutte int una volta che sono tradotte in linguaggio macchina (vedi codice ed esercizi su tipi e struct/union: [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es1.c|es1.c]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es2.c|es2.c]] e [[structUnion.c|structUnion.c]]).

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

![[C per i SO_image.png]]

In UNIX un file deve avere un nome ma può averne più di uno attraverso gli hard links. Il file esiste fino a che ha almeno un nome.

# Comunicazione avanzata con Segnali e sigqueue

> [!example]- Caso di Studio d'Esame: Trasferimento Dati con `sigqueue` — Appello 2026-02-09
> **Testo:**
> Realizzare una comunicazione client-server tramite segnali POSIX in cui il client invia al server un comando (fino a 8 caratteri) utilizzando un solo segnale `sigqueue` senza buffer o file condivisi.
>
> **Soluzione:**
> - La chiamata di sistema `sigqueue(pid_t pid, int sig, const union sigval value)` estende `kill` permettendo di allegare a un segnale un dato contenuto nella `union sigval`:
>   ```c
>   union sigval {
>       int   sival_int;
>       void *sival_ptr;
>   };
>   ```
> - **Tecnica di trasmissione a 64 bit**:
>   - In un'architettura a 64 bit, un puntatore `sival_ptr` ha dimensione pari a 8 byte (64 bit).
>   - Poiché 8 caratteri ASCII (`char`) occupano esattamente $8 \times 1\text{ byte} = 8\text{ byte}$, è possibile trasmettere una stringa di 8 caratteri per volta all'interno di un singolo segnale senza dover allocare buffer condivisi, impiegando una union tra array di 8 caratteri e puntatore:
>   ```c
>   union pack8 {
>       char str[8];
>       void *ptr;
>   };
>   ```
>   Assegnando gli 8 caratteri a `str` e passando `ptr` a `value.sival_ptr`, il processo ricevente (con handler registrato via `sigaction` con flag `SA_SIGINFO`) legge la stessa sequenza di 8 byte direttamente da `info->si_value.sival_ptr` (vedi soluzione pratica in [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_virtuale/1.c|esercizi_virtuale/1.c]]).

> [!example]- Caso d'esame: esecuzione remota mono-direzionale via `sigqueue` e `execvp` — Appello 2026-09-17 (es. 1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2026-09-17/es1.c|2026-09-17/es1.c]]
>
> **Testo:**
> Scrivere un programma C con doppia modalità (`-s` server e `-c <pid_server> <comando>`) in cui il client invia al server il nome di un comando (lungo al più 8 caratteri) tramite un singolo segnale `sigqueue`, e il server lo esegue tramite `fork()` + `execvp()` attendendone il completamento con `waitpid()`.
>
> **Soluzione:**
> - **Client (`-c`)**: verifica `strlen(cmd_name) <= 8`, copia i byte della stringa dentro `(char *)&val.sival_ptr` e invia il segnale `SIGUSR1` al server con `sigqueue(server_pid, SIGUSR1, val)`.
> - **Server (`-s`)**: installa il gestore `server_handler` con `sigaction(SIGUSR1, &sa, NULL)` e flag `SA_SIGINFO`, poi attende con `while (!done) pause();`.
> - Nel gestore copia gli 8 byte da `&info->si_value.sival_ptr` nel buffer globale `global_cmd` terminato da `'\0'` e imposta il flag `sig_atomic_t done = 1`.
> - Ripreso il flusso principale, il server crea un figlio con `fork()`: il figlio lancia `execvp(global_cmd, exec_args)`, mentre il padre attende la terminazione con `waitpid(pid, &status, 0)` e stampa `WEXITSTATUS(status)`.

> [!example]- Caso d'esame: esecuzione remota bidirezionale con risposta dell'exit code — Appello 2026-09-17 (es. 2)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2026-09-17/es2.c|2026-09-17/es2.c]]
>
> **Testo:**
> Estendere l'esercizio 1 in modo che, dopo aver eseguito il comando richiesto dal client, il server invii indietro al client il codice di uscita (o un valore negativo in caso di `execvp` fallita, oppure `128 + WTERMSIG(status)` se terminato da segnale), e il client attenda la risposta stampandone l'esito.
>
> **Soluzione:**
> - **Identificazione del mittente**: nel server, il signal handler legge il PID del client direttamente da `info->si_pid` fornito dal flag `SA_SIGINFO` di `sigaction`.
> - **Restituzione dell'esito**: il padre sul server esamina `status` con `WIFEXITED(status)` (distinguendo il codice sentinella `255` di `execvp` fallita, tradotto in `-1`) e `WIFSIGNALED(status)` (`128 + WTERMSIG(status)`), inserendo l'intero in `reply_val.sival_int` e inviando `SIGUSR2` al client tramite `sigqueue(client_pid, SIGUSR2, reply_val)`.
> - **Attesa sul client**: prima di spedire la richiesta con `SIGUSR1`, il client registra il proprio handler per `SIGUSR2` con `SA_SIGINFO` e attende il riscontro in `while (!client_got_reply) pause();`, evitando così race condition sulla risposta.

## File di codice sorgente collegati

> [!example] Gestione della memoria, tipi di dato e puntatori in C
> - [[dim_variables.c|dim_variables.c]] — Dimensione delle variabili e tipi primitivi in memoria
> - [[enum.c|enum.c]] — Enumerazioni in C e mappatura interi
> - [[big_int.c|big_int.c]] — Gestione di interi di grandi dimensioni e overflow
> - [[Node.c|Node.c]] — Allocazione dinamica e liste concatenate di nodi
> - [[structUnion.c|structUnion.c]] — Strutture, unioni e allineamento di memoria
> - [[mem.c|mem.c]] — Allocazione dinamica della memoria con malloc e free
> - [[swap.c|swap.c]] — Scambio puntatori e passaggio per riferimento
> - [[genera_array.c|genera_array.c]] — Allocazione dinamica di array in memoria heap
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es1.c|Sciullo/tipi_dati/es1.c]] — Esercizio 1: tipi di dato e conversioni
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_c_Sciullo/tipi_dati/es2.c|Sciullo/tipi_dati/es2.c]] — Esercizio 2: overflow e casting
> - [[es3.c|Sciullo/struct/es3.c]] — Esercizio 3: struct e padding
> - [[es4.c|Sciullo/memoria/es4.c]] — Esercizio 4: gestione puntatori e memoria dinamica
> - [[es5.c|Sciullo/union/es5.c]] — Esercizio 5: utilizzo pratico delle unioni
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Sciullo/esercizi_virtuale/1.c|esercizi_virtuale/1.c]] — Esercizio Virtuale 1 C
> - [[2.c|esercizi_virtuale/2.c]] — Esercizio Virtuale 2 C
> - [[3.c|esercizi_virtuale/3.c]] — Esercizio Virtuale 3 C
> - [[4.c|esercizi_virtuale/4.c]] — Esercizio Virtuale 4 C
> - [[5.c|esercizi_virtuale/5.c]] — Esercizio Virtuale 5 C
> - [[set_env.c|set_env.c]] — Manipolazione variabili d'ambiente in C
> - [[eccezioni.c|eccezioni.c]] — Gestione errori e condizioni anomale
> - [[sensore_difensivo.c|sensore_difensivo.c]] — Monitoraggio e controllo difensivo di risorse

---

# Domande di ripasso collegate
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_unix_c.md|Domande su UNIX, linguaggio C e rappresentazione dati]]
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_unix_syscall.md|Domande sulle system call UNIX (processi, file, file system)]]