# Differenti classi di problemi di apprendimento
## Apprendimento supervisionato
???
# Features
Informazioni/proprietà che descrivono i dati. Possono essere utili come no, e.g., la storia clinica di un paziente o gli interessi personali. Per un'immagine si può fare che ogni pixel ha come features le intensità di ogni colore primario. 
## Apprendimento non supervisionato o approccio deep o deep learning
Ai dati non sono state date etichette e categorie, sono grezzi. Certe volte il modello riesce a fare questo processo da sola. Attarverso questo procedimento il modello può trovare le vicinanze tra dati e cluster, eccetera, quindi opera sulla **distribuzione** di questi dati. Non usa la distribuzione gaussiana ma la **distribuzione campionaria**.
Questo sistema trova nuove features e anche nuove features che collegano le varie features, creando dei **layers** che rendono più profonda/complessa la rete neureale.
![[Pasted image 20260925133414.png]]
## **Apprendimento con rinforzo** (non ne parleremo)
Ho una funzione di stato e associando l'input all'output imparo il comportamento, ovvero come interpretare questi dati, e.g., come si gioca a un gioco. Al modello viene dato una 'ricompensa' come l'aumento dei punti quando fa una buona mossa, e 'muore nel gioco' quando fa un'azione sbagliata.
### Software
Useremo pytorch e tensor flow come backend e keras come frontend.
