Date: December 18, 2025
Prof: Sciullo
Created by: Riccardo Marchesini
Last updated time: December 18, 2025 3:22 PM

**dir: `print(dir)`**ritorna la lista di nomi, “variabilI”, definiti nello scope attuale.

Un pacchetto python è una serie di moduli che condividono funzioni per ottenere una certa funzionalità, hanno un file __init__.py che contiene il codice di inizializzazione.

# File I/O
*(Script Python: [[secondo_anno/SistemiOperativi/python/io.py|io.py]])*

Aprendo il file si ottiene un file descriptor su cui possiamo leggere e scrivere, e poi dobbiamo chiuderlo. Python ha un buffer che aspetta di riempire prima di scrivere sul file, per rendere l’operazione più efficiente. Per questo bisogna dire al codice quando si ha finito, perché magari si è in mezzo al buffer.

1. `open(FILENAME, MODE, [OPTIONS])` opzioni: `r, w, a (append), b (binary), t (textual)`.
2. `read(nbytes), readline(), readlines()`
3. `write(object)`
4. `close(descriptor)`.

L’interprete python fa in modo che i comandi funzionino allo stesso modo su architetture diverse.

# Task
*(Script Python: [[secondo_anno/SistemiOperativi/python/tasks.py|tasks.py]])*

Posso passare dei parametri e, senza usare interprete, direttamente da command line, eseguire del codice.

```bash
$invoke task1 [--task1_opt] …. taskN [--taskN_opt]
$invoke -- list
```

```python
from invoke import task
@task()
def hello(c):
	print("Hello world")
@task()
def sum(c,x,y):
	r = int(x) + int(y)
	print(r)
```

```bash
$invoke sum –x 3 –y 4
7
$invoke sum 3 4
7
```

# Pickle

Permette di salvare dei dati da python a formato binario, con `pickle.dump(data, file, version)` e `pickle.load(file)`.

```python
import pickle
file = open('myfile', 'wb')
data = ["Test","Hello","Let's try"]
pickle.dump(data, file)
file.close()
file = open('myfile', 'rb')
data = pickle.load(file)
file.close()
for item in data:
	print("Current item", item)
```