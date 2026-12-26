---
title: "Ch. 11 — Matrices symétriques et SVD"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch10_Orthogonalite_Moindres_Carres|Précédent]] · [[Ch12_Systemes_Differentiels|Suivant : Ch. 12]]
> Source : résumé officiel du cours, §11, semaine 13

# 11. Matrices symétriques et SVD

## 1. Symétriques ($A^t=A$)
Vecteurs propres de valeurs distinctes **orthogonaux**. $A^tA$ et $AA^t$ sont toujours symétriques.
**Théorème spectral** : valeurs propres réelles, $\dim E_\lambda$ = multiplicité, et
$$\boxed{A\text{ orthogonalement diagonalisable }(A=PDP^t)\iff A\text{ symétrique}}$$
Méthode : valeurs propres → base de chaque $E_\lambda$ → Gram-Schmidt **dans** chaque $E_\lambda$ → normer → $P$.
Décomposition spectrale : $A=\lambda_1u_1u_1^t+\dots+\lambda_nu_nu_n^t$.

## 2. Valeurs singulières ($A$ quelconque, $n\times m$)
$\sigma_j=\sqrt{\lambda_j(A^tA)}$, ordre décroissant. $\operatorname{rang}A$ = nombre de $\sigma_j\ne0$.
Si $A$ symétrique : $\sigma_j=\vert\mu_j\vert$. Les valeurs singulières **ne sont pas** les valeurs propres.

## 3. SVD
$$A=U\Sigma V^t,\quad U\ (n\times n),\ V\ (m\times m)\text{ orthogonales},\ \Sigma\ (n\times m)$$
1. Diagonaliser $A^tA$ : $v_j$ orthonormés, $V=(v_1\cdots v_m)$.
2. $\sigma_j=\sqrt{\lambda_j}$, construire $\Sigma$.
3. $u_j=\dfrac1{\sigma_j}Av_j$ pour $\sigma_j\ne0$.
4. Compléter en base orthonormée de $\mathbb R^n$.

> [!example] $A=\begin{pmatrix}3&0\\4&5\end{pmatrix}$ : $\sigma_1=3\sqrt5$, $\sigma_2=\sqrt5$ (valeurs propres : 3 et 5).
$\sigma_1=\max_{\Vert x\Vert=1}\Vert Ax\Vert$. La SVD n'est pas unique ($\Sigma$ l'est).
