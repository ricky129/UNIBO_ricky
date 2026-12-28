---
name: reformat-notes
description: Reformat and clarify study notes, especially Italian Obsidian notes drafted with AI assistance. Use when asked to make notes sound less AI-generated, fix Markdown or LaTeX rendering, or improve headings and structure.
---

# Reformat notes

When asked to reformat study notes, edit the requested note directly. Preserve its meaning, useful examples, mathematical content, and the author's intended scope while making it clearer, more natural, and easier to review.

## Style

- Use natural, concise Italian when the source is in Italian. Keep established technical terms where appropriate.
- Remove em dashes and other conspicuous AI-style phrasing. Prefer commas, colons, or separate sentences.
- Non usare parentesi dove si può usare una virgola, dei due punti o nessuna punteggiatura: evita l'accumulo di parentesi esplicative o accessorie in titoli, elenchi e testo (ad es. `Esercizio g.1: esercizio numerico/analitico` invece di `Esercizio g.1 (esercizio numerico/analitico)`, `su sistemi monoprocessore e SMP, con calcolo dei tempi...` invece di `(monoprocessore e SMP, calcolo...)`). Mantieni le parentesi solo quando strettamente necessarie per notazioni matematiche, sintassi di codice o formule.
- Avoid parentheses used only to introduce a synonym or alternate heading label. Prefer wording such as “L'assunzione *naïve* o indipendenza condizionale” instead of “L'assunzione *naïve* (indipendenza condizionale)”.
- Replace examples in parentheses with a colon or a comma when that reads more naturally, for example “Riconoscimento di immagini: cifre MNIST”.
- Rimuovi le maiuscole dove non necessarie: converti in minuscolo le maiuscole superflue (title case in stile inglese, iniziali maiuscole arbitrarie in intestazioni o elenchi), mantenendole solo dove obbligatorie per la grammatica (inizio frase o periodo), nomi propri o acronimi/sigle tecniche consolidate (ad es. CPU, RAM, OS, FIFO, LRU).
- Remove duplicated explanations, stray transcription artifacts, malformed list numbering, and unclear or overly emphatic prose. Do not add filler or unsupported claims.
- Treat blank lines as structural separators, not as default visual spacing.
- Remove blank lines between consecutive prose paragraphs or sentences that continue the same topic.
- Do not add blank lines after a heading before its first paragraph or list unless a Markdown element requires separation.
- Keep blank lines only when needed for correct Markdown rendering or to separate distinct structural blocks, such as headings and following lists, fenced code blocks, blockquotes, tables, or display equations.
- Do not introduce blank lines inside a list, between two consecutive list items, or between a label and the prose or code that directly belongs to it.
- Preserve an intentional blank line only when it separates distinct topics or a distinct structural block. Do not preserve blank lines merely because they already exist or for visual padding.

## Markdown and Obsidian math

- Use `$...$` for inline math and `$$` on separate lines for display math.
- Keep display equations in standalone blocks, not embedded in paragraphs or list labels.
- Escape prose inside equations with `\text{...}` where needed. Use standard LaTeX commands and balanced delimiters.
- Repair malformed Markdown headings, lists, blockquotes, tables, and code spans. Keep heading levels logical and consistent.
- If an initial H1 merely repeats the note's filename or title, remove it and promote every remaining heading by one level, preserving their relative hierarchy.
- Preserve valid Obsidian wikilinks and embeds, including image embeds, unless they are clearly broken and can be safely corrected.

## Organization and scope

- Read the whole note before editing. Group related material under descriptive headings and use heading levels to show the hierarchy.
- Reorder and refactor sentences, explanations, and topics when the material is disorganized or disconnected. This can include adding, removing, or rewriting text to improve the flow, eliminate repetition, and preserve the essential context.
- When two topics clearly belong together but the transition is abrupt or important context is missing, add a brief linking explanation or a small connecting subsection. Include only what is needed to make the relationship and progression clear.
- Keep material in the current chapter while it explains, applies, or provides relevant context for that chapter's main subject.
- When the note clearly changes to a distinct subject, make that transition a new top-level chapter (`#`); make its subsections `##` and lower levels as appropriate. Do not split a topic merely because one formula or method is also used elsewhere.
- Distinguish a method's specific assumptions and formulas from general mathematical tools it uses. For example, in Naïve Bayes, conditional-independence factorization is a model assumption, while taking logarithms to turn products into sums is a general property.
- Make explicit which model or method a statement describes when the scope could otherwise be mistaken as universal.
- If a supplied source, such as lecture slides or a PDF, is available and the request involves identifying topic boundaries or checking formulas, consult the relevant source. Do not invent missing content.

## Mathematical explanations

- Explain the role of each important formula and define its notation close to where it appears.
- Distinguish training-time parameter estimation from inference-time prediction, and explain what quantities are estimated, stored, or computed for each new example.
- State whether a value is a probability, density, likelihood, score, or normalized posterior when that distinction matters.
- For derivations, include only the steps needed to understand the result. Skip routine formal derivative algebra unless explicitly requested; state the result and explain its meaning instead.
- Preserve the author's level of detail. Do not expand a formatting task into a textbook treatment.

## Editing and verification

- Change only the requested note and directly related documentation or assets when necessary. Do not overwrite unrelated worktree changes.
- After editing, review the full modified note for heading hierarchy, mathematical delimiter balance, formatting artifacts, and consistency of terminology.
- Report briefly what was changed. Mention any content that could not be verified or whose meaning remains uncertain.
