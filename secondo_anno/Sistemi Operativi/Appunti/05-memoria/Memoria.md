[[Indice|← Sistemi Operativi]]

# Gestione della memoria

## Binding degli indirizzi
Il **binding** è l'associazione tra indirizzi logici usati dal programma e indirizzi fisici della memoria RAM. Può avvenire in tre momenti diversi:

### Durante la compilazione
Gli indirizzi restano fissi a ogni esecuzione; il codice generato è detto **assoluto**. Viene usato in contesti semplici come microcontrollori o porzioni del kernel, ma non è adatto alla multiprogrammazione.

![[Pasted image 20261119094058.png]]

Il compilatore conosce in anticipo l'indirizzo esatto in cui risiederà il programma in memoria. Di conseguenza inserisce l'indirizzo fisico definitivo `762` direttamente nell'istruzione `jal` già nel file eseguibile. Quando il programma viene caricato nell'intervallo tra 384 e 768, l'istruzione `jal 762` funziona senza dover applicare alcuna rilocazione.

### Durante il caricamento
Il compilatore genera codice **rilocabile**, con indirizzi relativi al program counter o a un registro di base.

![[Pasted image 20261119101141.png]]

Il caricatore aggiorna tutti i puntatori e i riferimenti agli indirizzi in base all'indirizzo iniziale in cui il programma viene posizionato nella memoria centrale.

### Durante l'esecuzione
L'associazione viene posticipata al momento dell'accesso effettivo all'istruzione o al dato. Richiede il supporto hardware della memory management unit, o MMU, tramite registri base e limite oppure tabelle delle pagine. È l'approccio standard adottato nei sistemi operativi moderni con memoria virtuale.

## Caricamento e collegamento

### Caricamento dinamico (dynamic loading)
Consente di caricare in memoria determinate routine di libreria o moduli solo nel momento in cui vengono effettivamente invocati a runtime, anziché caricare l'intero programma all'avvio.
- **Vantaggi**: risparmio di memoria fisica; le porzioni di codice usate raramente (come la gestione di errori eccezionali) non impegnano RAM.
- **Svantaggi**: possibile rallentamento alla prima invocazione e complessità di tracciamento.

### Collegamento (linking)
- **Statico**: i moduli e le funzioni di libreria (ad esempio la libreria standard C) vengono incorporati direttamente nel file eseguibile in fase di compilazione e build. Gli eseguibili risultano autonomi ma occupano più spazio su disco e in RAM se più programmi usano le stesse routine.
- **Dinamico**: il collegamento alle librerie condivise (*shared libraries* o `.so`/`.dll`) è posticipato all'esecuzione. Più processi in esecuzione possono condividere in memoria una singola copia del codice della libreria.
