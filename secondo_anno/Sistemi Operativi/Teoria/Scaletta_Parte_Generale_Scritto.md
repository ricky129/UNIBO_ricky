# 🎯 Panoramica della seconda parte dello scritto

## **`Esercizio g.1` (esercizio numerico/analitico)**
  - Scheduling di processi con diagrammi temporali/Gantt (monoprocessore e SMP, calcolo tempi di completamento e attesa).
  - Algoritmo del banchiere (verifica stato safe/unsafe, calcolo capitale minimo per prevenire deadlock).
  - Rilevamento deadlock con grafi di Holt / matrici di allocazione multirisorsa.
  - Memoria virtuale: calcolo del working set $W(t, \Delta)$ e identificazione del thrashing; confronto e simulazione di algoritmi di rimpiazzamento (MIN, FIFO, LRU, LIFO).
  - Strutture del file system (rappresentazione fisica inode ext2 con directory, file regolari, file speciali e link).
## **`Esercizio g.2` (domande teorico-critiche a risposta aperta)**
4 domande mirate che testano la comprensione architetturale profonda del sistema operativo, focalizzate su tradeoff, casi limite e motivazioni ingegneristiche (es. *perché LRU non si usa nei SO reali*, *perché il RAID non sostituisce il backup*, *perché la revoca nelle capability è più complessa che nelle ACL*).

---

# 🧭 Scaletta tematica dettagliata per moduli

## Modulo 1: gestione della memoria & memoria virtuale
*(Ricorrenza: presente in tutte le prove sia in `g.1` che in `g.2`)*

1. **Paginazione, segmentazione e MMU**:
   - Traduzione degli indirizzi logici/fisici, page table gerarchiche e page table entry (PTE).
   - Confronto **TLB miss** vs **page fault** (gestione hardware vs software/OS trap, overhead temporale).
   - Frammentazione interna (paginazione) vs frammentazione esterna (segmentazione).
   - Paginazione con segmentazione combinata.
2. **Algoritmi di rimpiazzamento pagine**:
   - Algoritmo ottimo (MIN/OPT), FIFO e **anomalia di Belàdy**.
   - LRU (least recently used) e proprietà di stack. *Perché LRU puro è impraticabile nei SO reali (overhead di aggiornamento hardware ad ogni accesso).*
   - Approssimazioni reali di LRU: **second chance (orologio)**, bit di riferimento, enhanced second chance (bit $R$ e $M$).
3. **Comportamento dinamico & thrashing**:
   - Modello di località dei riferimenti e **working set** $W(t, \Delta)$.
   - Condizione formale di **thrashing** ($\sum |W_i| > \text{frame disponibili}$) e crollo del throughput della CPU.
   - Risoluzione del thrashing: sospensione temporanea dei processi (swapping / scheduler a medio termine) vs terminazione forzata.
