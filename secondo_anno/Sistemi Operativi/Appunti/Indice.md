# 🐧 Sistemi Operativi — Indice Generale del Corso
*(A.A. 2026/2027 — Docenti: Prof. Renzo Davoli, Prof. Marco Sciullo)*

> [!INFO] Regolamento d'esame in sintesi
> - **Composizione voto finale**: Media ponderata = **Scritto 50%** (Concorrenza + Teoria) + **Pratica 25%** + **Progetto 25%**. Arrotondamento all'intero più vicino (mezzo punto in eccesso).
> - **Soglie minime**: Almeno **16/30** in ciascuna delle due parti dello scritto, con voto complessivo scritto $\ge 18/30$. Almeno 18 in tutte le prove.
> - **Parziale invernale**: Sostiene e convalida l'intera *Parte 1 (Concorrenza)* dello scritto per tutti gli appelli dell'A.A.

---

## 📝 Prova Scritta — Parte 1: Programmazione Concorrente (50% dello Scritto)
*Sincronizzazione di processi cooperanti, mutua esclusione, assenza di busy-waiting, correttezza formale.*

### Sezione Critica e Spinlock
- [[Spinlock e sezione critica|Spinlock e Sezione Critica]]
  - *Micro-argomenti*: Problema della sezione critica e proprietà (mutua esclusione, assenza di deadlock e ritardi inutili, eventual entry) • Istruzioni atomiche hardware (`Test&Set`, `Compare&Swap`, `Swap`) e busy waiting • Uso degli spinlock nei kernel SMP vs disabilitazione degli interrupt su monoprocessore • Confronto con soluzioni software (Dekker, Peterson), semafori, monitor e message passing.

### Semafori
- [[Semafori|Semafori (Concetti e Invariante)]]
  - *Micro-argomenti*: Definizione formale e atomicità di $P()$ e $V()$ • Invariante fondamentale $n_p \le n_v + \text{init}$ • Valore del semaforo $n_v + \text{init} - n_p \ge 0$ • Semafori per eventi (`init = 0`) vs risorse (`init > 0`) • Implementazione monoprocessore (interrupt off) e multiprocessore (spinlock/primitive kernel).
  - *Semafori Binari*: Vincolo di valore $\{0,1\}$ • Invariante $0 \le n_v + \text{init} - n_p \le 1$ • Implementazione con code bloccanti.
  - *Tecniche d'esame*: **Split Binary Semaphore** ($\sum \text{sem}_i + \text{mutex} \le 1$) • **Passaggio del testimone** (*baton passing*) senza rilascio intermedio del mutex • Prevenzione di deadlock e livelock.

