# Une extension en phase complexe du modèle Janus

## Déplétion de masse négative, mélange rétrocausal et test SPARC de la loi d'échelle de la densité de transition

**Gregory Lombardo**

Chercheur indépendant

Version 0.3, 21 décembre 2026

**Statut : hypothèse de travail non validée.** Ce document formalise un modèle effectif et rapporte un premier test quantitatif. Il ne revendique pas une découverte. La version à densité universelle formulée ci-dessous est rejetée par le test rapporté dans sa forme brute ; une loi d'échelle révisée, dépendante de la brillance de surface, est proposée post hoc et requiert une validation sur un échantillon indépendant.

## Résumé

Le modèle Janus décrit deux secteurs gravitationnels, l'un de masse positive et l'autre de masse négative. Je propose d'étendre cette alternative discrète en une phase continue $\theta(x,t)$. Le secteur positif correspond à $\theta=0$, le secteur négatif à $\theta=\pi$, et la frontière entre eux traverse $\theta=\pi/2$, formellement associée à un facteur de masse imaginaire. Dans une approximation newtonienne effective, une galaxie est une lacune de phase dans un fond négatif : la déplétion locale de masse négative produit, par rapport au fond, une densité effective positive capable d'aplatir une courbe de rotation. Pour le profil $\theta(r)=2\arctan(r/R_\theta)$, la densité effective est $\delta\rho_\theta=\rho_c/[1+(r/R_\theta)^2]$, mathématiquement identique à un halo à cœur pseudo-isotherme, avec une vitesse circulaire $v_\theta^2=v_\infty^2[1-\arctan(x)/x]$, $x=r/R_\theta$, et $v_\infty^2=4\pi G\rho_cR_\theta^2$. La même phase contrôle un mélange de réponses retardée et avancée, maximal à la frontière imaginaire $\theta=\pi/2$, sans signalisation contrôlable vers le passé. Si $\rho_c$ était universelle, la relation de Tully-Fisher baryonique impliquerait $R_\theta\propto M_b^{1/4}$. Je teste le modèle sur 40 galaxies SPARC de qualité 1, en comparant des composantes de phase, NFW et Burkert comportant chacune deux paramètres de halo, selon six variantes d'analyse. Burkert est le meilleur des trois dans 22 galaxies sur 40 dans la variante de référence, la phase dans 13, et NFW dans 5. La phase bat NFW dans 29 galaxies sur 40, mais Burkert dans seulement 18 sur 40. Pour les 34 galaxies dont le rayon de transition est résolu, la dispersion de $\rho_c$ est de 0.536 dex autour d'une médiane de $0.048\,M_\odot\,\mathrm{pc}^{-3}$ : la version à densité universelle est donc rejetée dans sa forme brute. Cependant, $\rho_c$ corrèle avec la brillance de surface effective, avec une pente de $0.34\pm0.12$ dans l'espace log-log. Cela motive une hypothèse de compression révisée, post hoc, $\rho_c\approx0.057\,(\mathrm{SBeff}/100)^{1/3}\,M_\odot\,\mathrm{pc}^{-3}$, qui prédit $R_\theta\propto M_b^{1/4}\mathrm{SBeff}^{-1/6}$ et doit maintenant être testée, de manière préenregistrée, sur les galaxies SPARC restantes.

**Mots-clés :** modèle Janus ; masse négative ; courbes de rotation des galaxies ; SPARC ; halo à cœur ; profil de Burkert ; rétrocausalité ; relations d'échelle

## 1. Motivation et positionnement

Dans le modèle Janus de Jean-Pierre Petit, inspiré par l'idée d'univers jumeaux d'Andrei Sakharov, la matière positive et un secteur jumeau de masse et d'énergie négatives interagissent gravitationnellement par l'intermédiaire de deux métriques couplées [1]. Dans l'approximation newtonienne, les masses de même signe s'attirent et les masses de signes opposés se repoussent. Les galaxies se trouvent dans des lacunes du secteur négatif, dont la contre-pression contribuerait à leur confinement et à l'aplatissement de leurs courbes de rotation externes.

La nouveauté proposée ici n'est pas la masse négative elle-même. Elle consiste à remplacer l'alternative binaire positif-ou-négatif par une phase continue,

$$e^{i\theta}=\cos\theta+i\sin\theta. \tag{1}$$

