---
title: "Série Condensée 1 — Systèmes Linéaires, Gauss-Jordan & Combinaisons Linéaires"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-2"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/systemes-lineaires
  - theme/gauss-jordan
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Synthese_Theorie_S1-S6|Cours S1–S6]] · [[Serie_Condensee_2_Span_Independance_Transformations|Série Condensée 2 →]]

# Série Condensée 1 — Systèmes Linéaires, Gauss-Jordan & Combinaisons Linéaires

**Au planning :** fait · [[Suivi_Revisions|Suivi]]

> [!info] Couverture & Sélection (HW1 + début HW2)
> - **Inclus (9 exercices)** : `HW1` Ex 2, 3, 4, 5, 6 (b, d, e), 8, 10 · `HW2` Ex 1+2 (fusionnés), 6, 10.
> - **Skippés (redondants ou trop basiques)** : `HW1` Ex 1 (droites simples dans $\mathbb{R}^2$, couvert par Ex 2), `HW1` Ex 6a/6c (triviaux), `HW1` Ex 7 (redondant avec Ex 8), `HW1` Ex 9 (V/F trop élémentaires), `HW2` Ex 2a (exactement le même système que `HW2` Ex 1).

---

### Exercice 1 — Interprétation géométrique & système à 2 paramètres `[HW1 Ex 2]`
- [x] On considère l'équation $\alpha x_1 + \beta x_2 = 1$, où $\alpha, \beta \in \mathbb{R}$.
  a) Tracer l'ensemble des solutions dans le plan $\mathbb{R}^2$ (coordonnées $(x_1, x_2)$) pour $\alpha = 1, \beta = 3$.
  b) Pour quelles valeurs de $\alpha$ et $\beta$ la droite décrite par $\alpha x_1 + \beta x_2 = 1$ est-elle parallèle à la droite $-x_1 + x_2 = -1$ ?
  c) Trouver les valeurs de $\alpha$ et $\beta$ (si elles existent) pour lesquelles le système linéaire :
  $$\begin{cases} -x_1 + x_2 = -1 \\ \alpha x_1 + \beta x_2 = 1 \\ (\alpha - 1)x_1 + (\beta + 1)x_2 = 0 \end{cases}$$
  admet : (i) une infinité de solutions ; (ii) aucune solution ; (iii) une solution unique.

> [!success]- Correction détaillée — Exercice 1
> a) Pour $\alpha = 1, \beta = 3$, l'équation est $x_1 + 3x_2 = 1 \iff x_2 = \dfrac{1 - x_1}{3}$. C'est la droite passant par $(1, 0)$ et $(0, 1/3)$.
> b) Deux droites sont parallèles lorsque leurs vecteurs normaux $(\alpha, \beta)$ et $(-1, 1)$ sont colinéaires (avec $(\alpha, \beta) \neq (0, 0)$ pour que la droite existe), c'est-à-dire :
> $$\alpha + \beta = 0 \quad \text{(soit } \beta = -\alpha\text{) avec } (\alpha, \beta) \neq (0, 0).$$
> c) La 3ᵉ équation est exactement la somme des deux premières ($L_3 \leftarrow L_3 - L_1 - L_2$ donne une ligne nulle). On applique ensuite $L_2 \leftarrow L_2 + \alpha L_1$ sur la matrice augmentée :
> $$\begin{pmatrix} -1 & 1 & \mid & -1 \\ \alpha & \beta & \mid & 1 \\ \alpha - 1 & \beta + 1 & \mid & 0 \end{pmatrix} \sim \begin{pmatrix} -1 & 1 & \mid & -1 \\ 0 & \alpha + \beta & \mid & 1 - \alpha \\ 0 & 0 & \mid & 0 \end{pmatrix}$$
> On obtient l'équation $(\alpha + \beta)x_2 = 1 - \alpha$ :
> - **(i) Infinité de solutions** : $\alpha + \beta = 0$ **et** $1 - \alpha = 0$, soit **$\alpha = 1$ et $\beta = -1$** (les deux droites sont confondues).
> - **(ii) Aucune solution** : $\alpha + \beta = 0$ **et** $1 - \alpha \neq 0$, soit **$\beta = -\alpha$ avec $\alpha \neq 1$** (droites strictement parallèles, ou $\alpha = \beta = 0$ qui donne $0 = 1$).
> - **(iii) Solution unique** : **$\alpha + \beta \neq 0$** (les deux droites sont sécantes).

---

### Exercice 2 — Classification des matrices $3 \times 3$ en RREF `[HW1 Ex 3]`
- [x] Déterminer toutes les formes possibles d'une matrice $3 \times 3$ en **forme échelonnée réduite** (RREF).

