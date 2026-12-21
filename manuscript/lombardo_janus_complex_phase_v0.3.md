# A Complex-Phase Extension of the Janus Model

## Negative-mass depletion, retrocausal mixing, and a SPARC test of the transition-density scaling

**Gregory Lombardo**

Independent researcher

Version 0.3, 21 December 2026

**Status: unvalidated working hypothesis.** This document formalizes an effective model and reports a first quantitative test. It does not claim a discovery. The universal-density version formulated below is rejected by the reported test in its raw form; a revised surface-brightness-dependent scaling is proposed post hoc and requires validation on an independent sample.

## Abstract

The Janus model describes two gravitational sectors, one of positive mass and one of negative mass. I propose extending this discrete alternative into a continuous phase $\theta(x,t)$. The positive sector corresponds to $\theta=0$, the negative sector to $\theta=\pi$, and the boundary between them crosses $\theta=\pi/2$, formally associated with an imaginary mass factor. In a Newtonian effective approximation, a galaxy is a phase lacuna in a negative background: the local depletion of negative mass produces, relative to the background, a positive effective density capable of flattening a rotation curve. For the profile $\theta(r)=2\arctan(r/R_\theta)$, the effective density is $\delta\rho_\theta=\rho_c/[1+(r/R_\theta)^2]$, mathematically identical to a pseudo-isothermal cored halo, with circular velocity $v_\theta^2=v_\infty^2[1-\arctan(x)/x]$, $x=r/R_\theta$, and $v_\infty^2=4\pi G\rho_cR_\theta^2$. The same phase controls a mixture of retarded and advanced responses, maximal at the imaginary boundary $\theta=\pi/2$, without controllable signalling to the past. If $\rho_c$ were universal, the baryonic Tully-Fisher relation would imply $R_\theta\propto M_b^{1/4}$. I test the model on 40 quality-1 SPARC galaxies, comparing phase, NFW, and Burkert components with two halo parameters each under six analysis variants. Burkert is the best of the three in 22 of 40 galaxies in the reference variant, phase in 13, and NFW in 5. Phase beats NFW in 29 of 40 galaxies but Burkert in only 18 of 40. For the 34 galaxies whose transition radius is resolved, the dispersion of $\rho_c$ is 0.536 dex around a median of $0.048\,M_\odot\,\mathrm{pc}^{-3}$: the universal-density version is therefore rejected in its raw form. However, $\rho_c$ correlates with effective surface brightness, with slope $0.34\pm0.12$ in log-log space. This motivates a revised, post hoc compression hypothesis, $\rho_c\approx0.057\,(\mathrm{SBeff}/100)^{1/3}\,M_\odot\,\mathrm{pc}^{-3}$, which predicts $R_\theta\propto M_b^{1/4}\mathrm{SBeff}^{-1/6}$ and must now be tested, preregistered, on the remaining SPARC galaxies.

**Keywords:** Janus model; negative mass; galaxy rotation curves; SPARC; cored halo; Burkert profile; retrocausality; scaling relations

## Résumé en français

Le modèle Janus décrit deux secteurs gravitationnels, l'un de masse positive et l'autre de masse négative. Je propose d'étendre cette alternative discrète en une phase continue $\theta(x,t)$. Le secteur positif correspond à $\theta=0$, le secteur négatif à $\theta=\pi$, et la frontière traverse $\theta=\pi/2$. Dans une approximation newtonienne effective, une galaxie est une lacune de phase dans un fond négatif : la déplétion locale de masse négative produit une densité effective positive capable d'aplatir une courbe de rotation. Si la densité caractéristique $\rho_c$ était universelle, le rayon de transition devrait varier comme $M_b^{1/4}$. Le test sur 40 galaxies SPARC de qualité 1 rejette cette version brute : la dispersion de $\rho_c$ vaut 0,536 dex sur les 34 galaxies résolues. En revanche, $\rho_c$ corrèle avec la brillance de surface, ce qui motive une hypothèse révisée de compression, $\rho_c\propto\mathrm{SBeff}^{1/3}$, à tester sur un échantillon indépendant.

## 1. Motivation and positioning

In Jean-Pierre Petit's Janus model, inspired by Andrei Sakharov's twin-universe idea, positive matter and a twin sector of negative mass and energy interact gravitationally through two coupled metrics [1]. In the Newtonian approximation, masses of the same sign attract and masses of opposite signs repel. Galaxies sit in lacunae of the negative sector, whose counter-pressure would contribute to their confinement and to the flattening of their outer rotation curves.

