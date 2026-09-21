[[UNIBO_ricky/secondo_anno/SistemiOperativi/Appunti/Prova pratica|← Prova pratica (Sistemi Operativi)]]

```python
import subprocess

a = subprocess.run((["ls", "-l", "/tmp"]), capture_output=True, text=True)
a.stdout
a.stdout.split('\n')
a.stdout.split('\n')[0]
a.stdout.split('\n')[1]
a = subprocess.run((["mkdir", "/etc/ciao"]), capture_output=False)
a.returncode
a.stderr

```