Le passage du positif au négatif devient une rotation de $\pi$, traversant nécessairement des valeurs imaginaires. L'analogie mathématique n'est pas une preuve physique. Elle ne devient intéressante que si la phase possède une dynamique, produit des profils calculables et conduit à des prédictions réfutables.

Trois notions doivent rester distinctes. Une masse négative réelle a $m<0$ et $m^2>0$ ; dans le secteur Janus, elle est associée à une énergie négative et à sa propre métrique. Une masse imaginaire, $m=i\mu$, a $m^2<0$ et décrit formellement un tachyon en relativité restreinte ; ce document ne revendique pas l'existence de tachyons matériels. L'antimatière n'est pas identifiée au secteur négatif : l'expérience ALPHA-g a observé l'antihydrogène tombant vers le bas, dans le même sens que la matière ordinaire [6].

Dans le modèle effectif ci-dessous, $e^{i\theta}$ ne désigne pas une masse observable complexe. C'est un facteur d'orientation pour le secteur, pour sa source gravitationnelle telle qu'elle est vue depuis notre secteur, et pour sa condition aux limites temporelle.

## 2. Hypothèses

**H1. Champ de phase.** Il existe un champ d'orientation scalaire $\theta(x,t)$, défini modulo $2\pi$, dont les valeurs stables préférées sont $\theta=0$ et $\theta=\pi$.

**H2. Secteurs.** La valeur $\theta=0$ décrit notre secteur. La valeur $\theta=\pi$ décrit le secteur jumeau Janus. Les valeurs intermédiaires décrivent des régions de transition, pas nécessairement de nouvelles particules.

**H3. Lacune gravitationnelle.** Une galaxie correspond à une région où $\theta$ s'élève progressivement de $0$ au centre à $\pi$ dans l'environnement. Par rapport au fond négatif, cette lacune produit une perturbation gravitationnelle positive.

**H4. Mélange temporel.** La phase contrôle également les poids relatifs des réponses retardée et avancée. Le secteur positif est dominé par la réponse retardée, le secteur négatif par la réponse avancée dans nos coordonnées, et la frontière $\theta=\pi/2$ est temporellement symétrique.

**H5. Absence de signalisation.** La composante avancée représente une condition aux limites et des corrélations symétriques dans le temps. Elle ne doit permettre aucun message contrôlable vers le passé. Toute complétion relativiste du modèle devra démontrer cette propriété.

## 3. Formalisme newtonien effectif

### 3.1. La phase comme angle de déplétion

La définition la plus cohérente n'est pas une densité signée proportionnelle à $\cos\theta$, mais une fraction de déplétion du bain négatif :

$$f_-(\theta)=\frac{1-\cos\theta}{2}=\sin^2\left(\frac{\theta}{2}\right). \tag{2}$$

La densité négative présente localement, en valeur absolue, est

$$|\rho_-(r)|=\rho_c f_-(\theta(r)), \tag{3}$$

où $\rho_c$ est la densité du bain loin de la galaxie. La perturbation positive par rapport au fond est donc

$$\delta\rho_\theta=\rho_c\left[1-f_-(\theta)\right]=\rho_c\frac{1+\cos\theta}{2}. \tag{4}$$

Ainsi, $\theta=0$ signifie une lacune vide de masse négative, $\theta=\pi/2$ un bain à moitié présent, et $\theta=\pi$ le bain complet. Dans l'approximation newtonienne, après soustraction du fond cosmologique, le potentiel effectif $\Phi$ obéit à

$$\nabla^2\Phi=4\pi G\left[\rho_b+\delta\rho_\theta\right], \tag{5}$$

où $\rho_b$ est la densité baryonique ordinaire. L'équation (5) est une loi effective locale. Elle ne remplace pas encore les équations bimétriques relativistes du modèle Janus.

### 3.2. Profil radial d'une lacune

Pour une galaxie sphérique idéalisée, j'adopte

$$\theta(r)=2\arctan\left(\frac{r}{R_\theta}\right), \tag{6}$$

où $R_\theta$ est le rayon de transition. Ce profil satisfait $\theta(0)=0$, $\theta(R_\theta)=\pi/2$, et $\theta(r)\to\pi$ lorsque $r\to\infty$. En substituant (6) dans (4), la densité de phase effective devient

$$\delta\rho_\theta(r)=\frac{\rho_c}{1+(r/R_\theta)^2}. \tag{7}$$

La masse de phase effective à l'intérieur du rayon $r$, avec $x=r/R_\theta$, est

