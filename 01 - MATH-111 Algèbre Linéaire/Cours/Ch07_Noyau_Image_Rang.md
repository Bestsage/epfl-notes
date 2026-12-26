---
title: "Ch. 7 — Noyau, image et rang"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch06_Espaces_Vectoriels_Bases|Précédent]] · [[Ch08_Matrices_Changement_Base|Suivant : Ch. 8]]
> Source : résumé officiel du cours, §7, semaines 3, 6, 8

# 7. Noyau, image et rang

## 1. Définitions
$\operatorname{Ker}T=\{u:T(u)=0\}$, $\operatorname{Im}T=\{T(u)\}$. Injective $\iff\operatorname{Ker}=\{0\}$ ; surjective $\iff\operatorname{Im}=W$. **Isomorphisme** = linéaire bijective.

## 2. Les quatre sous-espaces ($r$ = rang = nombre de pivots)
| Sous-espace | Vit dans | Dimension | Base |
|---|---|---|---|
| $\operatorname{Nul}A$ | $\mathbb R^m$ | $m-r$ | forme paramétrique de $Ax=0$ |
| $\operatorname{Row}A$ | $\mathbb R^m$ | $r$ | lignes non nulles de l'échelonnée $U$ |
| $\operatorname{Col}A$ | $\mathbb R^n$ | $r$ | colonnes pivots de **$A$** (pas de $U$) |
| $\operatorname{Nul}A^t$ | $\mathbb R^n$ | $n-r$ | échelonner $A^t$ |

$(\operatorname{Row}A)^\perp=\operatorname{Nul}A$ et $(\operatorname{Col}A)^\perp=\operatorname{Nul}A^t$.

## 3. Théorème du rang
$$\boxed{\operatorname{rang}A+\dim\operatorname{Nul}A=m\ (\text{colonnes})}\qquad\dim\operatorname{Im}T+\dim\operatorname{Ker}T=\dim V$$
$\operatorname{rang}A=\operatorname{rang}A^t$. Injective $\iff r=m$ ; surjective $\iff r=n$. Si $\dim V=\dim W$ : injective $\iff$ surjective.

## 4. Images de familles
- famille liée → images liées
- images libres → famille libre
- famille libre → images libres **seulement si $T$ injective**
- famille génératrice de $V$ → images génératrices de $\operatorname{Im}T$

$\operatorname{rang}(AB)\le\operatorname{rang}A$ ; en général $\operatorname{rang}(AB)\ne\operatorname{rang}(BA)$.
