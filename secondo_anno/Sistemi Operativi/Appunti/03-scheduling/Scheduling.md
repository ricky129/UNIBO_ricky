# Rappresentazione degli schedule
## Diagramma di Gantt
![[Pasted image 20261117171813.png]]
In questo esempio, la risorsa viene utilizzata dal processo $P_1$ dal tempo $0$ a $t_1$, viene poi assegnata a $P_2$ fino al tempo $t_2$ e infine a $P_3$ fino al tempo $t_3$.
## Gantt multi-risorsa
![[Pasted image 20261117171934.png]]
# Context switch
Eventi che possono causare un context switch:
1. passaggio da *running* a *waiting*, ad esempio per syscall bloccante o operazione di I/O;
2. passaggio da *running* a *ready*, causato da un interrupt;
3. passaggio da *waiting* a *ready*;
4. terminazione del processo.
- **Scheduler non-preemptive**: i context switch avvengono solo nelle condizioni 1 e 4, quindi la risorsa viene ceduta volontariamente; è più semplice da implementare.
- **Scheduler preemptive**: i context switch possono avvenire in ogni condizione, perciò le risorse possono essere sottratte forzatamente; garantisce una migliore efficienza e reattività.
# Criteri di scelta di uno scheduler
- **Utilizzo della CPU**: frazione di tempo in cui la CPU è attiva, da massimizzare.
- **Throughput**: numero di processi completati per unità di tempo, da massimizzare.
- **Tempo di turnaround**: intervallo tra la sottomissione di un processo e la sua terminazione, da minimizzare.
- **Tempo di attesa**: tempo complessivo trascorso da un processo nella coda *ready*, da minimizzare.
- **Tempo di risposta**: intervallo tra la sottomissione di una richiesta e il momento della prima risposta, da minimizzare.

> [!example]- Caso d'esame: scheduler non-preemptive e processi interattivi, appello 2017-02-09, esercizio g.2a
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-02-09-testo-generale.pdf|scritto 2017-02-09, g.2a]]
>
> **Testo:**
> Perché uno scheduler non preemptive non è adatto per processi interattivi?
>
> **Soluzione:**
> In uno scheduler non-preemptive un processo che ottiene la CPU la trattiene fino alla terminazione o a una richiesta volontaria di I/O. Se è in esecuzione un processo *CPU-bound* con un lungo burst di calcolo, i processi interattivi appena tornati pronti, ad esempio dopo un input da tastiera o mouse, restano bloccati nella *ready queue* subendo tempi di risposta elevati e imprevedibili per effetto convoglio, rendendo il sistema non reattivo.

> [!example]- Caso d'esame: ready queue vuota, appello 2018-06-21, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto 2018-06-21, g.2d]]
>
> **Testo:**
> In quali casi la ready queue di uno scheduler può essere vuota? Sono casi fisiologici o patologici della vita di un sistema?
>
> **Soluzione:**
> La *ready queue* è vuota ogni volta che non vi sono processi pronti in attesa della CPU, cioè quando tutti i processi del sistema sono o già in esecuzione su una CPU oppure bloccati su operazioni di I/O o sincronizzazione. Può verificarsi sia in casi fisiologici sia in casi patologici:
> - **casi fisiologici**: sistema scarico o in attesa di input interattivi o di rete, in cui tutti i processi utente e i demoni dormono in attesa di eventi e la CPU esegue il processo *idle* o istruzioni di risparmio energetico come `HLT`;
> - **casi patologici**: situazioni di **deadlock** globale in cui i processi si attendono circolarmente senza poter avanzare, oppure **thrashing** e grave congestione I/O in cui tutti i processi restano continuamente bloccati nella coda del paginatore su disco lasciando inutilizzata la CPU.

# Algoritmi
## First-come first-served o FCFS
- Politica non-preemptive e semplice, gestita tramite una coda FIFO.
- I processi *CPU-bound* ritardano i processi *I/O-bound*, causando elevati tempi di attesa e di turnaround.
### Esempio
![[Pasted image 20261117173511.png|720]]
![[Pasted image 20261117173542.png|720]]
## Shortest job first o SJF
La CPU viene assegnata al processo *ready* che ha la minima durata del CPU burst successivo.
![[Pasted image 20261117174615.png]]
È ottimo rispetto al tempo medio di attesa, ma non è realizzabile direttamente nella pratica perché richiede di conoscere in anticipo la durata del prossimo CPU burst, che può essere solo stimata; può inoltre causare starvation dei processi lunghi.
- **Variante non-preemptive**, detta *shortest next CPU burst first*: il processo corrente esegue fino al completamento del proprio CPU burst.
- **Variante preemptive**, detta *shortest remaining time first* o SRTF: il processo corrente viene rimesso nella coda *ready* se arriva un processo con un CPU burst più breve di quanto rimane da eseguire al processo corrente.

