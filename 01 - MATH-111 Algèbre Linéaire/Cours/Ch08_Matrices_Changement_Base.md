---
title: "Ch. 8 — Matrices d'applications et changement de base"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch07_Noyau_Image_Rang|Précédent]] · [[Ch09_Valeurs_Propres_Diagonalisation|Suivant : Ch. 9]]
> Source : résumé officiel du cours, §8, semaine 8

# 8. Matrices d'applications et changement de base

## 1. Coordonnées
$x=\sum\lambda_ib_i\Rightarrow[x]_{\mathcal B}=(\lambda_i)$. Dans $\mathbb R^n$ : $x=P_{\mathcal B}[x]_{\mathcal B}$.

## 2. Matrice de $T:V\to W$
$$\boxed{[T]_{\mathcal B,\mathcal C}=\big([T(b_1)]_{\mathcal C}\ \cdots\ [T(b_m)]_{\mathcal C}\big)}\qquad[T(x)]_{\mathcal C}=[T]_{\mathcal B,\mathcal C}[x]_{\mathcal B}$$
Taille $\dim W\times\dim V$. $[S\circ T]_{\mathcal B,\mathcal D}=[S]_{\mathcal C,\mathcal D}[T]_{\mathcal B,\mathcal C}$.
Les bases de $\operatorname{Nul}M$ / $\operatorname{Col}M$ sont des **coordonnées** : revenir dans $V$ / $W$ pour $\operatorname{Ker}T$ / $\operatorname{Im}T$.

## 3. Changement de base
$$P_{\mathcal B\to\mathcal C}=\big([b_1]_{\mathcal C}\ \cdots\ [b_n]_{\mathcal C}\big)\qquad[x]_{\mathcal C}=P_{\mathcal B\to\mathcal C}[x]_{\mathcal B}$$
$P_{\mathcal B\to\mathcal C}^{-1}=P_{\mathcal C\to\mathcal B}$. En pratique : $(c_1\cdots c_n\mid b_1\cdots b_n)\sim(I_n\mid P_{\mathcal B\to\mathcal C})$, la base **d'arrivée à gauche**.

## 4. Changer les bases d'une application
$$[T]_{\mathcal B',\mathcal C'}=P_{\mathcal C\to\mathcal C'}\,[T]_{\mathcal B,\mathcal C}\,P_{\mathcal B'\to\mathcal B}\qquad[T]_{\mathcal B'}=P^{-1}[T]_{\mathcal B}P\quad(P=P_{\mathcal B'\to\mathcal B})$$
> [!example] $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$, $b_1=(1,1)$, $b_2=(1,-1)$ : $[T]_{\mathcal B}=\operatorname{diag}(3,-1)$.
