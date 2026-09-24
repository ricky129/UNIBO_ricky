[[UNIBO_ricky/secondo_anno/Reti Di Calcolatori/Appunti/Reti di calcolatori|← Reti di Calcolatori]]

Date: March 20, 2026
Created by: Riccardo Marchesini
Last updated time: March 20, 2026 10:56 AM

**service model**: servizi di instradamento del traffico. su internet si usa ‘flow of datagrams’ (best effort), non ‘individual datagrams’. Il feedback di congestione è dato dalla perdita dei pacchetti, non esplicito. Il livello rete non garantisce l’ordine quindi si usa il riordinamento di TCP. **etichetta di flusso** serve al router per dare un bus privato a certi flussi nel suo hardware, per rendere più veloce il traffico. # Switching fabric **crossbar**: possibili più trasferimenti paralleli: è possibile fare routing di n pacchetti contemporaneamente, in base al numero di “corridoi” presenti. All'interno della crossbar c’è una vera e propria rete, **Network on chip**. Massimizza il parallelismo delle operazioni, semplice da produrre e usato in diversi prodotti hardware. **Spidergon**: architettura ad anello ma tutti i nodi sono collegati tra di loro tramite collegamenti interni. Previene il deadlock. ## Scheduling eliminare pacchetti quando il buffer è pieno: - **random**: evita starvation, più fair. Nel mondo reale si hanno due code, una di bassa e una di alta priorità. Questo potrebbe causare starvation per i pacchetti a bassa priorità. Si possono avere più code con diverse priorità.

# Livello 3

## Pacchetto IP

**Offset**: ****dice da quale byte del pacchetto originale parte questo pacchetto, il numero è diviso per 8.