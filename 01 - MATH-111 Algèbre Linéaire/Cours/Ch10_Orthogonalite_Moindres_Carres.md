---
title: "Ch. 10 — Orthogonalité, projections, moindres carrés"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch09_Valeurs_Propres_Diagonalisation|Précédent]] · [[Ch11_Matrices_Symetriques_SVD|Suivant : Ch. 11]]
> Source : résumé officiel du cours, §10, semaines 11-12

# 10. Orthogonalité, projections, moindres carrés

## 1. Produit scalaire
$\langle u,v\rangle=u^tv$, $\Vert v\Vert=\sqrt{\langle v,v\rangle}$, $\operatorname{dist}=\Vert u-v\Vert$. Pythagore : $u\perp v\iff\Vert u+v\Vert^2=\Vert u\Vert^2+\Vert v\Vert^2$.
Famille orthogonale de vecteurs non nuls : libre, et $\alpha_j=\dfrac{\langle y,u_j\rangle}{\langle u_j,u_j\rangle}$.

## 2. Matrices orthonormées
$U^tU=I_m\iff$ colonnes orthonormées (conserve produit scalaire et norme).
**Matrice orthogonale** = carrée + colonnes orthonormées : $U^{-1}=U^t$. Si $U$ n'est pas carrée, $UU^t\ne I$.

## 3. Complément orthogonal
$\dim W+\dim W^\perp=n$, $(W^\perp)^\perp=W$. Il suffit de tester sur une base de $W$.

## 4. Projection
$y=y^*+z$ (unique), $y^*\in W$, $z\in W^\perp$ ; $y^*$ est le plus proche point de $W$.
$$\operatorname{proj}_Wy=\sum_j\frac{\langle y,u_j\rangle}{\langle u_j,u_j\rangle}u_j\quad\textbf{(base orthogonale seulement)}$$
Trois méthodes : Gram-Schmidt ; $y^*=QQ^ty$ ; $A^tAx^*=A^ty$ puis $y^*=Ax^*$.

## 5. Gram-Schmidt et QR
$$v_1=x_1,\quad v_2=x_2-\frac{\langle x_2,v_1\rangle}{\langle v_1,v_1\rangle}v_1,\quad v_3=x_3-\frac{\langle x_3,v_1\rangle}{\langle v_1,v_1\rangle}v_1-\frac{\langle x_3,v_2\rangle}{\langle v_2,v_2\rangle}v_2$$
On projette sur les $v$, pas sur les $x$. $A=QR$, $Q$ orthonormée, $R=Q^tA$ triangulaire supérieure à diagonale positive.

## 6. Moindres carrés
$$\boxed{A^tAx^*=A^tb}$$
Toujours une solution ; unique $\iff$ colonnes de $A$ libres. Avec QR : $Rx^*=Q^tb$. Erreur : $\Vert b-Ax^*\Vert$.
**Droite de régression** $y=\beta_0+\beta_1x$ : $X$ a une colonne de 1 et la colonne des $x_i$ ; résoudre $X^tX\beta=X^ty$.
