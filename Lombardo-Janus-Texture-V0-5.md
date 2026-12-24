# The Janus Complex Phase as a Texture

## Exact planar solution, spherical extension, and empirical status

**Gregory Lombardo**

Independent researcher

Version 0.5, 24 December 2026

Status: theory note. This version corrects and hardens an earlier draft that presented the spherical profile as derived. The exact texture solution is planar. The spherical profile used in versions 0.3 and 0.4 remains an effective extension, not an exact solution. No rejected empirical scaling is revived.

## Abstract

Versions 0.3 and 0.4 postulated a spherical depletion profile delta rho_theta = rho_c/[1+(r/R_theta)^2], rejected a universal transition density, and rejected a preregistered compression scaling on 46 independent SPARC galaxies. This note asks whether the profile shape can be derived from the phase hypothesis. Promoting the complex phase to a unit-vector order parameter n, the planar texture ansatz in the galactic plane gives the nonlinear sigma-model equation whose Belavin-Polyakov solution is theta(varpi) = 2 arctan(R_theta/varpi), with depletion fraction sin^2(theta/2) = 1/[1+(varpi/R_theta)^2]. The Lorentzian form is therefore exact for a planar phase texture. It is not an exact solution of the three-dimensional spherically symmetric problem, and a razor-thin disk with Lorentzian surface density does not reproduce flat rotation curves: fitted to the 46 independent galaxies at fixed stellar mass-to-light ratio, it gives total chi-squared 4721 against 2641 for the spherical profile and wins in only 17 of 46 galaxies. The spherical Lorentzian thus remains an effective profile in search of a three-dimensional derivation. The texture picture still gives R_theta a meaning, identifies the stiffness coupling as the place where the baryonic Tully-Fisher scaling must enter, and yields a conditional weak-lensing prediction for the spherical profile. The open problem is stated precisely: find a scale-breaking three-dimensional phase dynamics whose spherically symmetric depletion is Lorentzian, or accept the profile as phenomenology.

Keywords: Janus model; complex phase; nonlinear sigma model; topological texture; SPARC; weak lensing; negative result

## 1. Empirical starting point

The Janus model describes positive-mass and negative-mass gravitational sectors [1]. Version 0.3 extended the discrete alternative into a continuous phase and modelled a galaxy as a depletion lacuna in a negative-mass bath, with effective density

delta rho_theta(r) = rho_c/[1+(r/R_theta)^2], (1)

circular velocity v_theta^2 = v_inf^2[1-arctan(x)/x], x = r/R_theta, and v_inf^2 = 4 pi G rho_c R_theta^2 [2]. On 40 quality-1 SPARC galaxies [3] a universal rho_c was rejected. A post hoc compression scaling rho_c proportional to SBeff^(1/3) was then preregistered and rejected on 46 independent galaxies, dispersion 0.777 dex against a 0.50 dex threshold [4,5]. What survives is a cored effective profile, competitive with Burkert and preferred over NFW, without a validated density law.

This note therefore does not search for another scaling. It asks a narrower question: can the shape (1) be derived, and what exactly does such a derivation prove?

## 2. Phase as an order parameter

A single angle cannot support a localized defect. Promote the phase to a unit vector n, |n| = 1, whose polar angle is theta. In the galactic plane, with cylindrical radius varpi and azimuth phi, take the texture ansatz

n(varpi,phi) = (sin theta(varpi) cos phi, sin theta(varpi) sin phi, cos theta(varpi)), (2)

with theta(0) = pi, the negative sector at the centre of the lacuna, and theta(infinity) = 0, the positive sector far away. The galaxy is a smooth interpolation between the two Janus sectors, topologically nontrivial in the plane.

The gradient energy is the nonlinear sigma-model functional

E[n] = (K/2) integral |grad n|^2 d^2x, (3)

with phase stiffness K. For the ansatz (2), |grad n|^2 = theta'^2 + sin^2 theta/varpi^2, and the Euler-Lagrange equation is

theta'' + theta'/varpi - sin(2 theta)/(2 varpi^2) = 0. (4)

## 3. Exact planar solution

Equation (4) admits the Belavin-Polyakov solution [6]

theta(varpi) = 2 arctan(R_theta/varpi), (5)

where R_theta is an integration constant, the texture scale. Direct substitution verifies (4). The fraction of the order parameter rotated away from the positive sector is

sin^2(theta/2) = 1/[1+(varpi/R_theta)^2]. (6)

Identifying the depletion fraction of the negative-mass bath with sin^2(theta/2) gives a Lorentzian depletion, exact in the plane. This is the precise sense in which the profile shape is derived: it is the density signature of a planar phase texture. R_theta is the radius over which the phase rotates between sectors, and the texture cannot be removed by a smooth local deformation.

## 4. What is not derived: the spherical profile

The profile fitted in versions 0.3 and 0.4 is spherically symmetric, equation (1) with r the three-dimensional radius. That profile is not an exact solution of the three-dimensional sigma model. For a spherically symmetric hedgehog the Euler-Lagrange equation acquires different radial coefficients, and theta(r) = 2 arctan(R_theta/r) does not satisfy it. An earlier draft of this note stated the three-dimensional equation incorrectly; the correction is recorded here rather than silently absorbed.