### Monitor
- [[Monitor|Monitor e Variabili Condition]]
  - *Micro-argomenti*: Definizione, incapsulamento dati privati, procedure entry e mutua esclusione implicita.
  - *Primitive di sincronizzazione*: `wait()` (bloccante, rilascio mutex, accodamento FIFO) vs `signal()` (risveglio immediato senza memoria).
  - *Disciplina Signal and Urgent (Hoare)*: Sospensione del segnalatore su **Urgent Stack** (prioritario rispetto alla coda d'ingresso) • Passaggio immediato del testimone al processo risvegliato • Assenza di memory leak e corse critiche.
  - *Confronto di potere espressivo*: Monitor vs Semafori vs Algoritmi a busy waiting (Dekker, Peterson, Test&Set).

### Message Passing
- [[Message passing|Message Passing (Scambio di Messaggi)]]
  - *Micro-argomenti*: Modello a memoria privata (senza memoria condivisa) • Primitive di comunicazione `send()` e `recv()` • Comunicazione sincrona vs asincrona • Copia dati ed efficienza/overhead • Emulazione di costrutti sincroni (*pseudo-send*, *timed-send*).

### Problemi Classici e Pattern d'Esame
- [[Problemi classici|Problemi Classici di Sincronizzazione]]
  - *Produttore-Consumatore*: Buffer unitario vs buffer limitato circolare • Invarianti e sincronizzazione semaforica (`empty`, `full`, `mutex`).
  - *Filosofi a Cena*: Modello delle bacchette, deadlock circolare, soluzione a rottura di simmetria (filosofo mancino).
  - *Lettori-Scrittori*: Invariante $(nr > 0 \land nw = 0) \lor (nr = 0 \land nw \le 1)$ • Soluzione semaforica con mutex e code di attesa • Versione **no-starvation** con risveglio a cascata.
  - *Formalismo di Andrews*: Guardie condizionali $\langle \text{await}(B) \to S \rangle$ e traduzione sistematica con Split Binary Semaphore e funzione `SIGNAL()`.
- [[Problema dei 3 processi|Problema dei 3 processi (Barriere e Sincronizzazione a Gruppi)]]
  - *Micro-argomenti*: Ruolo del processo **attivatore** • Raggruppamento dinamico di $N$ processi • Code di semafori privati • Gestione atomica del conteggio attesa (`wcount`, `processing`).
- [[Esercitazioni|Esercitazioni d'Aula Svolte (Davoli)]]
  - *Micro-argomenti*: Monitor `nmeet` (barriera con media valori) • Monitor `minlenbb` (buffer multipli a carico minimo) • Monitor `cbb` (count bounded buffer con rimozione selettiva).

### Archivio Compiti ed Esercizi d'Esame
- Cartella: `Prove/` (vedi anche [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Prova pratica/Prova pratica|Archivio Prove Pratiche e Soluzioni C]]) e domande di teoria orale in `Prove/Domande/` ([[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_concorrenza|Concorrenza]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_ristorante|Architettura]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_unix_c|Unix & C]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_unix_syscall|Syscall]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_pensieri|Informatica e Licenze]]).
  - 37 sorgenti C d'esame (2019–2026) in `Prove/YYYY-MM-DD/` (`c1_monobin.c`, `c2_pssend.c`, `c1_storage.c`, `c2_SAU.c`, `c1_unocent.c`, `c2_dispatcher.c`, `c1_choicesem.c`, `c2_tsend.c`, `c2_chained.c`, `es1.c`, `es2.c`, ecc.) e 18 testi scritti PDF (`2017`–`2021`) collegati direttamente sotto ciascun argomento.

---

## 📖 Prova Scritta — Parte 2: Teoria Generale (50% dello Scritto)
*Architettura del calcolatore, kernel, gestione risorse, astrazioni del SO e domande aperte di ragionamento.*

### Architettura del Sistema Operativo e Kernel
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/01-arch-hw/Architettura HW|Architettura hardware e modello di Von Neumann]]
- [[Architettura OS|Architettura del Sistema Operativo]]
  - *Micro-argomenti*: Dual-mode (User Mode vs Kernel/Supervisor Mode) • Bit di protezione CPU e istruzioni privilegiate • Meccanismo delle Chiamate di Sistema (System Call): passaggio argomenti, software interrupt/trap, commutazione di contesto (Context Switch) • Microkernel vs Kernel Monolitico vs Kernel Modulare.

### Interrupt e Gestione Eventi Asincroni
- [[Interrupt|Interrupt e Trap]]
  - *Micro-argomenti*: Interrupt hardware (asincroni, I/O, timer) vs Trap/Eccezioni software (sincrone, page fault, divisione per zero, syscall) • Tabella dei vettori di interruzione (IVT/IDT) • Salvataggio dello stato del processore (PC, PSW, registri) • Mascheramento interrupt e livelli di priorità • Bottom-half e interrupt handling strutturato.

### File System e Organizzazione Dati
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Appunti/Teoria/File System|File System]]
  - *Micro-argomenti*: Astrazione di file e directory • Struttura fisica: Superblock, descrittori inode, tabella dei blocchi • Allocazione: contigua, concatenata, indicizzata • File system gerarchico e hard link vs soft/symbolic link • Coerenza del file system, crash consistency e **Journaling** (write-ahead logging).

### Sicurezza e Controllo Accessi
- [[Sicurezza|Sicurezza nei Sistemi Operativi]]
  - *Micro-argomenti*: Autenticazione (utenti, gruppi, UID/GID) • Modelli di autorizzazione: DAC (Discretionary Access Control) vs MAC • Matrice degli accessi, Access Control List (ACL) e Capability • Permessi Unix standard (rwx per owner, group, others) • Bit speciali: SUID (SetUID), SGID, Sticky bit.

