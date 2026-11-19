[[Indice|← Sistemi Operativi]]

# Architettura del Sistema Operativo

> [!NOTE] Obiettivo didattico e d'esame
> Comprendere la struttura del kernel, le modalità operative del processore (dual-mode), il meccanismo delle chiamate di sistema (system call) con relativo context switch, le tecniche di virtualizzazione (emulazione, virtualizzazione hardware, container) e i tradeoff tra kernel monolitico, microkernel e modulare.

---

## 1. Modalità Operative e Protezione della CPU

I moderni sistemi operativi si basano sul supporto hardware per garantire protezione ed isolamento tra processi utente e kernel.

### Dual-Mode Operation
La CPU supporta almeno due diversi livelli di privilegio:
- **User Mode (Modalità Utente)**: modalità a privilegi limitati in cui vengono eseguiti i processi utente standard. Le istruzioni critiche (I/O diretto, disabilitazione degli interrupt, modifica dei registri di stato del processore come il registro di controllo della MMU) sono disabilitate.
- **Kernel Mode (Supervisor / Privileged Mode)**: modalità ad accesso totale all'hardware e allo spazio di indirizzamento fisico. Viene eseguito il codice fidato del sistema operativo.

Il bit di protezione nel registro di stato del processore (**PSW** o *Program Status Word*) indica se la CPU sta operando in user mode o in kernel mode.
Alla partenza (boot) il processore è sempre inizializzato in **modalità kernel**; viene caricato il SO e, solo quando si cede il controllo a un processo utente, si commuta in modalità utente.

### Transizione di Modalità: System Call e Trap
Il passaggio da User Mode a Kernel Mode avviene unicamente attraverso eventi hardware o istruzioni speciali:
1. **Interrupt hardware**: eventi asincroni generati da periferiche esterne (es. completamento I/O disco, timer).
2. **Trap / Eccezioni software**: eventi sincroni generati dalla CPU durante l'esecuzione del processo (es. divisione per zero, page fault, overflow).
3. **Chiamate di Sistema (System Call)**: istruzione speciale di trap software (es. `sysenter`, `syscall`, `int 0x80` su architetture x86) mediante la quale un processo utente richiede un servizio al sistema operativo.

Il processore salva lo stato di esecuzione del processo (PC, registri, PSW), imposta la modalità su *kernel mode* e salta alla routine dell'interrupt/system call handler indicata nella tabella dei vettori di interruzione.

---

## 2. Architetture del Kernel a Confronto

I sistemi operativi differiscono profondamente su quali funzionalità risiedono nello spazio di indirizzamento del kernel e quali risiedono a livello utente.

### Kernel Monolitico (es. Linux)
- **Struttura**: Il sistema operativo è compilato come un unico grande programma eseguito per intero in **kernel mode**. Tutti i sottosistemi fondamentali (gestore dei processi, scheduler, memoria virtuale, file system, stack di rete, device driver) condividono la medesima area di indirizzamento di memoria.
- **Vantaggi**:
  - Massime prestazioni: le chiamate tra moduli interni avvengono per chiamata a funzione diretta (`CALL`), senza commutazione di contesto o overhead IPC.
- **Svantaggi e Rischi**:
  - Minore tolleranza ai guasti: se un driver o un modulo presenta un bug o solleva un `Segmentation Fault` (o `Kernel Panic`), l'intero sistema operativo collassa.
- **Moduli dinamici**: I sistemi monolitici moderni (come Linux) supportano i *moduli caricabili a caldo* (Kernel Modules - `.ko`), che tuttavia vengono caricati direttamente nello spazio di memoria kernel.

### Microkernel (es. Minix, Mach, QNX)
- **Struttura**: Il kernel viene ridotto al minimo indispensabile per garantire la sicurezza del sistema: gestione dei thread/processi a basso livello, gestione minima degli interrupt e meccanismo fondamentale di comunicazione (*Message Passing*).
- **Separazione Politica vs Meccanismo**:
  - I servizi di livello superiore (File System, Network stack, Gestione periferiche e Device Driver) vengono eseguiti nello spazio utente (*User Space*) come processi/task indipendenti.
  - Il dialogo tra componenti avviene tramite scambio esplicito di messaggi mediato dal microkernel.
- **Vantaggi**:
  - Elevata affidabilità, manutenibilità e sicurezza: se un server di file system o un driver di periferica crasha, può essere riavviato dal sistema operativo senza che il kernel collassi.
- **Svantaggi**:
  - Overhead prestazionale: ogni operazione che richiede il dialogo tra driver e file system comporta molteplici passaggi di contesto (User $\to$ Kernel $\to$ Driver in User Space $\to$ Kernel $\to$ User).

