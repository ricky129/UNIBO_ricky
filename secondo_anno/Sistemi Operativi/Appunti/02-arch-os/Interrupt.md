[[Indice|← Sistemi Operativi]]

# Interrupt, Trap e Gestione dell'Hardware

> [!NOTE] Obiettivo didattico e d'esame
> Comprendere il ciclo di vita dell'interrupt, la distinzione tra eventi sincroni (trap) ed asincroni (interrupt hardware), la struttura dell'Interrupt Handler, il ruolo della tabella dei vettori (IVT/IDT), il Direct Memory Access (DMA) e le modalità di interazione tra CPU e memoria/dispositivi.

---

## 1. Definizione e Meccanismo Generale

L'**interrupt** è un meccanismo hardware fondamentale che permette l'interruzione del normale ciclo di fetch-decode-execute della CPU per rispondere tempestivamente a eventi asincroni o prioritari, consentendo una gestione efficiente e reattiva delle risorse del calcolatore.

> [!example]- Caso d'esame: efficienza portata dagli interrupt — Appello 2019-09-13 (g.2a)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto-2019-09-13 (g.2a)]]
>
> **Testo:**
> Perché l'invenzione degli interrupt ha reso i sistemi operativi più efficienti?
>
> **Soluzione:**
> Senza interrupt la CPU dovrebbe interrogare continuamente i registri di stato delle periferiche (*polling* / attesa attiva) sprecando cicli di calcolo in attesa di operazioni I/O lente di ordini di grandezza rispetto al processore. Con gli interrupt, invece, la CPU avvia l'operazione sul controller e può eseguire immediatamente codice utile di altri processi: sarà l'hardware a notificarla in modo asincrono solo al completamento dell'I/O o allo scadere di un timer, abilitando così la multiprogrammazione e il time-sharing.

### Differenza Fondamentale: Interrupt vs Trap
- **Interrupt Hardware (Asincrono)**:
  - Generato da una sorgente esterna al processore (un controller di periferica, una scheda di rete, il timer hardware di sistema).
  - È totalmente indipendente dall'istruzione che la CPU sta attualmente eseguendo.
  - Può avvenire in qualsiasi istante.
- **Trap / Eccezione Software (Sincrona)**:
  - Generata internamente alla CPU come conseguenza diretta dell'esecuzione di una specifica istruzione.
  - Esempi: divisione per zero, accesso a un indirizzo di memoria non mappato (*Page Fault* o violazione di segmento), istruzione privilegiata tentata in User Mode, o richiesta volontaria di servizio del kernel tramite chiamata a *System Call* (`syscall`/`int`).

---

## 2. Sequenza di Gestione di un Interrupt

Quando si verifica un interrupt, l'hardware e il sistema operativo cooperano attraverso i seguenti passaggi rigorosi:

```
[Periferica / Timer] 
        │ (Invia segnale elettrico)
        ▼
[Interrupt Request (IRQ)] ──► [CPU riceve il segnale a fine ciclo istruzione]
                                       │
        ┌──────────────────────────────┴──────────────────────────────┐
        ▼                                                             ▼
1. Salva PC, PSW e registri essenziali               2. Commuta CPU in Kernel Mode
        │                                                             │
        └──────────────────────────────┬──────────────────────────────┘
                                       ▼
        3. Identifica sorgente (Interrupt Vector Table / IDT)
                                       │
                                       ▼
        4. Salta all'indirizzo dell'Interrupt Handler (ISR)
                                       │
                                       ▼
        5. Esegue la routine di servizio (lettura dati dal controller)
                                       │
                                       ▼
        6. Esegue istruzione di ritorno (IRET) ──► Ripristino stato processo
```

![[Interrupt_image.png]]

### Dettaglio dei Passaggi:
1. **Interrupt Request (IRQ)**: Il controller della risorsa (es. disco, rete, tastiera) invia un segnale di richiesta di interrupt al processore attraverso il bus di controllo.
2. **Sospensione del Processo**: Al termine del ciclo di clock dell'istruzione corrente, la CPU rileva l'interrupt e sospende temporaneamente il processo in esecuzione.
3. **Salvataggio dello Stato Minimo**:
   - Prima di saltare alla routine, la CPU salva automaticamente almeno il **Program Counter (`$PC`)** (l'indirizzo dell'istruzione successiva da eseguire) e il registro di stato del processore (**`$PSW`** - flag di condizione e bit di privilegio).
   - L'handler salverà poi sullo stack del kernel i registri generali utilizzati dalla routine per non alterare i calcoli del processo utente interrotto.
4. **Vettore di Interruzione (IVT / IDT)**:
   - Ogni tipo di interrupt è associato a un indice univoco. La CPU consulta la **Interrupt Vector Table (IVT)** o **Interrupt Descriptor Table (IDT)**, una tabella allocata in memoria RAM che mappa ciascun numero di interrupt all'indirizzo fisico della routine di gestione.
5. **Esecuzione dell'Interrupt Handler (ISR - Interrupt Service Routine)**:
   - Il codice del sistema operativo entra in esecuzione come handler, effettua le operazioni necessarie (es. legge il byte dal controller, gestisce lo stato di I/O o risveglia un processo bloccato nella coda *Ready*).
