/*I semafori ennari possono assumere i valori 0,...,N-1 e
hanno la seguente interfaccia:*/
/*
class ensem:
 void __init__(int N, int init); //costruttore
 void P(void)
 void V(void)
L'invariante dei semafori ennari è:
0 <= nV + init <= nP + N - 1
*/
/*
dove nP è il numero di operazioni P completate, nV il
numero delle operazioni V completate e init è il valore
iniziale del semaforo. Semafori ennari e semafori ordinari
hanno lo stesso potere espressivo?*/

// Sì perché posso implementare l'uno con l'altro.

// Semaforo ennario dato un semaforo ordinario:

int wp, wv, N_max, valore;
sem mtuex, okToP, okToV;

void P()
{
    mutex.P();
    if (valore == 0){
        wp++;
        mutex.V();
        okToP.P();
        wp--;
    }
    valore--;
    if (wv > 0)
        okToV.V();
    else
        mutex.V();
}

void V()
{
    
}