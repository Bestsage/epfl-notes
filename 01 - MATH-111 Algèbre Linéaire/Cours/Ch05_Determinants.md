---
title: "Ch. 5 — Déterminants"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch04_Calcul_Matriciel_Inverse|Précédent]] · [[Ch06_Espaces_Vectoriels_Bases|Suivant : Ch. 6]]
> Source : résumé officiel du cours, §5, semaine 5

# 5. Déterminants

## 1. Cofacteurs (matrices **carrées** seulement)
$C_{ij}=(-1)^{i+j}M_{ij}$ ($M_{ij}$ : supprimer ligne $i$, colonne $j$).
$$\det A=\sum_j a_{ij}C_{ij}=\sum_i a_{ij}C_{ij}$$
(n'importe quelle ligne ou colonne). Triangulaire : produit de la diagonale.

## 2. Opérations sur les lignes (idem colonnes)
| Opération | Effet |
|---|---|
| échanger deux lignes | $\times(-1)$ |
| multiplier une ligne par $\lambda$ | $\times\lambda$ |
| $R_i\to R_i+cR_j$ | inchangé |

Méthode : échelonner avec $s$ échanges, $\det A=(-1)^s\cdot$ produit de la diagonale.
$R_i\to\lambda R_i+cR_j$ **multiplie** le déterminant par $\lambda$.

## 3. Propriétés
- $A$ inversible $\iff\det A\ne0$
- $\det(AB)=\det A\det B$ ; $\det A^t=\det A$ ; $\det A^{-1}=1/\det A$
- $\boxed{\det(kA)=k^n\det A}$
- matrices semblables : même déterminant
- en général $\det(A+B)\ne\det A+\det B$

## 4. Aire et volume
$\vert\det A\vert$ = aire du parallélogramme ($2\times2$) ou volume du parallélépipède ($3\times3$) des colonnes ; $\text{aire}(T(S))=\vert\det A\vert\cdot\text{aire}(S)$.