![[Architettura OS_image.png]]

### Sottosistemi d'Ambiente (es. Windows, WSL)
- Nei sistemi con architettura modulare/ibrida (come Windows NT), sopra il kernel risiedono i **sottosistemi d'ambiente** che forniscono l'interfaccia di programmazione (API) all'applicazione.
- Ad esempio, **WSL 1 (Windows Subsystem for Linux)** traduceva direttamente le system call Linux nelle corrispondenti chiamate native del kernel Windows NT, senza eseguire un kernel Linux reale.

---

## 3. Virtualizzazione ed Emulazione

La virtualizzazione permette di eseguire più sistemi operativi contemporaneamente su una medesima macchina fisica.

### Tipologie di Macchine Virtuali
- **Process Virtual Machine (PVM)**: virtualizzazione a livello di processo. Consente a una singola applicazione di essere eseguita su una piattaforma diversa (es. Java Virtual Machine - JVM).
- **Kernel Virtual Machine / System Virtual Machine (KVM)**: virtualizzazione completa a livello di sistema operativo. Viene emulato l'intero hardware (CPU, bus, controller, memoria, timer), permettendo a un intero sistema guest di avviarsi.

### QEMU e Tecniche di Esecuzione
- **Traduzione a Blocchi (Dynamic Binary Translation)**:
  - QEMU traduce le istruzioni binarie dell'architettura guest in istruzioni native dell'architettura host raggruppate in blocchi, conservando i blocchi tradotti in cache per velocizzare le esecuzioni successive.
- **Accelerazione Hardware (KVM - Kernel-based Virtual Machine)**:
  - Su Linux, tramite il flag `--enable-kvm`, le istruzioni della macchina virtuale vengono eseguite direttamente sulla CPU fisica sfruttando i moduli di virtualizzazione hardware (Intel VT-x / AMD-V), garantendo prestazioni quasi native.
  - Senza il flag `--enable-kvm` non si sfrutta l'accelerazione dell'host, consentendo l'emulazione software completa di processori eterogenei (es. emulare un'architettura RISC-V o ARM su un processore x86_64).
- **QEMU System Mode vs Process Mode**:
  - *System mode* (`qemu-system-x86_64`): emula l'intero computer. Molto efficiente se assistito da istruzioni I/O virtuali.
  - *User/Process mode* (`qemu-x86_64`): traduce al volo solo i binari a livello utente.

### Sistemi Embedded e BusyBox
- Nelle distribuzioni Linux minimali ed embedded, lo strumento standard è **BusyBox**:
  - Combina versioni compatte e leggere di numerosissime utilità standard Unix (es. `ls`, `sh`, `cp`, `cat`) in un **unico eseguibile binario**.
  - Tutti i comandi del sistema nel filesystem sono semplici **collegamenti simbolici (symlink)** che puntano a questo singolo binario (es. `/bin/ls -> /bin/busybox`).
  - All'avvio, BusyBox legge `argv[0]` per determinare quale comando deve emulare.

### Creazione di Dischi Virtuali
Per sperimentare con sistemi operativi o file system virtualizzati, è possibile creare immagini disco sparse con il comando `truncate`:

```bash
# Crea un'immagine disco 'sparsa' di 4 Gigabyte (occupa blocchi fisici solo al momento della scrittura)
truncate -s 4G disk
```

---

## 4. File di Codice Sorgente Collegati (Laboratorio)

> [!example] Processi, pipe, I/O multiplexing e architettura del kernel
> - [[cow.c|cow.c]] — Dimostrazione pratica del meccanismo **Copy-On-Write (COW)** durante la `fork()`.
> - [[pipe0.c|pipe0.c]] — Esempio introduttivo di comunicazione anonima via `pipe`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/pipe.c|pipe.c]] — Comunicazione IPC tra processi coordinati.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/studio/pipe.c|studio/pipe.c]] — Gestione file descriptor e pipe tra padre e figlio.
> - [[pipe_ls_sort.c|pipe_ls_sort.c]] — Implementazione della pipeline unix (`ls | sort`) tramite `fork` e redirezione con `dup2`.
> - [[mergepipe.c|mergepipe.c]] — Fusione di canali pipe multipli.
> - [[redirezione_stdout.c|redirezione_stdout.c]] — Redirezione dello standard output tramite `dup2`.
> - [[multiplexer.c|multiplexer.c]] — Multiplexing di I/O sincrono con chiamate di sistema `select()` o `poll()`.
> - [[nonno.c|nonno.c]] — Relazioni di parentela e gerarchie padre-figlio-nipote.
> - [[test.c|test.c]] — Test di sistema su chiamate kernel.
> - [[hw.c|hw.c]] — Programma C minimale a basso livello.
