---
title: "Ch. 4 — Calcul matriciel et inverse"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch03_Applications_Lineaires|Précédent]] · [[Ch05_Determinants|Suivant : Ch. 5]]
> Source : résumé officiel du cours, §4, semaine 4

# 4. Calcul matriciel et inverse

## 1. Opérations
$AB=(Ab_1\ \cdots\ Ab_m)$, $(AB)_{ij}=\sum_k a_{ik}b_{kj}$. La matrice de $S\circ T$ est $AB$.
$(A^t)^t=A$, $(A+B)^t=A^t+B^t$, $\boxed{(AB)^t=B^tA^t}$.

> [!warning] Pièges
> En général $AB\ne BA$ ; $AB=AC$ n'implique pas $B=C$ ; $AB=0$ n'implique pas $A=0$ ou $B=0$.

## 2. Inverse
$CA=AC=I_n$. $(AB)^{-1}=B^{-1}A^{-1}$ ; $(A^t)^{-1}=(A^{-1})^t$ ; $x=A^{-1}b$.
$$\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\quad(ad-bc\ne0)$$

## 3. Matrices élémentaires et Gauss-Jordan
$E$ = une opération élémentaire appliquée à $I_n$ ; $EA$ applique cette opération à $A$ ; $E$ est inversible.
$$\boxed{(A\mid I_n)\sim(I_n\mid A^{-1})}$$
$A$ inversible $\iff A\sim I_n$. Liste complète : [[Ch13_Inversibilite_Recap]].
