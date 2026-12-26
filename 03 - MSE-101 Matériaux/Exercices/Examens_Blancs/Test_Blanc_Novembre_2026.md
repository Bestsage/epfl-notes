---
title: "Test blanc — 5 novembre 2026"
course: "MSE-101"
type: "examen-blanc"
tags: [epfl/ba1, epfl/mse-101, type/examen]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · PDF : [[Testblanc_automne2026_énoncé.pdf|énoncé]], [[Testblanc_automne2026_corrigé.pdf|corrigé officiel]] · [[Formulaire_Examen_annote|Formulaire]]

50 points, 7 questions, formulaire et calculatrice non programmable seulement. Fais-le sans ouvrir les corrigés.

## Question 1 : vrai ou faux (12 pts, +1 / −1, total ≥ 0)
- [ ] a. Le rayon atomique et l'affinité électronique varient en sens inverse.
- [ ] b. Avec un potentiel de Lennard-Jones, l'énergie de surface dépend de la valeur de $V$ à $r_0$.
- [ ] c. Dans une liaison ionique, un atome cède des électrons qui sont principalement localisés sur un autre atome.
- [ ] d. Dans le graphène et le graphite, les C sont hybridés $sp^2$.
- [ ] e. D'après de Broglie, une bille de 10 g à 1 cm/min a une très grande longueur d'onde.
- [ ] f. Des précipités dans un métal augmentent son module d'élasticité.
- [ ] g. La densité d'énergie de déformation est l'aire sous $\sigma(\varepsilon)$, en élastique comme en élasto-plastique.
- [ ] h. La courbe de Wöhler s'applique à une contrainte moyenne non nulle.
- [ ] i. Une fissure de longueur $l$ **parallèle** au chargement fait rompre si $\sigma_0\sqrt{\pi l}>K_{1C}$.
- [ ] j. On caractérise un cristal avec des rayons X car la distance entre plans est de l'ordre de $10^{-6}$ m.
- [ ] k. Le coefficient d'écrouissage est la pente de $\sigma(\varepsilon)$ dans le domaine plastique.
- [ ] l. En fatigue oligocyclique ($\sigma_{moy}=0$), l'amplitude est entre $\sigma_Y$ et $\sigma_m$.

> [!success]- Corrigé
> **Vrai :** a, b ($\gamma=\varepsilon_0/2r_0^2$), c, d, g, k, l. **Faux :** e (longueur d'onde minuscule), f (ils augmentent $\sigma_Y$, pas $E$), h ($\sigma_{moy}=0$), i (la fissure doit être perpendiculaire), j ($10^{-10}$ m).

## Question 2 : carbure de silicium (11 pts)
Structure type diamant : Si aux sommets et faces, C à l'intérieur.

![[tb_mse_sic.png|300]]

- a) Formule, atomes par maille. b) Hybridation. c) Entourer le motif.
- d) $M_{Si}=28$, $M_C=12$ g/mol, $a=4{,}3$ Å : masse volumique ?
- e) Band gap de 2,36 eV : que dire de la conductivité ?
- f) Configurations électroniques de Si et C.
- g) Fissure de 300 µm perpendiculaire à l'axe, $K_{1C}=4{,}5$ MPa·m^½ : contrainte à rupture ?
- h) Alumine frottée sur SiC : 10 m, 100 kPa, section 1 cm², 800 mg perdus, $\rho=4000$ kg/m³ : coefficient d'Archard ?

> [!success]- Corrigé
> **a)** SiC : 4 Si ($8\cdot\frac18+6\cdot\frac12$) et 4 C. **b)** $sp^3$. **c)** Un Si et un C voisins.
> **d)** $\rho=\dfrac{4\cdot40\cdot10^{-3}/6\cdot10^{23}}{(4{,}3\cdot10^{-10})^3}\approx3350$ kg/m³
> **e)** Semi-conducteur : le gap est assez petit pour que des électrons passent en bande de conduction.
> **f)** Si : $1s^22s^22p^63s^23p^2$ ; C : $1s^22s^22p^2$
> **g)** $\sigma=K_{1C}/\sqrt{\pi l}\approx150$ MPa
> **h)** $\Delta V=2\cdot10^{-7}$ m³ ; $\Omega=\Delta V/(SL)=2\cdot10^{-4}$ ; $k_a=\Omega/p=2\cdot10^{-9}$ Pa⁻¹

