[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
import pathlib

p = pathlib.Path('/tmp')
dire = 0
files = 0
for x in p.iterdir():
  # print(x)
  if x.is_file():
    files += 1
  elif x.is_dir():
    dire += 1
print(files, dire)

```
