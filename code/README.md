# Code

- `expansion_sparc.py` : main analysis. Fits phase, NFW, and Burkert components to the 40 quality-1 SPARC galaxies in `data/sparc_extracted/` under six variants, writes `data/results/expansion_sparc.csv`, regenerates the expansion figures, and prints summary statistics. Dependencies: numpy, scipy, matplotlib.
- `toy_simulation.py` : toy Hernquist plus phase-lacuna rotation curve, regenerates the toy figure.

Run from the repository root:

```bash
python3 code/expansion_sparc.py
python3 code/toy_simulation.py
```
