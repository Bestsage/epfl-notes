---
title: "Midterm blanc — automne 2026"
course: "MATH-111"
type: "examen-blanc"
tags: [epfl/ba1, epfl/math-111, type/examen]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · PDF : [[A26_midterm_questions.pdf|énoncé]], [[A26_midterm_solutions.pdf|corrigé officiel]]

60 minutes, sans calculatrice ni document. QCM : +3 / 0 / −1. Vrai/Faux : +1 / 0 / −1. Énoncé traduit de l'anglais.

> [!warning] Notation
> À l'examen les lettres $m$ et $n$ sont inversées par rapport au cours.

# QCM

## Question 1
Pour quels $a$ les matrices $\begin{pmatrix}1&a\\a+2&1\end{pmatrix},\begin{pmatrix}a&1\\a+2&1\end{pmatrix},\begin{pmatrix}1&1\\a+2&a\end{pmatrix}$ sont-elles liées ?
- [ ] $\{-2,1\}$
- [ ] $\{-1,1\}$
- [ ] $\{-2,-1,1\}$
- [ ] $\{-2,-1\}$

> [!success]- Corrigé
> **$\{-2,1\}$.** Système homogène en $x,y,z$. Si $a\ne-2$ : $x+y+z=0$, puis $(a-1)x=(a-1)y=(a-1)z=0$, donc liées seulement si $a=1$. Si $a=-2$ : $(1,1,1)$ est solution.

## Question 2
$T:\mathbb R^3\to\mathbb R^3$ avec $\dim\operatorname{Ker}T=1$ et $T(v)=v$ sur le plan $P:x+2y+z=0$. Pour $w=(1,-1,1)$ :
- [ ] $w\in\operatorname{Im}T$ et $w\notin\operatorname{Ker}T$
- [ ] $w\in\operatorname{Im}T$ et $w\in\operatorname{Ker}T$
- [ ] $w\notin\operatorname{Im}T$ et $w\in\operatorname{Ker}T$
- [ ] $w\notin\operatorname{Im}T$ et $w\notin\operatorname{Ker}T$

> [!success]- Corrigé
> **$w\in\operatorname{Im}T$, $w\notin\operatorname{Ker}T$.** $w\in P$ donc $T(w)=w\ne0$.

## Question 3
$A=\begin{pmatrix}1&-3&-1\\5&-15&-6\\-2&5&2\end{pmatrix}$. Combien de zéros dans $A^{-1}$ ?
- [ ] quatre
- [ ] trois
- [ ] un
- [ ] deux

> [!success]- Corrigé
> **Trois.** $A^{-1}=\begin{pmatrix}0&-1&-3\\-2&0&-1\\5&-1&0\end{pmatrix}$.

## Question 4
$\det\begin{pmatrix}0&2&1&0\\\sqrt3+1&0&2&\pi\\0&2&1&\sqrt2\\1&0&2&0\end{pmatrix}$ ?
- [ ] $4\sqrt3$
- [ ] $-2\sqrt6$
- [ ] $-4\sqrt6$
- [ ] $4\sqrt6$

> [!success]- Corrigé
> **$4\sqrt6$.** $R_3-R_1$ laisse seulement $\sqrt2$ en ligne 3, puis développer.

## Question 5
$p_1=1+4x^2$, $p_2=-x+3x^2$, $p_3=1+2x-5x^2$, $q=9+7x$. $[q]_{\mathcal B}$ ?
- [ ] $(4,3,5)$
- [ ] $(5,4,3)$
- [ ] $(5,3,4)$
- [ ] $(4,5,3)$

> [!success]- Corrigé
> **$(4,3,5)$.** Résoudre $q=c_1p_1+c_2p_2+c_3p_3$.

## Question 6
$\begin{cases}x_1+x_2+x_3+x_4=10\\2x_1-x_2+x_3=3\\x_1+2x_2-x_3+x_4=6\\3x_1+x_2+2x_3-x_4=7\end{cases}$. Que vaut $x_4$ ?
- [ ] 4
- [ ] 3
- [ ] 1
- [ ] 2

> [!success]- Corrigé
> **$x_4=4$** (solution $(1,2,3,4)$).

## Question 7
$A=\begin{pmatrix}1&0&2\\3&1&4\\5&2&6\\7&3&\alpha\end{pmatrix}$. $x\mapsto Ax$ est injective ssi :
- [ ] $\alpha\ne6$
- [ ] $\alpha\ne0$
- [ ] $\alpha\ne4$
- [ ] $\alpha\ne8$

> [!success]- Corrigé
> **$\alpha\ne8$.** Après échelonnage, le 3ᵉ pivot vaut $\alpha-8$.

## Question 8
$\begin{cases}x+y+z=0\\3x+2y+az=0\\2x+3y-z=0\end{cases}$ a une infinité de solutions ssi :
- [ ] $a=0$
- [ ] $a=2$
- [ ] $a=6$
- [ ] $a=3$

> [!success]- Corrigé
> **$a=6$.** $\det=6-a$.

# Vrai ou faux

## Question 9
$T:V\to\mathbb R$ linéaire, $T(v_1)=2$, $T(v_2)=3$, $T(v_3)=1$. Alors $v_1-v_2+v_3\in\operatorname{Ker}T$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** $2-3+1=0$.

## Question 10
Si $\{p_1,\dots,p_4\}$ est une base de $\mathbb R[x]_{\le3}$, alors $\{p_j-p_j'\}$ en est une aussi.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** $p\mapsto p-p'$ est injective (car $p=p'\Rightarrow p=0$), donc un isomorphisme.

## Question 11
Si $A^2=0$, alors $I+A$ est inversible.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** $(I+A)(I-A)=I$.

## Question 12
$A$ de taille $m\times n$ (notation examen), $Ax=b$ a une solution unique pour au moins un $b$. Alors $\operatorname{Col}A=\mathbb R^m$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Faux.** $A=(1,0)^t$, $b=(1,0)^t$.

## Question 13
$A$ de taille $m\times n$, $m<n$, avec $r$ pivots. Les solutions de $Ax=0$ forment un sous-espace de dimension $r$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Faux.** La dimension est $n-r$ ; $A=(1\ 0\ 0)$.

## Question 14
$T,S:\mathbb R^n\to\mathbb R^n$ linéaires. Si $S\circ T$ est injective, $T$ l'est.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** $\operatorname{Ker}T\subseteq\operatorname{Ker}(S\circ T)$.

## Question 15
$v_1,v_2,v_3\in\mathbb R^2$, $T:\mathbb R^2\to\mathbb R^5$ injective. $T(v_1),T(v_2),T(v_3)$ sont liés.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** Toute application linéaire conserve la dépendance.

## Question 16
$A$ inversible $n\times n$ : $\operatorname{rang}(AA^t)=n$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé
> **Vrai.** $\det(AA^t)=(\det A)^2\ne0$.