## Question 3 : cristallographie (5 pts)
![[tb_mse_plan.png|300]]

- a) Indices de Miller du plan grisé ? b) Dessiner la direction $[112]$. c) Distance interplanaire ?
- d) Diffraction à $\theta=60°$ avec $\lambda=2{,}8$ Å $\approx2\sqrt2$ Å : paramètre $a$ ?

> [!success]- Corrigé
> **a)** $(1\bar12)$. **b)** Passe par $(\frac12,\frac12,1)$. **c)** $d=a/\sqrt{h^2+k^2+l^2}=a/\sqrt6$. **d)** $2d\sin\theta=\lambda\Rightarrow a\approx4$ Å.

## Question 4 : alliages d'aluminium (7 pts)
![[tb_mse_alliages.png|450]]

- a) Lequel a la plus grande limite élastique ? la plus grande ductilité ? le plus fort écrouissage ? $E$ change-t-il ? Pourquoi diffèrent-ils ?
- b) Réattribuer les duretés Vickers 95, 20, 87, 127. Laquelle surprend ?
- c) $K_{1C}$ : 27,5 (7020) et 17 MPa·m^½ (6082). $\sigma=100$ MPa, fissures $l=500$ µm : rupture ?

> [!success]- Corrigé
> **a)** 7020 ; 1050 ; 5083 ; $E$ ne change pas ; éléments d'alliage et microstructures bloquent plus ou moins les dislocations.
> **b)** 7020 : 127 ; 6082 : 95 ; 5083 : 87 ; 1050 : 20. Le 5083 est élevé à cause de son fort écrouissage.
> **c)** $K_1=\sigma\sqrt{\pi l}=3{,}96$ MPa·m^½ $<K_{1C}$ : non pour les deux.

## Question 5 : compression d'un cube (7 pts)
Cube de 20 cm, contact sans frottement, compression identique à la traction. Le graphique de l'énoncé montre déjà des constructions.

![[tb_mse_compression.png|420]]

- a) $E$, $\sigma_{el}$, écrouissage $n$ ?
- Hauteur : b) après 200 MPa puis relâché ; c) sous 425 MPa ; d) après relâchement de 425 MPa.
- e) Densité d'énergie pour 2 % de compression ; f) énergie totale.

> [!success]- Corrigé
> **a)** $E=25$ GPa ; $\sigma_{el}=250$ MPa (260 accepté) ; $n=5000$ MPa.
> **b)** 20 cm (élastique). **c)** $\varepsilon\approx4{,}5\%$ : 19,1 cm. **d)** $\varepsilon_{res}\approx3\%$ : 19,4 cm.
> **e)** Triangle + trapèze : $w=4\cdot10^6$ J/m³. **f)** $W=wV=4\cdot10^6\cdot8\cdot10^{-3}=3{,}2\cdot10^4$ J.

## Question 6 : barreau comprimé sur deux faces (6 pts)
![[tb_mse_barreau.png|500]]

Section $a\times a$, longueur $L$ selon $z$, contrainte $-\sigma$ selon $x$ puis selon $y$. Donner les dimensions après chaque étape (1er ordre).

> [!success]- Corrigé
> Après $x$ : $a'_x=a(1-\sigma/E)$, $a'_y=a(1+\nu\sigma/E)$, $L'=L(1+\nu\sigma/E)$.
> Après $y$ : $a''_x=a''_y=a\left(1+(\nu-1)\dfrac\sigma E\right)$, $L''=L\left(1+2\nu\dfrac\sigma E\right)$.

## Question 7 : spectre de l'hydrogène (2 pts)
- a) Électron en $n=4$ : combien de raies différentes au retour ? b) $\lambda$ de la transition directe $4\to1$ ?

> [!success]- Corrigé
> **a)** 6. **b)** $1/\lambda=R_H(1-1/16)$, $\lambda=97{,}2$ nm.