The novelty proposed here is not negative mass itself. It consists in replacing the binary positive-or-negative alternative by a continuous phase,

$$e^{i\theta}=\cos\theta+i\sin\theta. \tag{1}$$

The passage from positive to negative becomes a rotation by $\pi$, necessarily crossing imaginary values. The mathematical analogy is not physical evidence. It becomes interesting only if the phase has a dynamics, produces computable profiles, and leads to refutable predictions.

Three notions must remain distinct. A real negative mass has $m<0$ and $m^2>0$; in the Janus sector it is associated with negative energy and its own metric. An imaginary mass, $m=i\mu$, has $m^2<0$ and formally describes a tachyon in special relativity; this document does not claim the existence of material tachyons. Antimatter is not identified with the negative sector: the ALPHA-g experiment observed antihydrogen falling downward, in the same sense as ordinary matter [6].

In the effective model below, $e^{i\theta}$ does not denote a complex observable mass. It is an orientation factor for the sector, for its gravitational source as seen from our sector, and for its temporal boundary condition.

## 2. Hypotheses

**H1. Phase field.** There exists a scalar orientation field $\theta(x,t)$, defined modulo $2\pi$, whose preferred stable values are $\theta=0$ and $\theta=\pi$.

**H2. Sectors.** The value $\theta=0$ describes our sector. The value $\theta=\pi$ describes the Janus twin sector. Intermediate values describe transition regions, not necessarily new particles.

**H3. Gravitational lacuna.** A galaxy corresponds to a region where $\theta$ rises gradually from $0$ at the centre to $\pi$ in the environment. Relative to the negative background, this lacuna produces a positive gravitational perturbation.

**H4. Temporal mixing.** The phase also controls the relative weights of retarded and advanced responses. The positive sector is dominated by the retarded response, the negative sector by the advanced response in our coordinates, and the boundary $\theta=\pi/2$ is temporally symmetric.

**H5. No signalling.** The advanced component represents a boundary condition and time-symmetric correlations. It must allow no controllable message to the past. Any relativistic completion of the model will have to demonstrate this property.

## 3. Newtonian effective formalism

### 3.1. Phase as a depletion angle

The most coherent definition is not a signed density proportional to $\cos\theta$, but a depletion fraction of the negative bath:

$$f_-(\theta)=\frac{1-\cos\theta}{2}=\sin^2\left(\frac{\theta}{2}\right). \tag{2}$$

The negative density present locally, in absolute value, is

$$|\rho_-(r)|=\rho_c f_-(\theta(r)), \tag{3}$$

where $\rho_c$ is the bath density far from the galaxy. The positive perturbation relative to the background is therefore

$$\delta\rho_\theta=\rho_c\left[1-f_-(\theta)\right]=\rho_c\frac{1+\cos\theta}{2}. \tag{4}$$

Thus $\theta=0$ means a lacuna empty of negative mass, $\theta=\pi/2$ a half-present bath, and $\theta=\pi$ the complete bath. In the Newtonian approximation, after subtraction of the cosmological background, the effective potential $\Phi$ obeys

$$\nabla^2\Phi=4\pi G\left[\rho_b+\delta\rho_\theta\right], \tag{5}$$

where $\rho_b$ is the ordinary baryonic density. Equation (5) is a local effective law. It does not yet replace the relativistic bimetric equations of the Janus model.

### 3.2. Radial profile of a lacuna

For an idealized spherical galaxy, I adopt

$$\theta(r)=2\arctan\left(\frac{r}{R_\theta}\right), \tag{6}$$

where $R_\theta$ is the transition radius. This profile satisfies $\theta(0)=0$, $\theta(R_\theta)=\pi/2$, and $\theta(r)\to\pi$ as $r\to\infty$. Substituting (6) into (4), the effective phase density becomes

$$\delta\rho_\theta(r)=\frac{\rho_c}{1+(r/R_\theta)^2}. \tag{7}$$

The effective phase mass inside radius $r$, with $x=r/R_\theta$, is

$$M_\theta(<r)=4\pi\rho_c R_\theta^3\left[x-\arctan x\right], \tag{8}$$

and the corresponding circular velocity is

