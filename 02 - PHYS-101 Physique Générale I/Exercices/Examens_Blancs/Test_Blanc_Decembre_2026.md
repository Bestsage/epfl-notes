---
title: "Test blanc — 7 décembre 2026"
course: "PHYS-101"
type: "examen-blanc"
tags: [epfl/ba1, epfl/phys-101, type/examen]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · PDF : [[MullhauptExamenBlanc_Dec_2026.pdf|énoncé]], [[MullhauptExamenBlanc_Dec_2026corrige.pdf|corrigé officiel]]

## Équilibre d'un cylindre « demi-lune » (20 points)
Cylindre de rayon $R$ dont on a enlevé un cylindre de rayon $R/2$, masse totale $m$, posé sur un plan incliné d'angle $\alpha$.

![[examen_dec_demi_lune.png|450]]

1. Position du centre de masse.
2. Angle de l'objet à l'équilibre statique (frottement sec statique $\mu_s$, pas de frottement de pivotement).
3. Relation entre $\mu_s$ et $\alpha$ pour qu'il n'y ait plus de solution.

Indications : $\vec M_O=0$, $\sum\vec F=0$, $\|\vec F_{fr}\|\le\mu_s\|\vec N\|$.

> [!success]- Corrigé
> **1.** Masse négative pour le trou. Le trou a le quart de l'aire et son centre est à $R/2$ de l'axe, donc $G$ est à $\dfrac{(1/4)(R/2)}{3/4}=\dfrac R6$ de l'axe $O'$, à l'opposé du trou.
>
> **2.** $\hat x$ le long de la pente (montante), $\hat y$ normal. Forces : $\vec F_g=-mg(\sin\alpha\,\hat x+\cos\alpha\,\hat y)$, $T_x=mg\sin\alpha$, $T_y=mg\cos\alpha$. Avec $\vec{O'G}=\frac R6(\cos\theta\,\hat x+\sin\theta\,\hat y)$, la somme des moments nulle donne
> $$\cos(\theta+\alpha)=6\sin\alpha\qquad\boxed{\theta=\arccos(6\sin\alpha)-\alpha}$$
>
> **3.** $|T_x|\le\mu_s|T_y|\Rightarrow\tan\alpha\le\mu_s$. Plus de solution si $\tan\alpha>\mu_s$.

> [!warning] À vérifier (mes remarques, pas dans le corrigé officiel)
> - L'équation (2) du corrigé écrit $OG=\frac56R$ ; la suite utilise bien $\frac R6$.
> - Il faut aussi $6\sin\alpha\le1$, sinon le moment du poids ne peut pas être compensé : pas d'équilibre même avec un grand $\mu_s$.
> - $\theta+\alpha=\pm\arccos(6\sin\alpha)$ : deux positions d'équilibre (une stable, une instable).
