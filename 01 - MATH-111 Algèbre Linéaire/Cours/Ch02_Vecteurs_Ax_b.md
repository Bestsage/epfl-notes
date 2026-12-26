---
title: "Ch. 2 — Vecteurs de Rⁿ et Ax = b"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch01_Systemes_Lineaires|Précédent]] · [[Ch03_Applications_Lineaires|Suivant : Ch. 3]]
> Source : résumé officiel du cours, §2, lectures 2-4

# 2. Vecteurs de Rⁿ et Ax = b

## 1. Produit matrice-vecteur
$$Ax=x_1a_1+x_2a_2+\dots+x_ma_m$$
$\operatorname{Span}\{v_1,\dots,v_k\}$ = ensemble des combinaisons linéaires.
$Ax=b$ a une solution $\iff b\in\operatorname{Span}$ des colonnes.

## 2. Les colonnes engendrent $\mathbb R^n$
Équivalent : $Ax=b$ a une solution pour **tout** $b$ ; les colonnes engendrent $\mathbb R^n$ ; **pivot dans chaque ligne**.

## 3. Structure des solutions
Système **homogène** $Ax=0$ : solution non triviale $\iff$ variable libre.
Si $Ax=b$ est compatible et $s_p$ une solution : toutes les solutions sont $\boxed{s_p+s_h}$ avec $As_h=0$.

## 4. Indépendance linéaire
$x_1v_1+\dots+x_kv_k=0$ n'a que la solution nulle $\iff$ **pivot dans chaque colonne**.
- $k\ge2$, $v_1\ne0$ : liés $\iff$ un $v_j$ est combinaison des précédents.
- $k>n$ vecteurs de $\mathbb R^n$ : liés. Contient $0$ : liés.
