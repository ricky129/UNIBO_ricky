[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

# `es3.py`

```python
import os
import subprocess
import sys

from numpy._core.strings import startswith
from seaborn._core.typing import ColumnName

base_path = os.path.abspath(sys.argv[1])
tutti_file = subprocess.run((["ls", "-lR", base_path]), capture_output=True, text=True)
file_che_puntano = {}
percorso_attuale = base_path
print(tutti_file.stdout)
for x in tutti_file.stdout.splitlines():
  if (x.endswith(':')):
    percorso_attuale = x.rstrip(':')
  if (x.startswith('l')):
    file_che_punta = x.split('->')[0].strip().split()[-1]
    percorso_assoluto = os.path.join(percorso_attuale, file_che_punta)
    # con real path posso leggere il contenuto di un collegamento
    file_puntato = subprocess.run(["realpath", percorso_assoluto], capture_output=True, text=True).stdout.strip()
    if file_puntato not in file_che_puntano:
      file_che_puntano[file_puntato] = []
    file_che_puntano[file_puntato].append(os.path.join(percorso_attuale, file_che_punta))


for file_puntato, file_puntati in file_che_puntano.items():
  print(f"File puntato: {file_puntato}")
  for file_puntato in file_puntati:
    print(f"da: {file_puntato}")

```