> [!example]- Caso d'esame: differenza tra STF e SRTF, appello 2017-07-17, esercizio g.2c
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-07-17-testo.pdf|scritto 2017-07-17, g.2c]]
>
> **Testo:**
> Quale è la differenza fra gli algoritmi di scheduling "Shortest Time First" e "Shortest Remaining Time First"?
>
> **Soluzione:**
> **Shortest Time First**, o SJF, è uno scheduler **non-preemptive**: quando la CPU si libera seleziona il processo pronto con il prossimo CPU burst stimato più breve e lo lascia eseguire fino al completamento del burst. **Shortest Remaining Time First**, o SRTF, è la sua variante **preemptive**: se durante l'esecuzione diventa pronto un nuovo processo il cui CPU burst stimato è strettamente minore del tempo di calcolo **rimanente** al processo attualmente in CPU, quest'ultimo viene interrotto e rimesso nella *ready queue*, cedendo subito la CPU al nuovo arrivato.

> [!example]- Caso d'esame: tempo rimanente negativo in SRTF, appello 2018-02-12, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto 2018-02-12, g.2d]]
>
> **Testo:**
> Il tempo rimanente calcolato dall'algoritmo SRTF può diventare negativo? (sì o no, perché?)
>
> **Soluzione:**
> **Sì.** Poiché la durata reale del prossimo CPU burst non è nota a priori al sistema operativo, SRTF utilizza una **stima**, tipicamente ottenuta tramite media esponenziale $\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$ dei burst precedenti. Se un processo esegue un burst effettivamente più lungo della durata stimata $\tau_n$, il tempo rimanente calcolato come $\tau_n - t_{\text{eseguito}}$ diventa negativo, assegnando al processo priorità massima rispetto a qualsiasi altro fino alla fine del burst.

## Round robin
- Assegna a ciascun processo un quanto di tempo fisso, o *time slice*, regolato da un timer hardware.
- **Vantaggi**: facile da implementare ed equo sulla durata dei turni di CPU.
- **Svantaggi**: tratta tutti i processi allo stesso modo senza distinguere esigenze temporali diverse; ad esempio, un client di posta può tollerare un ritardo di mezzo secondo, mentre la riproduzione di un flusso video no.
![[Pasted image 20261118150001.png]]

> [!example]- Caso d'esame: scelta errata del quanto di tempo, appello 2017-06-19, esercizio g.2b
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto 2017-06-19, g.2b]]
>
> **Testo:**
> Cosa provoca la scelta errata della durata del quanto di tempo in uno scheduler round robin?
>
> **Soluzione:**
> - **Quanto troppo grande**: la maggior parte dei processi rilascia volontariamente la CPU per I/O prima dello scadere del timer, quindi Round Robin degenera di fatto in uno scheduler FCFS/FIFO, peggiorando i tempi di risposta per i processi interattivi.
> - **Quanto troppo piccolo**: i *context switch*, con i relativi costi di invalidazione di cache e TLB, diventano troppo frequenti rispetto al tempo utile di calcolo, aumentando drasticamente l'overhead di sistema e riducendo il throughput.

> [!example]- Caso d'esame: Round Robin rispetto a FIFO nei sistemi batch, appello 2019-01-15, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto 2019-01-15, g.2d]]
>
> **Testo:**
> Dato un sistema monoprocessore che elabora dati in modo batch, cosa cambia se si usa uno scheduler round-robin al posto di uno FIFO?
>
> **Soluzione:**
> Se i job batch sono puramente *CPU-bound* e privi di interazioni utente, Round Robin non porta benefici di interattività ma introduce **overhead di context switch** aggiuntivi, allungando leggermente il tempo totale di completamento; su processi di durata simile peggiora inoltre il tempo medio di *turnaround*, perché tutti i processi avanzano a piccoli quanti completando quasi insieme alla fine invece che in sequenza uno dopo l'altro. Se invece i job batch alternano fasi di CPU e I/O o hanno durate molto eterogenee, RR evita che un job lunghissimo blocchi quelli brevi per effetto convoglio e migliora la sovrapposizione tra CPU e I/O.

> [!example]- Caso d'esame: inadeguatezza di Round Robin per I/O multimediale, appelli 2020-01-15 e 2020-02-20, esercizio g.2a
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto 2020-01-15, g.2a]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto 2020-02-20, g.2a]]
>
> **Testo:**
> Perché uno scheduler round-robin può essere inadatto a gestire processi con I/O multimediale?
>
> **Soluzione:**
> I processi multimediali, come lo streaming audio e video, hanno requisiti *soft real-time*: devono rispettare scadenze periodiche strette e mantenere basso il *jitter* tra un campione e il successivo. Round Robin assegna la stessa priorità a tutti i processi nella coda circolare: all'aumentare del numero $N$ di processi pronti in esecuzione, il ritardo di attesa tra due turni cresce linearmente come $(N - 1)q$, causando ritardi imprevedibili, perdita di fotogrammi o interruzioni dell'audio.

> [!example]- Caso d'esame: dimensionamento del quanto di tempo con code multilivello, appello 2024-05-29
> **Testo:**
> In uno scheduler Round-Robin con code multilivello, perché è fondamentale aumentare progressivamente il time-slice per le code a priorità inferiore o garantire adeguate finestre ai processi interattivi?
>
> **Soluzione:**
> Senza un adeguato bilanciamento del time slice o meccanismi di *aging*, i processi interattivi o a priorità bassa andrebbero incontro a **starvation**, non riuscendo mai a completare le proprie operazioni *I/O-bound* a causa del continuo monopolio della CPU da parte di processi con burst computazionali lunghi.

