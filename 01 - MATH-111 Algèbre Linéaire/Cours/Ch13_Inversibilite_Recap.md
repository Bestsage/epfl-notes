---
title: "Ch. 13 — Récapitulatif : inversibilité et colonnes libres"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch12_Systemes_Differentiels|Précédent]]
> Source : résumé officiel du cours, §13

# 13. Récapitulatif : inversibilité et colonnes libres

## 1. $A$ carrée $n\times n$ : tout est équivalent
| Point de vue | Énoncé |
|---|---|
| Définition | $A$ inversible ; $A^t$ inversible ; $CA=I$ ; $AD=I$ |
| Lignes | $A\sim I_n$ ; $n$ pivots |
| Systèmes | $Ax=0\Rightarrow x=0$ ; $Ax=b$ a une solution pour tout $b$ |
| Colonnes | libres ; engendrent $\mathbb R^n$ ; base |
| Application | injective ; surjective |
| Rang | $\operatorname{Col}A=\mathbb R^n$ ; rang $=n$ ; $\operatorname{Nul}A=\{0\}$ |
| Autres | $\det A\ne0$ ; $0$ pas valeur propre ; $A^tA$ inversible ; $n$ valeurs singulières non nulles |

## 2. $A$ quelconque $n\times m$ : colonnes libres
$\iff Ax=0$ seulement $x=0\iff$ **au plus** une solution $\iff$ pivot dans chaque colonne $\iff$ injective $\iff$ rang $=m\iff A^tA$ inversible $\iff$ moindres carrés unique $\iff m$ valeurs singulières non nulles. Nécessite $m\le n$.

| Pivot dans chaque **colonne** | Pivot dans chaque **ligne** |
|---|---|
| colonnes libres | colonnes engendrent $\mathbb R^n$ |
| injective, rang $m$ | surjective, rang $n$ |

Les deux à la fois seulement si $n=m$.
