---
cssclasses:
  - cards
  - cards-cover
  - cards-16-9
---
## Corsi
```dataview
TABLE WITHOUT ID
  cover as "",
  file.link as Corso,
  cfu as CFU,
  durata as Durata,
  choice(stato = "In corso", "🟡 In corso", choice(stato = "Finito", "🟢 Finito", "🎓 Verbalizzato")) as Stato,
  appunti as Appunti
FROM #corso
WHERE stato != "Verbalizzato"
SORT cfu DESC
```

> [!check]- Corsi Verbalizzati (clicca per espandere)
> ```dataview
> TABLE WITHOUT ID
>   cover as "",
>   file.link as Corso,
>   cfu as CFU,
>   durata as Durata,
>   "🎓 Verbalizzato" as Stato,
>   appunti as Appunti
> FROM #corso
> WHERE stato = "Verbalizzato"
> SORT cfu DESC
> ```

---

## Attività & Scadenze



```dataview
TABLE WITHOUT ID
  file.link as Attività,
  corso as Corso,
  deadline as Scadenza,
  choice(done, "✅ Fatto", "⏳ Da fare") as Stato
FROM #assignment
SORT done ASC, deadline ASC
```

---

## Extracurriculars

- [Laboratori fra pari](../../secondo_anno/LaboratoriFraPari/Appunti/Laboratori%20fra%20pari.md)
