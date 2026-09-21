[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Sistemi operativi|← Sistemi Operativi]]

Date: December 18, 2025
Prof: Sciullo
Created by: Riccardo Marchesini
Last updated time: December 18, 2025 3:22 PM

**dir: `print(dir)`**ritorna la lista di nomi, “variabilI”, definiti nello scope attuale.

Un pacchetto python è una serie di moduli che condividono funzioni per ottenere una certa funzionalità, hanno un file __init__.py che contiene il codice di inizializzazione.

# File I/O
*(Script Python: [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/io.py|io.py]])*

Aprendo il file si ottiene un file descriptor su cui possiamo leggere e scrivere, e poi dobbiamo chiuderlo. Python ha un buffer che aspetta di riempire prima di scrivere sul file, per rendere l’operazione più efficiente. Per questo bisogna dire al codice quando si ha finito, perché magari si è in mezzo al buffer.

1. `open(FILENAME, MODE, [OPTIONS])` opzioni: `r, w, a (append), b (binary), t (textual)`.
2. `read(nbytes), readline(), readlines()`
3. `write(object)`
4. `close(descriptor)`.

L’interprete python fa in modo che i comandi funzionino allo stesso modo su architetture diverse.

# Task
*(Script Python: [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/tasks.py|tasks.py]])*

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

## File di codice sorgente collegati

> [!example] Script Python per l'interazione con il sistema operativo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/io.py|io.py]] — Esempi di gestione file I/O in Python
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/read.py|read.py]] — Lettura da file ed elaborazione flussi di testo
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/input.py|input.py]] — Acquisizione input utente da riga di comando
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/args.py|args.py]] — Gestione argomenti da terminale con sys.argv
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/params.py|params.py]] — Parsing parametri ed opzioni
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/os.py|os.py]] — Interazione con il modulo os (processi, percorsi ed env)
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/path.py|path.py]] — Manipolazione percorsi e filesystem con os.path
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/subprocess.py|subprocess.py]] — Esecuzione e controllo comandi esterni via subprocess
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/tasks.py|tasks.py]] — Automazione di comandi con invoke task
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/python/es/es3.py|es/es3.py]] — Esercizio su scripting Python e file processing
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/para.py|studio/para.py]] — Script di utilità per studio di processi e parametri
> - [[UNIBO_ricky/secondo_anno/SistemiOperativi/studio/proc.py|studio/proc.py]] — Analisi dei processi e directory proc