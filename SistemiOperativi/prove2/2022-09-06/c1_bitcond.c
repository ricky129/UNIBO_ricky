/*I bit di un numero intero rappresentano condizioni di un
sistema. Se lo stato attuale è 6 (0110) vuole dire che
attualmente sono vere le condizioni 2 (0010) e 4 (0100).
Scrivere un monitor bitcond che fornisca le seguenti
procedure entry:
void set(int bit2set); accende nello
stato attuale i bit di bit2set,
void unset(int bit2unset) spegne nello stato attuale i bit 
di bit2unset,
void statuswait(int bit2wait) attende che lo stato attuale
soddisfi tutti le condizioni indicate in bit2wait (cioè
che tutti i bit in bit2wait siano accesi nello stato
attuale).
Le richieste statuswait devono essere servite in
ordine FIFO (cioè un processo anche se sono presenti tutte
le condizioni necessarie deve attendere se un processo che
ha chiamato statuswait prima è in attesa). Lo stato
iniziale è zero (nessuna risorsa disponibile)*/

Queue q;
int stato = 0;

void set(int bit2set) {
    stato |= bit2set;

    while ((q[0] & stato) == q[0])
        q[0].signal();
}

void unset(int bit2unset) {
    stato => bit2unset;
}

void statuswait(int bit2wait) {
    q(bit2wait).wait();
}
