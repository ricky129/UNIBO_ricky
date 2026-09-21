[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

# `es1.sh`

```bash
#!/bin/bash

# Scrivere uno script che stampi a video i primi N numeri interi,
# dove N e' un parametro passato allo script. Se N non e' specificato,
# stampare un messaggio di errore.

if [ -z $1 ]; then
    echo "Uso: $0 <N>"
    exit 1
fi

for i in $(seq 1 $1); do
    echo $i
done

```
