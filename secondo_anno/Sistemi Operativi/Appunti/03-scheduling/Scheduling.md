# Rappresentazione degli schedule
## Diagramma di Gantt
![[Pasted image 20261117171813.png]]
In questo esempio, la risorsa viene utilizzata dal processo $P_1$ dal tempo 0 a $t_1$, viene quindi assegnata a $P_2$ fino al tempo $t_2$ e quindi a $P_3$ fino al tempo $t_3$.
## Gantt multi-risorsa
![[Pasted image 20261117171934.png]]
# Context switch
**Eventi che possono causare un context switch**:
1. passaggio da running a waiting: syscall bloccante, operazione di I/O;
2. passaggio da running a ready: interrupt;
3. passaggio da waiting a ready;
4. terminazione.
**Scheduler non-preemptive**: se i context switch avvengono solo nelle condizioni 1 e 4, quindi risorsa ceduta volontariamente. Più semplice.
**Scheduler preemptive**: i context switch possono avvenire in ogni condizione -> risorse possono essere cedute forzatamente. Più efficiente.
# Criteri di scelta di uno scheduler
- **tempo CPU (max)** : deve essere massimizzato;
- **throughput (max)**: n processi x unità di tempo;
- **tempo di turnaround (min)**: tempo tra la sottomissione di un processo alla sua terminazione.
- **tempo di attesa di un processo in ready (min)**: deve essere minimizzato;
- **tempo di risposta (min)**: tempo tra la sottomissione di un processo e il tempo di prima risposta.
# Algoritmi
## First come-first served (FCFS)
- non-preemptive. Semplice, tramite una coda FIFO;
- processi CPU bound ritardano i processi I/O bound => elevati tempi di attesa e di turnaround.
### Esempio
![[Pasted image 20261117173511.png|720]]
![[Pasted image 20261117173542.png|720]]
## Shortest job first
La CPU viene assegnata al processo ready che ha la minima durata del CPU burst successivo, non-preemptive.
![[Pasted image 20261117174615.png]]
È ottimale rispetto al tempo di attesa, ma è impossibile da implementare in pratica, ma solo fornire delle approssimazioni. Possibile starvation.
**non-preemeptive**: il processo corrente esegue fino al completamento del suo CPU burst: **Shortest next CPU burst first**.
**preemptive**: il processo corrente può essere messo nella coda ready, se arriva un processo con un CPU burst più breve di quanto rimane da eseguire al processo corrente: **Shortest remaining time first**.
## Round robin
- time slice, regolato da un timer I/O.
**Vantaggi**: facile da implementare.
**Svantaggi**: non tutti i processi sono uguali: un client di posta può aspettare mezzo secondo, ma la riproduzione di un video no.
![[Pasted image 20261118150001.png]]
## Scheduling a priorità
- Ogni processo ha una specifica **priorità** che può essere:
	- **statica**: definita dal sistema operativo, come SJF o definita a livello utente; rischio di starvation;
	- **dinamica**: cambia e.g., aging.
- **A classi di priorità**:
	- una coda ready per ogni classe di priorità, viene scelto il primo processo della coda di priorità più alta e.g., server -> utente interattivi -> utente normali.
- **Real-time**:
	- **hard real-time**: la deadline di esecuzione non deve essere superata, e.g., centrali nucleari;
	- **soft real-time**: errori occasionali sono tollerabili, e.g., ricostruzione audio-video.
	- **processi periodici**: vengono attivati a cadenza regolare.
	- **processi aperiodici**: vengono scatenati da un evento sporadico.
	- **Rate monotonic**: politica di scheduling:
		- ogni processo periodico deve completare entro il suo periodo;
		- tutti i processi sono indipendenti;
		- la preemption avviene istantaneamente e senza overhead.
		- priorità statica;
		- processi con frequenza più alta hanno priorità più alta;
		- coda prioritaria con preemption.
	- **Earliest deadline first**: politica di scheduling:
		- processi periodici;
		- viene scelto il processo che ha la deadline più prossima;
		- priorità dinamica perché la priorità relativa di due processi varia in momenti diversi.

---

# Casi di Studio ed Esercizi d'Esame

> [!example] Esercizio d'Esame: Analisi di Scheduling con Priorità e Periodicità (Appello 2025-02-15)
> **Contesto dell'esercizio (`g.1`)**:
> Si ha un insieme di processi periodici o con priorità concorrenti. In particolare, consideriamo una configurazione stabile in cui:
> - $P_1$ possiede la **priorità massima**: non appena transita nello stato *Ready*, ottiene immediatamente la CPU diventando *Running* (preemption immediata su qualsiasi altro processo a priorità inferiore).
> - $P_3$ possiede la **priorità minima**: la sua esecuzione è subordinata a tutti i burst dei processi a priorità più alta.
> 
> **Analisi del tempo di completamento e del periodo**:
> - Se $P_3$ partisse all'istante iniziale $t = 0$, a causa delle interruzioni e preemption dei processi prioritari terminerebbe al tempo $t = 34$.
> - Se $P_3$ fosse posticipato al momento più favorevole (es. partenza a $t = 2$), terminerebbe comunque al tempo $t = 34$.
> - Ne consegue che la durata utile minima / periodo minimo ammissibile del ciclo del sistema per garantire il rispetto delle scadenze senza interferenze è pari a **$32$** unità di tempo ($34 - 2 = 32$).

> [!example] Domanda d'Esame: Dimensionamento del Quanto di Tempo per Processi Interattivi (Appello 2024-05-29)
> **D**: *In uno scheduler Round-Robin con code multilivello, perché è fondamentale aumentare progressivamente il time-slice per le code a priorità inferiore o garantire adeguate finestre ai processi interattivi?*
> **R**: Senza un adeguato bilanciamento del time slice o meccanismi di aging, i processi interattivi o a priorità bassa andrebbero incontro a **starvation**, non riuscendo mai a completare le proprie operazioni I/O-bound a causa del continuo monopolio della CPU da parte di processi con burst computazionali lunghi.
