Il banchiere deve essere in grado di soddisfare tutte le richieste dei clienti, immediatamente o facendo aspettare un intervallo finito di tempo.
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
# Algoritmo dello struzzo
- Definizione: ignorare il problema dei deadlock simulando che non possano verificarsi.
- Motivazione: nei sistemi generici il costo computazionale e prestazionale necessario a prevenire o evitare sistematicamente i deadlock è spesso ingiustificato rispetto alla loro frequenza reale.
- Ambiti d'uso: approccio standard nei sistemi operativi Unix e Linux e nelle macchine virtuali come la JVM.