> [!example]- Caso d'esame: equivalenza tra FIFO e Round Robin, appello 2019-02-14, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-02-14-testo.pdf|scritto 2019-02-14, g.1]]
>
> **Testo:**
> In un sistema monoprocessore mostrare un caso nel quale l'algoritmo di scheduling FIFO e quello Round Robin producano la stessa sequenza di esecuzione (per evitare casi banali si richiede che siano presenti almeno 3 processi e ognuno faccia almeno due operazioni di I/O).
>
> **Soluzione:**
> I due algoritmi producono la medesima sequenza ogniqualvolta **nessun CPU burst supera il time slice $q$** del Round Robin: in tal caso nessun processo viene mai interrotto per scadenza del quanto, ma ciascuno cede sempre volontariamente la CPU avviando I/O o terminando, come in FIFO.
>
> **Esempio esplicito**: si fissi il quanto di Round Robin a $q = 4\text{ ms}$, con un'unica unità di I/O FIFO o dedicata, e tre processi attivati a $t = 0$ nell'ordine $P_1, P_2, P_3$, ciascuno con sequenza `2 ms CPU → 5 ms I/O → 2 ms CPU → 5 ms I/O → 2 ms CPU`.
> Con entrambi gli scheduler, nessuna preemption avviene mai allo scadere di $q = 4\text{ ms}$ poiché ogni burst dura $2\text{ ms} < 4\text{ ms}$:
> - `0..2`: $P_1$ esegue sulla CPU e avvia I/O su `2..7`.
> - `2..4`: $P_2$ esegue sulla CPU e attende o esegue I/O su `7..12`.
> - `4..6`: $P_3$ esegue sulla CPU e attende o esegue I/O su `12..17`.
> - `6..7`: CPU *idle* se l'unità I/O è singola FIFO; a `7..9` $P_1$ esegue il secondo burst CPU e poi I/O su `17..22`, proseguendo in modo identico in entrambi gli algoritmi.

> [!example]- Caso d'esame: tempo minimo e massimo in Round Robin, appello 2017-06-19, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto 2017-06-19, g.1]]
>
> **Testo:**
> Siano dati due processi in esecuzione in un sistema monoprocessore e gestiti da uno scheduler round-robin. I due processi sono gli unici nel sistema e usano la stessa unità di I/O gestita in modo FIFO.
> - `PA`: `1ms CPU, 2ms I/O, 1ms CPU, 6ms I/O, 1ms CPU`
> - `PB`: `2ms CPU, 1ms I/O, 6ms CPU, 1ms I/O, 1ms CPU`
> Quale è il tempo minimo e quale il tempo massimo impiegato dal sistema per completare l'elaborazione dei due processi al variare della lunghezza del quanto di tempo e della posizione iniziale dei processi nella ready queue (`PA` precede `PB` o viceversa).
>
> **Soluzione:**
> - **Tempo minimo pari a $12\text{ ms}$**: la somma totale dei CPU burst dei due processi è $(1+1+1) + (2+6+1) = 3 + 9 = 12\text{ ms}$, quindi $12\text{ ms}$ è il limite inferiore teorico senza inattività della CPU. Si ottiene con ordine iniziale `[PA, PB]` e $q \ge 2\text{ ms}$:
>   - `0..1`: `PA` usa la CPU e avvia I/O su `1..3`.
>   - `1..3`: `PB` usa la CPU e avvia I/O su `3..4`.
>   - `3..4`: `PA` usa la CPU e avvia I/O su `4..10`.
>   - `4..10`: `PB` usa la CPU per `6 ms` e avvia I/O su `10..11`.
>   - `10..11`: `PA` usa la CPU e termina a $t = 11$.
>   - `11..12`: `PB` usa la CPU e termina a $t = 12$.
> - **Tempo massimo pari a $17\text{ ms}$**: si ottiene quando `PB` avvia il proprio burst da $6\text{ ms}$ ritardando l'ultimo I/O da $6\text{ ms}$ di `PA`, con ordine iniziale `[PB, PA]` e $q \ge 6\text{ ms}$:
>   - `0..2`: `PB` usa la CPU e avvia I/O su `2..3`.
>   - `2..3`: `PA` usa la CPU e avvia I/O su `3..5`.
>   - `3..9`: `PB` usa la CPU per `6 ms` e avvia I/O su `9..10`; `PA` torna pronto a $t = 5$ ma attende fino a $t = 9$.
>   - `9..10`: `PA` usa la CPU e avvia I/O su `10..16`.
>   - `10..11`: `PB` usa la CPU e termina a $t = 11$.
>   - `11..16`: CPU **idle** in attesa del lungo I/O di `PA`.
>   - `16..17`: `PA` usa la CPU e termina a $t = 17$.

