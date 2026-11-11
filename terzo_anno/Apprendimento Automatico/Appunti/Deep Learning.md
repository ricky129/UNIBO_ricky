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
## Esempio
$$\sum_i w_ix_i+b=0$$
Questa funzione divide lo spazio cartesiano in due, in base al risultato del calcolo di una iterazione che sarà > o < di 1.