[[Indice|← Sistemi Operativi]]

> [!NOTE] Obiettivo didattico e d'esame
> Comprendere la struttura del kernel, le modalità operative del processore in dual-mode, il meccanismo delle chiamate di sistema con il relativo context switch, le tecniche di virtualizzazione, tra cui emulazione, virtualizzazione hardware e container, e i compromessi tra kernel monolitico, microkernel e architettura modulare.

# Modalità operative e protezione della CPU
I moderni sistemi operativi si basano sul supporto hardware per garantire protezione e isolamento tra processi utente e kernel.
## Funzionamento dual-mode
La CPU supporta almeno due diversi livelli di privilegio:
- **User mode**, o modalità utente: modalità a privilegi limitati in cui vengono eseguiti i processi utente standard. Le istruzioni critiche, come I/O diretto, disabilitazione degli interrupt e modifica dei registri di stato del processore come il registro di controllo della MMU, sono disabilitate.
- **Kernel mode**, o modalità supervisore: modalità ad accesso totale all'hardware e allo spazio di indirizzamento fisico, in cui viene eseguito il codice fidato del sistema operativo.
Il bit di protezione nel registro di stato del processore, detto PSW o *Program Status Word*, indica se la CPU sta operando in user mode o in kernel mode. Alla partenza, al boot, il processore è sempre inizializzato in **modalità kernel**; viene caricato il sistema operativo e, solo quando si cede il controllo a un processo utente, si commuta in modalità utente.

> [!example]- Caso d'esame: processori privi di istruzioni privilegiate, appello 2018-09-19, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto 2018-09-19, g.2d]]
>
> **Testo:**
> Esistono processori che non hanno istruzioni privilegiate per distinguere modo kernel e modo user. Quali conseguenze ci sono per i sistemi operativi?
>
> **Soluzione:**
> Senza supporto hardware per il dual-mode, come accade nei vecchi microprocessori quali l'Intel 8086 di MS-DOS o nei microcontrollori embedded più semplici, la CPU non può impedire al codice applicativo di eseguire operazioni critiche come accesso diretto ai dispositivi I/O, disabilitazione degli interrupt o modifica arbitraria della memoria. Di conseguenza:
> - non è possibile garantire isolamento né protezione reale tra processi utente e tra processi e kernel, poiché un bug o un programma malevolo può sovrascrivere il sistema operativo o bloccare l'intera macchina;
> - il sistema operativo si riduce in genere a sistemi mono-utente o a multitasking cooperativo senza memoria protetta, a meno di non rinunciare all'esecuzione nativa usando interpreti, bytecode o sandbox software per il codice utente.

## Transizione di modalità: system call e trap
Il passaggio da user mode a kernel mode avviene unicamente attraverso eventi hardware o istruzioni speciali:
1. **Interrupt hardware**: eventi asincroni generati da periferiche esterne, come il completamento di un'operazione I/O su disco o il timer.
2. **Trap ed eccezioni software**: eventi sincroni generati dalla CPU durante l'esecuzione del processo, come divisione per zero, page fault o overflow.
3. **Chiamate di sistema o system call**: istruzione speciale di trap software, come `sysenter`, `syscall` o `int 0x80` su architetture x86, mediante la quale un processo utente richiede un servizio al sistema operativo.
Il processore salva lo stato di esecuzione del processo: program counter, registri e PSW, imposta la modalità su *kernel mode* e salta alla routine di gestione indicata nella tabella dei vettori di interruzione.

> [!example]- Caso d'esame: perché una system call non è una normale chiamata di funzione, appello 2019-07-15, esercizio g.2a
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto 2019-07-15, g.2a]]
>
> **Testo:**
> Perché una system call non può essere implementata come una normale chiamata di funzione ad un indirizzo del kernel?
>
> **Soluzione:**
> Una normale chiamata a funzione, come `CALL` o `JAL`, non modifica il livello di privilegio della CPU né i permessi della MMU:
> - il codice eseguito rimarrebbe in *user mode* e non potrebbe eseguire istruzioni privilegiate né accedere alle pagine di memoria protette riservate al kernel, sollevando un'eccezione di protezione;
> - permettere a un programma utente di saltare a un indirizzo arbitrario del kernel violerebbe la sicurezza del sistema: l'istruzione di *trap*, come `syscall`, `sysenter` o `ecall`, forza invece l'ingresso controllato solo attraverso i punti di ingresso definiti nella tabella dei vettori del kernel.

# Architetture del kernel a confronto
I sistemi operativi differiscono profondamente su quali funzionalità risiedono nello spazio di indirizzamento del kernel e quali risiedono a livello utente.
## Kernel monolitico: Linux
- **Struttura**: il sistema operativo è compilato come un unico programma eseguito per intero in **kernel mode**. Tutti i sottosistemi fondamentali, cioè gestore dei processi, scheduler, memoria virtuale, file system, stack di rete e device driver, condividono la medesima area di indirizzamento in memoria.
- **Vantaggi**: massime prestazioni, perché le chiamate tra moduli interni avvengono tramite chiamata a funzione diretta (`CALL`), senza commutazione di contesto né overhead IPC.
- **Svantaggi e rischi**: minore tolleranza ai guasti, perché se un driver o un modulo presenta un bug o solleva un `Segmentation Fault` o un `Kernel Panic`, l'intero sistema operativo collassa.
- **Moduli dinamici**: i sistemi monolitici moderni come Linux supportano i moduli caricabili a caldo, detti kernel module con estensione `.ko`, che tuttavia vengono caricati direttamente nello spazio di memoria kernel.

