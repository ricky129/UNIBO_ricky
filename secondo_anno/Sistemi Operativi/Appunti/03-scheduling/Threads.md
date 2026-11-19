# Introduzione
Tutti i sistemi operativi moderni supportano l'esistenza di processi multithreaded. In un processo multithreaded esistono più linee di controllo, ognuna delle quali può eseguire un diverso insieme di istruzioni. Un thread è l'unità base di utilizzazione della CPU. Ogni thread possiede:
- La propria copia dello stack del processore;
- Il proprio PC;
- uno stack separato.
I thread appartenenti allo stesso processo condividono:
- codice;
- dati;
- risorse di I/O.
Condivisione di risorse: Condividere memoria e risorse tra thread logicamente correlati rende più semplice ed efficiente l'implementazione di certe applicazioni.
# Implementazione
## **User thread**
Gli user thread vengono supportati sopra il kernel e vengono implementati da una libreria a livello utente, senza alcun intervento del kernel.
**Vantaggi**: efficienti.
**Svantaggi**: se il kernel è single-threaded, qualsiasi user thread che effettua una chiamata di sistema bloccante, è bloccante per tutto il processo.
## **Kernel thread**
I kernel thread vengono supportati direttamente dal kernel.
**Vantaggi**: se un thread esegue un'operazione di I/O, il kernel può selezionare un altro thread in attesa di essere eseguito.
**Svantaggi**: più lenti poiché richiede un passaggio da livello utente a supervisore.
# Modelli
## Many-to-One
Un certo numero di user thread vengono mappati su un solo kernel thread. Alternativa più semplice ai kernel thread multipli.
## One-to-One
Ogni user thread viene mappato su un kernel thread. Problemi di scalabilità per il kernel.
## Many-to-Many
Ha i benefici di entrambe le arch.