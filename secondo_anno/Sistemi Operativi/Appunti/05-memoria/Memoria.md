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

> [!example]- Caso d'esame: vantaggi e svantaggi delle librerie dinamiche — Appello 2019-09-13 (g.2d)
> **Fonte:** [[UNIBO_ricky/secondo_anno/Sistemi Operativi/Prove/2. scritto-2019-09-13-testo.pdf|scritto-2019-09-13 (g.2d)]]
>
> **Testo:**
> Quali sono i vantaggi e quali gli svantaggi dell'utilizzo di librerie dinamiche?
>
> **Soluzione:**
> - **Vantaggi**:
>   - **risparmio di spazio su disco**: gli eseguibili non inglobano il codice di tutte le librerie standard/esterne;
>   - **risparmio di RAM**: più processi che usano la stessa libreria condivisa ne mappano in memoria un'unica copia delle pagine di codice *read-only*;
>   - **manutenibilità e sicurezza**: aggiornando la libreria condivisa (es. fix di una vulnerabilità) tutti i programmi beneficiano subito della correzione senza dover essere ricompilati.
> - **Svantaggi**:
>   - **overhead a runtime**: risoluzione dei simboli al caricamento o al primo richiamo (dynamic linker, GOT/PLT, rilocazione);
>   - **dipendenza dall'ambiente**: il programma non è autonomo e può fallire l'avvio se la libreria manca o ha una versione/ABI incompatibile (*dependency hell*).
