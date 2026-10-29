Un monitor è un modulo software che consiste di:
 dati locali
 una sequenza di inizializzazione
 una o più "procedure"
 Le caratteristiche principali sono:
 i dati locali sono accessibili solo alle procedure del modulo
stesso
 un processo entra in un monitor invocando una delle sue
procedure
 solo un processo alla volta può essere all'interno del monitor;
gli altri processi che invocano il monitor sono sospesi, in
attesa che il monitor diventi disponibile
# Operazioni `wait` e `signal`
c.wait()
 viene rilasciata la mutua esclusione
 il processo che chiama c.wait() viene sospeso in una coda
di attesa della condizione c
wait è sempre bloccante
P (se il semaforo ha valore positivo) no
 il processo risvegliato dalla signal viene eseguito per primo
 c.signal()
 causa la riattivazione immediata di un processo
(secondo una politica FIFO)
 il chiamante viene posto in attesa e verrà riattivato quando il
processo risvegliato avrà rilasciato la mutua esclusione
(urgent stack)
 se nessun processo sta attendendo c la chiamata non avrà
nessun effetto. signal non ha alcun effetto se nessun processo sta
attendendo la condizione
V "memorizza" il verificarsi degli eventi.
