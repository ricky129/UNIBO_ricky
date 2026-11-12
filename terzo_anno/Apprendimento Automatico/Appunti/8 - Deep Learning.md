# Percettrone
![[Pasted image 20261111162616.png]]
Il percettrone è il modello fondamentale di un neurone artificiale a singolo strato per la classificazione binaria.
## Funzionamento
Il funzionamento si articola in questi elementi:
- **Input e pesi**: riceve diverse caratteristiche d'ingresso $x_1, x_2, \dots, x_n$, ciascuna moltiplicata per il rispettivo peso $w_1, w_2, \dots, w_n$ per determinare l'importanza di ogni feature;
- **Somma pesata e bias**: il blocco centrale $\sum$ calcola la combinazione lineare sommando i prodotti tra input e pesi, aggiungendo inoltre un termine di sfasamento detto **bias** ($b$), rappresentato dall'ingresso $+1$;
- **Funzione di attivazione a soglia binaria**: il risultato passa attraverso una funzione di attivazione a gradino che restituisce un'uscita pari a $1$ se la somma supera la soglia stabilita, oppure $0$ in caso contrario;
- **Ruolo del bias**: come evidenziato nella nota finale, il bias sposta la posizione della soglia geometricamente, permettendo di adattare la frontiera di decisione dei dati.
# Iperpiani
L'iperpiano è la funzione che divide il piano cartesiano in due (o, nel caso generale, più) parti: a una di loro, ad esempio sopra l'iperpiano, viene assegnata la classe 1, e all'altra 0, in modo da poter classificare i risultati ottenuti dai calcoli del percettrone.
$$\sum_i w_ix_i+b=0$$
Questa funzione divide lo spazio cartesiano in due, in base al risultato del calcolo di una iterazione che sarà > o < di 1.
## Esempio
Prendendo l'equazione mostrata nei lucidi:

$$-\frac{1}{2} x_1 + x_2 + 1 = 0$$

1. Si isola $x_2$ portando gli altri termini a destra dell'uguale:
    
    $$x_2 = \frac{1}{2} x_1 - 1$$
    
2. Si scelgono due valori di prova per $x_1$ per calcolare i corrispondenti valori e trovare i punti:
    
    - Ponendo $x_1 = 0$, si ottiene $x_2 = \frac{1}{2}(0) - 1 = -1$, generando il punto di coordinate $(0, -1)$.
        
    - Ponendo $x_1 = 2$, si ottiene $x_2 = \frac{1}{2}(2) - 1 = 0$, generando il punto di coordinate $(2, 0)$.
        

Unendo questi due punti sul piano si traccia l'intera retta che separa le regioni dello spazio.
![[Pasted image 20261112094600.png]]
# Connettivo logico NAND

![[Pasted image 20261112094732.png|158]]

Un percettrone può realizzare la porta NAND? Sì: esistono pesi $w_1,w_2$ e un bias $b$ tali che
$$
\operatorname{NAND}(x_1,x_2)=
\begin{cases}
1 & \text{se } w_1x_1+w_2x_2+b\ge 0,\\
0 & \text{altrimenti}.
\end{cases}
$$
I parametri si possono trovare con un ragionamento analitico oppure addestrando il percettrone.

## Metodo analitico
La tabella di verità impone queste condizioni:

| $x_1$ | $x_2$ | Uscita $y$ | Condizione sui parametri |
|:---:|:---:|:---:|:---|
| 0 | 0 | 1 | $b\ge 0$ |
| 0 | 1 | 1 | $w_2+b\ge 0$ |
| 1 | 0 | 1 | $w_1+b\ge 0$ |
| 1 | 1 | 0 | $w_1+w_2+b<0$ |

Poiché gli ingressi sono simmetrici, possiamo scegliere pesi uguali, $w_1=w_2=w$. Le condizioni si riducono a:
$$
b\ge 0,\qquad w+b\ge 0,\qquad 2w+b<0.
$$
Perciò, dato un $b\ge 0$, il peso deve soddisfare
$$
-b\le w<-\frac{b}{2}.
$$
Per esempio, scegliendo $b=3$ si può prendere $w=-2$, ottenendo $w_1=w_2=-2$ e $b=3$, come nelle slide. Anche $b=1{,}5$ e $w=-1$ sono una soluzione valida.

## Apprendimento con l'algoritmo del percettrone
Invece di risolvere le disequazioni direttamente, si possono inizializzare pesi e bias e aggiornarli sugli esempi della tabella di verità. Per ogni esempio:
1. Si calcola l'uscita predetta $\hat y$.
2. Se $\hat y\ne y$, si aggiornano i parametri:
   $$
   w_i\leftarrow w_i+\eta(y-\hat y)x_i,
   \qquad
   b\leftarrow b+\eta(y-\hat y),
   $$
   dove $\eta$ è il learning rate.
La porta NAND è linearmente separabile: esiste una retta che separa gli input con uscita 1 da quello con uscita 0. Perciò il teorema di convergenza del percettrone garantisce che l'algoritmo trovi una soluzione in un numero finito di aggiornamenti.

# Percettroni multistrato
In certi casi non è possibile, con solo un percettrone, creare una funzione che separi le (due o più) classi di punti. Ciò non è dovuto al numero ridotto di variabili, ma alla **natura strettamente lineare** del percettrone, perché **la frontiera è sempre un iperpiano piatto**: il percettrone calcola una combinazione lineare dei suoi ingressi $\sum_{i=1}^n w_i x_i + b$. Di conseguenza, la condizione di confine $\sum w_i x_i + b = 0$ definisce sempre una geometria piatta:
- Con **2 ingressi**, la frontiera di separazione è una **retta**4.
- Con **3 ingressi**, la frontiera di separazione è un **piano**.
- Con $n$ **ingressi**, la frontiera di separazione è un **iperpiano piatto a** $n-1$ **dimensioni**.
![[Pasted image 20261112095901.png|362]]
