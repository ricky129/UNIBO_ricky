[[UNIBO_ricky/primo_anno/Logica/Appunti/Esame Logica per l’Informatica|← Esame Logica per l’Informatica]]

La differenza fondamentale tra una prova intuizionista e una prova classica risiede nelle **regole logiche ammesse** e nella **natura costruttiva (e informativa) del risultato**.

Ecco i punti chiave che le distinguono:

- **Uso della Riduzione per Assurdo e del Terzo Escluso:** Il sistema di regole base della deduzione naturale è completo per la logica intuizionista. Una **prova classica**, invece, estende questo sistema e permette di usare regole aggiuntive (che sono tautologie classiche) come la **Riduzione per Assurdo (RAA)** e il **Principio del Terzo Escluso (EM, $A \lor \neg A$)**. Se in un albero di deduzione sei costretto a usare la regola RAA o a procedere per casi tramite EM, la tua prova diventa esclusivamente classica.
- **Costruttività e Algoritmi:** La logica intuizionista si basa sulla "semantica dell'evidenza", per cui l'esistenza di un ente matematico equivale alla possibilità di procedere alla sua costruzione. Se una prova intuizionista dimostra un enunciato del tipo "per ogni input esiste un output", quella prova **contiene implicitamente al suo interno un algoritmo per calcolare concretamente quel risultato** a partire dall'input. Una prova classica, al contrario, fa "solo metà del lavoro": potendo ragionare per assurdo, **ci dice che la soluzione esiste, ma non ci spiega come calcolarla** o costruirla.
- **Equivalenze logiche valide:** A causa delle diverse regole, **non tutto ciò che è dimostrabile classicamente è dimostrabile intuizionisticamente**. Ad esempio, la regola della doppia negazione ($\neg\neg A \equiv A$), alcune leggi di De Morgan (come $\neg(A \land B) \equiv \neg A \lor \neg B$) e la traduzione dell'implicazione materiale ($A \Rightarrow B \equiv \neg A \lor B$) **valgono solo in logica classica**.
- **Qualità della prova:** Il docente sottolinea a chiare lettere che **le dimostrazioni intuizioniste sono sempre considerate "migliori (più informative)" e "più semplici"** rispetto a quelle classiche.

È proprio per via di questa maggiore ricchezza algoritmica ed eleganza che, come si nota nelle istruzioni degli esami, viene sempre richiesto di **"preferire sempre una prova intuizionista a una classica, se possibile"**.

---
### Lucidi e materiali correlati
- [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_semantica_intuizionista.pdf|slides_semantica_intuizionista.pdf]] — Semantica intuizionista
- [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_semantica_classica.pdf|slides_semantica_classica.pdf]] — Semantica classica
- [[UNIBO_ricky/primo_anno/Logica/lucidi/slides_deduzione_naturale.pdf|slides_deduzione_naturale.pdf]] — Deduzione naturale per la logica proposizionale