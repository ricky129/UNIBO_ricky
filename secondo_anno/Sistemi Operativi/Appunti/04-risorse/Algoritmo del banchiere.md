Il banchiere deve essere in grado di soddisfare tutte le richieste dei clienti, immediatamente o facendo aspettare un intervallo finito di tempo.

> [!example]- Caso d'esame: condizioni necessarie per l'algoritmo del banchiere — Appello 2017-06-19 (g.2c)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2017-06-19-testo.pdf|scritto-2017-06-19 (g.2c)]]
>
> **Testo:**
> Quali sono le condizioni necessarie per poter applicare l'algoritmo del banchiere?
>
> **Soluzione:**
> Per applicare l'algoritmo del banchiere devono valere le seguenti condizioni:
> 1. il numero totale di istanze per ciascuna classe di risorse è noto e fisso (o comunque non diminuisce inattesamente);
> 2. il numero massimo di processi/clienti e soprattutto il **credito massimo (`max`)** che ciascun processo potrà richiedere per ogni risorsa sono dichiarati **a priori** prima dell'esecuzione;
> 3. le risorse concesse sono riutilizzabili e non distruttive: ogni processo, una volta soddisfatto fino al proprio credito massimo, termina in tempo finito rilasciando tutte le risorse detenute;
> 4. i processi possono attendere le risorse, ma non esistono dipendenze di sincronizzazione incrociata tra processi tali da impedire a un processo che ha ottenuto tutte le risorse richieste di completare e rilasciarle.
# Dati
$N$ = n clienti;
$IC$ = capitale iniziale;
$c_i$ = limite di credito del cliente, $c \leq IC$;
$p_i$ = denaro prestato al cliente $i$ ($p_i \leq c_i$), ovvero le risorse attualmente assegnate a un processo;
$n_i=c_i-p_i$: credito residuo del cliente $i$, ovvero le risorse di cui ha bisogno per completare la sua esecuzione;
$n_s(j)$ è il bisogno residuo del processo scelto al $j$-esimo passo della permutazione;
$\text{COH} = IC- \sum_{i=1...N} p_i$ = saldo di cassa.
# Stati
## Stato SAFE
Sia $s$ una **permutazione dei valori $1 \dots N$**. Consideriamo una permutazione per simulare l'ordine misto in cui vengono eseguiti i processi, il cui numero indica solamente l'ordine di creazione. Esempio con $N = 4$: $s = 1, 3, 4, 2$:
- indichiamo con $s(i)$ l'**$i$-esima posizione della sequenza**;
- si calcoli il **vettore** $\text{avail}$ come segue:
$$\begin{aligned}
  \text{avail}[1] &= \text{COH} \\
  \text{avail}[j+1] &= \text{avail}[j] + p_{s(j)}, \quad \text{con } j = 1 \dots N-1
  \end{aligned}$$
  $\text{avail}[j]$ indica le risorse libere del sistema al passo $j$ della permutazione, ovvero quelle che devono essere ancora assegnate a un processo. $\text{avail}[j+1] = \text{avail}[j] + p_{s(j)}$ perché dopo la terminazione del processo $j$ le risorse libere saranno composte dalle risorse $\text{avail}[j+1]$ del sistema + quelle liberate dal processo $j$ appena terminato, ovvero $p_s(j)$.
- Uno stato del sistema si dice **safe** se vale la seguente condizione:
$$n_{s(j)} \le \text{avail}[j], \quad \text{con } j = 1 \dots N$$
## Stato UNSAFE
È condizione necessaria *ma non sufficiente* per avere deadlock. Ovvero, un sistema in uno stato **UNSAFE** può evolvere senza procurare alcun deadlock.