> [!example]- Caso d'esame: Round Robin su macchina SMP al variare del numero di CPU, appello 2018-01-22, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto 2018-01-22, g.1]]
>
> **Testo:**
> Considerare i seguenti processi gestiti mediante uno scheduler round robin con timeslice di `4ms` su una macchina SMP:
> - `P1`: `cpu 5 ms; I-O 4 ms; cpu 2 ms`
> - `P2`: `cpu 2 ms; I-O 4 ms; cpu 2 ms`
> - `P3`: `cpu 3 ms; I-O 3 ms; cpu 3 ms`
> - `P4`: `cpu 10 ms; I-O 1 ms`
> L'Input-Output avviene su un'unica unità. Calcolare il tempo necessario a completare l'esecuzione dei 4 processi al variare del numero di processori presenti nel sistema.
>
> **Soluzione:**
> La somma dei CPU burst è $(5+2)+(2+2)+(3+3)+10 = 27\text{ ms}$; la somma dei burst sull'unica unità I/O FIFO è $4+4+3+1 = 12\text{ ms}$.
> - **1 CPU, completamento in $28\text{ ms}$**: dall'istante $0$ a $27$ la CPU è sempre occupata secondo la sequenza `0..4 P1`, `4..6 P2`, `6..9 P3`, `9..13 P4`, `13..14 P1`, `14..18 P4`, `18..20 P2`, `20..23 P3`, `23..25 P4`, `25..27 P1`, mentre `P4` termina l'ultimo `1 ms` di I/O in `27..28`, per un totale di **$28\text{ ms}$**.
> - **2 CPU, completamento in $15\text{ ms}$**: le due CPU servono inizialmente `P1` e `P2`:
>   - `P2`: CPU `0..2`, poi I/O `2..6`, poi CPU `6..8` fino al termine.
>   - `P3`: CPU `2..5`, attende l'I/O su `5..6`, poi I/O `6..9`, infine CPU `9..12` fino al termine.
>   - `P1`: CPU `0..4` e `5..6`, attende l'I/O su `6..9`, poi I/O `9..13`, infine CPU `13..15` fino al termine.
>   - `P4`: CPU `4..14`, infine I/O `14..15` fino al termine.
> - **3 CPU o più CPU, completamento in $15\text{ ms}$**: il collo di bottiglia diventa l'**unica unità I/O** combinata con l'ordine di arrivo. `P2` termina il primo burst a $t = 2$, `P3` a $t = 3$ e `P1` a $t = 5$, eseguendo `0..4` e `4..5` con almeno 3 CPU; l'unità I/O resta quindi occupata senza interruzioni da `P2` in `2..6`, `P3` in `6..9` e `P1` in `9..13`, e `P1` necessita comunque dei `2 ms` finali di CPU in `13..15`, mentre `P4` finisce i `10 ms` di CPU a $t = 10$ con 4 CPU oppure a $t = 12$ con 3 CPU ed esegue `1 ms` di I/O in `13..14`. Pertanto con 2 o più CPU il tempo minimo resta **$15\text{ ms}$**.

> [!example]- Caso d'esame: scelta ottima e limite del time slice in Round Robin, appello 2018-05-28, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto 2018-05-28, g.1]]
>
> **Testo:**
> Ci siano in un sistema due processi `P1` e `P2` identici che iniziano contemporaneamente. Entrambi i processi computano per `4 ms`, fanno I/O per `2 ms` e poi elaborano nuovamente per `4 ms`. L'I/O dei due processi avviene sulla stessa unità con accesso FIFO. Il sistema usa uno scheduler di tipo round robin. Calcolare lo schedule per ogni scelta della lunghezza del quanto di tempo e quale sia la scelta (o siano le scelte) migliori. E quale è il limite massimo di durata dello schedule (considerando il time slice come numero reale positivo)?
>
> **Soluzione:**
> Ciascun processo richiede $8\text{ ms}$ di CPU totali, cioè $16\text{ ms}$ complessivi tra i due, quindi $16\text{ ms}$ è il minimo assoluto ottenibile. Sia $q \in \mathbb{R}^+$ la durata del quanto e assumiamo che parta `P1`, essendo i due processi identici.
> - **Caso $q \ge 4\text{ ms}$**: nessuna preemption avviene durante i burst da $4\text{ ms}$. Si eseguono `0..4` `P1` su CPU con I/O su `4..6`, `4..8` `P2` su CPU con I/O su `8..10`, `8..12` `P1` fino al termine e `12..16` `P2` fino al termine, con durata totale **$T(q) = 16\text{ ms}$**.
> - **Caso $0 < q < 4\text{ ms}$**: sia $m = \lceil 4/q \rceil \ge 2$ il numero di turni necessari a completare il primo burst da $4\text{ ms}$. I due processi si alternano sulla CPU per $m-1$ quanti completi ciascuno, impiegando $2(m-1)q\text{ ms}$; poi `P1` completa il residuo $4 - (m-1)q$ terminando il primo CPU burst all'istante $t_1 = 4 + (m - 1)q \in (4, 8)$ e avvia l'I/O in $[t_1, t_1 + 2]$, mentre `P2` completa il proprio primo CPU burst sempre all'istante $t_2 = 8$.
>   - Se **$q = 2\text{ ms}$**, allora $m = 2$ e $t_1 = 6\text{ ms}$: l'I/O di `P1` in `6..8` termina esattamente a $t = 8$ quando `P2` avvia il proprio I/O in `8..10`, perciò la CPU non rimane mai *idle* e `P1` in `8..12` e `P2` in `12..16` completano a **$T(2) = 16\text{ ms}$**.
>   - Per ogni altro $q \in (0, 2)$ oppure $q \in (2, 4)$ vale sempre $6 < t_1 < 8$: per $q \in (2,4)$ si ha $m = 2$ e quindi $t_1 = 4 + q > 6$, mentre per $q < 2$ vale $(m-1)q > 4 - q > 2$. A $t_2 = 8$ `P2` va in I/O mentre `P1` sta ancora completando il proprio fino a $t_1 + 2$: la CPU resta **idle** in $[8, t_1 + 2]$ per $t_1 - 6\text{ ms}$, quindi `P1` e `P2` eseguono gli ultimi $8\text{ ms}$ di CPU terminando a:
> $$T(q) = 16 + (t_1 - 6) = 14 + (\lceil 4/q \rceil - 1)q \in (16, 18)\text{ ms}$$
> - **Scelte migliori**: qualsiasi **$q \ge 4\text{ ms}$**, ottimo sia per durata minima $16\text{ ms}$ sia per numero minimo di *context switch*, oppure **$q = 2\text{ ms}$**, anch'esso di durata $16\text{ ms}$.
> - **Limite superiore della durata**: per $q \to 4^-$ oppure per $q = \frac{4}{k} \to 0^+$ al crescere di $k$, si ha $t_1 \to 8^-$ e dunque l'estremo superiore è **$\sup_{q > 0} T(q) = 18\text{ ms}$**, mai raggiunto da alcun $q > 0$.

