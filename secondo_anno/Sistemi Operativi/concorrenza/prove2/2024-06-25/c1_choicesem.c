/*Scrivere il monitor choicesem che implementa un semaforo
con scelta che ha le seguenti procedure entry:*/
void P(void);
void V(int n);
/*Il semaforo con scelta soddisfa l'invariante dei
semafori ma i processi non vengono riattivati in ordine
FIFO.*/

/*La funzione V se vi sono in attesa al più n processi
riattiva il primo altrimenti viene riattivato quello in
posizione n + 1 nella sequenza di attesa. es. se ci sono
in attesa i processi A, B e C, la funzione V(0)
attiverebbe A, V(1) attiverebbe B, V(2) attiverebbe C, per
tutti i valori del parametro maggiori di 2 verrebbe
riattivato A.*/

int value = 0;
condition q[];

void P(void)
{
    if (value == 0)
    {
        c = new condition();
        q(c).wait();
    }
    value--;
}

void V(int n)
{
    value++;
    if (q.count() <= n)
        q[0].signal();
    else
        q[n + 1].signal();
}
