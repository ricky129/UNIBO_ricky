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
## Equi-join
voglio fare un 'dept' join, ovvero un join indicando il dipartimento come primary key, e poi seguiamo l'dea che dept=code (quindi questa operazione di equi join ha lo stesso risultato di una normale join se code fosse rinominato a join). Otteniamo la tabella dove abbiamo filtrato le tuple che non avevano matchato sugli attributi dipartimento e codice.
![[Pasted image 20261002151636.png|520]]
![[Pasted image 20261002152121.png]]???
# Esempi
![[Pasted image 20261002153456.png]]
## Esempio 1
![[Pasted image 20261002153539.png]]
### Traduzione
```sql
SELECT DISTINCT s.Chief
FROM SUPERVISOR s
JOIN EMPLOYEE e ON s.Employee = e.Number
WHERE e.Wage > 40;
```
## Esempio 2
![[Pasted image 20261002153612.png]]
### Traduzione
```sql
SELECT DISTINCT e.Name, e.Wage
FROM EMPLOYEE e
JOIN SUPERVISOR s ON e.Number = s.Chief
JOIN EMPLOYEE emp ON s.Employee = emp.Number
WHERE emp.Wage > 40;
```
## Esempio 3
![[Pasted image 20261002153723.png]]
### Traduzione
```sql
SELECT e.Number, e.Name, e.Wage, c.Number AS NumC, c.Name AS NameC, c.Wage AS WageC
FROM EMPLOYEE e
JOIN SUPERVISOR s ON e.Number = s.Employee
JOIN EMPLOYEE c ON s.Chief = c.Number
WHERE e.Wage > c.Wage;
```
## Esempio 4
![[Pasted image 20261002153917.png]]
### Traduzione
```sql
SELECT DISTINCT Chief
FROM SUPERVISOR
WHERE Chief NOT IN (
    SELECT s.Chief
    FROM SUPERVISOR s.
    JOIN EMPLOYEE e ON s.Employee = e.Number
    WHERE e.Wage <= 40
);
```
Posso raccogliere tutte le matricole dei capi e poi togliere tutte le matricole dei capi che hanno almeno un dipendente che non rispetta la condizione.
# Viste (c'è già sulle slide)
## Viste materializzate
Vista salvata fisicamente sullo storage del sistema, e.g., una tabella che fa join/select tra due tabelle, viene salvata. informazioni ridondanti rispetto alle due tabelle da cui proviene, problema della consistenza dei dati.
## Relazioni virtuali o viste
Sono virtuali, i dati dentro non ci sono.
