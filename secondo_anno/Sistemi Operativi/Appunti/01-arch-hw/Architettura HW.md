# Modello di Von Neumann
Un calcolatore è composto da un processore, dalla memoria principale e dai dispositivi di input/output, collegati tramite un bus. Nel modello di Von Neumann, dati e istruzioni sono conservati nella stessa memoria.
- **CPU, Central Processing Unit**: esegue le istruzioni del programma. L'unità di controllo coordina le operazioni, mentre l'unità aritmetico-logica esegue calcoli e operazioni logiche. I registri conservano temporaneamente dati e stato dell'esecuzione.
- **Memoria principale**: contiene programmi e dati in uso. È accessibile direttamente dal processore tramite il bus e si legge o scrive con istruzioni di memoria.
- **Bus**: collega CPU, memoria e controller, trasportando le informazioni necessarie per le operazioni.

# Dispositivi, controller e driver
Un dispositivo fisico è gestito da un **controller**, che ne governa il funzionamento e presenta al processore un'interfaccia di registri:
- i registri di **comando** ricevono l'operazione da eseguire e i relativi parametri;
- i registri di **stato** indicano se l'operazione è in corso, terminata o in errore;
- il buffer locale del controller conserva temporaneamente i dati trasferiti.

Il **device driver** è il componente software del sistema operativo che conosce il controller specifico e traduce le richieste di I/O in comandi comprensibili dal dispositivo. Il sistema operativo accoda le richieste e il driver interagisce con il controller; i processi utente non accedono direttamente ai registri hardware.

In forma schematica:
`processo → richiesta al sistema operativo → device driver → controller → dispositivo`

Il completamento dell'operazione può essere rilevato tramite polling oppure notificato da un interrupt. Per trasferimenti di blocchi, il DMA permette al controller di scambiare dati direttamente con la memoria principale. Per i dettagli su interrupt, DMA e memory-mapped I/O, vedi [[Interrupt]].

# Memoria e protezione
Il processore accede direttamente ai registri e alla RAM; le periferiche comunicano invece tramite i rispettivi controller. Nei sistemi protetti, le istruzioni di I/O e l'accesso alla memoria sono controllati dall'hardware: i processi utente richiedono i servizi del kernel tramite system call, mentre la MMU traduce e protegge gli indirizzi di memoria.

Per dual-mode, system call, kernel e MMU, vedi [[Architettura OS]].

# Domande di ripasso collegate
- [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/Domande/domande_ristorante.md|Hardware, architettura di Von Neumann, CPU, bus, controller, registri e driver]]