$$v_\theta^2(r)=\frac{GM_\theta(<r)}{r}=v_\infty^2\left[1-\frac{\arctan x}{x}\right], \tag{9}$$

with

$$v_\infty^2=4\pi G\rho_c R_\theta^2. \tag{10}$$

At the imaginary radius $r=R_\theta$, $v_\theta/v_\infty=\sqrt{1-\pi/4}\simeq0.463$. The total model velocity is $v_{\mathrm{tot}}^2=v_b^2+v_\theta^2$.

Equation (7) must be stated plainly: it is mathematically identical to a pseudo-isothermal cored halo. Rotation curves alone will therefore never distinguish the phase interpretation from that halo. What can distinguish it is the scaling of $\rho_c$ and $R_\theta$, the environmental dependence, and eventually the lensing coupling.

![Toy model](figures/janus_complexe_rotation.png)

**Figure 1.** Toy model with $R_\theta=8$ kpc and $v_\infty=170$ km/s. Left: baryons alone, phase component alone, and total. Right: phase profile $\theta(r)$ and normalized effective density.

### 3.3. Dynamical audit: a scalar double well is not enough

A schematic Lagrangian for $\theta$ would be

$$\mathcal{L}_\theta=-\frac{f_\theta^2}{2}(\partial\theta)^2-V_0\sin^2\theta+\mathcal{L}_{\mathrm{coupling}}. \tag{11}$$

The potential $V_0\sin^2\theta$ has two minima, at $0$ and $\pi$, and a maximum barrier at $\pi/2$. However, for the adopted radial profile,

$$\nabla^2\theta=\frac{\sin\theta(1+\cos\theta)}{r^2}. \tag{12}$$

With an ordinary scalar field and a double-well potential $U(\theta)=V_0\sin^2\theta$, the static equation would be

$$f_\theta^2\nabla^2\theta-2V_0\sin\theta\cos\theta=0. \tag{13}$$

For $\theta>\pi/2$, both terms on the left are positive: the equation cannot be satisfied. In addition, the potential tail energy, proportional to $\int x^2\sin^2\theta\,dx$ with $x=r/R_\theta$, grows approximately as $4x$ at large cutoff and therefore diverges without truncation. The enclosed effective mass also grows as $M_\theta(<r)\propto r$ at large radius, requiring a cosmological matching or truncation by neighbouring lacunae.

Conclusion of the audit: $\theta$ must for now be treated as an effective order parameter describing depletion of the negative sector, not as a fundamental scalar field already derived from a double well. Its dynamics will have to come either from a richer action or from the two-fluid equilibrium of the Janus model. The profile (6) is an ansatz to be derived, not yet a demonstrated solution.

## 4. Phase and retrocausality

I define the retarded and advanced weights by

$$w_{\mathrm{ret}}(\theta)=\frac{1+\cos\theta}{2}, \qquad w_{\mathrm{adv}}(\theta)=\frac{1-\cos\theta}{2}. \tag{14}$$

Note that $w_{\mathrm{adv}}=f_-$ and $w_{\mathrm{ret}}=1-f_-$: the temporal weights are the depletion fraction itself. The schematic effective Green function is

$$G_\theta=w_{\mathrm{ret}}(\theta)G_{\mathrm{ret}}+w_{\mathrm{adv}}(\theta)G_{\mathrm{adv}}. \tag{15}$$

| Phase | Retarded weight | Advanced weight | Interpretation |
| --- | ---: | ---: | --- |
| $\theta=0$ | 1 | 0 | Ordinary local arrow |
| $\theta=\pi/2$ | 1/2 | 1/2 | Maximal temporal symmetry |
| $\theta=\pi$ | 0 | 1 | Arrow reversed in our coordinates |

The case $\theta=\pi/2$ formally recalls the Wheeler-Feynman absorber theory, based on a half-retarded, half-advanced combination [3]. In the present hypothesis, this symmetry is not universal: it is localized on phase boundaries. The proposed reading of equation (1) is then: $\cos\theta$ gives the sector sign and the dominant orientation of the local arrow; $\sin\theta$ measures the mixing between retarded and advanced responses; the mixing is maximal when the phase is imaginary, at $\theta=\pi/2$.

The sector $\theta=\pi$ must not be understood as a place where time would be abnormal for its own inhabitants. The reversal is relative to our coordinates and boundary condition. A covariant formulation will have to specify how the two local arrows join without observable causality violation. No result in this document tests the retrocausal component; the SPARC test below concerns only the gravitational profile and its scaling.

