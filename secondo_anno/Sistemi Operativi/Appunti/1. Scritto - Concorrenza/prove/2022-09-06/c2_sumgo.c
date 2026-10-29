/*Usando i semafori implementare un servizio che preveda
due funzioni:
 void sumstop(int v)
 int sumgo(void)
*/

blocked mutex(1), blocked;
int sum = 0, count = 0;

/*La funzione sumstop deve mettere il processo chiamante
in attesa. */
void sumstop(int v)
{
    count++;
    mutex.P();
    sum += v;
    mutex.V();
    blocked.P();
}

/*La funzione sumgo deve sbloccare tutti i processi messi
in attesa con la sumstop e restituire la somma algebrica
dei valori passati come parametro alla sumstop dai
processi che sono stati sbloccati (zero se la sumgo viene
richiamate quando non c'è nessun processo bloccato).*/
int sumgo(void)
{
    mutex.P();
    while (count > 0)
    {
        blocked.V();
        count--;
    }
    int ret = sum;
    sum = 0;
    mutex.V();
    return ret;
}