### Gestione della Memoria e Memoria Virtuale
- [[Memoria|Gestione della Memoria e Paginazione]]
  - *Micro-argomenti*: Binding (compilazione, caricamento, esecuzione) • TLB Miss vs Page Fault • Algoritmi di rimpiazzamento (MIN, FIFO, Anomalia di Belàdy, LRU, Second Chance / Orologio) • Località dei riferimenti, Working Set e Thrashing.

### CPU Scheduling e Risorse
- [[Scheduling|CPU Scheduling]] • [[Threads|Modelli di Thread]] • [[Algoritmo del banchiere|Allocazione Risorse e Deadlock]]
  - *Micro-argomenti*: Diagrammi di Gantt, algoritmi FCFS, SJF/SRTF, Round Robin, scheduling a priorità e real-time (Rate Monotonic, EDF) • Algoritmo del banchiere (stati safe/unsafe) e grafi di Holt.

---

## 🧪 Prova Pratica di Laboratorio (25% del Voto Finale)
*Svolgimento in ambiente GNU/Linux senza accesso a Internet; verifica pratica e discussione individuale.*

### Scripting di Shell e Automazione
- [[Shell scripting|Shell Scripting (Fondamenti)]]
  - *Micro-argomenti*: Filosofia Unix • Standard input/output/error (0, 1, 2) • Redirezioni (`<`, `>`, `>>`, `2>`, `&>`) • Pipe line (`|`) • Filtri essenziali: `grep`, `sed`, `awk`, `cut`, `sort`, `uniq`, `tr`, `find`, `xargs`.
- [[Bash|Bash Scripting Avanzato]]
  - *Micro-argomenti*: Sintassi script (`#!/bin/bash`) • Variabili d'ambiente e parametri posizionali (`$0`, `$1`, `$#`, `$@`) • Costrutti di controllo (`if`, `test`/`[[ ]]`, `case`, `for`, `while`) • Gestione exit code (`$?`) • Funzioni bash e subshell.

### Programmazione di Sistema in C (POSIX)
- [[C per i SO|Programmazione C di Sistema]]
  - *Micro-argomenti*: Gestione memoria dinamica (`malloc`, `free`, memory leak, puntatori) • Ciclo di vita dei processi POSIX: `fork()`, `exec*()`, `wait()` / `waitpid()` • Processi zombie e orfani • IPC nativa: pipe anonime (`pipe()`), FIFO (`mkfifo`), socket Unix • Gestione segnali: `signal()`, `sigaction()`, maschere di blocco.
- *Codici sorgente ed esempi pratici*: Cartella `C/Davoli/` e `C/Sciullo/`.

### Automazione e Scripting in Python
- [[Python scripting|Python Scripting per i Sistemi Operativi]]
  - *Micro-argomenti*: Interazione con il sistema operativo (`os`, `sys`, `pathlib`) • Esecuzione comandi esterni e cattura output (`subprocess`) • Elaborazione testi, file di log e regex (`re`) • Parsing argomenti CLI (`argparse`).

### Guida alla Prova Pratica e Temi d'Esame
- [[Prova pratica|Guida Completa alla Prova Pratica]]
  - *Micro-argomenti*: Casi studio d'esame tipici (Sciullo/Davoli) • Esercizi combinati (es. pipeline Shell + programma C + script Python di reportistica).

---

## ⚙️ Progetto di Gruppo (25% del Voto Finale)
*Progetto kernel didattico PandOS; lavoro a gruppi (max 4 studenti), consegne a fasi e colloquio finale.*

### Specifica e Fasi di PandOS
- [[PandOSsh|Specifiche di Progetto PandOS]]
  - *Fase 1*: Strutture dati del kernel (Process Control Block - PCB, code di priorità, ASID).
  - *Fase 2*: Nucleo del sistema operativo, gestione trap/interrupt hardware, scheduler round-robin o a priorità, primitive di sincronizzazione semaforica a livello kernel.
  - *Fasi successive*: Gestione memoria virtuale (supporto TLB, page table per processo, swap) e supporto I/O a dispositivi.
