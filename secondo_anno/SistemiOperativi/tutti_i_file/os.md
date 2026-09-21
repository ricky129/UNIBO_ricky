[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
import os

try:
  print("leggo processi")
  # ritorna il valore di ritorno del comando e stampa
  # l'esecuzione del comando
  processList = os.system('ps -aux')
  # processList è l'intero di ritorno del comando.
  # Infatti stamperà 0.
  print(processList)
except OSError:
  print(OSError)

```