$$M_\theta(<r)=4\pi\rho_c R_\theta^3\left[x-\arctan x\right], \tag{8}$$

et la vitesse circulaire correspondante est

$$v_\theta^2(r)=\frac{GM_\theta(<r)}{r}=v_\infty^2\left[1-\frac{\arctan x}{x}\right], \tag{9}$$

avec

$$v_\infty^2=4\pi G\rho_c R_\theta^2. \tag{10}$$

Au rayon imaginaire $r=R_\theta$, $v_\theta/v_\infty=\sqrt{1-\pi/4}\simeq0.463$. La vitesse totale du modèle est $v_{\mathrm{tot}}^2=v_b^2+v_\theta^2$.

L'équation (7) doit être énoncée clairement : elle est mathématiquement identique à un halo à cœur pseudo-isotherme. Les courbes de rotation seules ne distingueront donc jamais l'interprétation en termes de phase de ce halo. Ce qui peut la distinguer, c'est la loi d'échelle de $\rho_c$ et de $R_\theta$, la dépendance à l'environnement et, éventuellement, le couplage aux effets de lentille.

![Modèle jouet](figures/janus_complexe_rotation.png)

**Figure 1.** Modèle jouet avec $R_\theta=8$ kpc et $v_\infty=170$ km/s. À gauche : les baryons seuls, la composante de phase seule, et le total. À droite : profil de phase $\theta(r)$ et densité effective normalisée.

### 3.3. Audit dynamique : un double puits scalaire ne suffit pas

Un lagrangien schématique pour $\theta$ serait

$$\mathcal{L}_\theta=-\frac{f_\theta^2}{2}(\partial\theta)^2-V_0\sin^2\theta+\mathcal{L}_{\mathrm{coupling}}. \tag{11}$$

Le potentiel $V_0\sin^2\theta$ a deux minima, en $0$ et $\pi$, et une barrière maximale en $\pi/2$. Cependant, pour le profil radial adopté,

$$\nabla^2\theta=\frac{\sin\theta(1+\cos\theta)}{r^2}. \tag{12}$$

Avec un champ scalaire ordinaire et un potentiel en double puits $U(\theta)=V_0\sin^2\theta$, l'équation statique serait

$$f_\theta^2\nabla^2\theta-2V_0\sin\theta\cos\theta=0. \tag{13}$$

Pour $\theta>\pi/2$, les deux termes du membre de gauche sont positifs : l'équation ne peut pas être satisfaite. De plus, l'énergie potentielle de la queue, proportionnelle à $\int x^2\sin^2\theta\,dx$ avec $x=r/R_\theta$, croît approximativement comme $4x$ à grande coupure et diverge donc sans troncature. La masse effective enclose croît également comme $M_\theta(<r)\propto r$ à grand rayon, ce qui exige un raccordement cosmologique ou une troncature par les lacunes voisines.

Conclusion de l'audit : $\theta$ doit pour l'instant être traité comme un paramètre d'ordre effectif décrivant la déplétion du secteur négatif, et non comme un champ scalaire fondamental déjà dérivé d'un double puits. Sa dynamique devra provenir soit d'une action plus riche, soit de l'équilibre à deux fluides du modèle Janus. Le profil (6) est un ansatz à dériver, pas encore une solution démontrée.

## 4. Phase et rétrocausalité

Je définis les poids retardé et avancé par

$$w_{\mathrm{ret}}(\theta)=\frac{1+\cos\theta}{2}, \qquad w_{\mathrm{adv}}(\theta)=\frac{1-\cos\theta}{2}. \tag{14}$$

Notons que $w_{\mathrm{adv}}=f_-$ et $w_{\mathrm{ret}}=1-f_-$ : les poids temporels sont la fraction de déplétion elle-même. La fonction de Green effective schématique est

$$G_\theta=w_{\mathrm{ret}}(\theta)G_{\mathrm{ret}}+w_{\mathrm{adv}}(\theta)G_{\mathrm{adv}}. \tag{15}$$

| Phase | Poids retardé | Poids avancé | Interprétation |
| --- | ---: | ---: | --- |
| $\theta=0$ | 1 | 0 | Flèche locale ordinaire |
| $\theta=\pi/2$ | 1/2 | 1/2 | Symétrie temporelle maximale |
| $\theta=\pi$ | 0 | 1 | Flèche inversée dans nos coordonnées |