> [!success]- Correction détaillée — Exercice 2
> Il existe exactement **8 types** de matrices $3 \times 3$ en RREF (selon les positions des pivots, $2^3 = 8$ sous-ensembles de colonnes pivots), où $a, b, c, d, e, f \in \mathbb{R}$ sont quelconques :
>
> - **3 pivots** : $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$
> - **2 pivots** : $\begin{pmatrix} 1 & 0 & a \\ 0 & 1 & b \\ 0 & 0 & 0 \end{pmatrix}, \quad \begin{pmatrix} 1 & c & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}, \quad \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$
> - **1 pivot** : $\begin{pmatrix} 1 & d & e \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \quad \begin{pmatrix} 0 & 1 & f \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \quad \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$
> - **0 pivot** : $\begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}$

---

### Exercice 3 — Système $3 \times 3$ à paramètre $a$ `[HW1 Ex 4]`
- [x] Déterminer les valeurs du réel $a$ pour lesquelles le système linéaire ci-dessous admet au moins une solution, et donner les solutions dans chaque cas :
$$\begin{cases} x + 2y + 3z = a \\ 2x + ay + 4z = -4 \\ -x + y + az = 2 \end{cases}$$

> [!success]- Correction détaillée — Exercice 3
> On échelonne la matrice augmentée en évitant de diviser par un paramètre (astuce : échanger $L_2$ et $L_3$ pour utiliser le pivot constant $3$) :
> $$\begin{pmatrix} 1 & 2 & 3 & \mid & a \\ 2 & a & 4 & \mid & -4 \\ -1 & 1 & a & \mid & 2 \end{pmatrix} \xrightarrow[L_3 \leftarrow L_3 + L_1]{L_2 \leftarrow L_2 - 2L_1} \begin{pmatrix} 1 & 2 & 3 & \mid & a \\ 0 & a - 4 & -2 & \mid & -2a - 4 \\ 0 & 3 & a + 3 & \mid & a + 2 \end{pmatrix}$$
> On échange $L_2 \leftrightarrow L_3$, puis $L_2 \leftarrow \frac{1}{3}L_2$, puis $L_3 \leftarrow L_3 - (a-4)L_2$ :
> $$\sim \begin{pmatrix} 1 & 2 & 3 & \mid & a \\ 0 & 1 & \frac{a+3}{3} & \mid & \frac{a+2}{3} \\ 0 & 0 & -\frac{1}{3}(a+2)(a-3) & \mid & -\frac{1}{3}(a+2)^2 \end{pmatrix}$$
> La dernière équation s'écrit $(a+2)(a-3)z = (a+2)^2$. On distingue 3 cas :
> 1. **$a = 3$** : la ligne 3 donne $0 \cdot z = 25 \implies$ **Aucune solution**.
> 2. **$a = -2$** : la ligne 3 donne $0 = 0$. En remontant : $y + \frac{1}{3}z = 0 \implies y = -\frac{1}{3}t$, et $x + 2(-\frac{1}{3}t) + 3t = -2 \implies x = -2 - \frac{7}{3}t$.
>    **Infinité de solutions** :
>    $$\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} -2 \\ 0 \\ 0 \end{pmatrix} + t\begin{pmatrix} -7/3 \\ -1/3 \\ 1 \end{pmatrix}, \quad t \in \mathbb{R}.$$
> 3. **$a \in \mathbb{R} \setminus \{-2, 3\}$** : on divise par $(a+2)(a-3) \neq 0$, d'où $z = \dfrac{a+2}{a-3}$, puis $y = \dfrac{-2(a+2)}{a-3}$ et $x = \dfrac{a^2 - 2a + 2}{a-3}$.
>    **Solution unique** : $\mathbf{x} = \dfrac{1}{a-3}\begin{pmatrix} a^2 - 2a + 2 \\ -2(a+2) \\ a+2 \end{pmatrix}$.
>
> **Conclusion** : le système admet au moins une solution pour tout **$a \neq 3$**.

---

### Exercice 4 — Mise en EF / RREF & nombre de solutions `[HW1 Ex 5]`
- [x] a) Mettre les matrices suivantes en forme échelonnée (EF) puis en forme échelonnée réduite (RREF).
  b) En supposant que ce sont des matrices **augmentées** de systèmes linéaires, déterminer dans chaque cas si le système a une solution unique, une infinité de solutions ou aucune solution.