> [!example]- Caso d'esame: diagramma di Gantt di tre istanze in Round Robin, appello 2018-09-19, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-09-19-testo.pdf|scritto 2018-09-19, g.1]]
>
> **Testo:**
> Sia dato questo programma `Program P`:
> ```c
> for (i=0; i<2; i++) {
>     long_compute(); // 5 ms
>     io();           // 5 ms
> }
> short_compute();    // 2 ms
> ```
> `long_compute` impiega `5 ms`, `short_compute` `2 ms` e `io` impiega `5 ms`. Il programma usa un device condiviso gestito in modalità FIFO. Considerando in un sistema di elaborazione monoprocessore dove sono in esecuzione tre istanze del programma `P` che sono state attivate ai tempi `0`, `4ms` e `7ms` e che il sistema usa uno scheduler round robin con time slice `3 ms` per l'accesso alla CPU, disegnare il diagramma di Gantt dell'esecuzione e spiegarne i passaggi.
>
> **Soluzione:**
> Indichiamo le tre istanze con $P_1$ attiva a $t = 0$, $P_2$ attiva a $t = 4$ e $P_3$ attiva a $t = 7$. Ciascuna esegue la sequenza `5 CPU → 5 I/O → 5 CPU → 5 I/O → 2 CPU`:
> - `0..3`: $P_1$ esegue `3 ms`, lasciando `2 ms` del primo `long_compute`. A $t = 3$ la *ready queue* è vuota perché $P_2$ arriva a $t = 4$, quindi $P_1$ ottiene un nuovo quanto.
> - `3..5`: $P_1$ completa il primo `long_compute` e avvia il primo `io` su `5..10`. A $t = 4$ arriva $P_2$ nella *ready queue*.
> - `5..8`: $P_2$ esegue `3 ms`, lasciando `2 ms`. A $t = 7$ arriva $P_3$ nella *ready queue*; a $t = 8$ $P_2$ viene prelazionato e accodato dopo $P_3$.
> - `8..11`: $P_3$ esegue `3 ms`, lasciando `2 ms`. A $t = 10$ $P_1$ termina il primo `io` e rientra nella *ready queue* dietro $P_2$.
> - `11..13`: $P_2$ completa i `2 ms` residui del primo `long_compute` ed entra nel primo `io` su `13..18`.
> - `13..16`: $P_1$ esegue `3 ms` del secondo `long_compute`, lasciando `2 ms`; viene prelazionato e va dietro $P_3$.
> - `16..18`: $P_3$ completa i `2 ms` residui del primo `long_compute` ed entra nel primo `io` su `18..23`, subito dopo $P_2$.
> - `18..20`: $P_1$ completa i `2 ms` residui del secondo `long_compute` e richiede il secondo `io` in coda FIFO dopo $P_3$, che eseguirà in `23..28`; nel frattempo a $t = 18$ $P_2$ ha finito l'I/O ed è pronto.
> - `20..23`: $P_2$ esegue `3 ms` del secondo `long_compute`, lasciando `2 ms`; a $t = 23$ $P_3$ finisce il primo `io` e si accoda dietro $P_2$.
> - `23..26`: $P_3$ esegue `3 ms` del secondo `long_compute`, lasciando `2 ms`.
> - `26..28`: $P_2$ completa il secondo `long_compute` e avvia il secondo `io` su `28..33`, dopo $P_1$.
> - `28..30`: $P_3$ completa il secondo `long_compute` e avvia il secondo `io` su `33..38`, dopo $P_2$; nel frattempo a $t = 28$ $P_1$ è tornato pronto.
> - `30..32`: $P_1$ esegue `short_compute` per `2 ms` e **termina a $t = 32$**.
> - `32..33`: CPU **idle** in attesa di $P_2$.
> - `33..35`: $P_2$ esegue `short_compute` per `2 ms` e **termina a $t = 35$**.
> - `35..38`: CPU **idle** in attesa di $P_3$.
> - `38..40`: $P_3$ esegue `short_compute` per `2 ms` e **termina a $t = 40\text{ ms}$**.