Le cas $\theta=\pi/2$ rappelle formellement la théorie de l'absorbeur de Wheeler-Feynman, fondée sur une combinaison moitié retardée, moitié avancée [3]. Dans la présente hypothèse, cette symétrie n'est pas universelle : elle est localisée sur les frontières de phase. La lecture proposée de l'équation (1) est alors la suivante : $\cos\theta$ donne le signe du secteur et l'orientation dominante de la flèche locale ; $\sin\theta$ mesure le mélange entre réponses retardée et avancée ; le mélange est maximal lorsque la phase est imaginaire, à $\theta=\pi/2$.

Le secteur $\theta=\pi$ ne doit pas être compris comme un lieu où le temps serait anormal pour ses propres habitants. L'inversion est relative à nos coordonnées et à notre condition aux limites. Une formulation covariante devra spécifier comment les deux flèches locales se raccordent sans violation observable de la causalité. Aucun résultat de ce document ne teste la composante rétrocausale ; le test SPARC ci-dessous ne concerne que le profil gravitationnel et sa loi d'échelle.

## 5. Prédictions et critères de falsification

### P1. Loi d'échelle du rayon de transition

Si $\rho_c$ est universelle, l'équation (10) donne $v_\infty\propto R_\theta$. La relation de Tully-Fisher baryonique donne approximativement $M_b\propto v_{\mathrm{flat}}^4$ [5]. Si $v_\infty$ suit la vitesse plate observée, le modèle prédit

$$R_\theta\propto M_b^{1/4}. \tag{16}$$

Trois hypothèses d'échelle doivent être distinguées avant l'ajustement : rayon universel, pente $0$ dans $\log R_\theta$ en fonction de $\log M_b$ ; densité de phase universelle, pente $1/4$ ; accélération universelle $v_\infty^2/R_\theta$, pente $1/2$.

### P2. Forme de transition universelle

La fonction $v_\theta(r)/v_\infty$ ne dépend que de $x=r/R_\theta$. Les courbes ajustées doivent respecter cette forme sans paramètre de forme supplémentaire par galaxie. Parce que la forme est celle d'un halo pseudo-isotherme, le concurrent pertinent n'est pas seulement le profil NFW à cuspide [8], mais aussi les profils à cœur tels que Burkert [7].

### P3. Dynamique et lentille gravitationnelle

Le modèle devra spécifier, avant l'ajustement, comment les photons se couplent au gradient de $\theta$. Il prédira alors une relation précise entre la masse dynamique déduite des étoiles et du gaz et la masse déduite de la lentille gravitationnelle. Si cette relation est identique à celle d'un halo ordinaire dans chaque observable, la phase ne sera qu'une redescription du halo.

### P4. Effet d'environnement

Si la frontière de phase est imposée par l'environnement négatif, les paramètres $R_\theta$ et $\rho_c$ peuvent dépendre de l'isolement de la galaxie, de sa position dans un amas ou de sa proximité avec un vide cosmique. Cette dépendance devra être prédite quantitativement avant d'être recherchée dans les données.

### Critères d'abandon

La présente version doit être abandonnée ou profondément révisée si les ajustements SPARC sont systématiquement moins bons que ceux d'un halo standard à nombre égal de paramètres ; si la loi d'échelle (16) est exclue par les données ; si $\rho_c$ doit varier de plusieurs ordres de grandeur sans mécanisme explicatif ; si aucune complétion relativiste stable n'évite le mouvement auto-accéléré et la signalisation vers le passé ; ou si la lentille gravitationnelle contredit le couplage aux photons finalement retenu. Les problèmes de mouvement auto-accéléré liés à la masse négative sont classiques et doivent être affrontés explicitement [2,4].

## 6. Test SPARC : méthodes

### 6.1. Données et échantillon

J'utilise la base de données SPARC de modèles de masse de galaxies disques avec photométrie Spitzer et courbes de rotation précises [5]. La table publique des modèles de masse donne, pour chaque rayon, la vitesse observée et son incertitude ainsi que les contributions de vitesse du gaz, du disque et du bulbe tabulées pour un rapport masse-lumière égal à l'unité. La table de l'échantillon donne la distance, l'inclinaison, la luminosité à 3.6 microns, le rayon effectif et la brillance de surface, la longueur d'échelle du disque et la brillance de surface centrale, la masse HI, la vitesse plate et un indicateur de qualité, 1 désignant une qualité élevée.

