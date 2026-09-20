Date: February 25, 2026
Prof: Davoli
Created by: Riccardo Marchesini
Last updated time: March 4, 2026 11:21 AM

Sottosistema d’ambiente (soprattutto Windows): micro-kernel con system calls che fornisce un ambiente per l’esecuzione dei programmi. e.g., il sottosistema wsl traduce le sue system call in system call di linux.

kernel monolitico (esempio: Linux): il S.O. è un unico eseguibile non modulare, tutto il codice del kernel è eseguito in kernel mode. Anche eventuali moduli vanno a vivere in un’unica area di indirizzamento di memoria. Se c’è un segmentation fault crasha tutto il sistema.

Minix: kernel diviso in task che prendono le richieste dai moduli esterni. il dialogo tra politica e meccanismi è dato dai driver tramite message passing.

![image.png](Architettura%20OS/image.png)

Nella virtualizzazione le istruzioni possono essere mandate direttamente all’hardware o tradotte dalla macchina virtuale.

pvm: processo. kvm: sistema.

Qemu traduce il codice a blocchi, tenendo in cache dei blocchi riutilizzabili. Qemu in modalità di sistema è molto più veloce che in modalità processo. Usa le istruzioni di I/O virtuali di Qemu al posto di tradurle.

busybox: eseguibile di virtualizzazione dei sistemi embedded. Tutti i comandi del sistema sono symbolic links a questo eseguibile e.g., .`/busybox_{architettura} ls`.

Su qemu se tolgo la flag —enable-kvm non uso più il kernel della mia macchina host, non uso l’accelerazione hardware, quindi posso emulare sistemi per due processori diversi.

`truncate` per creare un disco virtuale su Linux.

```bash
truncate -s 4G disk
```

crea un disco vuoto di 4G chiamato ‘disk’.