[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
from invoke import task


@task()
# c è il contesto
def auguri(c):
  print("Buon Natale")

@task()
def somma(c, a, b):
  print(int(a)+int(b))

```
