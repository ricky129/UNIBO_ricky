#include <stdio.h>
#include <stdlib.h>
#include <dirent.h> // Libreria fondamentale per opendir, readdir, closedir e struct dirent

int main(void) {
    // 1. Apertura dello stream di directory per la cartella corrente (".")
    DIR *d = opendir(".");

    // Controllo del fallimento di opendir (restituisce NULL se non riesce ad accedere)
    if (d == NULL) {
        perror("Errore nell'apertura della directory corrente");
        return 1;
    }

    struct dirent *de;

    // 2. Lettura ciclica di ciascuna voce contenuta nella directory
    // readdir() restituisce il puntatore alla prossima struct dirent, oppure NULL a fine directory
    while ((de = readdir(d)) != NULL) {
        // de->d_name contiene la stringa con il nome del file o della cartella
        printf("%s\n", de->d_name);
    }

    // 3. Chiusura dello stream di directory
    closedir(d);

    return 0;
}

