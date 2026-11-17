/* Scrivere il monitor alrv (at least rendez-vous) che
fornisce una sola procedure entry: procedure entry void
at_least(int n) Quando un processo chiama la funzione
at_least vuol dire che vuole sincronizzarsi con un insieme
di almeno n processi (incluso il chiamante). Esempi: Se un
processo chiama at_least(1) non si blocca. Se il processo
p chiama at_least(2) si blocca, se poi il processo q
chiama at_least(2) oppure at_least(1) si sbloccano sia p
sia q (la richiesta di p è soddisfatta, ne aspettava
almeno 2, p e q) Se il processo p chiama at_least(2) si
blocca, se poi il processo q chiama at_least(3) si blocca
anch'esso perché sebbene la richiesta di p possa essere
soddisfatta, q non può ancora sbloccarsi: ci sono solo 2
processi in attesa mentre q ne vuole 3. Un terzo processo
che chiami at_least(x) con x=1,2,3 li sblocca tutti. Hint:
sia w[k ] il numero dei processi in attesa di essere in
almeno k (quelli che hanno chiamato at_least(k) e non
hanno completato l'esecuzione della funzione). Sia s[n]=∑
k=1 n w[k ] (rappresenta il numero di processi
soddisfacibili: e.g. se ci sono 4 processi in attesa,
potrebbero essere soddisfatte le richieste dei processi
che ne aspettano almeno 2, almeno 3 o almeno 4). Preso, se
esiste, il massimo indice m tale che s[m]≥m tutti i
processi in attesa di essere in n, per n≤m possono essere
sbloccati.*/

#define MAX 100

int w[MAX];       // Processi in attesa per ogni soglia k
condition c[MAX]; // Code di condizione specifiche

void at_least(int n)
{
    // Inizializzazione: includo me stesso nel conteggio globale
    int processi_liberabili = 1;
    int m_max = 0;

    /**
     * CALCOLO PREVENTIVO DELLA SOGLIA
     * Verifico se la mia entrata sblocca un gruppo di processi (incluso me).
     * Se s[m] >= m, il gruppo fino alla soglia m può essere liberato.
     */
    for (int m = 1; m < MAX; m++)
    {
        processi_liberabili += w[m];
        if (processi_liberabili >= m)
            m_max = m;
    }

    /**
     * DECISIONE SULLO SBLOCCO
     * Se n <= m_max, la mia presenza ha completato un appuntamento valido.
     * Sblocco le code coinvolte
     */
    if (n <= m_max)
    {
        // Apro i cancelli per ogni soglia che ha raggiunto la massa critica
        for (int i = 1; i <= m_max; i++)
            if (w[i] > 0)
                c[i].signal();
    }
    else
    {
        /**
         * AUTO-BLOCCO
         * Se n > m_max, significa che nonostante la mia entrata aumenti il numero
         * totale di processi, non è stata raggiunta NESSUNA nuova soglia critica
         * (né per me, né per chi era già dentro). Mi metto quindi in attesa.
         */
        w[n]++;
        c[n].wait();

        // --- RISVEGLIO A CASCATA (Testimone) ---
        w[n]--;
        if (w[n] > 0)
            c[n].signal(); // Passo il testimone al prossimo nella mia coda
    }
}