Le test s'est déroulé en trois étapes : un pilote de 12 galaxies couvrant une large gamme de masses ; un test de robustesse sur les mêmes galaxies avec tous les points ; et une extension à 40 galaxies de qualité 1. L'échantillon d'extension se compose des 10 galaxies pilotes de qualité 1 plus 30 ajouts de qualité 1 avec une inclinaison d'au moins 40 degrés, répartis par strates de vitesse plate de 46 à 314 km/s, pour 941 points de courbe de rotation au total. Deux galaxies pilotes de qualité 2, DDO154 et UGCA444, sont exclues de l'échantillon d'extension. La masse baryonique est estimée comme $M_b=0.5L_{[3.6]}+1.33M_{\mathrm{HI}}$, en unités de $10^9\,M_\odot$.

Les fichiers CSV extraits par galaxie sont inclus dans le dépôt d'accompagnement. Ils ont été transcrits à partir des tables SPARC publiques pour cette analyse et devraient être vérifiés par rapport aux tables originales avant toute soumission à une revue.

### 6.2. Modèles

Pour chaque galaxie, le modèle ajusté est

$$v_{\mathrm{mod}}^2(r)=V_{\mathrm{gas}}|V_{\mathrm{gas}}|+\Upsilon_{\mathrm{disk}}V_{\mathrm{disk}}^2+\Upsilon_{\mathrm{bul}}V_{\mathrm{bul}}^2+v_{\mathrm{halo}}^2(r), \tag{17}$$

avec $\Upsilon_{\mathrm{bul}}=1.4\,\Upsilon_{\mathrm{disk}}$. Trois composantes de halo à deux paramètres sont comparées. Phase : équation (9), paramètres $R_\theta$ et $v_\infty$. NFW : paramètres $V_{200}$ et concentration $c$, avec $R_{200}=V_{200}/0.73$. Burkert : densité $\rho_0/[(1+r/r_0)(1+(r/r_0)^2)]$, paramètres $r_0$ et une échelle de vitesse $v_B$ définie par $v_B^2=2\pi G\rho_0r_0^2$, donnant $v^2=v_B^2[\ln(1+x)+\tfrac12\ln(1+x^2)-\arctan x]/x$ avec $x=r/r_0$.

Les bornes des paramètres sont $R_\theta\in[0.03,80]$ kpc, $v_\infty\in[5,600]$ km/s, $V_{200}\in[10,600]$ km/s, $c\in[1,60]$, $r_0\in[0.05,100]$ kpc et $v_B\in[5,900]$ km/s. Les ajustements utilisent des moindres carrés bornés à démarrages multiples en paramètres logarithmiques.

### 6.3. Variantes

Six variantes testent la robustesse. Référence : $\Upsilon_{\mathrm{disk}}$ libre avec un prior log-normal centré sur 0.5 avec une largeur de 0.15 dex, tous les points, incertitudes tabulées. $\Upsilon$ fixe : $\Upsilon_{\mathrm{disk}}=0.5$. $\Upsilon$ libre : pas de prior, borné à $[0.05,1.5]$. Sans le kiloparsec interne : points avec $r<1$ kpc exclus. Sans les trois premiers points : les trois points les plus internes exclus. Plancher de cinq pour cent : incertitudes remplacées par $\sqrt{e_V^2+(0.05V_{\mathrm{obs}})^2}$, tenant compte de systématiques telles que l'inclinaison, qui ne sont pas incluses dans les erreurs tabulées.

Les quantités décisives, spécifiées dans la note de travail avant l'ajustement, sont la qualité d'ajustement à nombre égal de paramètres, la pente de $\log R_\theta$ en fonction de $\log M_b$, et la dispersion de $\rho_c$ dérivée de l'équation (10). Le protocole a été spécifié dans une note de travail avant les ajustements, mais n'a pas été préenregistré de manière externe avec un horodatage ; le présent dépôt vise à fixer l'état de l'hypothèse avant le test sur échantillon réservé proposé ci-dessous.

## 7. Résultats

### 7.1. Pilote et robustesse

Sur le pilote de 12 galaxies, les ajustements de phase étaient compétitifs avec NFW à nombre égal de paramètres, avec une pente de $\log R_\theta$ en fonction de $\log M_b$ de $0.18\pm0.07$ après correction d'une erreur de mise à l'échelle des erreurs jackknife dans les rapports internes, et une dispersion de $\rho_c$ d'environ 0.55 dex. Le test de robustesse, utilisant les 364 points des galaxies pilotes et ajoutant le concurrent Burkert, a montré que l'avantage sur NFW était largement un effet de cœur : Burkert était le meilleur dans 7 galaxies sur 12, la phase dans 3, et NFW dans 2, tandis que la phase battait NFW dans 9 cas sur 12 et Burkert dans 5 cas sur 12. Cela a motivé l'extension.

