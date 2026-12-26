---
title: "Ch. 9 — Valeurs propres et diagonalisation"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch08_Matrices_Changement_Base|Précédent]] · [[Ch10_Orthogonalite_Moindres_Carres|Suivant : Ch. 10]]
> Source : résumé officiel du cours, §9, semaines 9-10

# 9. Valeurs propres et diagonalisation

## 1. Définitions
$Av=\lambda v$, $v\ne0$. $E_\lambda=\operatorname{Nul}(A-\lambda I)$. $c_A(\lambda)=\det(A-\lambda I)$.
$$1\le\dim E_\lambda\le\text{multiplicité algébrique}$$

## 2. Diagonalisation
$$\boxed{A=PDP^{-1}}\quad P\text{ : vecteurs propres en colonnes},\ D\text{ : valeurs propres dans le même ordre}$$
Diagonalisable $\iff$ base de vecteurs propres $\iff\sum\dim E_{\lambda}=n$.
Suffisant : $n$ valeurs propres réelles distinctes, ou $A$ symétrique.

| Matrice | Diagonalisable ? |
|---|---|
| $\begin{pmatrix}2&0\\0&2\end{pmatrix}$ | oui |
| $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ | non ($\dim E_2=1$) |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | pas sur $\mathbb R$ |

## 3. Propriétés
- inversible $\iff0$ n'est pas valeur propre (rien à voir avec diagonalisable)
- triangulaire : valeurs propres sur la diagonale
- $A$, $A^t$ et les matrices semblables : même $c_A$
- $A^kv=\lambda^kv$, $(A+cI)v=(\lambda+c)v$, $A^k=PD^kP^{-1}$

## 4. Complexes
Matrice réelle : valeurs propres en paires conjuguées.
$C=\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ : valeurs $a\pm bi$, rotation + homothétie de rapport $\sqrt{a^2+b^2}$.
Si $\lambda=a-bi$, $v=u+iw$ : $A=PCP^{-1}$ avec $P=(u\ w)$.

## 5. Affirmations **fausses** (classiques du Vrai/Faux)
- lignes équivalentes ⇒ mêmes valeurs propres
- valeurs propres de $A+B$ = sommes
- même polynôme caractéristique ⇒ semblables
- semblables ⇒ mêmes vecteurs propres
- $A^2$ diagonalisable ⇒ $A$ diagonalisable
- valeur propre multiple ⇒ non diagonalisable