## Scheduling a priorità
Ogni processo ha una specifica **priorità** che può essere:
- **statica**: definita dal sistema operativo, come SJF, oppure impostata a livello utente, con rischio di starvation;
- **dinamica**: variabile nel tempo, ad esempio tramite *aging*.
### Classi di priorità
Si mantiene una *ready queue* distinta per ciascuna classe di priorità, scegliendo il primo processo della coda non vuota a priorità più alta, ad esempio nell'ordine processi server, poi processi utente interattivi e infine processi utente normali.
### Scheduling real-time
- **Hard real-time**: la deadline di esecuzione non deve mai essere superata, ad esempio nei sistemi di controllo di centrali nucleari.
- **Soft real-time**: ritardi occasionali sono tollerabili, ad esempio nella riproduzione audio e video.
- **Processi periodici**: vengono attivati a cadenza regolare.
- **Processi aperiodici**: vengono scatenati da un evento sporadico.
- **Rate monotonic**, o RM: politica di scheduling basata sulle ipotesi che ogni processo periodico completi entro il proprio periodo, tutti i processi siano indipendenti e la preemption avvenga istantaneamente senza overhead. Adotta priorità **statica**, assegnando priorità più alta ai processi con frequenza più alta, cioè periodo più breve, su coda prioritaria con preemption.
- **Earliest deadline first**, o EDF: politica di scheduling per processi periodici che seleziona il processo con la deadline assoluta più prossima; adotta priorità **dinamica**, perché la priorità relativa tra due processi può cambiare nel tempo.

> [!example]- Caso d'esame: tecnica dell'aging contro la starvation, appello 2018-01-22, esercizio g.2d
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-01-22-testo.pdf|scritto 2018-01-22, g.2d]]
>
> **Testo:**
> Come funziona la tecnica denominata *aging* e come riesce ad evitare la starvation negli scheduler a priorità?
>
> **Soluzione:**
> L'*aging*, o invecchiamento, consiste nell'aumentare progressivamente e periodicamente la priorità dinamica dei processi che rimangono in attesa nella *ready queue* senza essere serviti, ad esempio incrementando la priorità di $+1$ ogni $T$ millisecondi di attesa. In questo modo anche un processo partito con priorità molto bassa, se trascurato a lungo da processi più prioritari, raggiungerà in tempo finito la priorità massima del sistema ottenendo con certezza la CPU ed eliminando così il rischio di *starvation*.

> [!example]- Caso d'esame: analisi inversa di un diagramma di Gantt SMP, appello 2018-07-17, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto 2018-07-17, g.1]]
>
> **Testo:**
> Sia dato il seguente diagramma di Gantt di uno scheduler nell'intervallo `0..15`:
> - `CPU 1`: `A` su `0..3`, `D` su `3..6`, `D` su `6..9`, `C` su `9..12`, `D` su `12..13`, `A` su `13..15`
> - `CPU 2`: `B` su `0..2`, `C` su `2..5`, `A` su `5..7`, `B` su `7..10`, `D` su `10..12`, `idle` su `12..14`, `D` su `14..15`
> - `I/O`: `B` su `2..7`, `C` su `7..9`, `A` su `9..13`, `D` su `13..14`
> Indicare le caratteristiche del sistema che si possono individuare dal diagramma, il tipo di scheduler utilizzato e mostrare la sequenza delle richieste dei processi. Ogni risposta deve essere opportunamente motivata.
>
> **Soluzione:**
> - **Caratteristiche del sistema**:
>   - Architettura **multiprocessore simmetrica SMP a 2 CPU** con **ready queue globale condivisa**, poiché i processi `A`, `C` e `D` migrano tra CPU 1 e CPU 2.
>   - **Unica unità di I/O condivisa gestita in modo FIFO**: `C` finisce il primo burst CPU a $t = 5$ ma attende fino a $t = 7$ che `B` liberi il dispositivo; `A` finisce a $t = 7$ ma avvia l'I/O solo a $t = 9$ quando `C` lo libera.
> - **Tipo di scheduler**: **Round Robin con time slice $q = 3\text{ ms}$**. Infatti `A` viene interrotto allo scadere dei `3 ms` a $t = 3$ quando `D` subentra su CPU 1; `D` termina il primo quanto a $t = 6$ e prosegue in `6..9` perché nessun altro processo è pronto; a $t = 9$ viene nuovamente prelazionato dopo `3 ms` da `C` rientrato dall'I/O.
> - **Sequenza delle richieste dei processi**:
>   - `A`, pronto a $t = 0$: `5 ms` di CPU in `0..3` e `5..7`, `4 ms` di I/O richiesto a $t = 7$ ed eseguito in `9..13`, infine `2 ms` di CPU in `13..15`.
>   - `B`, pronto a $t = 0$: `2 ms` di CPU in `0..2`, `5 ms` di I/O in `2..7`, infine `3 ms` di CPU in `7..10` fino al termine a $t = 10$.
>   - `C`, pronto entro $t = 2$ dopo `A` e `B`: `3 ms` di CPU in `2..5`, `2 ms` di I/O richiesto a $t = 5$ ed eseguito in `7..9`, infine `3 ms` di CPU in `9..12` fino al termine a $t = 12$.
>   - `D`, arrivato tra $t = 2$ e $t = 3$ dopo `C`: `9 ms` di CPU in `3..6`, `6..9`, `10..12` e `12..13`, poi `1 ms` di I/O in `13..14`, infine `1 ms` di CPU in `14..15`. Durante `12..14` la CPU 2 è `idle` perché `D` è sull'altra CPU in `12..13` e in I/O in `13..14`, mentre `A` è in I/O fino a `13` e poi usa la CPU 1 in `13..15`.

