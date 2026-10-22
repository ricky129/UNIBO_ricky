Classifichiamo le parole nei documenti in modo che ciascuna variabile aleatoria $X_i$ e $Y$ siano le varie parole del vocabolario, della categoria $\ell$ e in posizione $i$:
$$\theta_{i,\text{word},\ell}=P(X_{i}=\text{word}|Y=\ell)$$
ovvero la probabilità che nel documento della categoria $\ell$ la parola **word** appaia in posizione $i$. Assumiamo che tutti gli eventi siano [[Naïve Bayes#Assunzione di indipendenza condizionale|indipendenti condizionatamente alla classe]] e che la probabilità sia indipendente dalla posizione.
# Training e Classificazione (Naive Bayes)

Per le formule generali del classificatore e la stima dei parametri, vedi [[Naïve Bayes#Apprendimento e stima dei parametri|Naïve Bayes]].
- Per ogni possibile valore $y_k$ di $Y$, stimiamo la probabilità a priori di appartenere alla categoria $y_k$:
$$\pi_k = P(Y = y_k)$$
- Per ogni possibile parola $w_j$ del vocabolario (valore $x_{ij}$ dell'attributo $X_i$), stimiamo la probabilità condizionata che la feature $X_i$ assuma quel valore dato che la classe è $y_k$:
$$\theta_{ijk} = P(X_i = x_{ij} \mid Y = y_k)$$
- **Classificazione** di $a^{new} = \langle a_1, \dots, a_n \rangle$, ovvero sequenza di $n$ parole appartenenti al vocabolario $w_j$:
  - **Forma standard** (con prodotti):
$$\begin{aligned} 
    Y^{new} &= \arg \max_{y_k} P(Y = y_k) \cdot \prod_i P(X_i = a_i \mid Y = y_k) \\ 
    &= \arg \max_k \pi_k \cdot \prod_i \theta_{ijk} 
    \end{aligned}$$
    *dove $x_{ij} = a_i$

  - **Log-likelihood** per evitare l'underflow numerico e trasformare i prodotti in somme, come spiegato in [[Da prodotti a log]]:
$$\begin{aligned}
    Y^{new} &= \arg \max_{y_k} \log\left(P(Y = y_k) \cdot \prod_i P(X_i = a_i \mid Y = y_k)\right) \\
    &= \arg \max_k \log(\pi_k) + \sum_i \log(\theta_{ijk})
    \end{aligned}$$
  - Assumendo $\theta_{ijk} = \theta_{i'jk} = \theta_{jk}$, semplifichiamo per posizione:
$$\sum_i \log(\theta_{ijk}) = \sum_j n_j \cdot \log(\theta_{jk})$$

> [!NOTE] Nota
>  dove $w_j$ (valore $x_{ij}$ dell'attributo $X_i$) è la $j$-esima parola del vocabolario ed $n_j$ è il numero di occorrenze di quella parola nel documento da classificare.

- **In sintesi**: 
  - La formula calcola per ciascuna categoria un "punteggio" dato da:
$$\text{Punteggio della classe} = (\text{Quanto è comune quella classe in generale}) \times (\text{Quanto è probabile trovare quelle parole in quella classe})$$
  - Viene infine scelta la classe $y_k$ che massimizza questo valore.