---
title: "Séries d'assimilation de la théorie"
course: "PHYS-101"
type: "exercices"
tags: [epfl/ba1, epfl/phys-101, type/exercices]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]]

Énoncés résumés ; les figures sont dans les PDF. Essaie avant d'ouvrir le corrigé. Il n'y a pas de série 3 dans l'export Moodle.

## 1. Vecteurs — [[SerieAssimilation_1.pdf|énoncé]] · [[SerieAssimilation_1_corrige.pdf|corrigé]]
1. Construire $C$ tel que $\vec{AB}-\vec v=\vec{AC}$ (géométriquement puis en coordonnées), avec $\vec{AB}=(3,2)$, $\vec v=(3,-2)$.
2. $\vec a=(7,3)$, $\vec b=(2,2)$ : normes, angle, projections.
3. Calculer $\begin{vmatrix}2&3\\7&5\end{vmatrix}$, puis l'aire du parallélogramme sur $(3,-2)$ et $(1,3)$.

> [!success]- Résultats
> 1. $\vec{AC}=(0,4)$
> 2. $\|a\|=\sqrt{58}$, $\|b\|=2\sqrt2$, $\alpha=\arccos(5/\sqrt{29})\approx21{,}8°$ ; projection de $a$ sur $b$ ≈ 7,07 ; de $b$ sur $a$ ≈ 2,63
> 3. Déterminant $-11$ ; aire 11

## 2. Balistique — [[SerieAssimilation_2.pdf|énoncé]] · [[SerieAssimilation_2_corrige.pdf|corrigé]]
**Sans frottement** ($g=10$) : balle 1 lancée horizontalement à 1 m/s depuis 1 m.
1. Temps pour atteindre 0,5 m ?
2. Balle 2 lancée de 0,5 m à 30° : quelle vitesse pour revenir à 0,5 m après ce même temps ?
3. Comment placer les lanceurs pour que les balles s'entrechoquent ?

**Avec frottement** : $\ddot x=-\beta\dot x$.
1. $\beta$ ? 2. $x=C_1+C_2e^{-\beta t}$ est-elle solution ? 3. $C_1,C_2$ ? 4. $\beta=1$, $x(0)=0$ : quelle $\dot x(0)$ pour avoir $x(1)=1$ m ?

> [!success]- Résultats
> Sans frottement : $T=\sqrt{0{,}1}\approx0{,}316$ s ; $v\approx3{,}16$ m/s ; deux solutions : $x_2(0)\approx-0{,}55$ m (même sens) ou $1{,}18$ m (sens contraire).
> Avec : $\beta=b/m$ ; oui ; $C_2=-\frac mb\dot x(0)$, $C_1=x(0)+\frac mb\dot x(0)$ ; $\dot x(0)=\frac{e}{e-1}\approx1{,}58$ m/s.

## 4. Énergie — [[SerieAssimilation_4.pdf|énoncé]] · [[SerieAssimilation_4_corrige.pdf|corrigé]]
Point dans le plan, potentiel $V=x^2+3xy+y^2+4$, plus un ressort vers l'origine ($k=2$, $l_0=\sqrt2$), sans gravité.
1. Montrer que $(-2,2)$ et $(2,-2)$ sont des équilibres.
2. et 3. Travail de la force de $V$ nul sur un carré de côté 1 et sur un cercle de rayon $R$.
4. Potentiel total. 5. Travail de la résultante sur ces chemins.

> [!success]- Résultats
> $\vec F=-(2x+3y)\hat x-(3x+2y)\hat y$. $V_{tot}=V+\frac12k(\sqrt{x^2+y^2}-l_0)^2$. Tous les travaux sur chemins fermés sont nuls (forces conservatives). Deux autres équilibres en $\pm(2/7,2/7)$.

## 5. Oscillateur forcé — [[SerieAssimilation_5.pdf|énoncé]] · [[SerieAssimilation_5_corrige.pdf|corrigé]]
$m=1$, $k=1$, $b=0{,}2$, $\omega=0{,}5$ : écrire la matrice, l'inverser, donner $x_p$ et vérifier.