$$A = \begin{pmatrix} 1 & 2 & 3 & 4 \\ 4 & 5 & 6 & 7 \\ 6 & 7 & 8 & 9 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 3 \\ -4 & 2 \\ -3 & -2 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 3 & 5 & 7 \\ 3 & 5 & 7 & 9 \\ 5 & 7 & 9 & 1 \end{pmatrix}$$

> [!success]- Correction détaillée — Exercice 4
> - **Matrice $A$** :
>   $$\operatorname{RREF}(A) = \begin{pmatrix} 1 & 0 & -1 & \mid & -2 \\ 0 & 1 & 2 & \mid & 3 \\ 0 & 0 & 0 & \mid & 0 \end{pmatrix}$$
>   Pas de pivot en dernière colonne, et la 3ᵉ colonne ($x_3$) est libre $\implies$ **infinité de solutions**.
> - **Matrice $B$** :
>   $$\operatorname{RREF}(B) = \begin{pmatrix} 1 & \mid & 0 \\ 0 & \mid & 1 \\ 0 & \mid & 0 \end{pmatrix}$$
>   Pivot dans la dernière colonne ($0 = 1$) $\implies$ **aucune solution** (système incompatible).
> - **Matrice $C$** :
>   $$\operatorname{RREF}(C) = \begin{pmatrix} 1 & 0 & -1 & \mid & 0 \\ 0 & 1 & 2 & \mid & 0 \\ 0 & 0 & 0 & \mid & 1 \end{pmatrix}$$
>   Pivot dans la dernière colonne ($0 = 1$) $\implies$ **aucune solution** (système incompatible).

---

### Exercice 5 — Résolution complète par Gauss-Jordan (3 cas types) `[HW1 Ex 6 b, d, e]`
- [x] Pour chacun des systèmes suivants : (i) écrire la matrice augmentée, (ii) trouver sa RREF, (iii) identifier les variables de base (pivots), les variables libres et écrire la solution générale.
  a) $\begin{cases} 3x_1 + 2x_2 + x_3 = 0 \\ -2x_1 + x_2 - x_3 = 2 \\ 2x_1 - x_2 + 2x_3 = -1 \end{cases}$
  b) $\begin{cases} x_1 + 2x_2 + x_3 = 1 \\ 2x_1 + 4x_2 + 2x_3 = 3 \end{cases}$
  c) $\begin{cases} x_1 + x_2 + x_3 + x_4 + x_5 = 2 \\ x_1 + x_2 + x_3 + 2x_4 + 2x_5 = 3 \\ x_1 + x_2 + x_3 + 2x_4 + 3x_5 = 2 \end{cases}$

> [!success]- Correction détaillée — Exercice 5
> a) $\operatorname{RREF} = \begin{pmatrix} 1 & 0 & 0 & \mid & -1 \\ 0 & 1 & 0 & \mid & 1 \\ 0 & 0 & 1 & \mid & 1 \end{pmatrix}$.
>    Variables de base : $x_1, x_2, x_3$. Aucune variable libre. **Solution unique** : $(x_1, x_2, x_3) = (-1, 1, 1)$.
>
> b) $\operatorname{RREF} = \begin{pmatrix} 1 & 2 & 1 & \mid & 0 \\ 0 & 0 & 0 & \mid & 1 \end{pmatrix}$.
>    La 2ᵉ ligne donne $0 = 1$ $\implies$ **aucune solution** ($S = \varnothing$).
>
> c) $\operatorname{RREF} = \begin{pmatrix} 1 & 1 & 1 & 0 & 0 & \mid & 1 \\ 0 & 0 & 0 & 1 & 0 & \mid & 2 \\ 0 & 0 & 0 & 0 & 1 & \mid & -1 \end{pmatrix}$.
>    Variables de base : $x_1, x_4, x_5$. Variables libres : $x_2 = s, x_3 = t \in \mathbb{R}$.
>    **Solution générale** :
>    $$\begin{pmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \\ x_5 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 2 \\ -1 \end{pmatrix} + s\begin{pmatrix} -1 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} + t\begin{pmatrix} -1 \\ 0 \\ 1 \\ 0 \\ 0 \end{pmatrix}, \quad s, t \in \mathbb{R}.$$

---

### Exercice 6 — Combinaison linéaire avec paramètre `[HW1 Ex 8]`
- [x] On considère les vecteurs :
$$\mathbf{a}_1 = \begin{pmatrix} 1 \\ 0 \\ -2 \end{pmatrix}, \qquad \mathbf{a}_2 = \begin{pmatrix} -3 \\ 1 \\ 8 \end{pmatrix}, \qquad \mathbf{b} = \begin{pmatrix} \alpha \\ -5 \\ -3 \end{pmatrix}.$$
Pour quelle(s) valeur(s) de $\alpha \in \mathbb{R}$ le vecteur $\mathbf{b}$ est-il une combinaison linéaire de $\mathbf{a}_1$ et $\mathbf{a}_2$ ?