6. **Invisibilità per il Processo Utente**:
   - Dal punto di vista del processo utente, l'interrupt è completamente trasparente ed invisibile: l'unico effetto rilevabile è un eventuale allungamento del tempo di esecuzione complessivo (*wall-clock time*).
   - L'avvicendamento dei processi (*scheduling*) e il passaggio da uno stato all'altro (Running $\to$ Blocked o Waiting $\to$ Ready) sono guidati principalmente dagli interrupt.

> [!example]- Caso d'esame: sospensione dei processi in attesa di I/O — Appello 2021-05-26 (g.2b)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto-2021-05-26 (g.2b)]]
>
> **Testo:**
> Come fa il sistema operativo a sospendere i processi che sono in attesa del completamento di una richiesta di I/O?
>
> **Soluzione:**
> Quando un processo esegue un'operazione di I/O, invoca una **system call** (trap sincrona verso il kernel). Il gestore del sistema operativo:
> 1. salva il contesto corrente del processo (PC, PSW e registri) nel suo *Process Control Block* (PCB);
> 2. invia il comando al device driver/controller della periferica per avviare l'operazione;
> 3. cambia lo stato del processo da *Running* a *Blocked/Waiting* e accoda il suo PCB nella **coda di attesa (waiting queue)** associata allo specifico dispositivo o evento;
> 4. invoca lo scheduler/dispatcher per assegnare la CPU a un altro processo presente nella *ready queue*.
> Al termine dell'operazione hardware, il controller invierà un **interrupt** alla CPU: l'ISR sposterà quindi il PCB dalla coda di attesa del dispositivo alla *ready queue*.

---

## 3. Mascheramento e Code di Interrupt

- **Interrupt Mascherabili**: La maggior parte degli interrupt può essere temporaneamente disabilitata (mascherata) impostando un flag specifico nel registro PSW della CPU (es. istruzioni `cli` - *clear interrupt* e `sti` - *set interrupt* in x86).
  - Serve per consentire al kernel di eseguire porzioni di codice critiche a bassissimo livello senza essere interrotto.
- **Interrupt Non Mascherabili (NMI - Non-Maskable Interrupt)**:
  - Linea speciale di interrupt che la CPU non può ignorare. Viene riservata a condizioni di emergenza o guasti catastrofici dell'hardware (es. errori di parità della memoria RAM, surriscaldamento critico, anomalie gravi dell'alimentazione).
- **Accodamento e Priorità**:
  - Se un nuovo interrupt si presenta mentre la CPU sta già eseguendo un handler, gli interrupt vengono accodati o gestiti in base a livelli di priorità prefissati.
  - La risorsa che in un moderno sistema operativo genera il volume e la frequenza più elevata di interrupt è la **scheda di interfaccia di rete (NIC)**.

---

## 4. Comunicazione con le Periferiche: DMA e Memory-Mapped I/O

Per scambiare dati tra i dispositivi e la memoria centrale (RAM), esistono diverse architetture:

### Programmed I/O vs Direct Memory Access (DMA)
- **Programmed I/O (Senza DMA)**:
  - Il processore controlla direttamente ogni singolo trasferimento. Quando un blocco di dati viene letto da disco nel buffer del controller, la CPU deve leggere i dati dal controller e copiarli nella RAM parola per parola.
  - Questo impegna la CPU al 100% durante i trasferimenti di massa, degradando drasticamente le prestazioni.
- **DMA (Direct Memory Access)**:
  - Il controller della periferica (o un controller DMA dedicato) dialoga ed effettua trasferimenti di blocchi direttamente con la **memoria RAM**, senza l'intervento della CPU.
  - La CPU si limita a programmare il controller DMA indicando: indirizzo di partenza in RAM, numero di byte da trasferire e direzione (lettura/scrittura).
  - La CPU può quindi continuare ad eseguire altri processi in contemporanea; al termine del trasferimento complessivo del blocco, il DMA invia **un singolo interrupt** alla CPU.

### Memory-Mapped I/O vs I/O Mappato su Porte
- **Memory-Mapped I/O (Dispositivi mappati in memoria)**:
  - I registri di controllo e i buffer dati del dispositivo sono mappati direttamente all'interno dello spazio di indirizzamento della memoria centrale.
  - La CPU interagisce con la periferica usando le normali istruzioni di memoria (`LOAD`, `STORE`), come ad esempio avviene per il frame buffer video delle schede grafiche.
  - Semplifica le istruzioni della CPU ma richiede attenta sincronizzazione e disabilitazione del caching su quelle pagine di memoria.

### Struttura della Memoria e Dispositivi di Memoria Secondaria
- La memoria **RAM** (insieme ai registri del processore) è l'unico spazio di memoria a cui la CPU può accedere direttamente tramite il bus dati e istruzioni.
- **Memorie di massa SSD (Flash)**:
  - Funzionano con una geometria asimmetrica: la **lettura** e la programmazione avvengono a livello di singoli **blocchi/pagine** (es. 4 KB), mentre la **cancellazione** può avvenire unicamente a **banchi** (*erase blocks*, composti da decine o centinaia di pagine).
