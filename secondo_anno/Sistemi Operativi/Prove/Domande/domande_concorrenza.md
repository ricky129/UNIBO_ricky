Quale è la differenza fra programma e processo?
Cos'è l'assioma di finite progress? perché è necessario?
Quali sono gli stati dei processi?
Cos'è la concorrenza?
Qual è la differenza fra concorrenza reale e apparente?
I problemi da risolvere per la programmazione concorrente sono diversi
fra parallelismo reale o apparente?
Cosa è una race condition?
Cosa è una proprietà di un programma?
Quali sono le proprietà di safety?
Quali sono le proprietà di liveness?
Cosa è il deadlock?
Cosa è la starvation?
Cosa è una azione atomica?
(quali operazioni assumiamo atomiche nella nostra trattazione?)

Cosa è una sezione critica?
Perché il compilatore non può individuare autonomamente le sezioni critiche?
Come possiamo definire le sezioni critiche tramite le proprietà?

Approcci software per implementare sezioni critiche:
Come funziona l'algoritmo di Dekker?

Algoritmo di Peterson per due processi, Come funziona?
Generalizzazione dell Algoritmo di Peterson per N processi, Come funziona?

Sono possibili soluzioni hardware per il problema delle sezioni critiche?
Quali?
In quali casi può applicare la disabilitazione degli interrupt?
SpinLock: cosa sono? quale supporto hardware serve per utilizzarli?
Gli spinlock forniscono una soluzione al problema delle sezioni critiche?
(tutte le quattro proprietà sono soddisfatte?)

Semafori: cosa sono? Quali operazioni supportano?
qual è l'invariante del semaforo?
cosa è il valore del semaforo?
Come si implementa una critical section tramite i semafori?

COsa significa che un semaforo è fair?

Come possono essere implementati i semafori in un sistema operativo?
Perché conviene implementare le critical section nei processi utente con i semafori anche se l'implementazione dei semafori usa busy-wait (spinlock o Peterson)?

Semafori binari, cosa sono?
Cosa è il potere espressivo di un paradigma di programmazione concorrente?
Semafori e semafori binari hanno lo stesso potere espressivo? perché?
Quali sono le specifiche del problema "produttore consumatore"?
Come si scrive una soluzione del problema "produttore consumatore" usando i semafori?

Quali sono le specifiche del problema "buffer limitato"?
Come si scrive una soluzione del problema "buffer limitato" usando i semafori?
Perché nella soluzione del "buffer limitato" serve un semaforo ulteriore di mutua esclusione?

Quali sono le specifiche del problema "cena dei filosofi"?
Cosa succede se si considerano le forchette/bacchette Come risorse
e ogni filosofo prende prima la bacchetta di sx e poi quella a dx? perché?
Come si può risolvere il problema?
Esistono soluzioni che presentino starvation?

Quali sono le specifiche del problema "lettori/scrittori"?
Come funziona la metodologia di Andrews?
Come si può costruire una soluzione esente da casi di starvation?

Quali sono i problemi dei semafori?

Cosa sono e Come funzionano i Monitor?
A cosa servono le variabili di condizione?
Quali sono i metodi delle variabili di condizione e quali sono gli effetti?
Cosa è lo urgent stack?
Quali sono le differenze di uso delle variabili di condizione e dei semafori?
Perché la politica signal urgent è più comoda delle alte per scrivere programmi concorrenti?

Come si implementano i semafori usando i monitor?
Come si implementano i monitor usando i semafori?

Come si implementano i problemi campione (producer-consumer, buffer limitato
 cena dei filosofi, lettori&scrittori) con i monitor?

Qual è la differenza fre i modelli di programmazione concorrente a memoria condivisa e a memoria privata?
Cosa è il Message passing sincrono e quali sono le operazioni definite?
Cosa è il Message passing asincrono e quali sono le operazioni definite?
Cosa è il Message passing completamente asincrono e quali sono le operazioni definite?

Come si implementa un meccanismo di MP sicrono dato quello asincrono?
Come si implementa un meccanismo di MP asicrono dato quello sincrono?
MP sincrono e asincrono hanno lo stesso potere espressivo? perché?