### 7.2. Extension à 40 galaxies : qualité d'ajustement

| Variante | Meilleur des trois (phase/NFW/Burkert) | La phase bat NFW | La phase bat Burkert | $\chi^2$ phase | $\chi^2$ Burkert | $\chi^2$ NFW |
| --- | --- | --- | --- | --- | --- | --- |
| Référence | 13/5/22 | 29/40 | 18/40 | 2421 | 2337 | 3121 |
| $\Upsilon$ fixe | 16/3/21 | 34/40 | 19/40 | 4499 | 5508 | 6479 |
| $\Upsilon$ libre | 13/6/21 | 29/40 | 17/40 | 2405 | 2272 | 3053 |
| Sans $r<1$ kpc | 13/8/19 | 27/40 | 20/40 | 2017 | 1986 | 2365 |
| Sans les trois premiers points | 14/8/18 | 25/40 | 21/40 | 1788 | 1711 | 1738 |
| Plancher de 5 % | 14/3/23 | 31/40 | 16/40 | 455 | 381 | 1026 |

Les totaux de chi-carré ne sont comparables qu'au sein d'une variante, puisque les coupures et les incertitudes changent entre variantes. Dans la variante de référence, le chi-carré réduit médian est de 0.82 pour la phase, 0.77 pour Burkert et 1.65 pour NFW. Le $\Delta\chi^2$ médian de la phase moins Burkert est de $+0.4$ : quasi-égalité pour la galaxie typique, Burkert étant en tête au total de 84.

Contre NFW, la phase gagne dans 29 galaxies sur 40 dans la variante de référence. La réserve importante est qu'après suppression des trois points les plus internes, la phase gagne encore dans 25 galaxies sur 40 avec un $\Delta\chi^2$ médian de $-0.4$, mais le total s'inverse à $+50$ en faveur de NFW. L'avantage total sur NFW est donc concentré dans les régions internes, exactement là où un cœur bat une cuspide. Battre NFW n'est pas une preuve spécifique à l'interprétation en termes de phase.

![Différences de chi-carré](figures/expansion_sparc_dchi2.png)

**Figure 2.** $\Delta\chi^2$ par galaxie dans la variante de référence, tronqué à $\pm80$. Les valeurs négatives favorisent la phase. Rouge : phase moins NFW. Vert : phase moins Burkert.

### 7.3. Densité de transition : version universelle rejetée

Six galaxies donnent un $R_\theta$ inférieur au premier rayon mesuré. Pour deux d'entre elles, NGC5371 et NGC5907, $R_\theta$ s'effondre vers zéro et $\rho_c$ devient formellement énorme, 553 et 33 $M_\odot\,\mathrm{pc}^{-3}$, sans signification physique : le cœur n'est pas résolu et seule une borne existe. L'exclusion des six cas non résolus laisse 34 galaxies.

Pour ces 34 galaxies résolues, la dispersion de $\rho_c$ est de **0.536 dex**, avec une médiane de $0.048\,M_\odot\,\mathrm{pc}^{-3}$. C'est la valeur du pilote, inchangée par l'échantillon plus grand. La soustraction en quadrature des incertitudes de profil laisse une dispersion intrinsèque d'environ 0.40 dex. Ni le traitement de $\Upsilon$, ni la stabilité de $R_\theta$ entre variantes, ni la qualité d'ajustement ne la resserrent sensiblement : 0.49 dex à $\Upsilon$ fixe, 0.52 dex pour les bons ajustements, 0.49 dex pour les galaxies de faible brillance de surface. Selon le critère fixé à l'avance, la version à densité universelle est rejetée dans sa forme brute. À titre de comparaison, la densité centrale de Burkert $\rho_0$ a une dispersion de 0.57 dex sur le même échantillon ; la non-universalité de la densité centrale est générique aux profils à cœur ici, mais Burkert ne prédit pas l'universalité, alors que le modèle de phase dans sa forme brute la prédit.

### 7.4. Relations d'échelle