> [!success]- Résultats
> $M=\begin{pmatrix}0{,}75&-0{,}1\\0{,}1&0{,}75\end{pmatrix}$, $\det=0{,}5725$, $x_p=A\,(1{,}31\sin0{,}5t-0{,}175\cos0{,}5t)$

## 6. Vitesse en cylindriques sans Poisson — [[SerieAssimilation_6.pdf|énoncé]] · [[SerieAssimilation_6_corrige.pdf|corrigé]]
Démontrer $\vec v=\dot r\,\vec e_r+r\dot\theta\,\vec e_\theta$ (1) avec la matrice de rotation, (2) à partir de $r=\sqrt{x^2+y^2}$, $\theta=\arctan(y/x)$.

> [!success]- Idée
> (1) $e_\theta=-\sin\theta\,\hat x+\cos\theta\,\hat y$ ; dériver $r\cos\theta\,\hat x+r\sin\theta\,\hat y$ puis revenir à $(e_r,e_\theta)$.
> (2) $\dot r=\frac{x\dot x+y\dot y}{r}$, $\dot\theta=\frac{x\dot y-y\dot x}{r^2}$ (l'arctan seule suppose $x>0$).

## 7. Cylindre sur plan incliné — [[SerieAssimilation_7.pdf|énoncé]] · [[SerieAssimilation_7_corrige.pdf|corrigé]]
Cylindre homogène ($m$, $R$) qui roule sans glisser : équation en $\theta$ avec $\dot{\vec L}_G=\vec M_G$.

> [!success]- Résultat
> $\vec v_A=0\Rightarrow\dot x=-R\dot\theta$. Avec le théorème du centre de masse : $\ddot\theta=\dfrac{2g\sin\alpha}{3R}$.

## 8. Angles d'Euler — [[SerieAssimilation_8.pdf|énoncé]] · [[SerieAssimilation_8_corrige.pdf|corrigé]]
1. $\vec\omega=30\,\hat x_2'''$, avec $\psi=\pi/4$, $\theta=\pi/6$, $\phi=\pi$ : composantes dans les repères $''$, $'$ et fixe, puis $\dot\psi,\dot\theta,\dot\phi$.
2. Glissière hémisphérique penchée d'un angle $\alpha$ : matrice 1-3-1 vers le repère sphérique, puis projection de $m\vec g$.

> [!success]- Résultats
> $''$ : $(0,-30,0)$ ; $'$ : $(0,-15\sqrt3,-15)$ ; fixe : $\left(\frac{15\sqrt6}{2},-\frac{15\sqrt6}{2},-15\right)$. $\dot\theta=0$, $\dot\psi=-60$, $\dot\phi=30\sqrt3$.
> Gravité : $mg_\phi=-mg\sin\phi\sin\alpha$, $mg_{-\theta}=-mg(\cos\theta\cos\phi\sin\alpha+\sin\theta\cos\alpha)$, $mg_r=mg(\sin\theta\cos\phi\sin\alpha-\cos\theta\cos\alpha)$.

## 13. Forces généralisées — [[SerieAssimilation_13.pdf|énoncé]] · [[SerieAssimilation_13_corrige.pdf|corrigé]]
(Le PDF l'intitule « Assimilation de la Théorie 8 ».)
1. Cylindre sur pente avec ressort et amortisseur ($F=-b\dot x$) : force généralisée et équation.
2. Cylindre qui roule **en glissant**, ressort, frottement sec $\mu_c$ : équations par Lagrange.

> [!success]- Résultats
> 1. $Q_x=-b\dot x$ ; $M\ddot x+b\dot x+k(x-l_0)-Mg\sin\alpha=0$
> 2. Avec $s=\text{sign}(\dot x+R\dot\theta)$ : $Q_x=-\mu_cmg\cos\alpha\,s$, $Q_\theta=R\,Q_x$
> $$m\ddot x+k(x-l_0)-mg\sin\alpha=-\mu_cmg\cos\alpha\,s\qquad\tfrac12mR^2\ddot\theta=-R\mu_cmg\cos\alpha\,s$$
> (Le corrigé écrit $\hat y$ pour la direction de $\vec v_P$ ; c'est $\hat x$.)
