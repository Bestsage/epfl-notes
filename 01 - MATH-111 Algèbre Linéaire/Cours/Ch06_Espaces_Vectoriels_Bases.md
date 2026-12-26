---
title: "Ch. 6 — Espaces vectoriels, bases, dimension"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch05_Determinants|Précédent]] · [[Ch07_Noyau_Image_Rang|Suivant : Ch. 7]]
> Source : résumé officiel du cours, §6, semaines 6-8

# 6. Espaces vectoriels, bases, dimension

## 1. Sous-espace $H\subseteq V$
(1) $0_V\in H$ ; (2) stable par addition ; (3) stable par multiplication scalaire.
Pour réfuter : **un** contre-exemple. Pour prouver : (2) et (3) pour **tous** les vecteurs.

| Sous-ensemble | Sous-espace ? |
|---|---|
| $x_1+x_2=0$ | oui |
| $x_1+x_2=1$ | non (pas $0$) |
| $x_1x_2=0$ | non (addition) |
| $x_1\ge0$ | non (scalaire négatif) |
| $\{p : p(1)=0\}$ | oui |

Toujours des sous-espaces : $\operatorname{Span}$, $\operatorname{Nul}$, $\operatorname{Col}$, $\operatorname{Ker}$, $\operatorname{Im}$, $E_\lambda$, $W^\perp$.

## 2. Base
Libre **et** génératrice : chaque $v$ s'écrit d'une seule façon. On peut extraire une base d'une famille génératrice, ou compléter une famille libre.

## 3. Dimension
$$\dim\mathbb R^n=n\qquad\boxed{\dim\mathbb R[t]_{\le n}=n+1}\qquad\dim M_{n\times m}=nm\qquad\dim\{0\}=0$$
Pour $k$ vecteurs en dimension $n$ : $k>n$ liés ; $k<n$ n’engendrent pas ; $k=n$ : libre $\iff$ génératrice $\iff$ base.

## 4. Passer aux coordonnées
$v\mapsto[v]_{\mathcal B}$ est un isomorphisme $V\to\mathbb R^n$ : on teste liberté et génération en échelonnant les vecteurs coordonnées.
> [!example] $\{1+t,\ t+t^2,\ 1+t^2\}$ : matrice des coordonnées de déterminant $2\ne0$, donc base de $\mathbb R[t]_{\le2}$.
