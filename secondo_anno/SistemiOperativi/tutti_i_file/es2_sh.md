[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

# `es2.sh`

```bash
#!/bin/bash

# Scrivere uno script che, data una directory, stampi a video
# il numero di file e directory in essa contenuti.

if [ -z $1 ]; then
    echo "Uso: $0 <directory>"
    exit 1
fi

if [ ! -d $1 ]; then
    echo "La directory $1 non esiste."
    exit 1
fi

n_files=$(find $1 -maxdepth 1 -type f | wc -l)
n_dirs=$(find $1 -maxdepth 1 -type d | wc -l)
n_dirs=$((n_dirs-1)) # togliamo la dir stessa

echo "Nella directory $1 ci sono:"
echo "- $n_files file"
echo "- $n_dirs directory"

```