> [!example]- Caso d'esame: invocazione del banchiere e gestione dello stato unsafe — Appelli 2018-02-12 (g.2a), 2018-05-28 (g.2d), 2019-07-15 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto-2018-02-12 (g.2a)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-05-28-testo.pdf|scritto-2018-05-28 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-07-15-testo.pdf|scritto-2019-07-15 (g.2d)]]
>
> **Testo:**
> - *2018-02-12 (g.2a)*: Quando viene richiamato l'algoritmo del Banchiere e cosa succede se lo stato risultante viene valutato unsafe (non safe)?
> - *2018-05-28 (g.2d)*: Cosa occorre fare per evitare il deadlock quando lo stato calcolato dall'algoritmo del banchiere risulta unsafe?
> - *2019-07-15 (g.2d)*: Quando viene richiamato l'algoritmo del Banchiere e cosa succede se il risultato dell'algoritmo mostra che lo stato non è safe?
>
> **Soluzione:**
> L'algoritmo del banchiere viene invocato **ogni volta che un processo richiede l'allocazione di nuove risorse** (prima di concederle effettivamente). Il sistema simula temporaneamente la concessione aggiornando `alloc`, `need` e `COH` e verifica se lo stato ipotetico è *safe*.
> Se lo stato risultante è **unsafe**, non significa che il sistema sia già in deadlock, ma che non è più possibile garantire l'assenza di deadlock nel caso peggiore. Per evitare il deadlock, il sistema operativo **annulla la simulazione** (ripristina lo stato precedente), **nega temporaneamente l'allocazione** e **sospende il processo richiedente**, che verrà risvegliato solo quando altri processi avranno rilasciato abbastanza risorse da rendere *safe* la sua richiesta.
# Simulazione
## Situazione iniziale
- Capitale iniziale $IC$: $150$
- Saldo di cassa $\text{COH}$: $150$

| Cliente $i$ | Limite di credito del cliente, $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ |
| :---------: | :----------------------------------: | :--------------------: | :-------------------: |
|      1      |                 100                  |           0            |          100          |
|      2      |                  20                  |           0            |          20           |
|      3      |                  30                  |           0            |          30           |
|      4      |                  50                  |           0            |          50           |
|      5      |                  70                  |           0            |          70           |

## Esempio di stato safe
- Capitale iniziale $IC$: $150$
- Saldo di cassa $\text{COH}$: $0$

| Cliente $i$ | Limite di credito del cliente, $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ |
| :---------: | :----------------------------------: | :--------------------: | :-------------------: |
|      1      |                 100                  |           70           |          30           |
|      2      |                  20                  |           10           |          10           |
|      3      |                  30                  |           30           |           0           |
|      4      |                  50                  |           10           |          40           |
|      5      |                  70                  |           30           |          40           |

La sequenza $3, 2, 1, 4, 5$ consente di soddisfare tutte le richieste.
## Regola pratica per il banchiere a singola valuta
Nel caso a singola valuta, lo stato safe si può verificare ordinando i processi per valori crescenti del credito residuo $n_i$ (questo mi sembra un metodo molto naïve). Se esiste una sequenza in grado di verificare la safety dello stato, anche la sequenza ordinata per valori crescenti di $n_i$ permette di verificarla.
## Verifica dello stato safe
- Capitale iniziale $IC$: $150$
- Saldo di cassa $\text{COH}$: $0$
Ordinando i clienti per valori crescenti di $n_i$, si ottiene la sequenza $3, 2, 1, 4, 5$:

| Cliente $i$ | limite di credito del cliente $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ | $\text{avail}[j]$ | Condizione $n_i \le \text{avail}[j]$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 3 | 30 | 30 | 0 | 0 | $0 \le 0$, soddisfacibile: rilascia 30 |
| 2 | 20 | 10 | 10 | 30 | $10 \le 30$, soddisfacibile: rilascia 10 |
| 1 | 100 | 70 | 30 | 40 | $30 \le 40$, soddisfacibile: rilascia 70 |
| 4 | 50 | 10 | 40 | 110 | $40 \le 110$, soddisfacibile: rilascia 10 |
| 5 | 70 | 30 | 40 | 120 | $40 \le 120$, soddisfacibile: rilascia 30 |

