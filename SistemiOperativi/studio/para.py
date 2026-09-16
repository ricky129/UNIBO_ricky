import subprocess
import sys

args = sys.argv[1:]
if not args:
    sys.exit(0)

# Separazione degli argomenti in sottoliste di comandi dividendoli per '//'
commands = []
current_cmd = []
for arg in args:
    if arg == "//":
        if current_cmd:
            commands.append(current_cmd)
            current_cmd = []
    else:
        current_cmd.append(arg)

if current_cmd:
    commands.append(current_cmd)

# Avvio in parallelo di tutti i processi con Popen (non bloccante)
processes = []
for cmd in commands:
    p = subprocess.Popen(cmd)
    processes.append(p)

# Attesa della terminazione di ciascun processo figlio
for p in processes:
    p.wait()