Sur les 34 galaxies résolues, la pente de $\log R_\theta$ en fonction de $\log M_b$ est de $0.12\pm0.06$ dans la variante de référence. Une pente de $1/2$ est fermement exclue ; $1/4$ se situe à 2.3 sigma au-dessus de l'estimation et $0$ à 2.2 sigma en dessous. La pente dépend du traitement de $\Upsilon$ : à $\Upsilon$ fixe, elle vaut $0.25\pm0.06$, exactement la prédiction de la densité universelle. La loi d'échelle est donc fragile.

Le résultat frappant est la régression multiple

$$\log R_\theta = 0.25\log M_b - 0.18\log\mathrm{SBeff} + \mathrm{constant}, \tag{18}$$

avec des erreurs de coefficients de 0.09 et 0.10. À brillance de surface fixe, l'exposant $1/4$ est retrouvé. De manière cohérente, $\rho_c$ corrèle avec la brillance de surface effective : pente $0.34\pm0.12$ dans $\log\rho_c$ en fonction de $\log\mathrm{SBeff}$, Pearson $r=0.46$, $p=0.007$, sur les galaxies résolues. La corrélation survit à l'ajout de $V_{\mathrm{flat}}$ à la régression, alors que $V_{\mathrm{flat}}$ n'y survit pas. Il existe aussi une anticorrélation avec la fraction de gaz. La dispersion résiduelle autour de la relation de brillance de surface est de 0.48 dex, encore importante : la brillance de surface explique une partie de la variation, pas l'essentiel.

Deux invariants secondaires méritent d'être consignés. Le rapport $v_\infty/V_{\mathrm{flat}}$ a une médiane de 1.015 avec une dispersion de 0.06 dex. L'accélération $v_\infty^2/R_\theta$ a une médiane de $2.2\times10^{-10}$ m/s² avec une dispersion de 0.36 dex, moins dispersée que $\rho_c$ mais corrélée avec la brillance de surface.

