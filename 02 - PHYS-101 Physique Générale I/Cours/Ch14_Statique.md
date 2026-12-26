---
title: "Ch. XIV — Statique et travaux virtuels"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch13_Frottement|Précédent]]
> Source : slides « Leçon 14 » (`Statique_Complet.pdf`)

# XIV. Statique

## 1. Torseur
Ensemble de vecteurs liés (ou glissants) de même nature : $\mathcal T=\{(P_1,\vec v_1),\dots,(P_N,\vec v_N)\}$. En statique, ce sont des forces.

**Éléments de réduction en $A$** :
$$\vec R=\sum\vec v_\alpha\qquad\vec M_A=\sum\vec{AP}_\alpha\wedge\vec v_\alpha$$
**Transfert (règle BABAR)** :
$$\boxed{\vec M_B=\vec M_A+\vec{BA}\wedge\vec R}$$

## 2. Conditions d'équilibre
En tout point $A$ : $\vec R=\sum\vec F_\alpha=0$ et $\vec M_A=\sum\vec{AP}_\alpha\wedge\vec F_\alpha=0$.

## 3. Exemple : table avec masse
Table de longueur $L$, masse $M$, deux pieds $A,B$ à la distance $r$ de chaque extrémité ; masse $m$ posée en $C$ à l'extrémité. Quelle masse maximale sans basculer ?

À la limite, $F_A=0$. Moments en $C$ : $Mg\frac L2-rF_B=0$. Donc
$$F_B=Mg\frac{L}{2r}\qquad m=M\left(\frac{L}{2r}-1\right)$$

## 4. Coupe virtuelle
On sépare le solide en deux blocs $\gamma$ et $\delta$, avec $\mathcal T=\mathcal T_\gamma\cup\mathcal T_\delta$. À l'équilibre :
$$\vec R_\gamma+\vec R_\delta=0\qquad\vec M_A^\gamma+\vec M_A^\delta=0$$

## 5. Travaux virtuels
Système $m_i\ddot{\vec r}_i=\vec F_i+\vec T_i$.
- **D'Alembert** (mouvement ou équilibre, liaisons bilatérales) : $\sum(\vec F_i-m_i\ddot{\vec r}_i)\cdot\delta\vec r_i=0$
- **Principe des travaux virtuels** (équilibre seulement) :
$$\boxed{\delta W=\sum\vec F_i\cdot\delta\vec r_i=0}$$
pour tout $\delta\vec r_i$ compatible. Les forces de liaison n'apparaissent pas.

### Démonstration
- **Lemme II** : $T=\frac12\sum m_{ij}(q)\,\dot q_i\dot q_j$, forme quadratique des vitesses (les $\dot x_i=\sum\frac{\partial f_i}{\partial q_j}\dot q_j$ sont linéaires).
- **Lemme I** : à l'équilibre ($\dot q=\ddot q=0$), $\frac{d}{dt}\frac{\partial T}{\partial\dot q_r}-\frac{\partial T}{\partial q_r}=0$.
- D'Alembert donne $\sum\left(\frac{d}{dt}\frac{\partial T}{\partial\dot q_i}-\frac{\partial T}{\partial q_i}\right)\delta q_i=\delta W$, donc $\delta W=0$.
- **Réciproque** : si $\dot q=0$ et $\delta W=0$, alors $Q_r-\frac{\partial V}{\partial q_r}=0$, donc $\sum_i m_{ir}\ddot q_i=0$ ; $(m_{ij})$ est inversible, d'où $\ddot q=0$.

## 6. Exemple : deux blocs reliés par une tige
Deux blocs de masse $m$, tige de longueur $l$ faisant l'angle $\theta$ : le bloc 1 glisse le long d'un mur, le bloc 2 sur le sol, sans frottement. Quelle force horizontale $F_2$ sur le bloc 2 ?

4 coordonnées, 3 liaisons, 1 degré de liberté $\theta$ : $y_1=\bar y_2+l\sin\theta$, $x_2=\bar x_1+l\cos\theta$, donc $\delta y_1=l\cos\theta\,\delta\theta$ et $\delta x_2=-l\sin\theta\,\delta\theta$.

**Travaux virtuels** ($\vec F_2=-F_2\hat x$, vers le mur) :
$$\delta W=-mg\,\delta y_1-F_2\,\delta x_2=(-mgl\cos\theta+F_2l\sin\theta)\,\delta\theta=0\Rightarrow\boxed{F_2=\frac{mg}{\tan\theta}}$$

**D'Alembert sur les forces de liaison** (équilibre ou non) : $T_{1y}=T_{2x}\tan\theta$.

**Forces de liaison** (on supprime les liaisons et on les traite en forces appliquées) :
$$T_{1x}=0\quad T_{1y}=mg\quad T_{2x}=\frac{mg}{\tan\theta}\quad T_{2y}=mg$$
La slide écrit $T_{2x}=-\dfrac{mg}{\tan\theta}$, ce qui contredit $T_{1y}=T_{2x}\tan\theta$ avec $T_{1y}=mg$ : $T_{2x}$ est positif (il compense $\vec F_2$).

La méthode classique (torseur) doit supposer la direction des forces (le long de la tige, perpendiculaires aux parois) ; les travaux virtuels non.
