# Files 
## Tipi di file
### **A seconda della struttura interna**
- **senza formato/stringa di byte**: file di testo, file ASCII e file sorgente.
- **con formato**: file di record, file di database, a.out, file di database.
## Metodi di accesso
- **Sequenziale**: read, write;
- **Ad accesso diretto**: read pos, write pos o seek.
- **Indicizzato**: read key, write key, tipico dei database.
### **Metodo di accesso indicizzato**
L'**indice** è una tabella di corrispondenza chiave-posizione, che fa parte del file system. È una struttura indipendente dal tipo di supporto sottostante, e per ogni file salva la posizione fisica sul supporto dei blocchi (gruppi di settori) che lo compongono.
## Accesso concorrente
In un sistema operativo multitasking, i processi accedono ai
file indipendentemente
Come vengono viste le modifiche ai file da parte dei vari
processi?
In UNIX
+ le modifiche al contenuto di un file aperto vengono rese visibili agli
altri processi immediatamente.
+ esistono due tipi di condivisione del file:
+ condivisione del puntatore alla posizione corrente nel file
(condivisione ottenibile con fork)
+ condivisione con distinti puntatori alla posizione corrente.
## Struttura dei file
### **Modelli di strutturazione logica**
- **Sequenze di byte**: il file non possiede alcuna struttura imposta dal sistema operativo;
- **Sequenze di record logici**: il file è visto come un insieme di record a dimensione fissa o variabile;
- **File indicizzati**: organizzazione complessa con struttura ad albero, tipica dei database.
### **Scelte implementative dei sistemi operativi**
- **Scelta minimale**: i file sono considerati semplici stringhe di byte, a parte i file eseguibili il cui formato è dettato dal sistema operativo:
  - adottata da UNIX e MS-DOS;
- **Parte strutturata e parte a scelta dell'utente**: presenza di componenti distinte nello stesso file:
  - implementata nel classico Macintosh con resource fork e data fork;
- **Diversi tipi di file predefiniti**: il sistema operativo riconosce e supporta nativamente molteplici strutture interne:
  - adottata da sistemi storici come VMS e MVS.
### **Trade-off nel supporto alla struttura dei file**
- **Gestione di più formati nel sistema operativo**:
  - *Svantaggi*: codice del sistema operativo più ingombrante e incompatibilità tra programmi nell'accesso a formati differenti;
  - *Vantaggi*: gestione efficiente e non duplicata per i formati speciali.
- **Gestione di meno formati nel sistema operativo**:
  - *Vantaggi*: codice di sistema snello, modulare e flessibile;
  - *Approccio UNIX*: la semantica del contenuto viene delegata interamente ai programmi applicativi.
# Directory
L'organizzazione logica: Albero contro Grafo Aciclico

- **Struttura ad albero puro**: ogni file possiede un percorso univoco, ma non consente la condivisione diretta di file tra rami separati.
	![[Pasted image 20261123105344.png]]
- **Struttura a grafo diretto aciclico o DAG**: consente a un file di comparire in due o più directory contemporaneamente tramite collegamenti.
	![[Pasted image 20261123105308.png]]
- **Perché si evita il grafo con cicli**: se si consentisse di creare liberamente collegamenti tra directory creando cicli, gli algoritmi di ricerca ricorsiva, di backup o di calcolo dello spazio occupato finirebbero in loop infiniti, e la cancellazione dei file diventerebbe complessa.

Come si realizza il grafo aciclico: i due tipi di Link

Nelle slide successive, 56, 57 e 58, viene spiegato come i sistemi operativi permettono a due directory di condividere un file:

- **Hard link**: due voci in directory diverse puntano allo stesso identico **i-node**. Non esiste una copia originale e una secondaria: entrambi i nomi hanno pari dignità. Per gestire le cancellazioni, l'i-node mantiene un **contatore di riferimenti**: quando un utente cancella il file, il contatore scala di uno; il blocco fisico viene liberato solo quando il contatore arriva a zero.
- **Link simbolico**: è un file speciale che contiene al suo interno una stringa con il percorso del file puntato. Se il file di destinazione viene rimosso, il link simbolico rimane ma diventa un riferimento rotto, puntando a un percorso inesistente.

Come è implementata una directory a livello fisico

La directory per il sistema operativo è un file speciale suddiviso in record detti **directory entry**. Esistono due modi storici per organizzarla, descritti nella slide 52:

- **Approccio MS-DOS**: la directory entry contiene tutte le informazioni del file, ossia il nome, la dimensione, la data, i permessi e il puntatore al primo blocco di dati.
- **Approccio UNIX**: la directory entry è minimale e contiene soltanto due campi, ossia il **nome del file** e il **numero di i-node**. Tutti gli attributi, i permessi, le date e i puntatori ai blocchi di dati risiedono separatamente nella tabella degli i-node.
