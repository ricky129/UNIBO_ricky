- Per aggiungere un nuovo corso: crea una nota nella cartella e aggiungi nelle proprietà: tags: [corso], cfu, durata, stato: "In progress". Apparirà subito nella griglia.
- Per aggiungere un compito/esame: crea una nota con tags: [assignment], corso:   "[[Nome]]", deadline: 2025-XX-XX, done: false.`
- Se in futuro vorrai consultare rapidamente i corsi già completati senza occupare spazio nella vista principale, puoi aggiungere sotto un box richiudibile (Callout collassabile):
    > [!info]- Corsi completati (clicca per espandere)
    > ```dataview
    > TABLE WITHOUT ID
    >   file.link as Corso,
    >   cfu as CFU,
    >   durata as Durata,
    >   appunti as Appunti
    > FROM #corso
    > WHERE stato = "Done"
    > SORT cfu DESC
    > ```

- ### 3. Come fare in futuro per un nuovo corso (in 3 passaggi)

  Quando aggiungi un nuovo corso in terzo_anno (o qualsiasi altro anno):

  1. Crea la cartella degli appunti:
      • Ad esempio terzo_anno/Sicurezza/ e dentro crea la tua prima nota (es.
      Sicurezza.md oppure Lezione 1.md).
  2. Crea la card del corso:
      • Crea un file in  (es. Sicurezza.md).
  3. Collega gli appunti nelle Proprietà della card:
      • Imposta il campo appunti puntando alla nota appena creata:
	---
	cover: "![[foto_sicurezza.jpg]]"
	tags:
	  - corso
	cfu: 6
	durata: "1o semestre"
	stato: "In corso"
	appunti: "[[terzo_anno/Sicurezza/Sicurezza|Apri appunti]]"
	---

  (La sintassi [[percorso/file|Apri appunti]] fa apparire sulla card la scritta
  pulita "Apri appunti" pur reindirizzando al percorso esatto).`
- 