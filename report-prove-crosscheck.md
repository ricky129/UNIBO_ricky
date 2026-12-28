# Report: Confronto lacune degli appunti con le prove
Last updated: 2026-12-28 · Status: awaiting user review
Last pushed commit: 5401e53 vault backup: 2026-12-28 10:37:35 · Local-only commits: 0

## Objective
Completare gli appunti di Sistemi Operativi aggiungendo, nello stile esistente, i temi effettivamente chiesti negli scritti archiviati in `Prove/` ma non coperti dagli appunti.

## Working rules
- Leggere integralmente le note pertinenti prima di modificarle e consultare i lucidi quando servono a definire il contenuto.
- Modificare solo gli appunti necessari e gli eventuali link dell'indice; non modificare `Prove/` o file estranei.
- Integrare solo contenuti verificati nei lucidi o nelle prove, nello stile conciso italiano degli appunti; non ripetere materiale già presente.
- Al termine lasciare le modifiche non committate per la revisione; nessun commit o push.
- Le modifiche agli appunti sono documentazione e non richiedono test, ma rivedere il testo, i titoli, le formule e i link.

## References
- Read on resume: questo report.
- Cartelle chiave: `secondo_anno/Sistemi Operativi/Prove/`, `Appunti/`, `Lucidi/`.
- Verifica: confronto con i quesiti OCR già registrati qui e rilettura completa delle note modificate.

## Constraints and decisions
- Limitare la conclusione alle prove archiviate localmente, non all'intero programma d'esame.
- L'istruzione attuale dell'utente autorizza modifiche alle note e sostituisce la precedente regola di sola lettura.

## Done
- [x] Verificati con OCR i quesiti dei 18 PDF di scritto (2017–2021); i riscontri e i limiti sono riportati sotto.
- [x] Rilette le note su scheduling, risorse/deadlock, sicurezza, architettura OS, interrupt, memoria, filesystem e I/O: i temi delle prove scritte già esaminati sono già trattati, spesso con quesiti d'esame svolti.
- [x] Verificati i lucidi hardware 01 e la raccolta `Domande/domande_ristorante.md`; la trattazione di Von Neumann, CPU, bus, controller e driver manca come nota autonoma, mentre alcune parti I/O/protezione sono già coperte altrove.
- [x] Creata la nota hardware e aggiunto il collegamento nell'indice generale.

## To do (in order)
1. Attendere la revisione dell'utente; non committare né pubblicare senza approvazione.

## In progress
- What I am doing right now: AWAITING USER REVIEW.
- Exact point reached: `Appunti/01-arch-hw/Architettura HW.md` aggiunto e collegato da `Appunti/Indice.md`; rimossa l'intestazione col nome file e portati i titoli dei capitoli a H1.
- Uncommitted or partial changes; does the project build/test?: modifiche non committate; gerarchia dei titoli verificata, `git diff --check` passato e file dei link esistenti verificati; build/test non applicabili.
- Next immediate action: attendere l'OK dell'utente prima di commit o push.
- Commit message proposto: `Appunti: aggiungi architettura hardware`.
- Suggested model for the next phase: mechanical.

## Known issues and open questions
- Le domande nelle raccolte `Domande/*.md` sono repertori di ripasso, non datate; non dimostrano da sole che ogni quesito sia stato effettivamente posto.
- I PDF sono scansioni lette via OCR; possibili refusi. Le conclusioni sullo scritto si riferiscono ai 18 compiti archiviati, non a tutti gli appelli.
- I sorgenti C d'esame sono esercizi pratici di concorrenza, non prove pratiche di Bash/C di laboratorio.
- La nuova nota tratta i fondamenti di hardware richiesti dalla raccolta non datata `Domande/domande_ristorante.md`; i temi delle prove scritte datate precedentemente considerati lacunosi erano già presenti nelle note.

## Measurements / baselines
- `Prove/` contiene 18 PDF di scritto (2017–2021), 5 raccolte `.md` in `Domande/` e 37 sorgenti C d'esame distribuiti in sottocartelle (60 file discendenti in totale).
- I 18 PDF di scritto non hanno testo estraibile con `pdftotext`; serve OCR per verificare i quesiti effettivi nei PDF.
- Le raccolte `Domande/` sono accessibili come testo, ma non costituiscono necessariamente verbali di domande effettivamente poste.
- Riscontri utili: scheduling in 2017-02-09, 2017-06-19, 2017-07-17, 2018-01-22, 2018-06-21, 2019-05-18 e 2021-05-26; banchiere/deadlock in 2017-06-19, 2018-02-12, 2018-05-28, 2018-06-21, 2018-07-17, 2019-01-15, 2019-07-15 e 2020-02-20; sicurezza in 2017-02-09, 2017-05-29, 2017-07-17, 2018-05-28, 2018-06-21 e 2021-05-26.
- Architettura/OS: spinlock SMP (2017-05-29), modalità privilegiate (2018-09-19), microkernel (2019-05-18), system call (2019-07-15), interrupt (2019-09-13). Memoria, file system e storage hanno riscontri ricorrenti nei compiti.