> [!example]- Caso d'esame: ricompilazione di un kernel Linux specifico, appello 2019-02-14, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto 2019-02-14, g.2d]]
>
> **Testo:**
> I sorgenti del sistema operativo Linux possono essere scaricati e il kernel può essere ricompilato. In quali casi pensate sia necessario compilare un kernel specifico?
>
> **Soluzione:**
> Ricompilare un kernel su misura rispetto a quello generico delle distribuzioni è necessario quando:
> - si lavora su **sistemi embedded** o con risorse limitate, come RAM o memoria flash ridotte, per escludere tutti i driver, sottosistemi e file system non necessari;
> - occorre effettuare una **cross-compilazione** per una specifica scheda o architettura hardware, ad esempio ARM o RISC-V dedicata, con il relativo device tree;
> - si vogliono attivare funzionalità o patch non abilitate nei binari standard, come il kernel *real-time* `PREEMPT_RT`, opzioni di debugging, strumentazione o driver sperimentali;
> - si costruisce un kernel minimale per ambienti virtualizzati, container speciali o sistemi ad alta sicurezza con superficie d'attacco ridotta.

> [!example]- Caso d'esame: uso degli spinlock nei kernel SMP e in Linux, appelli 2017-05-29 e 2019-01-15, esercizi g.2b e g.2a
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-05-29-testo.pdf|scritto 2017-05-29, g.2b]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto 2019-01-15, g.2a]]
>
> **Testo:**
> - *2017-05-29, g.2b*: Perché è necessario usare spinlock in sistemi multiprocessore per implementare kernel di tipo simmetrico (SMP)?
> - *2019-01-15, g.2a*: Ci sono spinlock (strutture di sincronizzazione simili al `Test&Set`) nel kernel Linux? Perché?
>
> **Soluzione:**
> Sì, il kernel Linux usa ampiamente gli **spinlock** basati su istruzioni atomiche hardware come `Test&Set` o `Compare&Swap`. Nei sistemi monoprocessore bastava disabilitare gli interrupt per proteggere brevi sezioni critiche del kernel; in un kernel **SMP**, *Symmetric Multiprocessing*, invece, la disabilitazione degli interrupt agisce solo sul core locale e non impedisce ad altre CPU di accedere contemporaneamente alle stesse strutture dati condivise del kernel.
> Gli spinlock garantiscono la mutua esclusione tra core diversi per attese molto brevi, e sono inoltre indispensabili negli *interrupt handler*, dove in contesto atomico non è possibile sospendere l'esecuzione su un semaforo o mutex bloccante perché non esiste un processo da mettere in coda; se la struttura è condivisa con una ISR, lo spinlock viene combinato con la disabilitazione locale degli interrupt.

## Microkernel: Minix, Mach e QNX
- **Struttura**: il kernel viene ridotto al minimo indispensabile per garantire la sicurezza del sistema: gestione dei thread e dei processi a basso livello, gestione minima degli interrupt e meccanismo fondamentale di comunicazione tramite *message passing*.
- **Separazione tra politica e meccanismo**: i servizi di livello superiore, come file system, stack di rete, gestione delle periferiche e device driver, vengono eseguiti nello spazio utente come processi o task indipendenti; il dialogo tra componenti avviene tramite scambio esplicito di messaggi mediato dal microkernel.
- **Vantaggi**: elevata affidabilità, manutenibilità e sicurezza; se un server di file system o un driver di periferica va in crash, può essere riavviato dal sistema operativo senza che il kernel collassi.
- **Svantaggi**: overhead prestazionale, perché ogni operazione che richiede il dialogo tra driver e file system comporta molteplici passaggi di contesto: `User → Kernel → Driver in User Space → Kernel → User`.
![[Architettura OS_image.png]]

> [!example]- Caso d'esame: vantaggi e limiti dei microkernel, appello 2019-05-18, esercizio g.2c
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto 2019-05-18, g.2c]]
>
> **Testo:**
> Un sistema operativo a microkernel è più flessibile, più affidabile ma meno efficiente di un kernel monolitico. Spiegare brevemente il motivo delle tre affermazioni.
>
> **Soluzione:**
> - **Più flessibile**: quasi tutti i servizi, tra cui driver, file system e stack di rete, sono processi server separati in user space e possono essere aggiunti, aggiornati, sostituiti o configurati dinamicamente senza modificare né ricompilare il nucleo.
> - **Più affidabile**: poiché driver e server girano con privilegi ridotti in spazi di indirizzamento isolati, un errore o il crash di un componente non provoca un kernel panic dell'intero sistema ma consente di riavviare il singolo server.
> - **Meno efficiente**: mentre in un kernel monolitico i sottosistemi comunicano con semplici chiamate dirette di funzione nello stesso spazio di indirizzamento, in un microkernel ogni interazione richiede scambio esplicito di messaggi IPC e ripetuti passaggi di contesto tra user mode e kernel mode.

