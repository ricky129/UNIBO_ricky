# Premessa
Normalmente non possiamo usare Naïve Bayes con dati di distribuzione continua perché le probabilità puntuali $X_i$ sono nulle, dunque assumiamo che $P(X_i|Y)$ abbia una distribuzione **Gaussiana**, anche detta Normale.
# Esempio
Classificare il genere $m/f$ data l'altezza.
![[Pasted image 20261020152237.png]]
Il **decision boundary** ha posizionamento quasi arbitrario.

# Metriche di Valutazione della Classificazione

- **Accuratezza**:
  Quante istanze sono classificate correttamente?
$$\text{Accuratezza} = \frac{\#TP + \#TN}{\#\text{All}}$$

> [!NOTE] Nota
> Può non essere affidabile perché ci possono essere pochi positivi/negativi in generale/in assoluto.
- **Precisione**:
  Quanto è precisa la classificazione (sui positivi)?
$$\text{Precisione} = \frac{\#TP}{\#TP + \#FP}$$
- **Richiamo**:
  Che percentuale dei positivi è recuperata?$$\text{Richiamo} = \frac{\#TP}{\#TP + \#FN}$$
- **F1-score**, metrica più usata:
  Media armonica tra precisione e richiamo$$F1 = 2 \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
S