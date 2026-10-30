/*I processi di tipo A chiamano la swapa e quelli di tipo
B chiamano la swapb. In ordine FIFO i processi che
chiamano la swapa e quelli che chiamano la swapb copiano
vicendevolmente il valore degli oggetti passati come
parametro: Il primo processo che chiama la swapa copia il
valore del proprio parametro out nel parametro in del
primo processo che ha chiamato la swapb e viceversa (copia
il parametro out del primo swapb nel parametro in del
primo swapa). Similmente devono fare il secondo processo
che chiama swapa con secondo che chiama swapb e così via*/

int wa = 0, wb = 0;
obj_t *a_in, *a_out, *b_in, *b_out;
condition okToA, okToB;

void swapa(obj_t *in, obj_t *out)
{
    if (wb == 0)
    {
        wa++;
        /*Non c'è nessuno che sta aspettando: scrivo i
        miei dati e aspetto per finire.*/
        a_in = in;
        a_out = out;
        okToA.wait();
        wa--;
    }
    else
    {
        /*C'è qualcuno che sta aspettando: scambio i
        dati.*/
        b_in = out;
        in = b_out;
        okToB.signal();
    }
}
void swapb(obj_t *in, obj_t *out)
{
}