## 5. Predictions and falsification criteria

### P1. Transition-radius scaling

If $\rho_c$ is universal, equation (10) gives $v_\infty\propto R_\theta$. The baryonic Tully-Fisher relation gives approximately $M_b\propto v_{\mathrm{flat}}^4$ [5]. If $v_\infty$ tracks the observed flat velocity, the model predicts

$$R_\theta\propto M_b^{1/4}. \tag{16}$$

Three scale hypotheses must be distinguished before fitting: universal radius, slope $0$ in $\log R_\theta$ against $\log M_b$; universal phase density, slope $1/4$; universal acceleration $v_\infty^2/R_\theta$, slope $1/2$.

### P2. Universal transition shape

The function $v_\theta(r)/v_\infty$ depends only on $x=r/R_\theta$. Fitted curves must respect this shape without an additional shape parameter per galaxy. Because the shape is that of a pseudo-isothermal halo, the relevant competitor is not only the cusped NFW profile [8] but also cored profiles such as Burkert [7].

### P3. Dynamics and gravitational lensing

The model will have to specify, before fitting, how photons couple to the gradient of $\theta$. It will then predict a precise relation between the dynamical mass inferred from stars and gas and the mass inferred from gravitational lensing. If this relation is identical to that of an ordinary halo in every observable, the phase will be only a redescription of the halo.

### P4. Environmental effect

If the phase boundary is imposed by the negative environment, the parameters $R_\theta$ and $\rho_c$ may depend on galaxy isolation, cluster position, or proximity to a cosmic void. This dependence will have to be predicted quantitatively before being searched for in data.

### Abandonment criteria

The present version must be abandoned or deeply revised if SPARC fits are systematically worse than those of a standard halo at equal parameter count; if the scaling (16) is excluded by the data; if $\rho_c$ must vary by orders of magnitude without an explanatory mechanism; if no stable relativistic completion avoids runaway motion and signalling to the past; or if gravitational lensing contradicts the photon coupling eventually retained. Negative-mass runaway problems are classical and must be faced explicitly [2,4].

## 6. SPARC test: methods

### 6.1. Data and sample

I use the SPARC database of disk-galaxy mass models with Spitzer photometry and accurate rotation curves [5]. The public mass-model table gives, for each radius, the observed velocity and its uncertainty and the gas, disk, and bulge velocity contributions tabulated for a mass-to-light ratio of unity. The sample table gives distance, inclination, 3.6-micron luminosity, effective radius and surface brightness, disk scale length and central surface brightness, HI mass, flat velocity, and a quality flag, with 1 denoting high quality.

The test proceeded in three stages: a 12-galaxy pilot spanning a wide mass range; a robustness test on the same galaxies with all points; and an expansion to 40 quality-1 galaxies. The expansion sample consists of the 10 pilot galaxies of quality 1 plus 30 additions of quality 1 with inclination at least 40 degrees, distributed by flat-velocity strata from 46 to 314 km/s, for 941 rotation-curve points in total. Two pilot galaxies of quality 2, DDO154 and UGCA444, are excluded from the expansion sample. The baryonic mass is estimated as $M_b=0.5L_{[3.6]}+1.33M_{\mathrm{HI}}$, in units of $10^9\,M_\odot$.

Extracted per-galaxy CSV files are included in the accompanying repository. They were transcribed from the public SPARC tables for this analysis and should be verified against the original tables before any journal submission.

### 6.2. Models

For each galaxy, the fitted model is

$$v_{\mathrm{mod}}^2(r)=V_{\mathrm{gas}}|V_{\mathrm{gas}}|+\Upsilon_{\mathrm{disk}}V_{\mathrm{disk}}^2+\Upsilon_{\mathrm{bul}}V_{\mathrm{bul}}^2+v_{\mathrm{halo}}^2(r), \tag{17}$$

with $\Upsilon_{\mathrm{bul}}=1.4\,\Upsilon_{\mathrm{disk}}$. Three two-parameter halo components are compared. Phase: equation (9), parameters $R_\theta$ and $v_\infty$. NFW: parameters $V_{200}$ and concentration $c$, with $R_{200}=V_{200}/0.73$. Burkert: density $\rho_0/[(1+r/r_0)(1+(r/r_0)^2)]$, parameters $r_0$ and a velocity scale $v_B$ defined by $v_B^2=2\pi G\rho_0r_0^2$, giving $v^2=v_B^2[\ln(1+x)+\tfrac12\ln(1+x^2)-\arctan x]/x$ with $x=r/r_0$.

