# site-grile-baze-de-date-an-2-sem-1

Static databases / SQL MCQ practice site for year 2, semester 1.

Live site:

```text
https://firedmosquito831.github.io/site-grile-baze-de-date-an-2-sem-1/
```

Current GitHub Pages source:

```text
branch: new-backend
folder: / (repo root)
```

## Contents

- `index.html`: main quiz app with inline datasets and set switching.
- `materials.html`: ordered study-materials page with downloadable PDFs.
- `materials/`: PDFs used by `materials.html`.
- `PREVIOUS EXAM.json`: previous exam set source.
- `generated_set.json`: generated-question set source.
- `intrebari carte.json`: book-based set source.

## Active MCQ Sets

- `Previous Exam`
- `Generated Questions`
- `Grile Carte`

## Materials

The materials page is ordered by study value:

1. `Databases Courses Synthesis`
2. `Best Practice For Exam Practical Part`
3. `Cheatsheet V3 Including Hierarchies And Views`
4. `DB Cheatsheet 2 Updated And Most Recent`
5. `Courses 1-14`
6. `Seminars 1-14`
7. `Seminars 1-14 Rewritten`
8. `Databases Sem 1-9`
9. Topic drill PDFs for DDL, DML, functions, hierarchies, views, indexes, storage, and NoSQL

## Stability Note

The app uses inline React + Babel in the browser. Keep Babel pinned to a specific version instead of `latest`, otherwise GitHub Pages can break at runtime when the upstream Babel bundle changes behavior.
