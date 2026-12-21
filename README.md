# Janus Complex Phase

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25497065.svg)](https://doi.org/10.5281/zenodo.25497065)

**Author: Gregory Lombardo**

Working hypothesis and quantitative test of a complex-phase extension of the Janus model: a galaxy as a depletion lacuna in a negative-mass bath, with a phase boundary at theta = pi/2 where retarded and advanced weights are equal.

**Status: unvalidated working hypothesis.** The universal transition-density version is rejected by the SPARC test reported here in its raw form. A revised surface-brightness-dependent scaling is proposed post hoc and requires validation on an independent sample.

## Contents

- `manuscript/lombardo_janus_complex_phase_v0.3.pdf` : manuscript ready for Zenodo deposit.
- `manuscript/lombardo_janus_complex_phase_v0.3.md` : manuscript source.
- `manuscript/lombardo_janus_complex_phase_v0.3_fr.pdf`, `_it.pdf`, `_es.pdf` : French, Italian, and Spanish versions, with Markdown sources alongside.
- `manuscript/note_janus_complexe_v0_2.md` : earlier French working note, version 0.2.
- `manuscript/figures/` : figures.
- `code/expansion_sparc.py` : fits phase, NFW, and Burkert components to 40 quality-1 SPARC galaxies under six variants.
- `code/toy_simulation.py` : toy rotation-curve simulation.
- `data/sparc_extracted/` : per-galaxy CSV files transcribed from the public SPARC mass-model table. Verify against the original SPARC tables before journal submission.
- `data/results/` : pilot, robustness, and expansion result tables.
- `zenodo/metadata.json` : suggested Zenodo metadata.
- `timestamp/HORODATAGE.md` : timestamping instructions, in French.
- `timestamp/SHA256SUMS.txt` : SHA-256 manifest of the deposited files.

## Reproduce the expansion analysis

```bash
python3 -m pip install numpy scipy matplotlib
python3 code/expansion_sparc.py
```

This regenerates `data/results/expansion_sparc.csv` and the expansion figures, and prints the summary statistics reported in the manuscript.

## Main result

Burkert is the best of the three components in 22 of 40 galaxies, phase in 13, NFW in 5. For the 34 galaxies with resolved transition radius, the dispersion of the phase density rho_c is 0.536 dex: the universal-density version fails. Rho_c correlates with effective surface brightness with log-log slope 0.34 +- 0.12, motivating the post hoc compression hypothesis rho_c proportional to SBeff^(1/3), to be tested preregistered on the remaining SPARC galaxies.

## Citation

Gregory Lombardo, *A Complex-Phase Extension of the Janus Model: Negative-Mass Depletion, Retrocausal Mixing, and a SPARC Test of the Transition-Density Scaling*, version 0.3, 21 December 2026. Zenodo DOI to be added after deposit.

SPARC data: Lelli, McGaugh, and Schombert (2016), Astronomical Journal 152, 157.

## License

Manuscript, figures, and result tables: Creative Commons Attribution 4.0 International (CC BY 4.0). Code: MIT. Extracted SPARC values remain subject to the original SPARC attribution requirements.
