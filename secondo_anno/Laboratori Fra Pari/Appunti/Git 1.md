Date: November 13, 2025
Created by: Riccardo Marchesini
Last updated time: November 13, 2025 5:57 PM

`.git` cartella che serve per tenere traccia di (creati come sottocartelle) branch, commits, files, modifiche, tags, worktrees.

Ogni file viene creato come `untracked`. 

`git add [<path>]` per aggiungerlo. 

`git commit -m [messaggio]` per fare una commit con un messaggio.

`git add .` aggiunge alla staging area tutti i file della directory corrente.

## git commit - buone abitudini

- add
- feat
- fix
- docs
- style

`git log --graph` permette di controllare lo schema delle versioni e delle branch.

`git diff` stampa solo quello che risulta modificato da git, non quello che è nella staging area.

`git diff --cached` mostra tutto o `git diff --cached [<path>]` per un singolo file.

`git restore [--staged] <path_file>` permette di tornare alla versione precedente di un file. `[--staged]` permette di portare un file da staged a modified. Senza la flag va da modified a unmodified (versione precedente).

`git restore --source=<commit/branch> <path_file>` permette di riportare un file dallo stato attuale alla commit specificata con l’hash in `<commit/branch>`.

`git checkout <hash_code>` permette di spostarsi su un’altra commit/branch (`git log` mostrerà la commit history fino alla commit/branch a cui siamo tornati indietro).

`git stash` permette di togliere i file dalla staging area, e `git stash pop` per riprendere le modifiche.

`git log -p <file>` permette di controllare le versioni di un singolo file

```bash
ricky@ricky-IdeaPad-Slim-3-15AMN8 ~/D/AppStaff (main)> git stash list
stash@{0}: WIP on main: 60ac228 edit: README.md
```

work in progress sul main

![image.png](UNIBO_ricky/secondo_anno/Laboratori%20Fra%20Pari/Appunti/Git%201/image.png)