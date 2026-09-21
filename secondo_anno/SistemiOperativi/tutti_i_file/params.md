[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
import sys

n = len(sys.argv)
print(n) # 4 perché c'è anche il nome del file
print("nome programma: " + sys.argv[0])
print("primo parametro: " + sys.argv[1])

```