Prendiamo come esempio la seconda riga della tua tabella, quella del **cliente 2**, dove $\text{avail}[2] = 30$, il prestito attuale è $p_2 = 10$ e il credito residuo è $n_2 = 10$. Nella simulazione avvengono tre passaggi consecutivi:
1. **Il cliente chiede tutto il credito residuo $n_2$:** l'algoritmo ipotizza il caso peggiore, cioè che il cliente 2 chieda subito tutti i $10$ che gli mancano per arrivare al suo limite $c_2 = 20$. La condizione $10 \le 30$ verifica proprio che la banca abbia abbastanza liquidità per coprire questa richiesta.
2. **La banca eroga i $10$:** in questo preciso istante, durante l'esecuzione del cliente 2, la cassa della banca scende davvero a $30 - 10 = 20$. Il cliente 2 ora ha in mano $p_2 + n_2 = 10 + 10 = 20$, cioè il massimo assoluto che potrà mai richiedere.
3. **Il cliente termina e restituisce tutto:** poiché ha raggiunto il suo tetto massimo $c_2 = 20$, il cliente 2 non può rompere l'esecuzione chiedendo altre risorse. Completa quindi il suo lavoro e restituisce alla banca **l'intero importo** che aveva in mano: i $10$ appena presi in prestito **più** i $10$ del prestito iniziale $p_2$.
Il calcolo completo della cassa per passare al turno successivo è quindi:
$$\text{avail}[3] = (\text{avail}[2] - n_2) + n_2 + p_2 = (30 - 10) + 10 + 10 = 40$$
### **Perché nella formula si vede solo $\text{avail}[j] + p_i$**
Poiché il termine $-n_2$ del prelievo e il termine $+n_2$ della restituzione si annullano sempre a vicenda, la formula viene semplificata direttamente in:
$$\text{avail}[3] = \text{avail}[2] + p_2 = 30 + 10 = 40$$
Lo stesso vale per ogni altra riga, ad esempio per il cliente 1: prende i $30$ di credito residuo portando momentaneamente la cassa da $40$ a $10$, raggiunge il suo limite massimo $c_1 = 100$, termina e restituisce sia i $30$ appena presi sia i $70$ di prestito iniziale $p_1$, portando la cassa al turno successivo a $10 + 30 + 70 = 110$.
Il controllo $n_i \le \text{avail}[j]$ serve esattamente a garantire che, durante il passaggio intermedio del punto 2, la cassa della banca non scenda mai sotto zero.
La sequenza $3, 2, 1, 4, 5$ soddisfa tutti i clienti in ordine: lo stato è safe.
## Esempio di stato unsafe
- Capitale iniziale $IC$: $150$
- Saldo di cassa $\text{COH}$: $10$

| Cliente $i$ | limite di credito del cliente $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ |
| :---: | :---: | :---: | :---: |
| 1 | 100 | 65 | 35 |
| 2 | 20 | 10 | 10 |
| 3 | 30 | 5 | 25 |
| 4 | 50 | 15 | 35 |
| 5 | 70 | 35 | 35 |

## Verifica dello stato unsafe
- Capitale iniziale $IC$: $150$
- Saldo di cassa $\text{COH}$: $10$
Ordinando i clienti per valori crescenti di $n_i$, l'unica sequenza candidata è $2, 3, 1, 5, 4$:

| Cliente $i$ | limite di credito del cliente $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ | $\text{avail}[j]$ | Esito |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 2 | 20 | 10 | 10 | 10 | $10 \le 10$, soddisfacibile: rilascia 10 |
| 3 | 30 | 5 | 25 | 20 | $25 > 20$, condizione non soddisfatta |
| 1 | 100 | 65 | 35 | 25 | $35 > 25$, condizione non soddisfatta |
| 5 | 70 | 35 | 35 | non raggiungibile | |
| 4 | 50 | 15 | 35 | non raggiungibile | |

Dopo il cliente 2, con cassa disponibile pari a $20$, nessun altro processo può essere soddisfatto. Lo stato è quindi unsafe.
## Relazione tra stato unsafe e deadlock
Uno stato unsafe non implica necessariamente un deadlock. Ad esempio, se il cliente 5 restituisce spontaneamente il proprio prestito di $35$ senza richiedere prima il credito residuo, il sistema torna in uno stato safe:
- Nuovo saldo di cassa $\text{COH}$: $10 + 35 = 45$, con $p_5 = 0$ e $n_5 = 70$

| Cliente $i$ | limite di credito del cliente $c_i$ | Prestito attuale $p_i$ | Credito residuo $n_i$ | $\text{avail}[j]$ | Esito |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 2 | 20 | 10 | 10 | 45 | $10 \le 45$, rilascia 10 |
| 3 | 30 | 5 | 25 | 55 | $25 \le 55$, rilascia 5 |
| 1 | 100 | 75 | 35 | 60 | $35 \le 60$, rilascia 75 |
| 4 | 50 | 15 | 35 | 135 | $35 \le 135$, rilascia 15 |
| 5 | 70 | 0 | 70 | 150 | $70 \le 150$ |