Parameter bounds are $R_\theta\in[0.03,80]$ kpc, $v_\infty\in[5,600]$ km/s, $V_{200}\in[10,600]$ km/s, $c\in[1,60]$, $r_0\in[0.05,100]$ kpc, and $v_B\in[5,900]$ km/s. Fits use multi-start bounded least squares in log-parameters.

### 6.3. Variants

Six variants test robustness. Reference: $\Upsilon_{\mathrm{disk}}$ free with a log-normal prior centred at 0.5 with width 0.15 dex, all points, tabulated uncertainties. Fixed $\Upsilon$: $\Upsilon_{\mathrm{disk}}=0.5$. Free $\Upsilon$: no prior, bounded to $[0.05,1.5]$. No inner kiloparsec: points with $r<1$ kpc excluded. No first three points: the three innermost points excluded. Five-percent floor: uncertainties replaced by $\sqrt{e_V^2+(0.05V_{\mathrm{obs}})^2}$, accounting for systematics such as inclination that are not included in the tabulated errors.

The decisive quantities, specified in the working note before fitting, are fit quality at equal parameter count, the slope of $\log R_\theta$ against $\log M_b$, and the dispersion of $\rho_c$ derived from equation (10). The protocol was specified in a working note before the fits but was not externally preregistered with a timestamp; the present deposit is intended to fix the state of the hypothesis before the holdout test proposed below.

## 7. Results

### 7.1. Pilot and robustness

On the 12-galaxy pilot, phase fits were competitive with NFW at equal parameter count, with a slope $\log R_\theta$ against $\log M_b$ of $0.18\pm0.07$ after correction of a jackknife error-scaling mistake in the internal reports, and a $\rho_c$ dispersion of about 0.55 dex. The robustness test, using all 364 points of the pilot galaxies and adding the Burkert competitor, showed that the advantage over NFW was largely a core effect: Burkert was best in 7 of 12 galaxies, phase in 3, and NFW in 2, while phase beat NFW in 9 of 12 and Burkert in 5 of 12. This motivated the expansion.

### 7.2. Expansion to 40 galaxies: fit quality

| Variant | Best of three (phase/NFW/Burkert) | Phase beats NFW | Phase beats Burkert | $\chi^2$ phase | $\chi^2$ Burkert | $\chi^2$ NFW |
| --- | --- | --- | --- | --- | --- | --- |
| Reference | 13/5/22 | 29/40 | 18/40 | 2421 | 2337 | 3121 |
| Fixed $\Upsilon$ | 16/3/21 | 34/40 | 19/40 | 4499 | 5508 | 6479 |
| Free $\Upsilon$ | 13/6/21 | 29/40 | 17/40 | 2405 | 2272 | 3053 |
| No $r<1$ kpc | 13/8/19 | 27/40 | 20/40 | 2017 | 1986 | 2365 |
| No first three points | 14/8/18 | 25/40 | 21/40 | 1788 | 1711 | 1738 |
| 5% floor | 14/3/23 | 31/40 | 16/40 | 455 | 381 | 1026 |

Chi-squared totals are comparable only within a variant, since cuts and uncertainties change between variants. In the reference variant, the median reduced chi-squared is 0.82 for phase, 0.77 for Burkert, and 1.65 for NFW. The median $\Delta\chi^2$ of phase minus Burkert is $+0.4$: near equality for the typical galaxy, with Burkert ahead in total by 84.

Against NFW, phase wins 29 of 40 galaxies in the reference variant. The important qualification is that, after removing the three innermost points, phase still wins 25 of 40 galaxies with a median $\Delta\chi^2$ of $-0.4$, but the total reverses to $+50$ in favour of NFW. The total advantage over NFW is therefore concentrated in the inner regions, exactly where a core beats a cusp. Beating NFW is not evidence specific to the phase interpretation.

![Chi-squared differences](figures/expansion_sparc_dchi2.png)

**Figure 2.** Reference-variant $\Delta\chi^2$ per galaxy, truncated at $\pm80$. Negative values favour phase. Red: phase minus NFW. Green: phase minus Burkert.

