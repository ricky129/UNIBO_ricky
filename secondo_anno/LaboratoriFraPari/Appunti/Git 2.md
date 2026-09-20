Date: November 20, 2025
Created by: Riccardo Marchesini
Last updated time: November 20, 2025 6:02 PM

[02-git2-branch-conflitti.pdf](Git%202/02-git2-branch-conflitti.pdf)

# Le branch

`git branch` mostra le branch disponibili sul locale.

`git switch <nome-branch>` cambia la branch su cui stiamo lavorando.

```bash
git2 mini-feat ? ❯ git branch
  main      * mini-feat

git2 mini-feat ? ❯ 
```

```bash
git2 mini-feat ❯ git log --graph --all
* commit 5242670ae15bc2e4c08c2a7defea934f8e66b4d7 (HEAD -> mini-feat)
| Author: Riccardo Marchesini <riccardomarchesini036@gmail.com>
| Date:   Thu Nov 20 16:40:54 2025 +0100
| 
|     add: new mini.cpp file
| 
* commit fcf18417365545f7ef2ef89f415c36082d3411ca (main)
  Author: Riccardo Marchesini <riccardomarchesini036@gmail.com>
  Date:   Thu Nov 20 16:24:30 2025 +0100
  
      add: readme.md

git2 mini-feat ❯ 
```

`(HEAD -> mini-feat)`  sono allineate perché noi (`HEAD`) stiamo lavorando sulla branch.

```bash
git2 main ❯ git log --graph --all
* commit c7e05738e596b8e15dd0c9cdc4877f65a966dc4c (HEAD -> main)
| Author: Riccardo Marchesini <riccardomarchesini036@gmail.com>
| Date:   Thu Nov 20 16:44:55 2025 +0100
| 
|     add: README.md file
|   
| * commit 5242670ae15bc2e4c08c2a7defea934f8e66b4d7 (mini-feat)
|/  Author: Riccardo Marchesini <riccardomarchesini036@gmail.com>
|   Date:   Thu Nov 20 16:40:54 2025 +0100
|   
|       add: new mini.cpp file
| 
* commit fcf18417365545f7ef2ef89f415c36082d3411ca
  Author: Riccardo Marchesini <riccardomarchesini036@gmail.com>
  Date:   Thu Nov 20 16:24:30 2025 +0100
  
      add: readme.md

git2 main ❯ 

```

Mostra che la mia branch è diversa dal main.

`git merge` con il fast-forward non fa il commit di merge ma direttamente unire le due versioni: viene spostata la branch main allo stesso commit di mini-feat. Questo è possibile solo se gli unici commit di differenza tra le due branch sono sulla branch che si sta mergiando (nel nostro caso mini-feat).

Se ho due file con lo stesso nome (anche se diversi) nella mia branch corrente e in main, non verrà fatto un fast-forward perché c’è un “conflitto”, e aprirà l’editor di testo per scrivere un file di commit sulla merge. Verranno salvate solo le righe non commentate, i commenti iniziali sono per dire al dev cosa scrivere e dare indicazioni su quello che sta facendo.

```bash
git2 main ❯ git branch docs

git2 main ❯ git switch docs 
Switched to branch 'docs'

git2 docs ❯ nvim TODO.md

git2 docs ✗ git switch main 
Switched to branch 'main'

git2 main ❯ git merge docs
Updating b76a00c..f23a2bd
Fast-forward
 TODO.md | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 TODO.md

git2 main ❯ 
```

In questo caso fa il fast-forward perché ho creato un nuovo file che non c’era in main.

`git rebase <branch_di_origine>` permette di cambiare la base da un altro punto nella commit history, senza fare la merge con il punto verso cui facciamo rebase.

`git show <hash_della_commit>` mostra i diff di una commit.

`git reset <hash_della_commit>` riporta la branch allo stato del commit specificato. Dalla branch attuale, elimina i commit fino ad <hash_code_commit> (escluso).

Il resto è tutta pratica con i comandi delle slides.