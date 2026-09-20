# include <stdio.h>
# include <dirent.h>

int main() {
  DIR *d = opendir(".");
  struct dirent *de;
  while ((de = readdir(d)) != NULL)
    printf("%s\n", de->d_name);
  closedir(d);
}

//*
// fa vedere tutti gli elementi di directory, . la corrente
// e .. la superiore. l'ordine è sparso perché segue
// l'ottimizzazione dell'SO.
// */
