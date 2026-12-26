---
title: "Ch. X — Lagrange I"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours, theme/lagrange]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch09_Chocs|Précédent]] · [[Ch11_Lagrange_II|Suivant : Ch. XI]]
> Source : slides « Leçon 10 » (`LagrangeI_complet.pdf`)

# X. Lagrange I

## 1. D'un point matériel au lagrangien
Force issue d'un potentiel : $m\ddot x_i=-\dfrac{\partial V}{\partial x_i}$. Avec $T=\frac12m(\dot x_1^2+\dot x_2^2+\dot x_3^2)$, on a $m\dot x_i=\dfrac{\partial T}{\partial\dot x_i}$, donc
$$\frac{d}{dt}\left(\frac{\partial T}{\partial\dot x_i}\right)=-\frac{\partial V}{\partial x_i}$$

## 2. Formalisme de Lagrange (conservatif, plusieurs points et solides)
$$L=T(q,\dot q)-V(q)\qquad\boxed{\frac{d}{dt}\left(\frac{\partial L}{\partial\dot q_i}\right)-\frac{\partial L}{\partial q_i}=0},\quad i=1,\dots,n$$

## 3. Coordonnées généralisées
- **Contraintes** : relations entre les coordonnées cartésiennes.
- **Degrés de liberté** $n$ = nombre de coordonnées − nombre de contraintes indépendantes.
- **Coordonnées généralisées** : $n$ coordonnées libres, pas forcément cartésiennes ni uniques.

## 4. Énergie cinétique
- Point : $T=\frac12m\sum\dot x_i^2$
- Solide, en $G$ : $T=\frac12Mv_G^2+\frac12\vec\omega\cdot\mathsf I_G\vec\omega$
- Solide, en $A$ quelconque du solide : $T=\frac12Mv_A^2+M\vec v_A\cdot(\vec\omega\wedge\vec{AG})+\frac12\vec\omega\cdot\mathsf I_A\vec\omega$

> [!abstract] Démonstration (forme en $A$)
> Partir de $\vec v_\alpha=\vec v_A+\vec\omega\wedge\vec{AP}_\alpha$ et développer le carré. Le dernier terme s'écrit $\frac12\sum m_\alpha\,\vec\omega^T[\vec{AP}_\alpha\wedge]^T[\vec{AP}_\alpha\wedge]\vec\omega$, et $\sum m_\alpha[\vec{AP}_\alpha\wedge]^T[\vec{AP}_\alpha\wedge]=\mathsf I_A$.

## 5. Marche à suivre
1. Identifier les liaisons ; vérifier qu'elles sont **holonômes** (entre coordonnées, ou intégrables)
2. Degrés de liberté $n$
3. Choisir $n$ coordonnées généralisées
4. $T$ de chaque point matériel
5. $T$ de chaque solide
6. $T$ totale
7. Potentiel unique $V(q)$
8. $L=T-V$
9. Équations de Lagrange

## 6. Exemple : barre et anneau
Barre (masse $M$, longueur $L$) tournant autour de $O$, angle $\varphi$ ; anneau (masse $m$) coulissant à la distance $r$. Coordonnées : $\varphi,r$.

$v_P^2=\dot r^2+r^2\dot\varphi^2$, $v_G^2=\frac{L^2}{4}\dot\varphi^2$, $I_G=\frac1{12}ML^2$, $I_O=\frac13ML^2$
$$T=\tfrac12I_O\dot\varphi^2+\tfrac12m\dot r^2+\tfrac12mr^2\dot\varphi^2\qquad V=mgr\sin\varphi+Mg\tfrac L2\sin\varphi$$

Équations :
$$\varphi:\quad(I_O+mr^2)\ddot\varphi+2mr\dot r\dot\varphi+\left(mr+M\tfrac L2\right)g\cos\varphi=0$$
$$r:\quad m\ddot r-mr\dot\varphi^2+mg\sin\varphi=0$$
