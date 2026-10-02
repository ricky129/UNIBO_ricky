# Operatori ortogonali
## Selezione
...
## Operatore di proiezione
unario (relazione -> relazione)
lo schema dell'output è un sottoinsieme dello schema dell'input
pi_attributeList (RELATION)
restituisce delle tuple che sono quelle iniziali, della relazione in input, ma solo in corrispondenza degli attributi indicati nella lista degli attributi.
esempio: pi_number,surname (EMPLOYEE)
restituisce la tabella iniziale (stesse tuple) ma con solo gli attributi richiesti.

selezione e proiezione:
\pi_number,surname (\sigma_salary>50 (EMPLOYEE)) ritorna il numero e cognome degli impiegati che hanno un salario più alto di 50.

## Natural join
combino due tabelle sulla colonna di una e l'altra tabella che hanno lo stesso nome. Lo schema di risultato è l'unione dei due schema di relazione.
insieme di tuple t dato da x1 unito a x2, t.c. esiste una t1 che appartiene a r1 e stessa cosa per r2, per cui vale che la tupla t ristretta agli attributi x1 produce t1 e stessa cosa per t2.
	\\