## Sottosistemi d'ambiente: Windows e WSL
- Nei sistemi con architettura modulare o ibrida come Windows NT, sopra il kernel risiedono i **sottosistemi d'ambiente** che forniscono l'interfaccia di programmazione all'applicazione.
- Ad esempio, **WSL 1**, *Windows Subsystem for Linux*, traduceva direttamente le system call Linux nelle corrispondenti chiamate native del kernel Windows NT, senza eseguire un kernel Linux reale.
# Virtualizzazione ed emulazione
La virtualizzazione permette di eseguire più sistemi operativi contemporaneamente su una medesima macchina fisica.
## Tipologie di macchine virtuali
- **Process Virtual Machine**, o PVM: virtualizzazione a livello di processo, che consente a una singola applicazione di essere eseguita su una piattaforma diversa, come nel caso della Java Virtual Machine.
- **Kernel Virtual Machine o System Virtual Machine**, o KVM: virtualizzazione completa a livello di sistema operativo, in cui viene emulato l'intero hardware, comprendente CPU, bus, controller, memoria e timer, permettendo l'avvio di un intero sistema guest.
## QEMU e tecniche di esecuzione
- **Traduzione dinamica a blocchi**, o *dynamic binary translation*: QEMU traduce le istruzioni binarie dell'architettura guest in istruzioni native dell'architettura host raggruppate in blocchi, conservando i blocchi tradotti in cache per velocizzare le esecuzioni successive.
- **Accelerazione hardware con KVM**: su Linux, tramite il flag `--enable-kvm`, le istruzioni della macchina virtuale vengono eseguite direttamente sulla CPU fisica sfruttando i moduli di virtualizzazione hardware Intel VT-x o AMD-V, garantendo prestazioni quasi native. Senza il flag `--enable-kvm` non si sfrutta l'accelerazione dell'host, consentendo l'emulazione software completa di processori eterogenei, ad esempio per emulare un'architettura RISC-V o ARM su un processore x86_64.
- **QEMU system mode vs process mode**: in *system mode*, con `qemu-system-x86_64`, QEMU emula l'intero computer ed è molto efficiente se assistito da istruzioni I/O virtuali; in *user/process mode*, con `qemu-x86_64`, traduce al volo solo i binari a livello utente.
## Sistemi embedded e BusyBox
Nelle distribuzioni Linux minimali ed embedded lo strumento standard è **BusyBox**:
- combina versioni compatte e leggere di numerosissime utilità standard Unix, come `ls`, `sh`, `cp` e `cat`, in un **unico eseguibile binario**;
- tutti i comandi del sistema nel filesystem sono semplici collegamenti simbolici che puntano a questo singolo binario, ad esempio `/bin/ls -> /bin/busybox`;
- all'avvio, BusyBox legge `argv[0]` per determinare quale comando deve emulare.
## Creazione di dischi virtuali
Per sperimentare con sistemi operativi o file system virtualizzati, è possibile creare immagini disco sparse con il comando `truncate`:
```bash
# Crea un'immagine disco 'sparsa' di 4 Gigabyte (occupa blocchi fisici solo al momento della scrittura)
truncate -s 4G disk
```
# Codice sorgente di laboratorio
> [!example]- Processi, pipe, I/O multiplexing e architettura del kernel
> - [[cow.c|cow.c]]: dimostrazione pratica del meccanismo **Copy-On-Write** durante la `fork()`.
> - [[pipe0.c|pipe0.c]]: esempio introduttivo di comunicazione anonima via `pipe`.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/C/Davoli/20251127/pipe.c|pipe.c]]: comunicazione IPC tra processi coordinati.
> - [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Laboratorio/studio/pipe.c|studio/pipe.c]]: gestione file descriptor e pipe tra padre e figlio.
> - [[pipe_ls_sort.c|pipe_ls_sort.c]]: implementazione della pipeline Unix `ls | sort` tramite `fork()` e redirezione con `dup2()`.
> - [[mergepipe.c|mergepipe.c]]: fusione di canali pipe multipli.
> - [[redirezione_stdout.c|redirezione_stdout.c]]: redirezione dello standard output tramite `dup2()`.
> - [[multiplexer.c|multiplexer.c]]: multiplexing di I/O sincrono con chiamate di sistema `select()` o `poll()`.
> - [[nonno.c|nonno.c]]: relazioni di parentela e gerarchie padre-figlio-nipote.
> - [[test.c|test.c]]: test di sistema su chiamate kernel.
> - [[hw.c|hw.c]]: programma C minimale a basso livello.

# Domande di ripasso collegate
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_ristorante.md|Domande di teoria generale: architettura OS, kernel, system call e interrupt]]