* 🔗 **Fonti e collegamenti nel vault**:
  - [[Teoria/Esercizi|Teoria/Esercizi.md]]: modelli di calcolo per working set, simulazione stringhe di riferimenti e paginazione.
  - [[Indice#File System e Organizzazione Dati|Indice.md — Sezione teoria generale]].

---

## Modulo 2: CPU scheduling & gestione dei processi
*(Ricorrenza: presente in circa il 60% degli esercizi `g.1` e frequente in `g.2`)*

1. **Algoritmi di scheduling per uniprocessore**:
   - **FCFS / FIFO**, **SJF / STF** (shortest job first) vs **SRTF** (shortest remaining time first - preemptive).
   - **Round robin (RR)**: dimensionamento del quanto di tempo $q$ (overhead di context switch per $q \to 0$; degenerazione in FIFO per $q \to \infty$).
   - Code a priorità, multilevel feedback queue e tecnica dell'**aging** per prevenire la starvation.
   - Inadeguatezza di scheduler non-preemptive o round robin puro per flussi multimediali real-time o processi I/O bound interattivi.
2. **Scheduling multiprocessore (SMP) e real-time**:
   - Esecuzione concorrente su macchine SMP con contesa di risorse e periferiche I/O condivise.
   - Scheduling periodico real-time: **Rate Monotonic (RM)** e condizione di schedulabilità (limite di Liu & Layland).
3. **Stati del processo e meccanica del kernel**:
   - Transizioni di stato (ready, running, blocked) e salvataggio dello stato nel **process control block (PCB)**.
   - Meccanismo di sospensione e riattivazione di processi in attesa di completamento I/O (device driver, interrupt hardware, risveglio).
   - Gestione della *ready queue* vuota e ruolo del processo idle/null.
* 🔗 **Fonti e collegamenti nel vault**:
  - [[Teoria/Architettura OS|Teoria/Architettura OS.md]]: dual-mode (user vs kernel), context switch, system call.
  - [[Teoria/Interrupt|Teoria/Interrupt.md]]: interrupt hardware, trap, IVT/IDT e routine di servizio.
  - [[domande_ristorante|Domande ristorante]]: ruolo del PCB, CPU scheduling e gestione code I/O.

---

## Modulo 3: deadlock & allocazione delle risorse
*(Ricorrenza: tema centrale alternativo per `g.1`; presente in `g.2`)*

1. **Condizioni di Coffman e modelli formali**:
   - Le 4 condizioni necessarie: mutua esclusione, hold and wait, no preemption, attesa circolare.
   - **Grafo di Holt (resource allocation graph)**: dimostrazione del perché un ciclo è condizione necessaria e sufficiente solo per risorse singole, mentre con risorse a istanze multiple è solo necessaria.
2. **Algoritmo del banchiere (Dijkstra)**:
   - Strutture dati: vettori *available*, matrici *max*, *allocation*, *need*.
   - Definizione rigorosa di **stato safe** (esistenza di una sequenza di terminazione sicura) e **stato unsafe**.
   - Procedura del SO quando una richiesta porta a uno stato unsafe (sospensione della richiesta).
   - Calcolo del capitale iniziale minimo per garantire la safe state.
* 🔗 **Fonti e collegamenti nel vault**:
  - [[concorrenza2526.pdf|lucidi/concorrenza2526.pdf]]: sezioni teoriche su deadlock, starvation e modelli di risorse.
  - [[domande_concorrenza|Domande concorrenza]]: condizioni di correttezza, deadlock e starvation.

---

## Modulo 4: file system & storage secondario
*(Ricorrenza: compare costantemente in `g.2` e come esercizio strutturale in `g.1`)*

1. **Metodi di allocazione & strutture dati su disco**:
   - **Allocazione contigua**: vantaggi (accesso sequenziale e diretto rapido) e casi d'uso ottimali (supporti read-only tipo CD/DVD, streaming), svantaggi (frammentazione esterna).
   - **Allocazione concatenata & FAT (file allocation table)**: la FAT in memoria centrale per evitare seek continui dei blocchi. Limiti di dimensione massima file.
   - **Allocazione indicizzata & inode Unix / ext2**:
     - Struttura dei blocchi: puntatori diretti, indiretto singolo, indiretto doppio, indiretto triplo.
     - Calcolo della dimensione massima teorica di un file su ext2/ext3.
     - Gestione dei link: hard link (`st_nlink`, problemi di conteggio orfano) vs symbolic link.
2. **Coerenza dei dati e affidabilità**:
   - **Journaling (write-ahead logging)**: modalità metadata-only vs full-journaling. Tipi di inconsistenze non risolvibili dal journaling (scritture parziali già flushate senza log o corruzioni hardware).
3. **Dischi e architetture RAID**:
   - Livelli fondamentali: **RAID 0** (striping), **RAID 1** (mirroring), **RAID 5** (striping con parità distribuita).
   - Calcolo della capacità utile netta e tolleranza ai guasti ($N-1$ dischi per RAID 5, minimo 3 dischi necessari).
   - Perché RAID non è un backup (non protegge da cancellazioni accidentali, malware o corruzioni logiche).
* 🔗 **Fonti e collegamenti nel vault**:
  - [[Teoria/File System|Teoria/File System.md]]: struttura dei descrittori inode, directory, blocchi disco e journaling.

---

## Modulo 5: protezione, sicurezza & meccanismi kernel
*(Ricorrenza: domande concettuali ricorrenti in `g.2`)*

1. **Matrice degli accessi & modelli di protezione**:
   - **ACL (access control list)**: associazione dei diritti all'oggetto.
   - **Capability list**: associazione dei diritti al soggetto/processo.
   - Confronto: complessità e tecniche di **revoca dei diritti** (facile per ACL, problematica per capability senza intermediari o crittografia).
2. **Autenticazione e cifratura password**:
   - Memorizzazione password con hash one-way.
   - Il meccanismo del **sale (salt)**: come previene gli attacchi a dizionario e le tabelle precalcolate (rainbow tables).
3. **Concorrenza a basso livello nel kernel**:
   - Necessità degli **spinlock** su kernel simmetrici multiprocessore (SMP) rispetto alla semplice disabilitazione degli interrupt (sufficiente solo in monoprocessore).
   - Differenza di potere espressivo tra message passing sincrono e asincrono.
* 🔗 **Fonti e collegamenti nel vault**:
  - [[Teoria/Sicurezza|Teoria/Sicurezza.md]]: modelli di sicurezza, matrice degli accessi, DAC/MAC, salt e hashing.
  - [[Indice|Indice.md]]: quadro completo delle prove d'esame e collegamenti trasversali.