### 7.3. Transition density: universal version rejected

Six galaxies give $R_\theta$ below the first measured radius. For two of them, NGC5371 and NGC5907, $R_\theta$ collapses toward zero and $\rho_c$ becomes formally enormous, 553 and 33 $M_\odot\,\mathrm{pc}^{-3}$, without physical meaning: the core is unresolved and only a bound exists. Excluding the six unresolved cases leaves 34 galaxies.

For these 34 resolved galaxies, the dispersion of $\rho_c$ is **0.536 dex**, with median $0.048\,M_\odot\,\mathrm{pc}^{-3}$. This is the pilot value, unchanged by the larger sample. Subtracting profile uncertainties in quadrature leaves an intrinsic dispersion of about 0.40 dex. Neither the treatment of $\Upsilon$, nor the stability of $R_\theta$ across variants, nor fit quality tightens it materially: 0.49 dex at fixed $\Upsilon$, 0.52 dex for good fits, 0.49 dex for low-surface-brightness galaxies. By the criterion set in advance, the universal-density version is rejected in its raw form. For comparison, the Burkert central density $\rho_0$ has a dispersion of 0.57 dex on the same sample; non-universality of central density is generic to cored profiles here, but Burkert does not predict universality, whereas the phase model in its raw form does.

### 7.4. Scaling relations

On the 34 resolved galaxies, the slope of $\log R_\theta$ against $\log M_b$ is $0.12\pm0.06$ in the reference variant. A slope of $1/2$ is firmly excluded; $1/4$ lies 2.3 sigma above the estimate and $0$ lies 2.2 sigma below. The slope depends on the treatment of $\Upsilon$: at fixed $\Upsilon$ it is $0.25\pm0.06$, exactly the universal-density prediction. The scaling is therefore fragile.

The striking result is the multiple regression

$$\log R_\theta = 0.25\log M_b - 0.18\log\mathrm{SBeff} + \mathrm{constant}, \tag{18}$$

with coefficient errors of 0.09 and 0.10. At fixed surface brightness, the $1/4$ exponent is recovered. Consistently, $\rho_c$ correlates with effective surface brightness: slope $0.34\pm0.12$ in $\log\rho_c$ against $\log\mathrm{SBeff}$, Pearson $r=0.46$, $p=0.007$, on the resolved galaxies. The correlation survives adding $V_{\mathrm{flat}}$ to the regression, while $V_{\mathrm{flat}}$ does not. There is also an anticorrelation with gas fraction. The residual dispersion around the surface-brightness relation is 0.48 dex, still large: surface brightness explains part of the variation, not most of it.

Two secondary invariants are worth recording. The ratio $v_\infty/V_{\mathrm{flat}}$ has median 1.015 with 0.06 dex dispersion. The acceleration $v_\infty^2/R_\theta$ has median $2.2\times10^{-10}$ m/s² with 0.36 dex dispersion, less dispersed than $\rho_c$ but correlated with surface brightness.

![Scaling relations](figures/expansion_sparc_echelle.png)

**Figure 3.** Left: transition radius against baryonic mass for the 34 resolved galaxies, with slope 0, 1/4, and 1/2 reference lines. Right: transition density against effective surface brightness, with fitted slope 0.34.

## 8. Discussion

### 8.1. What the test establishes

Three conclusions are solid within the stated protocol. First, a cored component is strongly preferred over NFW in most of these galaxies, and the phase profile shares that preference because it is a cored profile. Second, Burkert is at least as good as phase overall and better for the typical galaxy; the phase shape has no demonstrated advantage over a standard cored halo. Third, the raw universal-density prediction fails: $\rho_c$ varies by about half a dex intrinsically, in the pilot and in the expansion alike.

### 8.2. Revised hypothesis: compression by baryonic surface density

The surface-brightness dependence motivates a revised hypothesis: the phase lacuna is compressed by the baryonic surface density, so that a compact, bright galaxy carves a denser and smaller lacuna. Quantitatively,

$$\rho_c \approx 0.057\left(\frac{\mathrm{SBeff}}{100\,L_\odot\,\mathrm{pc}^{-2}}\right)^{1/3} M_\odot\,\mathrm{pc}^{-3}. \tag{19}$$

Combined with $v_\infty\propto M_b^{1/4}$ and equation (10), this predicts

