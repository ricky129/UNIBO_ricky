# Semafori
## Descrizione informale
Un semaforo può essere visto come una variabile intera che viene inizializzata ad un valore non negativo. L'operazione **P** attende che il valore del semaforo sia positivo e decrementa il valore del semaforo, l'operazione **V** incrementa il valore del semaforo. Le operazioni **P** e **V** sono atomiche, ovvero si garantisce che l'azione non interferisca con altri processi durante la sua esecuzione.
## Invariante
Siano
+ $n_p$ il numero di operazioni P completate
+ $n_v$ il numero di operazioni V completate
+ init il valore iniziale del semaforo
Vale il seguente invariante:
+ $n_p<n_v+\text{init}$
In altre parole, detto valore del semaforo: $n_v +\text{init} - n_p$
+ il valore del semaforo deve sempre essere non negativo ($\geq 0$)
Due casi d’uso:
+ eventi ($\text{init} = 0$)
+ il numero di eventi "consegnati" deve essere non superiore al numero di
volte che I'evento si è verificato
+ risorse ($\text{init} > 0$)
+ il numero di richieste soddisfatte non deve essere superiore al numero
iniziale di risorse + il numero di risorse restituite.
## Implementazione
In un sistema uniprocessore
+ & possibile disabilitare/riabilitare gli interrupt all'inizio/fine di
PeVv
+ note:
+ & possibile farlo perché P e V sono implementate direttamente
dal sistema operativo
« lintervallo temporale in cui gli interrupt sono disabilitati &€ molto
breve
+ owiamente, eseguire un'operazione suspend deve comportare
anche la riabilitazione degli interrupt
In un sistema multiprocessore
+ ¢& possibile disabilitare gli interrupt?
+ No occorrono spinlock

> [!NOTE] Nota
> Utilizzando queste tecniche non abbiamo eliminato busy-waiting ma l'abbiamo limitato nelle sezioni critiche di **P** e **V**, che sono molto brevi.
![[Pasted image 20261028160511.png]]

ciao