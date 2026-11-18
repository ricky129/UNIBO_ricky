#define _DEFAULT_SOURCE // Richiesto per esporre la definizione di scandir e alphasort

#include <stdio.h>
#include <stdlib.h>
#include <dirent.h>

int main(void) {
    // 1. Dichiarazione di un doppio puntatore (array di puntatori a struct dirent)
    struct dirent **namelist;

    // 2. Invocazione di scandir per la directory corrente "."
    // - Parametro 1: percorso della directory (".")
    // - Parametro 2: indirizzo del doppio puntatore (&namelist)
    // - Parametro 3: funzione di filtro (NULL per includere tutte le voci)
    // - Parametro 4: funzione di confronto (alphasort per l'ordinamento alfabetico)
    int n = scandir(".", &namelist, NULL, alphasort);

    // 3. Controllo degli errori
    if (n < 0) {
        perror("Errore durante l'esecuzione di scandir");
        return EXIT_FAILURE;
    }

    // 4. Scorrimento dell'array, stampa e liberazione della memoria delle singole voci
    for (int i = 0; i < n; i++) {
        printf("%s\n", namelist[i]->d_name);

        // Libera la memoria allocata internamente da scandir per la singola struct dirent
        free(namelist[i]);
    }

    // 5. Libera la memoria dell'array principale di puntatori
    free(namelist);

    return EXIT_SUCCESS;
}