# Algoritmo del banchiere multivaluta
## Modello multivaluta
Nei sistemi operativi reali sono presenti diverse classi di risorse:
- il denaro corrisponde alle risorse di sistema;
- le diverse valute corrispondono a classi distinte di risorse (chiaramente non sono convertibili);
- il sistema deve allocare le risorse ai processi garantendo l'assenza di situazioni di deadlock.
## Dati e notazione
- $N$: numero di processi o clienti.
- $\overline{IC}$: vettore del capitale iniziale, con un elemento per ciascuna risorsa o valuta.
- $\overline{c}_i$: vettore del limite di credito del cliente $i$, con $\overline{c}_i \le \overline{IC}$.
- $\overline{p}_i$: vettore delle risorse attualmente assegnate al cliente $i$, con $\overline{p}_i \le \overline{c}_i$.
- $\overline{n}_i = \overline{c}_i - \overline{p}_i$: vettore del fabbisogno residuo del cliente $i$.
- $\overline{\text{COH}} = \overline{IC} - \sum_{i=1}^N \overline{p}_i$: vettore delle risorse attualmente disponibili in cassa.
## Definizione di stato safe multivaluta
Sia $s$ una permutazione degli indici $1 \dots N$, dove $s(i)$ indica l'$i$-esimo processo nella sequenza.
Si definisce il vettore $\overline{\text{avail}}$:
$$\begin{aligned}
\overline{\text{avail}}[1] &= \overline{\text{COH}} \\
\overline{\text{avail}}[j+1] &= \overline{\text{avail}}[j] + \overline{p}_{s(j)}, \quad \text{con } j = 1 \dots N-1
\end{aligned}$$
Uno stato del sistema è safe se per ogni passo della permutazione vale componente per componente:
$$\overline{n}_{s(j)} \le \overline{\text{avail}}[j], \quad \text{con } j = 1 \dots N$$
## Ricerca della sequenza safe
Nel caso multivaluta la regola di ordinare i processi per valori crescenti di $n_i$ non è applicabile, poiché l'ordine dei bisogni residui può differire tra le diverse classi di risorsa.
La sequenza si costruisce passo dopo passo aggiungendo un qualunque processo completamente soddisfacibile (tutte le risorse) con le risorse correntemente libere:
$$\overline{n}_{s(j)} \le \overline{\text{avail}}[j]$$
## Teorema dell'algoritmo del banchiere
### **Enunciato**
Se durante la costruzione della sequenza $s$ si giunge a un punto in cui nessun processo rimanente è soddisfacibile, lo stato non è safe: non esiste alcuna sequenza in grado di portare a termine tutti i processi.
### **Dimostrazione per assurdo**
Si supponga per assurdo che lo stato sia safe e che esista quindi una sequenza valida $C'$ che soddisfa tutti i processi. Sia $C$ la sequenza che si è interrotta senza poter proseguire.
Siano definiti:
- $H = \{ p \in \text{processi} \mid p \notin C \}$, l'insieme dei processi non ancora inclusi in $C$;
- $h$, il primo elemento dell'insieme $H$ che compare all'interno della sequenza valida $C'$;
- $C''$, il prefisso di $C'$ che precede immediatamente l'esecuzione di $h$.
Poiché $h$ è il primo elemento di $H$ a comparire in $C'$, tutti i processi che precedono $h$ in $C'$ devono appartenere a $C$, ovvero $C'' \subseteq C$.
Le risorse disponibili al momento dell'esecuzione di $h$ in $C'$ sono:
$$\text{avail}(C'') = \text{COH} + \sum_{j \in C''} p_j$$
Dato che $h$ è eseguibile in $C'$, vale:
$$n_h \le \text{avail}(C'')$$
Le risorse disponibili al termine della sequenza interrotta $C$ sono:
$$\text{avail}(C) = \text{COH} + \sum_{j \in C} p_j$$
Poiché $C'' \subseteq C$ e le allocazioni $p_j$ sono non negative ($p_j \ge 0$), si ha:
$$\text{avail}(C'') \le \text{avail}(C)$$
Di conseguenza:
$$n_h \le \text{avail}(C'') \le \text{avail}(C) \implies n_h \le \text{avail}(C)$$
Il processo $h$ risulta quindi soddisfacibile anche al termine della sequenza $C$. Questo contraddice l'ipotesi iniziale che la sequenza $C$ non fosse ulteriormente estendibile. Non può dunque esistere alcuna sequenza valida $C'$, confermando che lo stato non è safe.