Nor does the planar solution, taken literally as a razor-thin disk, reproduce the data. A disk with surface density Sigma(varpi) = Sigma_c/[1+(varpi/R_theta)^2] has circular velocity

v_disk^2(varpi) = 2 pi G Sigma_c R_theta^2 g(varpi/R_theta), (7)

where g(x) = x integral_0^infinity k J_1(kx) K_0(k) dk, with J_1 and K_0 Bessel functions. The function g rises to a maximum near x = 1 and declines at large x, because a Lorentzian surface density falls as varpi^-2, faster than the varpi^-1 of a Mestel disk. Fitted to the 46 independent galaxies of version 0.4, at fixed Upsilon_disk = 0.5 and Upsilon_bul = 0.7, with the same bounds and multi-start protocol, the disk texture gives total chi-squared 4721, against 2641 for the spherical profile, and is preferred in only 17 of 46 galaxies. The literal planar texture is therefore disfavoured as a complete model, while the spherical Lorentzian remains effective phenomenology.

A three-dimensional derivation, if it exists, needs additional structure: a scale-breaking potential, a coupling to the baryonic disk that selects a finite thickness and a sphericalized depletion, or a relativistic completion in which the phase dynamics is not the flat-space sigma model. Until one of these is supplied and shown to yield equation (1), the correct statement is: Lorentzian shape derived in the plane, spherical profile postulated in three dimensions.

## 5. Stiffness, scale, and the Tully-Fisher relation

The texture energy density scales as K/R_theta^2 times a function of varpi/R_theta. Identifying rho_c with an energy density divided by c^2 gives rho_c proportional to K/(c^2 R_theta^2), hence v_inf^2 proportional to K for the spherical profile. A universal stiffness would predict a universal v_inf, which is false: on the 42 resolved independent galaxies, log v_inf has dispersion 0.225 dex. The stiffness must be set by the galaxy.

Empirically, the slope of log v_inf against log M_b on those galaxies is 0.248 +/- 0.019, the baryonic Tully-Fisher slope, so in texture language K proportional to M_b^(1/2). This note does not derive that relation. It locates the required physics: the coupling between baryonic matter and phase stiffness, or a scale-breaking term selecting R_theta and K together. The scale invariance of equation (3), which leaves R_theta free, must be broken by that coupling. Any future claim to explain the Tully-Fisher relation from the phase hypothesis must derive K(M_b), not assume it.

## 6. Conditional lensing prediction

For the spherical effective profile (1), the projected density at impact parameter b is

Sigma(b) = pi rho_c R_theta^2/sqrt(b^2+R_theta^2), (8)

and the weak-lensing deflection is

alpha(b) = (2 pi v_inf^2/c^2)(sqrt(b^2+R_theta^2)-R_theta)/b. (9)

At large b, alpha tends to the constant 2 pi v_inf^2/c^2. At small b, alpha grows linearly, the signature of a core. For galaxies with rotation-curve values of v_inf and R_theta, equation (9) is a parameter-free prediction. It is conditional on the spherical profile, whose derivation is incomplete as shown above, and on a photon coupling that the hypothesis has not yet specified. A test by stacked galaxy-galaxy lensing must therefore be preregistered with those conditions stated, following the protocol discipline of version 0.4.

## 7. Open problems

First, three-dimensional dynamics: find a phase functional, with scale breaking, whose spherically symmetric depletion is exactly or approximately Lorentzian, and state the approximation error. Second, stiffness coupling: derive K(M_b) or an equivalent selection of R_theta. Third, relativistic completion: causal field equations, photon coupling, and the status of the retrocausal component proposed in version 0.3, which none of the present results tests. Fourth, empirical: a preregistered second-observable test, lensing being the cleanest candidate.

## 8. Conclusion

The Lorentzian depletion is the exact density signature of a planar Janus phase texture, theta(varpi) = 2 arctan(R_theta/varpi). The spherical profile that fits rotation curves is not thereby derived, and the literal planar disk fits worse than the spherical profile, chi-squared 4721 against 2641 on the independent sample. The hypothesis thus gains a derived shape in two dimensions, a physical meaning for R_theta, and a precise statement of what remains missing in three dimensions. That is progress of a limited, honestly bounded kind.

## Data and code availability

The independent sample, rotation curves, and fitting results are those of version 0.4 [4]. The disk-texture comparison of section 4 uses the same extracted curves at fixed mass-to-light ratio.

## References

[1] Petit, J.-P., Janus cosmological model, works on bimetric gravity with positive and negative mass sectors.

[2] Lombardo, G. (2026). A Complex-Phase Extension of the Janus Model, version 0.3.0, Zenodo, DOI 10.5281/zenodo.25497065.

[3] Lelli, F., McGaugh, S. S., and Schombert, J. M. (2016). SPARC: Mass Models for 175 Disk Galaxies with Spitzer Photometry and Accurate Rotation Curves, Astronomical Journal, 152, 157.

[4] Lombardo, G. (2026). A Preregistered Independent Test of the Janus Complex-Phase Compression Scaling, version 0.4.0, Zenodo, DOI 10.5281/zenodo.25588107.

[5] Lombardo, G. (2026). Same work, version 0.4.1, translations, Zenodo, DOI 10.5281/zenodo.25588444.

[6] Belavin, A. A. and Polyakov, A. M. (1975). Metastable states of two-dimensional isotropic ferromagnets, JETP Letters, 22, 245.