> [!example]- Caso d'esame: equivalenza tra Round Robin e priorità statica non-preemptive, appello 2019-09-13, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto 2019-09-13, g.1]]
>
> **Testo:**
> Sia dato in programma che elabori per $x$ millisecondi, compia una operazione di I/O su uno specifico device per $y$ millisecondi quindi faccia una elaborazione finale per $x$ millisecondi e termini. Si eseguano tre istanze dello stesso programma su un sistema monoprocessore. I tre processi iniziano l'esecuzione al tempo zero e accedono allo stesso device in modo mutualmente esclusivo: le richieste di I/O vengono gestite in modalità FIFO. Si confronti ora il comportamento di uno scheduler del processore round-robin con valore di time slice $m$ e quello di uno scheduler non preemptive a priorità statica (i tre processi hanno priorità diversa). A quali condizioni e per quali valori di $x$, $y$ e $m$ i due scheduler si comportano nello stesso modo?
>
> **Soluzione:**
> Siano $P_1, P_2, P_3$ i tre processi ordinati per priorità decrescente con $P_1 > P_2 > P_3$. Escluso il caso banale $x = 0$ senza calcolo CPU, per $x > 0$ i due scheduler producono la medesima esecuzione se e solo se valgono tutte e tre le condizioni seguenti:
> 1. **Ordine iniziale nella ready queue di Round Robin**: a $t = 0$ la coda *ready* del Round Robin deve contenere i processi nell'ordine di priorità decrescente $P_1, P_2, P_3$.
> 2. **$m \ge x$**: il time slice di RR non può essere minore di $x$, altrimenti RR interromperebbe $P_1$ dopo $m < x$ millisecondi, mentre lo scheduler non-preemptive fa completare a $P_1$ tutto il primo burst di durata $x$.
> 3. **$y > x$**:
>    - $P_1$ termina il primo burst e avvia l'I/O a $t = x$, completando l'I/O a $t = x + y$.
>    - Nel frattempo, poiché $m \ge x$, sia RR sia lo scheduler a priorità eseguono $P_2$ nell'intervallo $[x, 2x]$.
>    - All'istante $t = 2x$: se fosse $y \le x$, allora $P_1$ avrebbe già completato l'I/O in $x + y \le 2x$ rientrando nella *ready queue*, perciò lo scheduler a priorità sceglierebbe subito $P_1$ per il burst finale mentre RR sceglierebbe $P_3$ in testa alla coda FIFO.
>    - Con **$y > x$**, invece, a $t = 2x$ $P_1$ è ancora impegnato in I/O, per cui entrambi gli scheduler mandano in esecuzione $P_3$ in $[2x, 3x]$. I tre processi completano poi l'I/O sul device FIFO esattamente nell'ordine $P_1$ a $x + y$, $P_2$ a $x + 2y$ e $P_3$ a $x + 3y$, ritrovandosi nella *ready queue* già ordinati per priorità decrescente anche per la seconda fase di elaborazione.

> [!example]- Caso d'esame: scheduling di processi periodici, appello 2019-05-18, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-05-18-testo.pdf|scritto 2019-05-18, g.1]]
>
> **Testo:**
> In un sistema vengono eseguiti due tipi di processo, il tipo A richiede `3ms` di calcolo e termina, il tipo B richiede `4ms` di calcolo e poi termina. Processi di tipo A vengono attivati ogni `6 ms` (cioè al tempo 0, 6, 12, 18, 24, 30...) mentre processi di tipo B ogni `8ms` (al tempo 0, 8, 16, 24, 32, 40...). Ogni processo di tipo A deve completare l'esecuzione prima che inizi il successivo dello stesso tipo, e in modo equivalente ogni processo di tipo B deve terminare prima che venga eseguito il successivo.
> - a) è possibile eseguire i processi con uno scheduler non-preemptive a priorità con i processi di tipo B a maggiore priorità di quelli del tipo A?
> - b) è possibile eseguire i processi con uno scheduler non-preemptive a priorità con i processi di tipo A a maggiore priorità di quelli del tipo B?
> - c) è possibile eseguire i processi con uno scheduler round robin con timeslice `2ms`? (il primo a partire potrebbe essere di tipo A o di tipo B).
>
> **Soluzione:**
> Il fattore di utilizzo è $U = \frac{3}{6} + \frac{4}{8} = 1$, e l'iperperiodo è $\text{mcm}(6, 8) = 24\text{ ms}$.
> - **a) Priorità non-preemptive con $B > A$: no.** A $t = 0$ parte $B_0$ in `0..4`, poi parte $A_0$ in `4..7`, che supera la propria scadenza $t = 6$.
> - **b) Priorità non-preemptive con $A > B$: sì.** Nell'iperperiodo $[0, 24]$ tutte le deadline sono rispettate senza accumulare ritardi: `0..3` $A_0$ entro 6; `3..7` $B_0$ entro 8, non-preemptive quindi $A_1$ arrivato a $t = 6$ attende fino a $t = 7$; `7..10` $A_1$ entro 12; `10..14` $B_1$ entro 16; `14..17` $A_2$ entro 18; `17..21` $B_2$ entro 24; `21..24` $A_3$ entro 24. A $t = 24$ il sistema torna nelle condizioni iniziali e la sequenza si ripete all'infinito.
> - **c) Round Robin con $q = 2\text{ ms}$: no** in nessuno dei due ordini iniziali. Se parte prima $B_0$, la sequenza `0..2 B0`, `2..4 A0`, `4..6 B0`, `6..7 A0` fa mancare a $A_0$ la scadenza 6. Se parte prima $A_0$, si ha `0..2 A0`, `2..4 B0`, `4..5 A0`, `5..7 B0`, `7..9 A1`, `9..11 B1`, `11..12 A1` con $B_1$ già tornato in coda *ready* a $t = 11$ prima dell'arrivo di $A_2$ a $t = 12$, poi `12..14 B1`, `14..16 A2` con `1 ms` residuo; a $t = 16$ $A_2$ è prelazionato ed entra $B_2$ in `16..18`, così $A_2$ completa solo in `18..19` mancando la deadline $18$.

