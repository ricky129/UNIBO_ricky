[[UNIBO_ricky/primo_anno/Algoritmi/Appunti/Algoritmi e strutture dati|← Algoritmi e strutture dati]]

# Bilanciamento degli Alberi AVL: Identificazione del Nodo $v$

Nel bilanciamento degli alberi AVL, dopo aver individuato il primo nodo sbilanciato $u$ (con fattore di bilanciamento $\beta(u) = \pm 2$ risalendo verso la radice), la scelta del nodo figlio $v$ è univoca e dipende dal sottoalbero che causa lo sbilanciamento.

Il nodo $v$ è sempre il **figlio di $u$ che si trova sul sottoalbero di altezza maggiore**:
- **Se $\beta(u) = 2$:** Il sottoalbero sinistro è più alto. In questo caso, $v$ è il figlio sinistro di $u$ ($v = u.left$). Si valuterà poi $\beta(v)$ per distinguere tra caso SS e SD.
- **Se $\beta(u) = -2$:** Il sottoalbero destro è più alto. In questo caso, $v$ è il figlio destro di $u$ ($v = u.right$). Si valuterà poi $\beta(v)$ per distinguere tra caso DD e DS.

Una volta identificati $u$ e $v$, il fattore di bilanciamento del figlio determina il tipo di sbilanciamento (linea dritta o zig-zag) e le relative rotazioni per ripristinare il bilanciamento dell’albero AVL.