> [!example]- Caso d'esame: banchiere a due valute — Appello 2018-02-12 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-02-12-testo.pdf|scritto-2018-02-12 (g.1)]]
>
> **Testo:**
> Si consideri lo stato seguente dell'algoritmo del banchiere con due valute:
> - Valuta A: $\text{COH} = x$
> - Valuta B: $\text{COH} = y$
> - `p1`: credito $(6, 8)$, assegnati $(4, 5)$
> - `p2`: credito $(6, 3)$, assegnati $(3, 3)$
> - `p3`: credito $(6, 8)$, assegnati $(2, 4)$
>
> Denotare l'insieme di tutti i valori $(x, y)$ per i quali lo stato sopra indicato risulta safe.
>
> **Soluzione:**
> I fabbisogni residui $\overline{n}_i = \overline{c}_i - \overline{p}_i$ sono:
> - `p1`: $\overline{n}_1 = (6-4, 8-5) = (2, 3)$
> - `p2`: $\overline{n}_2 = (6-3, 3-3) = (3, 0)$
> - `p3`: $\overline{n}_3 = (6-2, 8-4) = (4, 4)$.
>
> Analizziamo quale processo può partire per primo da $\overline{\text{COH}} = (x, y)$:
> - Se parte **`p1`**, serve $x \ge 2 \land y \ge 3$. Dopo `p1` la cassa diventa $(x+4, y+5) \ge (6, 8)$, sufficiente a soddisfare sia `p2` sia `p3`.
> - Se parte **`p2`**, serve $x \ge 3 \land y \ge 0$. Dopo `p2` la cassa diventa $(x+3, y+3) \ge (6, 3)$, che soddisfa sempre `p1` ($(2, 3) \le (6, 3)$) qualunque sia $y \ge 0$, e poi `p3` ($(4, 4) \le (x+7, y+8)$).
> - Se parte **`p3`**, serve $x \ge 4 \land y \ge 4$, già compreso nei casi precedenti.
>
> Pertanto lo stato è **safe** per tutti e soli i valori $(x, y) \in \mathbb{N}^2$ tali che:
> $$\{(x, y) \in \mathbb{N}^2 \mid (x = 2 \land y \ge 3) \lor (x \ge 3 \land y \ge 0)\}$$

> [!example]- Caso d'esame: costruzione di stato unsafe al confine con safe — Appello 2018-06-21 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-06-21-testo.pdf|scritto-2018-06-21 (g.1)]]
>
> **Testo:**
> Costruire uno stato di un banchiere a tre valute in modo che sia unsafe. Questo stato deve essere tale che aggiungendo una istanza (una unità di valuta) di ogni valuta lo stato torni safe ma se si aggiungesse una unità a solamente una o due valute rimarrebbe unsafe. Ricordarsi che, per ogni valuta, il fido concesso ad ogni cliente deve essere minore o uguale della dotazione totale del banchiere.
>
> **Soluzione:**
> Consideriamo tre valute $(A, B, C)$ con dotazione iniziale totale $\overline{IC} = (3, 3, 3)$, cassa attuale $\overline{\text{COH}} = (0, 0, 0)$ e 3 processi $P_1, P_2, P_3$ identici:
> - $\overline{c}_i = (2, 2, 2) \le (3, 3, 3)$ per $i = 1, 2, 3$
> - $\overline{p}_i = (1, 1, 1)$ per $i = 1, 2, 3$
> - $\overline{n}_i = (1, 1, 1)$ per $i = 1, 2, 3$.
>
> Verifica:
> - Con $\overline{\text{COH}} = (0, 0, 0)$ o aggiungendo $+1$ a una sola o a due valute, almeno una componente della cassa rimane $0 < 1$, quindi nessun processo soddisfa $\overline{n}_i \le \overline{\text{COH}}$ e lo stato resta **unsafe**.
> - Aggiungendo $(1, 1, 1)$, si ottiene $\overline{\text{COH}}' = (1, 1, 1) \ge \overline{n}_1$: termina $P_1$ liberando $(1,1,1) \implies (2,2,2)$, poi terminano $P_2$ e $P_3$ $\implies$ stato **safe**.