> [!example]- Caso d'esame: schedulabilità con Rate Monotonic, appello 2021-05-26, esercizio g.1
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2021-05-26-testo.pdf|scritto 2021-05-26, g.1]]
>
> **Testo:**
> Lo scheduler RM è a priorità statica, preemptive e gestisce processi periodici (processi che si riattivano periodicamente, allo scadere di un periodo se ne attiva una nuova istanza). Sono processi che fanno solo calcolo. Al fine di questo esercizio il costo del context switch sia considerato nullo.
> Si considerino due sistemi:
> - Sistema A: `p1` con periodo 15, priorità massima e tempo 5; `p2` con periodo 20, priorità media e tempo 5; `p3` con periodo 25, priorità minima e tempo 6.
> - Sistema B: `p1` con periodo 8, priorità massima e tempo 2; `p2` con periodo 16, priorità media e tempo 4; `p3` con periodo 32, priorità minima e tempo 16.
> I processi del sistema A sono schedulabili con RM? (si può costruire uno schedule di durata indefinita che consenta di eseguire tutti i processi). E i processi del sistema B?
>
> **Soluzione:**
> - **Sistema A: non schedulabile con RM.** Il fattore di utilizzo è $U_A = \frac{5}{15} + \frac{5}{20} + \frac{6}{25} = \frac{247}{300} \approx 0.8233$, superiore al limite sufficiente di Liu e Layland $3(2^{1/3} - 1) \approx 0.7798$ ma minore di $1$, per cui occorre simulare l'istante critico $t = 0$:
>   - `0..5`: `p1` completa entro 15.
>   - `5..10`: `p2` completa entro 20.
>   - `10..15`: `p3` esegue `5 ms` e ne resta `1 ms`.
>   - `15..20`: rientra `p1` con priorità massima e prelaziona `p3`.
>   - `20..25`: rientra `p2` con priorità maggiore di `p3`.
>   - `25..26`: `p3` completa il suo sesto millisecondo solo a $t = 26 > 25$, mancando la propria deadline.
> - **Sistema B: sì, schedulabile con RM.** Il fattore di utilizzo è $U_B = \frac{2}{8} + \frac{4}{16} + \frac{16}{32} = 1.00$. Poiché i periodi sono **armonici** ($8 \mid 16 \mid 32$), Rate Monotonic raggiunge l'utilizzo massimo del 100% senza perdere deadline: nell'iperperiodo $[0, 32]$, `p1` usa $4 \times 2 = 8\text{ ms}$, `p2` usa $2 \times 4 = 8\text{ ms}$, e `p3` riceve i restanti $16\text{ ms}$ negli intervalli `6..8`, `10..16`, `22..24` e `26..32`, completando esattamente a $t = 32$.

> [!example]- Caso d'esame: analisi di scheduling con priorità e periodicità, appello 2025-02-15, esercizio g.1
> **Testo:**
> Si ha un insieme di processi periodici o con priorità concorrenti in cui $P_1$ possiede la priorità massima, ottenendo la CPU con preemption immediata non appena transita in *Ready*, e $P_3$ possiede la priorità minima, risultando subordinato a tutti i burst dei processi a priorità più alta. Determinare il periodo minimo ammissibile del ciclo di $P_3$ se, partendo a $t = 0$ oppure al momento più favorevole $t = 2$, termina al tempo $t = 34$.
>
> **Soluzione:**
> - Se $P_3$ partisse all'istante iniziale $t = 0$, a causa delle interruzioni e preemption dei processi prioritari terminerebbe al tempo $t = 34$.
> - Se $P_3$ fosse posticipato al momento più favorevole $t = 2$, terminerebbe comunque al tempo $t = 34$.
> - Ne consegue che la durata utile minima o periodo minimo ammissibile del ciclo del sistema per garantire il rispetto delle scadenze senza interferenze è pari a **$32$** unità di tempo, cioè $34 - 2 = 32$.
