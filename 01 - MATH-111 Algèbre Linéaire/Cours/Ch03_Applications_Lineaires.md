---
title: "Ch. 3 — Applications linéaires de Rᵐ dans Rⁿ"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch02_Vecteurs_Ax_b|Précédent]] · [[Ch04_Calcul_Matriciel_Inverse|Suivant : Ch. 4]]
> Source : résumé officiel du cours, §3, semaine 3

# 3. Applications linéaires de Rᵐ dans Rⁿ

## 1. Définition
$T(x+y)=T(x)+T(y)$ et $T(\lambda x)=\lambda T(x)$.
**Matrice standard** (unique) :
$$\boxed{A=\big(T(e_1)\ T(e_2)\ \cdots\ T(e_m)\big)}$$

## 2. Injective, surjective
| | Injective | Surjective |
|---|---|---|
| Sens | au plus un antécédent | au moins un antécédent |
| Test | $Ax=0\Rightarrow x=0$ | colonnes engendrent $\mathbb R^n$ |
| Pivots | dans chaque colonne | dans chaque ligne |
| Impossible si | $m>n$ | $m<n$ |

Sommes, multiples et composées d'applications linéaires sont linéaires.
