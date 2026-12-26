---
title: "Ch. 1 — Systèmes linéaires"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch02_Vecteurs_Ax_b|Suivant : Ch. 2]]
> Source : résumé officiel du cours, §1, lectures 1-2

# 1. Systèmes linéaires

## 1. Vocabulaire
Système à $n$ équations et $m$ inconnues : matrice des coefficients $A\in M_{n\times m}$, matrice augmentée $(A\mid b)$. **Compatible** = au moins une solution. Toujours **0, 1 ou une infinité** de solutions.

> [!warning] Notation
> Le cours écrit $n\times m$ ($n$ lignes, $m$ colonnes). Le livre de Lay **et les examens échangent** $m$ et $n$.

## 2. Opérations élémentaires
(I) $R_i\leftrightarrow R_j$ ; (II) $R_i\to\lambda R_i$, $\lambda\ne0$ ; (III) $R_i\to R_i+cR_j$. Elles conservent les solutions.

## 3. Formes échelonnées
**Échelonnée** : lignes nulles en bas, chaque pivot strictement à droite de celui du dessus. **Réduite** : en plus, pivots égaux à 1 et seuls dans leur colonne. La forme réduite est **unique**.
Variables **de base** = colonnes pivots ; les autres sont **libres**.

## 4. Existence et unicité
$$\boxed{\text{compatible}\iff\text{la dernière colonne de }(A\mid b)\text{ n'est pas pivot}}$$
(pas de ligne $(0\cdots0\mid b)$ avec $b\ne0$). Unique si aucune variable libre, sinon infinité.
Si $n<m$ (moins d'équations que d'inconnues), $Ax=0$ a une solution non triviale.