![Relations d'échelle](figures/expansion_sparc_echelle.png)

**Figure 3.** À gauche : rayon de transition en fonction de la masse baryonique pour les 34 galaxies résolues, avec les droites de référence de pentes 0, 1/4 et 1/2. À droite : densité de transition en fonction de la brillance de surface effective, avec une pente ajustée de 0.34.

## 8. Discussion

### 8.1. Ce que le test établit

Trois conclusions sont solides dans le cadre du protocole énoncé. Premièrement, une composante à cœur est fortement préférée à NFW dans la plupart de ces galaxies, et le profil de phase partage cette préférence parce que c'est un profil à cœur. Deuxièmement, Burkert est au moins aussi bon que la phase dans l'ensemble et meilleur pour la galaxie typique ; la forme de phase n'a aucun avantage démontré sur un halo à cœur standard. Troisièmement, la prédiction brute de densité universelle échoue : $\rho_c$ varie intrinsèquement d'environ un demi-dex, dans le pilote comme dans l'extension.

### 8.2. Hypothèse révisée : compression par la densité de surface baryonique

La dépendance à la brillance de surface motive une hypothèse révisée : la lacune de phase est comprimée par la densité de surface baryonique, de sorte qu'une galaxie compacte et brillante creuse une lacune plus dense et plus petite. Quantitativement,

$$\rho_c \approx 0.057\left(\frac{\mathrm{SBeff}}{100\,L_\odot\,\mathrm{pc}^{-2}}\right)^{1/3} M_\odot\,\mathrm{pc}^{-3}. \tag{19}$$

Combinée avec $v_\infty\propto M_b^{1/4}$ et l'équation (10), elle prédit

$$R_\theta\propto M_b^{1/4}\,\mathrm{SBeff}^{-1/6}, \tag{20}$$

en accord avec la régression multiple (18). L'exposant $1/3$ est post hoc. Il doit être préenregistré et testé sur les galaxies SPARC de qualité 1 restantes, non utilisées ici. Si la pente de $\rho_c$ en fonction de SBeff y est compatible avec $1/3$ et si la dispersion résiduelle reste inférieure à environ 0.5 dex, la version révisée survit. Sinon, $\rho_c$ varie sans loi simple et la phase devient un halo pseudo-isotherme renommé.

Une dérivation physique de l'exposant fait défaut. Les voies candidates incluent l'équilibre de pression entre le bain négatif et le disque baryonique, un équilibre de déplétion dans lequel la densité du bain répond au potentiel baryonique local, et une dépendance à l'environnement se faisant passer pour une dépendance à la brillance de surface. Celles-ci sont distinguables en principe : l'équilibre de pression prédit une relation avec la densité dans le plan médian du disque plutôt qu'avec la seule brillance de surface en luminosité, tandis qu'une origine environnementale prédit des résidus corrélés avec l'isolement à brillance de surface fixe.

### 8.3. Limites

L'échantillon est stratifié par vitesse plate, non aléatoire, et inclut les galaxies pilotes. Les points des courbes de rotation ont été transcrits à partir de tables publiques et doivent être vérifiés. Les ajustements supposent une symétrie sphérique pour la composante de phase, un rapport masse-lumière bulbe-disque fixe, et aucun ajustement de la distance ou de l'inclinaison. Plusieurs galaxies sont mal ajustées par tous les modèles, notamment ESO563-G021, NGC2403, IC4202, NGC5055 et NGC5033, et les totaux y sont sensibles. La composante rétrocausale n'est pas testée. La complétion relativiste, le couplage aux photons, la stabilité vis-à-vis du mouvement auto-accéléré et la dérivation du profil restent ouverts. La loi d'échelle révisée est post hoc et sa dispersion résiduelle est importante.

## 9. Conclusion

Étendre l'alternative Janus en une phase continue donne une image effective cohérente : une galaxie comme lacune de déplétion dans un bain négatif, une frontière imaginaire à $\theta=\pi/2$ où les poids retardé et avancé sont égaux, et une composante de courbe de rotation calculable. Le test SPARC montre que cette composante se comporte comme un bon halo à cœur, pas mieux que Burkert, et que sa densité caractéristique n'est pas universelle. La piste empirique survivante est une loi d'échelle de compression, $\rho_c\propto\mathrm{SBeff}^{1/3}$, qui restaure la loi du rayon de transition en $M_b^{1/4}$ à brillance de surface fixe. La valeur de l'hypothèse dépend maintenant de trois tâches : dériver le profil de phase au lieu de le postuler, construire une complétion relativiste causale, et valider la loi d'échelle révisée sur un échantillon indépendant et préenregistré.

## Disponibilité des données et du code

Le dépôt d'accompagnement contient les fichiers CSV extraits des courbes de rotation SPARC utilisés ici, les tables de résultats du pilote, de la robustesse et de l'extension, les figures, la note de travail antérieure version 0.2, et le code Python pour l'analyse d'extension et la simulation jouet. Les données SPARC restent la propriété de leurs auteurs originaux et devraient être citées comme dans la référence [5].

## Remerciements et divulgation

L'implémentation computationnelle, l'aide à l'extraction des données et la préparation du manuscrit ont été assistées par un système d'IA en dialogue avec l'auteur. L'hypothèse, la décision de la tester contre Burkert ainsi que contre NFW, et la responsabilité scientifique des affirmations restent celles de l'auteur. Les erreurs sont celles de l'auteur.

## Références

[1] J.-P. Petit, Cosmological bimetric model with interacting positive and negative masses and two different speeds of light, in agreement with the observed acceleration of the Universe, *Modern Physics Letters A* 29, 1450182 (2014).

[2] H. Bondi, Negative mass in general relativity, *Reviews of Modern Physics* 29, 423-428 (1957).

[3] J. A. Wheeler et R. P. Feynman, Interaction with the absorber as the mechanism of radiation, *Reviews of Modern Physics* 17, 157-181 (1945).

[4] J. S. Farnes, A unifying theory of dark energy and dark matter: Negative masses and matter creation within a modified $\Lambda$CDM framework, *Astronomy and Astrophysics* 620, A92 (2018).

[5] F. Lelli, S. S. McGaugh et J. M. Schombert, SPARC: Mass models for 175 disk galaxies with Spitzer photometry and accurate rotation curves, *Astronomical Journal* 152, 157 (2016) ; F. Lelli et al., One law to rule them all: The radial acceleration relation of galaxies, *Astrophysical Journal* 836, 152 (2017).

[6] ALPHA Collaboration, Observation of the effect of gravity on the motion of antimatter, *Nature* 621, 716-722 (2023).

[7] A. Burkert, The structure of dark matter halos in dwarf galaxies, *Astrophysical Journal Letters* 447, L25-L28 (1995).

[8] J. F. Navarro, C. S. Frenk et S. D. M. White, The structure of cold dark matter halos, *Astrophysical Journal* 462, 563-575 (1996).
