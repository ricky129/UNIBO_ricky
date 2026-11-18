# 🎯 Panoramica della seconda parte dello scritto

## `Esercizio g.1`: esercizio numerico/analitico

1. **Scheduling di processi e diagrammi di Gantt**:
   - Tracciamento temporale su sistemi monoprocessore e multiprocessore SMP, calcolo dei tempi di completamento e attesa, equivalenza tra Round Robin e priorità statica o FIFO, e verifica di schedulabilità real-time con Rate Monotonic.
   - 🔗 Fonti teoriche: [[Lucidi/03-scheduling.pdf|Lucidi: Modulo 3: Scheduling]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
   - 📝 Esempi nelle prove d'esame: [[Prove/2. scritto-2018-01-22-testo.pdf|scritto 2018-01-22]], [[Prove/2. scritto-2018-05-28-testo.pdf|scritto 2018-05-28]], [[Prove/2. scritto-2018-07-17-testo.pdf|scritto 2018-07-17]], [[Prove/2. scritto-2019-02-14-testo.pdf|scritto 2019-02-14]], [[Prove/2. scritto-2019-09-13-testo.pdf|scritto 2019-09-13]], [[Prove/2. scritto-2021-05-26-testo.pdf|scritto 2021-05-26]].

2. **Algoritmo del banchiere per l'allocazione delle risorse**:
   - Verifica di stato safe o unsafe, calcolo del capitale residuo minimo e ricerca delle sequenze sicure a due o tre valute.
   - 🔗 Fonti teoriche: [[Lucidi/04-risorse.pdf|Lucidi: Modulo 4: Gestione risorse e deadlock]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
   - 📝 Esempi nelle prove d'esame: [[Prove/2. scritto-2018-06-21-testo.pdf|scritto 2018-06-21]], [[Prove/2. scritto-2019-01-15-testo.pdf|scritto 2019-01-15]], [[Prove/2. scritto-2020-01-15-testo.pdf|scritto 2020-01-15]].

3. **Rilevamento del deadlock con modelli multirisorsa e grafi di Holt**:
   - Analisi di matrici di allocazione e richieste pendenti per verificare formalmente la presenza di stalli.
   - 🔗 Fonti teoriche: [[Lucidi/04-risorse.pdf|Lucidi: Modulo 4: Gestione risorse e deadlock]], [[Prove/Domande/domande_concorrenza|domande_concorrenza.md]].
   - 📝 Esempi nelle prove d'esame: [[Prove/2. scritto-2020-02-20-testo.pdf|scritto 2020-02-20]].

4. **Memoria virtuale, working set e algoritmi di rimpiazzamento**:
   - Calcolo del working set $W(t, \Delta)$ su flussi concorrenti con verifica del thrashing, e simulazione o confronto di algoritmi di rimpiazzamento MIN, FIFO, LRU e LIFO su stringhe di riferimenti.
   - 🔗 Fonti teoriche: [[Lucidi/05-memoria.pdf|Lucidi: Modulo 5: Gestione della memoria]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
   - 📝 Esempi nelle prove d'esame: [[Prove/2. scritto-2017-05-29-testo.pdf|scritto 2017-05-29]], [[Prove/2. scritto-2017-07-17-testo.pdf|scritto 2017-07-17]], [[Prove/2. scritto-2019-07-15-testo.pdf|scritto 2019-07-15]].

5. **Strutture fisiche del file system**:
   - Rappresentazione su disco di inode ext2, directory, file speciali, link fisici e simbolici.
   - 🔗 Fonti teoriche: [[Lucidi/07-filesystem.pdf|Lucidi: Modulo 7: File System]], [[Teoria/File System|Teoria/File System.md]].
   - 📝 Esempi nelle prove d'esame: [[Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto 2017-02-09]].

Fonti riassuntive generali: [[Prove|archivio prove d'esame]] e [[Teoria/Esercizi|Teoria/Esercizi.md]].

## `Esercizio g.2`: domande teorico-critiche a risposta aperta
Quattro domande mirate per testare la comprensione architetturale profonda del sistema operativo, focalizzate su tradeoff, casi limite e motivazioni ingegneristiche, ad esempio perché LRU non si usa nei SO reali, perché il RAID non sostituisce il backup, o perché la revoca nelle capability è più complessa che nelle ACL.

Fonti di riferimento per le domande: [[Prove/Domande/domande_concorrenza|domande_concorrenza.md]], [[Prove/Domande/domande_ristorante|domande_ristorante.md]] e le note monografiche di [[Teoria/Architettura OS|Architettura OS.md]], [[Teoria/Interrupt|Interrupt.md]], [[Teoria/File System|File System.md]], [[Teoria/Sicurezza|Sicurezza.md]]

---

# 🧭 Scaletta tematica dettagliata per moduli

## Modulo 1: gestione della memoria e memoria virtuale
Argomento sempre presente sia in `g.1` che in `g.2`.

1. **Paginazione, segmentazione e MMU**:
   - Traduzione degli indirizzi logici e fisici, page table gerarchiche e page table entry, o PTE.
   - Confronto tra **TLB miss** e **page fault**: gestione hardware versus software o trap del sistema operativo, con relativo overhead temporale.
   - Frammentazione interna nella paginazione versus frammentazione esterna nella segmentazione.
   - Paginazione con segmentazione combinata.
   - 🔗 Fonti: [[Lucidi/05-memoria.pdf|Lucidi: Modulo 5: Gestione della memoria]], [[Teoria/Architettura OS|Teoria/Architettura OS.md]].
1. **Algoritmi di rimpiazzamento pagine**:
   - Algoritmo ottimo MIN o OPT, FIFO e **anomalia di Belàdy**.
   - LRU, ovvero least recently used, e proprietà di stack. Ragioni per cui LRU puro è impraticabile nei sistemi operativi reali a causa dell'overhead di aggiornamento hardware a ogni accesso.
   - Approssimazioni reali di LRU: **second chance o algoritmo dell'orologio**, bit di riferimento, ed enhanced second chance con bit $R$ e $M$.
   - 🔗 Fonti: [[Lucidi/05-memoria.pdf|Lucidi: Modulo 5: Gestione della memoria]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
3. **Comportamento dinamico e thrashing**:
   - Modello di località dei riferimenti e **working set** $W(t, \Delta)$.
   - Condizione formale di **thrashing**: $\sum |W_i| > \text{frame disponibili}$, con crollo del throughput della CPU.
   - Risoluzione del thrashing: sospensione temporanea dei processi tramite swapping o scheduler a medio termine versus terminazione forzata.
   - 🔗 Fonti: [[Lucidi/05-memoria.pdf|Lucidi: Modulo 5: Gestione della memoria]], [[Teoria/Esercizi|Teoria/Esercizi.md]].

---

## Modulo 2: CPU scheduling e gestione dei processi
Argomento presente in circa il 60% degli esercizi `g.1` e frequente in `g.2`.

1. **Algoritmi di scheduling per uniprocessore**:
   - **FCFS o FIFO**, **SJF o STF** ovvero shortest job first, versus **SRTF**, shortest remaining time first con preemption.
   - **Round robin o RR**: dimensionamento del quanto di tempo $q$, valutando l'overhead di context switch per $q \to 0$ e la degenerazione in FIFO per $q \to \infty$.
   - Code a priorità, multilevel feedback queue e tecnica dell'**aging** per prevenire la starvation.
   - Inadeguatezza degli scheduler non preemptive o round robin puro per flussi multimediali real-time o processi interattivi I/O bound.
   - 🔗 Fonti: [[Lucidi/03-scheduling.pdf|Lucidi: Modulo 3: Scheduling]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
2. **Scheduling multiprocessore SMP e real-time**:
   - Esecuzione concorrente su macchine SMP con contesa di risorse e periferiche I/O condivise.
   - Scheduling periodico real-time: **Rate Monotonic o RM** e condizione di schedulabilità secondo il limite di Liu e Layland.
   - 🔗 Fonti: [[Lucidi/03-scheduling.pdf|Lucidi: Modulo 3: Scheduling]], [[Teoria/Esercizi|Teoria/Esercizi.md]].
3. **Stati del processo e meccanica del kernel**:
   - Transizioni di stato tra ready, running e blocked, con salvataggio dello stato nel **process control block o PCB**.
   - Meccanismo di sospensione e riattivazione dei processi in attesa del completamento dell'I/O tramite device driver, interrupt hardware e routine di risveglio.
   - Gestione della ready queue vuota e ruolo del processo idle o null.
   - 🔗 Fonti: [[Lucidi/02-arch-os.pdf|Lucidi: Modulo 2: Architettura dei sistemi operativi]], [[Lucidi/01-arch-hw.pdf|Lucidi: Modulo HW: richiami architettura]], [[Teoria/Architettura OS|Teoria/Architettura OS.md]], [[Teoria/Interrupt|Teoria/Interrupt.md]], [[Prove/Domande/domande_ristorante|Prove/Domande/domande_ristorante.md]].

---

## Modulo 3: deadlock e allocazione delle risorse
Tema centrale alternativo per `g.1` e presente in `g.2`.

1. **Condizioni di Coffman e modelli formali**:
   - Le quattro condizioni necessarie: mutua esclusione, hold and wait, no preemption e attesa circolare.
   - **Grafo di Holt o resource allocation graph**: dimostrazione del perché un ciclo è condizione necessaria e sufficiente solo per risorse singole, mentre con risorse a istanze multiple è unicamente necessaria.
   - 🔗 Fonti: [[Lucidi/04-risorse.pdf|Lucidi: Modulo 4: Gestione risorse e deadlock]], [[Prove/Domande/domande_concorrenza|Prove/Domande/domande_concorrenza.md]].
2. **Algoritmo del banchiere di Dijkstra**:
   - Strutture dati: vettori *available*, matrici *max*, *allocation* e *need*.
   - Definizione rigorosa di **stato safe**, con esistenza di una sequenza di terminazione sicura, e di **stato unsafe**.
   - Procedura del sistema operativo quando una richiesta porta a uno stato unsafe tramite la sospensione della richiesta.
   - Calcolo del capitale iniziale minimo per garantire uno stato safe.
   - 🔗 Fonti: [[Lucidi/04-risorse.pdf|Lucidi: Modulo 4: Gestione risorse e deadlock]], [[Teoria/Esercizi|Teoria/Esercizi.md]].

---

## Modulo 4: file system e storage secondario
Compare costantemente in `g.2` e come esercizio strutturale in `g.1`.

1. **Metodi di allocazione e strutture dati su disco**:
   - **Allocazione contigua**: vantaggi con accesso sequenziale e diretto rapido, casi d'uso ottimali per supporti a sola lettura come CD, DVD o flussi di streaming, e svantaggi legati alla frammentazione esterna.
   - **Allocazione concatenata e FAT, ovvero file allocation table**: la tabella FAT in memoria centrale per evitare seek continui dei blocchi, con relativi limiti di dimensione massima del file.
   - **Allocazione indicizzata e inode Unix o ext2**:
     - Struttura dei blocchi: puntatori diretti, indiretto singolo, indiretto doppio e indiretto triplo.
     - Calcolo della dimensione massima teorica di un file su ext2 o ext3.
     - Gestione dei link: hard link con contatore `st_nlink` e rischi di conteggio orfano versus symbolic link.
   - 🔗 Fonti: [[Lucidi/07-filesystem.pdf|Lucidi: Modulo 7: File System]], [[Teoria/File System|Teoria/File System.md]].
2. **Coerenza dei dati e affidabilità**:
   - **Journaling o write-ahead logging**: modalità metadata-only versus full-journaling. Tipi di inconsistenze non risolvibili dal journaling, ad esempio scritture parziali già salvate senza log o corruzioni hardware.
   - 🔗 Fonti: [[Lucidi/07-filesystem.pdf|Lucidi: Modulo 7: File System]], [[Teoria/File System|Teoria/File System.md]].
3. **Dischi e architetture RAID**:
   - Livelli fondamentali: **RAID 0** a striping, **RAID 1** a mirroring, **RAID 5** a striping con parità distribuita.
   - Calcolo della capacità utile netta e tolleranza ai guasti con $N-1$ dischi per RAID 5, con un minimo di 3 dischi necessari.
   - Ragioni per cui il RAID non sostituisce il backup, non proteggendo da cancellazioni accidentali, malware o corruzioni logiche.
   - 🔗 Fonti: [[Lucidi/06-secondaria.pdf|Lucidi: Modulo 6: Gestione I/O, Memoria secondaria]], [[Teoria/File System|Teoria/File System.md]].

---

## Modulo 5: protezione, sicurezza e meccanismi kernel
Domande concettuali ricorrenti in `g.2`.

1. **Matrice degli accessi e modelli di protezione**:
   - **ACL, ovvero access control list**: associazione dei diritti all'oggetto.
   - **Capability list**: associazione dei diritti al soggetto o processo.
   - Confronto sulla complessità e sulle tecniche di **revoca dei diritti**: immediata per le ACL, problematica per le capability senza intermediari o crittografia.
   - 🔗 Fonti: [[Lucidi/08-sicurezza.pdf|Lucidi: Modulo 8: Sicurezza]], [[Teoria/Sicurezza|Teoria/Sicurezza.md]].
2. **Autenticazione e cifratura delle password**:
   - Memorizzazione delle password con hash a una via.
   - Il meccanismo del **sale o salt**: prevenzione degli attacchi a dizionario e neutralizzazione delle tabelle precalcolate come le rainbow tables.
   - 🔗 Fonti: [[Lucidi/08-sicurezza.pdf|Lucidi: Modulo 8: Sicurezza]], [[Teoria/Sicurezza|Teoria/Sicurezza.md]].
3. **Concorrenza a basso livello nel kernel**:
   - Necessità degli **spinlock** su kernel simmetrici multiprocessore SMP rispetto alla semplice disabilitazione degli interrupt, valida solo su architetture monoprocessore.
   - Differenza di potere espressivo tra message passing sincrono e asincrono.
   - 🔗 Fonti: [[Lucidi/02-arch-os.pdf|Lucidi: Modulo 2: Architettura dei sistemi operativi]], [[Lucidi/concorrenza2526.pdf|Lucidi: Concorrenza]], [[Concorrenza/Message passing/Appunti|Concorrenza/Message passing/Appunti.md]].
