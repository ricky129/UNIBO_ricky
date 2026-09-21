[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Guida al Ribilanciamento degli Alberi AVL

Il ribilanciamento di un albero AVL dopo operazioni di inserimento o rimozione si basa sull’analisi dei fattori di bilanciamento $\beta$ del nodo sbilanciato ($u$) e del suo figlio ($v$). Si distinguono quattro casi fondamentali, gestiti tramite rotazioni:

### 1. Sbilanciamenti Semplici (Linea Dritta)

L’albero pende interamente da un lato:
- **Caso Sinistra-Sinistra (SS)**: Il nodo $u$ ha $\beta(u) = 2$ e il suo figlio sinistro $v$ ha $\beta(v) \ge 0$. Si risolve con una singola **rotazione a destra** con perno $u$.
- **Caso Destra-Destra (DD)**: Il nodo $u$ ha $\beta(u) = -2$ e il suo figlio destro $v$ ha $\beta(v) \le 0$. Si risolve con una singola **rotazione a sinistra** con perno $u$.

### 2. Sbilanciamenti Doppi (Zig-Zag)

Il peso dell’albero cambia direzione:
- **Caso Sinistra-Destra (SD)**: Il nodo $u$ ha $\beta(u) = 2$ e il suo figlio sinistro $v$ ha $\beta(v) = -1$. Si esegue prima una **rotazione a sinistra sul figlio** $v$ (riconducendosi a un caso SS) e poi una **rotazione a destra sul padre** $u$.
- **Caso Destra-Sinistra (DS)**: Il nodo $u$ ha $\beta(u) = -2$ e il suo figlio destro $v$ ha $\beta(v) = 1$. Si esegue prima una **rotazione a destra sul figlio** $v$ (riconducendosi a un caso DD) e poi una **rotazione a sinistra sul padre** $u$.

> [!TIP]
> Per visualizzare l'esecuzione passo-passo di queste rotazioni su Cytoscape, vedi lo script: [[UNIBO_ricky/primo_anno/Algoritmi/avl.py|avl.py]].