> [!example]- Caso d'esame: capitale iniziale minimo a tre valute — Appelli 2019-01-15 (g.1), 2020-01-15 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-01-15-testo.pdf|scritto-2019-01-15 (g.1)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-01-15-testo.pdf|scritto-2020-01-15 (g.1)]]
>
> **Testo:**
> Si consideri l'algoritmo del banchiere a tre valute. Si prenda in considerazione una situazione nella quale tre processi `p1`, `p2`, `p3` abbiano un massimo credito disponibile rispettivamente di $(3, 2, 3)$, $(3, 3, 2)$, $(2, 3, 3)$, cioè per esempio `p1` può prendere in prestito $3$ unità della prima e della terza valuta ma solo $2$ della seconda. In un certo istante `p1` ha $2$ unità della prima valuta, `p2` ha $2$ unità della seconda, `p3` ha $3$ unità della terza e nessuna altra risorsa è stata assegnata. Qual è il capitale iniziale minimo che consente allo stato di essere safe? (considerare tutti i casi possibili e spiegare bene il procedimento).
>
> **Soluzione:**
> Riepilogo stato corrente:
> - `p1`: $\overline{c}_1 = (3,2,3)$, $\overline{p}_1 = (2,0,0) \implies \overline{n}_1 = (1,2,3)$
> - `p2`: $\overline{c}_2 = (3,3,2)$, $\overline{p}_2 = (0,2,0) \implies \overline{n}_2 = (3,1,2)$
> - `p3`: $\overline{c}_3 = (2,3,3)$, $\overline{p}_3 = (0,0,3) \implies \overline{n}_3 = (2,3,0)$.
>
> Totale già allocato: $\sum \overline{p}_i = (2, 2, 3)$, quindi per ogni scelta di capitale iniziale $\overline{IC}$ la cassa è $\overline{\text{COH}} = \overline{IC} - (2, 2, 3)$ (con vincolo $\overline{IC} \ge (3, 3, 3)$ affinché valga $\overline{c}_i \le \overline{IC}$). Esaminiamo tutte le $3! = 6$ permutazioni possibili:
> 1. **`p1 -> p2 -> p3`** o **`p1 -> p3 -> p2`**: `p1` richiede $\overline{\text{COH}} \ge (1, 2, 3) \implies \overline{IC} \ge (3, 4, 6)$. Dopo `p1`, `avail` $\ge (3, 2, 3)$, sufficiente per `p2` e poi `p3`. Capitale minimale: **$(3, 4, 6)$** (13 unità).
> 2. **`p2 -> p3 -> p1`**: `p2` richiede $\overline{\text{COH}} \ge (3, 1, 2) \implies \overline{IC} \ge (5, 3, 5)$. Dopo `p2`, `avail` $= (3, 3, 2) \ge \overline{n}_3 = (2, 3, 0)$; dopo `p3`, `avail` $= (3, 3, 5) \ge \overline{n}_1 = (1, 2, 3)$. Capitale minimale: **$(5, 3, 5)$** (13 unità). *(La sequenza `p2 -> p1 -> p3` richiederebbe $(5, 3, 6)$, meno vantaggiosa.)*
> 3. **`p3 -> p1 -> p2`**: `p3` richiede $\overline{\text{COH}} \ge (2, 3, 0) \implies \overline{IC} \ge (4, 5, 3)$. Dopo `p3`, `avail` $= (2, 3, 3) \ge \overline{n}_1 = (1, 2, 3)$; dopo `p1`, `avail` $= (4, 3, 3) \ge \overline{n}_2 = (3, 1, 2)$. Capitale minimale: **$(4, 5, 3)$** (12 unità). *(La sequenza `p3 -> p2 -> p1` richiederebbe $(5, 5, 3)$, meno vantaggiosa.)*
>
> **Conclusione**: i vettori di capitale iniziale minimali (non confrontabili componente per componente) che rendono safe lo stato sono **$(4, 5, 3)$**, **$(3, 4, 6)$** e **$(5, 3, 5)$**; il minimo in assoluto per somma totale di unità di risorse è **$(4, 5, 3)$** (12 unità complessive).