$$R_\theta\propto M_b^{1/4}\,\mathrm{SBeff}^{-1/6}, \tag{20}$$

consistent with the multiple regression (18). The exponent $1/3$ is post hoc. It must be preregistered and tested on the remaining quality-1 SPARC galaxies not used here. If the $\rho_c$ against SBeff slope there is compatible with $1/3$ and the residual dispersion stays below about 0.5 dex, the revised version survives. If not, $\rho_c$ varies without a simple law and the phase becomes a renamed pseudo-isothermal halo.

A physical derivation of the exponent is lacking. Candidate routes include pressure balance between the negative bath and the baryonic disk, a depletion equilibrium in which the bath density responds to the local baryonic potential, and an environmental dependence masquerading as a surface-brightness dependence. These are distinguishable in principle: pressure balance predicts a relation with disk midplane density rather than luminosity surface brightness alone, while an environmental origin predicts residuals correlated with isolation at fixed surface brightness.

### 8.3. Limitations

The sample is stratified by flat velocity, not random, and includes the pilot galaxies. Rotation-curve points were transcribed from public tables and must be verified. The fits assume spherical symmetry for the phase component, fixed bulge-to-disk mass-to-light ratio, and no distance or inclination fitting. Several galaxies are poorly fitted by every model, notably ESO563-G021, NGC2403, IC4202, NGC5055, and NGC5033, and totals are sensitive to them. The retrocausal component is untested. The relativistic completion, photon coupling, runaway stability, and derivation of the profile remain open. The revised scaling is post hoc and its residual dispersion is large.

## 9. Conclusion

Extending the Janus alternative into a continuous phase gives a coherent effective picture: a galaxy as a depletion lacuna in a negative bath, an imaginary boundary at $\theta=\pi/2$ where retarded and advanced weights are equal, and a computable rotation-curve component. The SPARC test shows that this component behaves like a good cored halo, no better than Burkert, and that its characteristic density is not universal. The surviving empirical lead is a compression scaling, $\rho_c\propto\mathrm{SBeff}^{1/3}$, which restores the $M_b^{1/4}$ transition-radius law at fixed surface brightness. The value of the hypothesis now depends on three tasks: deriving the phase profile instead of postulating it, constructing a causal relativistic completion, and validating the revised scaling on an independent, preregistered sample.

## Data and code availability

The accompanying repository contains the extracted SPARC rotation-curve CSV files used here, the pilot, robustness, and expansion result tables, the figures, the earlier working note version 0.2, and the Python code for the expansion analysis and the toy simulation. SPARC data remain the property of their original authors and should be cited as in reference [5].

## Acknowledgements and disclosure

Computational implementation, data extraction assistance, and manuscript preparation were assisted by an AI system in dialogue with the author. The hypothesis, the decision to test it against Burkert as well as NFW, and scientific responsibility for the claims remain the author's. Errors are the author's.

## References

[1] J.-P. Petit, Cosmological bimetric model with interacting positive and negative masses and two different speeds of light, in agreement with the observed acceleration of the Universe, *Modern Physics Letters A* 29, 1450182 (2014).

[2] H. Bondi, Negative mass in general relativity, *Reviews of Modern Physics* 29, 423-428 (1957).

[3] J. A. Wheeler and R. P. Feynman, Interaction with the absorber as the mechanism of radiation, *Reviews of Modern Physics* 17, 157-181 (1945).

[4] J. S. Farnes, A unifying theory of dark energy and dark matter: Negative masses and matter creation within a modified $\Lambda$CDM framework, *Astronomy and Astrophysics* 620, A92 (2018).

[5] F. Lelli, S. S. McGaugh, and J. M. Schombert, SPARC: Mass models for 175 disk galaxies with Spitzer photometry and accurate rotation curves, *Astronomical Journal* 152, 157 (2016); F. Lelli et al., One law to rule them all: The radial acceleration relation of galaxies, *Astrophysical Journal* 836, 152 (2017).

[6] ALPHA Collaboration, Observation of the effect of gravity on the motion of antimatter, *Nature* 621, 716-722 (2023).

[7] A. Burkert, The structure of dark matter halos in dwarf galaxies, *Astrophysical Journal Letters* 447, L25-L28 (1995).

[8] J. F. Navarro, C. S. Frenk, and S. D. M. White, The structure of cold dark matter halos, *Astrophysical Journal* 462, 563-575 (1996).
