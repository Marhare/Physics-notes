# Physics Notes

Structured undergraduate lecture notes and laboratory reports from the **B.Sc. in Physics** at the **University of Santiago de Compostela (USC)**, typeset in LaTeX and version-controlled for reproducibility.

> **Language note:** Repository documentation is written in English, while the lecture notes and compiled PDFs remain in Spanish (the language of instruction).

## Contents

### Third Year (`3ro/`)

| Course | Directory | Key Topics | Compiled PDF |
| :--- | :--- | :--- | :--- |
| Quantum Mechanics | [`3ro/Cuántica`](3ro/Cu%C3%A1ntica) | Postulates, operator formalism, angular momentum, perturbation theory | [`apuntes.pdf`](3ro/Cu%C3%A1ntica/out/apuntes.pdf) |
| Electrodynamics | [`3ro/electrodinamica`](3ro/electrodinamica) | Maxwell equations, electromagnetic waves, potentials and gauges, radiation | [`electrodinámica.pdf`](3ro/electrodinamica/out/electrodin%C3%A1mica.pdf) |
| Optics | [`3ro/Óptica`](3ro/%C3%93ptica) | Wave optics, interference and diffraction, polarization, geometrical optics | [`Ondas.pdf`](3ro/%C3%93ptica/out/Ondas.pdf) |
| Experimental Techniques III | [`3ro/tecnicas iii`](3ro/tecnicas%20iii) | Laboratory procedures, data analysis, uncertainty estimation (Electrodynamics lab) | [`electrodina.pdf`](3ro/tecnicas%20iii/electrodinamica/out/electrodina.pdf) |

## Shared LaTeX Template (`_template/`)

All notes share a common LaTeX structure located in [`_template/`](_template):

- **`main.tex` & `chapters/intro.tex`**: minimal entry point and chapter layout.
- **`uni-theorems.sty`**: custom environments for definitions, theorems, derivations, and remarks.
- **`latexmkrc`**: build configuration outputting auxiliary files and PDFs to `out/`.

To compile any note locally:

```bash
latexmk -pdf main.tex
```

## License

MIT License — see [LICENSE](LICENSE).
