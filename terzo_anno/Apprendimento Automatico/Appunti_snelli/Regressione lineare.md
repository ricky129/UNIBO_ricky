# Obiettivo del modello
A differenza dei problemi di classificazione come la [[Classificazione di documenti]], che mirano ad assegnare categorie o a trovare superfici di separazione, la **regressione lineare** cerca di modellare e quantificare una relazione continua tra:
- Una variabile **target** di output continua $y \in \mathbb{R}$;
- Una o più feature di input $x = (x_1, \dots, x_n)$.

La predizione è una combinazione lineare delle feature:

$$
\hat{y} = w_0 + w^\mathsf{T}x = w_0 + \sum_{i=1}^n w_i x_i
$$

# Funzione di Loss
L'addestramento quantifica l'errore confrontando i valori continui predetti $\hat{y}$ con quelli reali $y$. La funzione di costo tipica è l'errore quadratico medio (*Mean Squared Error* o *MSE*):

$$
J(w) = \frac{1}{N}\sum_{j=1}^{N}(y^{(j)} - \hat{y}^{(j)})^2
$$

# Soluzione e addestramento
Il problema di minimizzazione dell'errore quadratico:
- **Ammette una soluzione in forma chiusa**: i parametri ottimali possono essere calcolati direttamente mediante l'equazione analitica dei minimi quadrati ordinari, detta anche *equazione normale*:$$
  w^* = (X^\mathsf{T}X)^{-1}X^\mathsf{T}y
  $$
  Non è quindi obbligatorio ricorrere a procedimenti euristici o iterativi per dataset di dimensioni contenute.
- Quando il numero di esempi o di feature è estremamente elevato e quindi il calcolo dell'inversa di matrice risulta computazionalmente oneroso, la funzione di costo può essere minimizzata anche tramite algoritmi iterativi di **discesa del gradiente**.

> [!NOTE] Concetti chiave per le prove d'esame
> - **Cosa NON fa**: la regressione lineare **non** cerca un iperpiano di separazione tra due categorie di dati (questo è l'obiettivo della classificazione o della [[Appunti_snelli/Regressione logistica|regressione logistica]]).
> - **Forma chiusa**: ammette soluzione analitica esplicita in forma chiusa (a differenza della [[Appunti_snelli/Regressione logistica|regressione logistica]]).
> - **Funzione di Loss**: usa una distanza quadratica tra i valori osservati e quelli predetti.