> [!example]- Caso d'esame: analisi di deadlock e grafo di Holt multirisorsa — Appelli 2018-07-17 (g.2d), 2020-02-20 (g.1)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2018-07-17-testo.pdf|scritto-2018-07-17 (g.2d)]], [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2020-02-20-testo.pdf|scritto-2020-02-20 (g.1)]]
>
> **Testo:**
> - *2018-07-17 (g.2d)*: Dimostrare che un ciclo in un grafo di Holt multirisorsa non è condizione sufficiente perché ci sia un deadlock.
> - *2020-02-20 (g.1)*: In un sistema ci sono 3 classi di risorse $A, B, C$ e 4 processi $p, q, r, s$. In un determinato istante le tre risorse della classe $A$ sono assegnate a $p$ (due risorse) e a $s$ (1 risorsa), l'unica risorsa della classe $B$ è assegnata ad $r$ mentre le due risorse della classe $C$ sono assegnate a $q$ ed a $r$. Sono pendenti le seguenti richieste: $p$ ed $s$ richiedono una risorsa della classe $C$ e $q$ chiede una risorsa della classe $A$. Lo stato così determinato è di deadlock? Mostrare il procedimento usato per ottenere la risposta.
>
> **Soluzione:**
> - **Parte teorica (`2018-07-17 g.2d`)**: In presenza di classi di risorse con più istanze, un ciclo può coinvolgere solo una parte delle istanze mentre altre istanze della stessa classe sono detenute da processi privi di richieste pendenti (nodi non bloccati). Controesempio: due classi $R_1, R_2$ con $2$ istanze ciascuna e quattro processi $P_1, P_2, P_3, P_4$: $P_1$ detiene $R_1$ e chiede $R_2$, $P_2$ detiene $R_2$ e chiede $R_1$ (formando il ciclo $P_1 \to R_2 \to P_2 \to R_1 \to P_1$), mentre $P_3$ detiene la seconda istanza di $R_1$ e $P_4$ la seconda di $R_2$ senza ulteriori richieste. $P_3$ e $P_4$ possono terminare e liberare $R_1$ ed $R_2$, sbloccando $P_1$ e $P_2$ (il grafo è riducibile: niente deadlock).
> - **Parte applicativa (`2020-02-20 g.1`)**:
>   - Risorse totali: $E = (3, 1, 2)$; assegnate: $p=(2,0,0), q=(0,0,1), r=(0,1,1), s=(1,0,0) \implies \overline{\text{avail}} = (0, 0, 0)$.
>   - Richieste pendenti: $p=(0,0,1), q=(1,0,0), r=(0,0,0), s=(0,0,1)$.
>   - **Riduzione del grafo di Holt**:
>     1. Il processo **$r$** non ha richieste pendenti ($(0,0,0) \le (0,0,0)$): può completare rilasciando $(0, 1, 1) \implies \overline{\text{avail}} = (0, 1, 1)$.
>     2. Ora la richiesta di **$p$** ($(0,0,1) \le (0,1,1)$) può essere soddisfatta: $p$ completa e rilascia $(2,0,0) \implies \overline{\text{avail}} = (2, 1, 1)$.
>     3. Ora sia **$q$** ($(1,0,0)$) sia **$s$** ($(0,0,1)$) possono essere soddisfatti e terminare fino a liberare tutto $(3, 1, 2)$.
>   - **Risposta**: lo stato **non è di deadlock** (notare peraltro che il grafo presenta un ciclo su $p \to C \to q \to A \to p$, confermando il punto precedente!).
# Algoritmo dello struzzo
- Definizione: ignorare il problema dei deadlock simulando che non possano verificarsi.
- Motivazione: nei sistemi generici il costo computazionale e prestazionale necessario a prevenire o evitare sistematicamente i deadlock è spesso ingiustificato rispetto alla loro frequenza reale.
- Ambiti d'uso: approccio standard nei sistemi operativi Unix e Linux e nelle macchine virtuali come la JVM.
