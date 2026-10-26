# Naïve Bayes Gaussiano

## Feature continue
Per una feature continua si usa una densità di probabilità. Naïve Bayes Gaussiano assume che, data la classe, ciascuna feature abbia una distribuzione Normale:

$$
f(x_i\mid Y=y_k)
=\mathcal{N}(x_i\mid\mu_{ik},\sigma_{ik}^2)
=\frac{1}{\sigma_{ik}\sqrt{2\pi}}
\exp\left(-\frac{(x_i-\mu_{ik})^2}{2\sigma_{ik}^2}\right)
$$

La funzione esponenziale $\exp(z)=e^z$ garantisce valori sempre strettamente positivi per qualunque esponente reale, è monotona crescente ed è l'inversa del logaritmo naturale.

$\mu_{ik}$ e $\sigma_{ik}^2$ sono la media e la varianza della feature $X_i$ tra gli esempi della classe $y_k$. La formula dà una densità, non la probabilità di un singolo valore. Durante il training media e varianza si stimano separatamente per ogni feature e classe, in forma chiusa. Per la probabilità congiunta si assume **indipendenza condizionale**, come nel [[Appunti_snelli/Naïve Bayes#Assunzione di indipendenza condizionale|Naïve Bayes discreto]].

## Caso binario con varianze uguali
Nel caso binario ($Y \in \{0, 1\}$), se per ogni feature la varianza è identica nelle due classi ($\sigma_{i0}^2 = \sigma_{i1}^2 = \sigma_i^2$), i termini quadratici delle densità gaussiane si cancellano nel rapporto di verosimiglianza:

$$
\frac{P(X=x\mid Y=1)}{P(X=x\mid Y=0)}
$$

Di conseguenza, il log-rapporto a posteriori diventa una combinazione lineare delle feature:
- La probabilità a posteriori $P(Y=1\mid X=x)$ assume esattamente l'espressione analitica della sigmoide:
  $$
  P(Y=1\mid X=x) = \sigma(w_0 + w^\mathsf{T}x)
  $$
- La frontiera di decisione risultante è un iperpiano lineare ($w_0 + w^\mathsf{T}x = 0$), la stessa forma funzionale della [[Appunti_snelli/Regressione logistica|regressione logistica]].
- Se invece le varianze differiscono tra le classi ($\sigma_{i0}^2 \ne \sigma_{i1}^2$), i termini quadratici non si cancellano e la superficie di decisione può risultare curva o quadratica.

> [!NOTE] Relazione con la regressione logistica
> Pur convergendo alla stessa equazione di predizione nel caso di varianze condivise, i due metodi rimangono concettualmente distinti:
> - Naïve Bayes Gaussiano è un modello **generativo** (stima medie, varianze e prior in forma chiusa).
> - La regressione logistica è un modello **discriminativo** (apprende direttamente i pesi della frontiera tramite discesa del gradiente).
> 
> Per lo studio approfondito del modello discriminativo, vedi [[Appunti_snelli/Regressione logistica]].

# Metriche di valutazione della classificazione
Per una classe positiva, $TP$ sono i veri positivi, $TN$ i veri negativi, $FP$ i falsi positivi e $FN$ i falsi negativi.

- **Accuratezza**: quota di predizioni corrette.

  $$
  \frac{TP+TN}{TP+TN+FP+FN}
  $$

- **Precisione**: quota di predizioni positive che sono corrette.

  $$
  \text{Precisione}=\frac{TP}{TP+FP}
  $$

- **Recall o richiamo**: quota di esempi positivi reali individuati.

  $$
  \text{Recall}=\frac{TP}{TP+FN}
  $$

  Dalla recall e dal numero di positivi si possono ricavare i falsi negativi. Precisione e quota di positivi, da sole, non bastano sempre a determinare i falsi positivi.

- **F1-score**: media armonica tra precisione e recall.

  $$
  F_1=2\frac{\text{Precisione}\cdot\text{Recall}}
  {\text{Precisione}+\text{Recall}}
  $$