> [!success]- Correction détaillée — Exercice 6
> On cherche $x_1, x_2 \in \mathbb{R}$ tels que $x_1\mathbf{a}_1 + x_2\mathbf{a}_2 = \mathbf{b}$. On échelonne la matrice augmentée :
> $$\begin{pmatrix} 1 & -3 & \mid & \alpha \\ 0 & 1 & \mid & -5 \\ -2 & 8 & \mid & -3 \end{pmatrix} \xrightarrow{L_3 \leftarrow L_3 + 2L_1} \begin{pmatrix} 1 & -3 & \mid & \alpha \\ 0 & 1 & \mid & -5 \\ 0 & 2 & \mid & 2\alpha - 3 \end{pmatrix} \xrightarrow{L_3 \leftarrow L_3 - 2L_2} \begin{pmatrix} 1 & -3 & \mid & \alpha \\ 0 & 1 & \mid & -5 \\ 0 & 0 & \mid & 2\alpha + 7 \end{pmatrix}$$
> Le système est compatible si et seulement si $2\alpha + 7 = 0 \iff \mathbf{\alpha = -\dfrac{7}{2}}$.

---

### Exercice 7 — Forme matricielle $A\mathbf{x}=\mathbf{b}$ et décomposition $\mathbf{x} = \mathbf{p} + \mathbf{v}$ `[HW2 Ex 1 & 2]`
- [x] a) On considère le système :
$$\begin{cases} x_1 + 3x_2 - 5x_3 = 4 \\ x_1 + 4x_2 - 8x_3 = 7 \\ -3x_1 - 7x_2 + 9x_3 = -6 \end{cases}$$
  1. Écrire le système sous la forme matricielle $A\mathbf{x} = \mathbf{b}$ puis comme combinaison linéaire des colonnes de $A$.
  2. Résoudre le système et écrire la solution sous la forme $\mathbf{x} = \mathbf{p} + \mathbf{v}$, où $\mathbf{p}$ est une solution particulière et $\mathbf{v}$ la solution générale du système homogène $A\mathbf{x} = \mathbf{0}$.
- [x] b) Même question (forme $\mathbf{x} = \mathbf{p} + \mathbf{v}$) pour le système :
$$\begin{cases} x_1 + x_2 - x_3 = 2 \\ 3x_1 + 2x_2 + x_3 = 1 \\ 2x_1 + 2x_2 - 2x_3 = 1 \end{cases}$$

> [!success]- Correction détaillée — Exercice 7
> a) **1.** Forme matricielle : $\begin{pmatrix} 1 & 3 & -5 \\ 1 & 4 & -8 \\ -3 & -7 & 9 \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} 4 \\ 7 \\ -6 \end{pmatrix}$, soit $x_1\begin{pmatrix} 1 \\ 1 \\ -3 \end{pmatrix} + x_2\begin{pmatrix} 3 \\ 4 \\ -7 \end{pmatrix} + x_3\begin{pmatrix} -5 \\ -8 \\ 9 \end{pmatrix} = \begin{pmatrix} 4 \\ 7 \\ -6 \end{pmatrix}$.
>    **2.** La RREF de $(A \mid \mathbf{b})$ est :
>    $$\begin{pmatrix} 1 & 0 & 4 & \mid & -5 \\ 0 & 1 & -3 & \mid & 3 \\ 0 & 0 & 0 & \mid & 0 \end{pmatrix}$$
>    Avec $x_3 = t \in \mathbb{R}$ libre, on a $x_1 = -5 - 4t$ et $x_2 = 3 + 3t$, donc :
>    $$\mathbf{x} = \underbrace{\begin{pmatrix} -5 \\ 3 \\ 0 \end{pmatrix}}_{\mathbf{p}} + \underbrace{t\begin{pmatrix} -4 \\ 3 \\ 1 \end{pmatrix}}_{\mathbf{v} \in \operatorname{Nul}(A)}, \quad t \in \mathbb{R}.$$
>
> b) La 3ᵉ équation est $2(x_1 + x_2 - x_3) = 1$, ce qui contredit la 1ʳᵉ ($x_1 + x_2 - x_3 = 2$). La RREF donne une ligne $(0\;\; 0\;\; 0 \mid 1)$ : **aucune solution** ($S = \varnothing$).

