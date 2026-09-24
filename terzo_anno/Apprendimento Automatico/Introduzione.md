# Differenti classi di problemi di apprendimento
## Apprendimento supervisionato
## Apprendimento non supervisionato
Ai dati non sono state date etichette e categorie, sono grezzi. Certe volte il modello riesce a fare questo processo da sola. Attarverso questo procedimento il modello può trovare le vicinanze tra dati e cluster, eccetera, quindi opera sulla **distribuzione** di questi dati. Non usa la distribuzione gaussiana ma la **distribuzione campionaria**.
## **Apprendimento con rinforzo** (non ne parleremo)
Ho una funzione di stato e associando l'input all'output imparo il comportamento, ovvero come interpretare questi dati, e.g., come si gioca a un gioco. Al modello viene dato una 'ricompensa' come l'aumento dei punti quando fa una buona mossa, e 'muore nel gioco' quando fa un'azione sbagliata.
### Software
Useremo pytorch e tensor flow come backend e keras come frontend.
