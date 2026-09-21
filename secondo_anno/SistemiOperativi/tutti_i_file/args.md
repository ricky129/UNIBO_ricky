[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
import argparse

parser = argparse.ArgumentParser()
# parser.add_argument("-b", "--base", help="valore base", type=int)
parser.add_argument("value", help="valore da convertire", type=int)
# argomenti multipli
parser.add_argument("-b", "--base", help="valore da convertire", nargs='+', type=int)

# se chiamato con -h mostra che di default viene aggiunta
# la gestione del '-h'
args = parser.parse_args()

# aggiungiamo dei parametri
print(f"value: {args.value}")
print(f"base: {args.base}")

```