---

### Exercice 8 — Ensemble des seconds membres compatibles `[HW2 Ex 6]`
- [x] Soit $A = \begin{pmatrix} -3 & 1 \\ 6 & -2 \end{pmatrix}$.
  Montrer que l'équation $A\mathbf{x} = \mathbf{b}$ n'est pas compatible pour tout $\mathbf{b} \in \mathbb{R}^2$. Trouver et décrire géométriquement l'ensemble des vecteurs $\mathbf{b} = \begin{pmatrix} b_1 \\ b_2 \end{pmatrix}$ pour lesquels $A\mathbf{x} = \mathbf{b}$ est compatible.

> [!success]- Correction détaillée — Exercice 8
> On échelonne la matrice augmentée $(A \mid \mathbf{b})$ par $L_2 \leftarrow L_2 + 2L_1$ :
> $$\begin{pmatrix} -3 & 1 & \mid & b_1 \\ 6 & -2 & \mid & b_2 \end{pmatrix} \sim \begin{pmatrix} -3 & 1 & \mid & b_1 \\ 0 & 0 & \mid & b_2 + 2b_1 \end{pmatrix}$$
> Le système est compatible si et seulement si $b_2 + 2b_1 = 0 \iff b_2 = -2b_1$.
> Il n'est donc pas compatible pour tout $\mathbf{b} \in \mathbb{R}^2$ (par exemple $\mathbf{b} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ donne $0 = 2$).
> L'ensemble des $\mathbf{b}$ compatibles est la **droite passant par l'origine** :
> $$\left\{ \begin{pmatrix} b_1 \\ -2b_1 \end{pmatrix} \;\middle|\; b_1 \in \mathbb{R} \right\} = \operatorname{span}\left\{\begin{pmatrix} 1 \\ -2 \end{pmatrix}\right\}.$$

---

### Exercice 9 — Vrai / Faux & QCM style Examen `[HW1 Ex 10 & HW2 Ex 10]`
- [x] **Partie A — QCM** `[HW1 Ex 10]` :
  1. Pour quelle valeur de $h$ la matrice $\begin{pmatrix} 1 & -3 & \mid & h \\ -2 & 6 & \mid & -5 \end{pmatrix}$ est-elle la matrice augmentée d'un système compatible ?
     - [ ] $h = 5$ · [ ] $h = 5/2$ · [ ] $h \neq 5/2$ · [ ] $h = -5/2$
  2. Même question pour $\begin{pmatrix} 1 & h & \mid & 4 \\ 3 & 6 & \mid & 8 \end{pmatrix}$ :
     - [ ] $h = 2$ · [ ] $h = -2$ · [ ] $h \neq 2$ · [ ] $h \neq -2$

- [x] **Partie B — Vrai / Faux** *(justifier brièvement)* `[HW2 Ex 10]` :
  a) En appliquant différentes suites d'opérations élémentaires sur les lignes d'une matrice, on peut obtenir différentes formes échelonnées réduites (RREF).
  b) Une variable de base d'un système linéaire correspond à une colonne contenant un pivot.
  c) La dernière colonne d'une matrice augmentée peut être une colonne de pivot.
  d) Pour qu'un système soit compatible, chaque colonne doit contenir un pivot.

> [!success]- Correction détaillée — Exercice 9
> **Partie A (QCM) :**
> 1. $L_2 \leftarrow L_2 + 2L_1$ donne $(0\;\; 0 \mid 2h - 5)$. Compatible $\iff 2h - 5 = 0 \iff \mathbf{h = 5/2}$.
> 2. $L_2 \leftarrow L_2 - 3L_1$ donne $(0\;\; 6 - 3h \mid -4)$. Pour éviter $0 = -4$, il faut $6 - 3h \neq 0 \iff \mathbf{h \neq 2}$.
>
> **Partie B (Vrai / Faux) :**
> - **a) FAUX.** La forme échelonnée réduite (RREF) d'une matrice est **unique** (contrairement à la forme échelonnée simple EF, qui n'est pas unique).
> - **b) VRAI.** Par définition, les variables de base correspondent aux colonnes de pivots de la matrice des coefficients, et les variables libres aux colonnes sans pivot.
> - **c) VRAI.** La dernière colonne d'une matrice augmentée peut contenir un pivot — c'est précisément le cas où le système est **incompatible** (ligne $(0 \dots 0 \mid 1)$).
> - **d) FAUX.** Un système compatible peut avoir des variables libres (colonnes sans pivot dans $A$), et de plus il ne doit **pas** avoir de pivot dans la dernière colonne !
