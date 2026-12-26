---
title: "Série Condensée 2 — Span, Indépendance Linéaire & Transformations Linéaires"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "2-3"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/independance-lineaire
  - theme/transformations-lineaires
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Serie_Condensee_1_Systemes_Gauss|← Série Condensée 1]] · [[Serie_Condensee_3_Matrices_Inverses|Série Condensée 3 →]]

# Série Condensée 2 — Span, Indépendance Linéaire & Transformations Linéaires

**Au planning :** fait · [[Suivi_Revisions|Suivi]]

> [!info] Couverture & Sélection (fin HW2 + tout HW3)
> - **Inclus (9 exercices)** : `HW2` Ex 3, 4, 7, 8+9 (condensé) · `HW3` Ex 1, 2, 3, 4 (B, C), 5+6 (condensé), 7, 8.
> - **Skippés (redondants ou trop basiques)** : `HW2` Ex 5 (redondant avec `HW1` Ex 8), `HW2` Ex 11 (QCM trivial), `HW3` Ex 4A (redondant avec 4B/4C), `HW3` Ex 9 (redondant avec `HW1` Ex 8), `HW3` Ex 10 (redondant avec `HW3` Ex 3–4).

---

### Exercice 1 — Indépendance linéaire & famille génératrice `[HW2 Ex 3]`
- [x] Les trois vecteurs suivants sont-ils linéairement indépendants ? Engendrent-ils tout $\mathbb{R}^3$ (pour a et b) ou tout $\mathbb{R}^2$ (pour c) ?
  a) $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 2 \\ 1 \end{pmatrix},\; \mathbf{v}_2 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix},\; \mathbf{v}_3 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}$
  b) $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix},\; \mathbf{v}_2 = \begin{pmatrix} -1 \\ -1 \\ 0 \end{pmatrix},\; \mathbf{v}_3 = \begin{pmatrix} 1 \\ 2 \\ 3 \end{pmatrix}$
  c) $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 1 \end{pmatrix},\; \mathbf{v}_2 = \begin{pmatrix} 3 \\ 1 \end{pmatrix},\; \mathbf{v}_3 = \begin{pmatrix} 2 \\ 7 \end{pmatrix}$

> [!success]- Correction détaillée — Exercice 1
> a) $\operatorname{RREF}\begin{pmatrix} 1 & 1 & 0 \\ 2 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix} = I_3$. Un pivot dans chaque colonne et chaque ligne $\implies$ **linéairement indépendants** ET **engendrent $\mathbb{R}^3$**.
> b) On remarque immédiatement $\mathbf{v}_2 = -\mathbf{v}_1$, donc ils sont **linéairement dépendants**. La matrice $3\times 3$ formée de ces colonnes n'a donc que 2 pivots (il en faudrait 3) : ils **n'engendrent pas $\mathbb{R}^3$** (ils engendrent un plan).
> c) 3 vecteurs dans $\mathbb{R}^2$ ($3 > 2$) $\implies$ automatiquement **linéairement dépendants**. Cependant $\mathbf{v}_1$ et $\mathbf{v}_2$ ne sont pas colinéaires ($\operatorname{RREF} = \begin{pmatrix} 1 & 0 & 19/2 \\ 0 & 1 & -5/2 \end{pmatrix}$, un pivot dans chaque ligne) $\implies$ ils **engendrent $\mathbb{R}^2$**.

---

### Exercice 2 — Déduire la RREF à partir de propriétés théoriques `[HW2 Ex 4]`
- [x] Décrire la forme échelonnée réduite (RREF) de $A$ dans chacun des cas suivants :
  a) $A$ est une matrice $3 \times 3$ dont les colonnes sont linéairement indépendantes.
  b) $A = (\mathbf{a}_1\;\; \mathbf{a}_2)$ est une matrice $4 \times 2$ où $\mathbf{a}_2$ n'est pas un multiple de $\mathbf{a}_1$ (et $\mathbf{a}_1 \neq \mathbf{0}$).
  c) $A = (\mathbf{a}_1\;\; \mathbf{a}_2\;\; \mathbf{a}_3)$ est une matrice $4 \times 3$ telle que $\mathbf{a}_1, \mathbf{a}_2$ sont linéairement indépendants et $\mathbf{a}_3$ n'est pas combinaison linéaire de $\mathbf{a}_1$ et $\mathbf{a}_2$.

> [!success]- Correction détaillée — Exercice 2
> a) Colonnes libres $\iff$ un pivot dans chaque colonne. Pour une $3 \times 3$, cela donne l'identité :
>    $$\operatorname{RREF}(A) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$
> b) Les 2 colonnes sont linéairement indépendantes (donc 2 pivots dans les 2 colonnes) :
>    $$\operatorname{RREF}(A) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 0 & 0 \\ 0 & 0 \end{pmatrix}$$
> c) Les 3 colonnes sont linéairement indépendantes (donc 3 pivots dans les 3 colonnes) :
>    $$\operatorname{RREF}(A) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{pmatrix}$$

---

### Exercice 3 — Géométrie du Span & appartenance `[HW2 Ex 7]`
- [x] Soient $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 1 \\ -2 \end{pmatrix}$ et $\mathbf{v}_2 = \begin{pmatrix} -2 \\ 3 \\ 0 \end{pmatrix}$.
  a) Donner une interprétation géométrique de $\operatorname{span}\{\mathbf{v}_1, \mathbf{v}_2\}$.
  b) Le vecteur $\mathbf{b} = \begin{pmatrix} 1 \\ 1 \\ 2 \end{pmatrix}$ appartient-il à $\operatorname{span}\{\mathbf{v}_1, \mathbf{v}_2\}$ ?

> [!success]- Correction détaillée — Exercice 3
> a) $\mathbf{v}_1$ et $\mathbf{v}_2$ ne sont pas colinéaires (linéairement indépendants), donc $\operatorname{span}\{\mathbf{v}_1, \mathbf{v}_2\}$ est un **plan dans $\mathbb{R}^3$ passant par l'origine**.
> b) On résout $x_1\mathbf{v}_1 + x_2\mathbf{v}_2 = \mathbf{b}$ :
>    $$\begin{pmatrix} 1 & -2 & \mid & 1 \\ 1 & 3 & \mid & 1 \\ -2 & 0 & \mid & 2 \end{pmatrix} \sim \begin{pmatrix} 1 & 0 & \mid & 0 \\ 0 & 1 & \mid & 0 \\ 0 & 0 & \mid & 1 \end{pmatrix}$$
>    (En effet, la 3ᵉ ligne impose $-2x_1 = 2 \implies x_1 = -1$, puis la 1ʳᵉ donne $x_2 = -1$, mais la 2ᵉ donne $-1 - 3 = -4 \neq 1$.)
>    Le système est incompatible $\implies$ **$\mathbf{b} \notin \operatorname{span}\{\mathbf{v}_1, \mathbf{v}_2\}$**.

---

### Exercice 4 — Reconnaître une transformation linéaire & matrice standard `[HW3 Ex 1]`
- [x] Déterminer lesquelles des transformations suivantes sont linéaires et écrire leur matrice standard lorsque c'est possible :
  a) $T : \mathbb{R} \to \mathbb{R},\; x \mapsto \sin x$
  b) $T : \mathbb{R} \to \mathbb{R}^2,\; x \mapsto (x, x^2)$
  c) $T : \mathbb{R}^2 \to \mathbb{R}^2,\; (x, y) \mapsto (x + y,\; 2x - 3y)$
  d) $T : \mathbb{R}^3 \to \mathbb{R}^2,\; (x, y, z) \mapsto (2x - z,\; x + y)$
  e) $T : \mathbb{R}^4 \to \mathbb{R}^2,\; (x, y, z, u) \mapsto (2x + u,\; y - z + 1)$

> [!success]- Correction détaillée — Exercice 4
> - **a) Non linéaire** : $T(2 \cdot \frac{\pi}{2}) = \sin(\pi) = 0 \neq 2\sin(\frac{\pi}{2}) = 2$.
> - **b) Non linéaire** : $T(2) = (2, 4) \neq 2T(1) = (2, 2)$.
> - **c) Linéaire**, de matrice standard $A = \begin{pmatrix} 1 & 1 \\ 2 & -3 \end{pmatrix}$.
> - **d) Linéaire**, de matrice standard $A = \begin{pmatrix} 2 & 0 & -1 \\ 1 & 1 & 0 \end{pmatrix}$.
> - **e) Non linéaire** : $T(0, 0, 0, 0) = (0, 1) \neq (0, 0)$ (une application linéaire envoie toujours $\mathbf{0}$ sur $\mathbf{0}$).

---

### Exercice 5 — Rotation dans le plan $\mathbb{R}^2$ `[HW3 Ex 2]`
- [x] Décrire géométriquement la transformation linéaire $T : \mathbb{R}^2 \to \mathbb{R}^2$ donnée par $T(\mathbf{u}) = A\mathbf{u}$, où :
$$A = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}.$$
*Indice : calculer les images de $\mathbf{e}_1 = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ et $\mathbf{e}_2 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$.*

> [!success]- Correction détaillée — Exercice 5
> On a $T(\mathbf{e}_1) = \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix}$ et $T(\mathbf{e}_2) = \begin{pmatrix} -\sin\theta \\ \cos\theta \end{pmatrix} = \begin{pmatrix} \cos(\theta + \frac{\pi}{2}) \\ \sin(\theta + \frac{\pi}{2}) \end{pmatrix}$.
> Les deux vecteurs de la base canonique subissent une rotation d'angle $\theta$ dans le sens trigonométrique (antihoraire) autour de l'origine. Par linéarité, $T$ est la **rotation de centre $O$ et d'angle $\theta$ (sens antihoraire)** dans $\mathbb{R}^2$.

---

### Exercice 6 — Injectivité, surjectivité, bijectivité `[HW3 Ex 3 & 4 B, C]`
- [x] a) Calculer la matrice standard de $T : \mathbb{R}^4 \to \mathbb{R}^3$ définie par :
$$T\begin{pmatrix} x \\ y \\ z \\ u \end{pmatrix} = \begin{pmatrix} x + 3y + 5z + 7u \\ -x + 3y \\ x + 2y + 3z + 7u \end{pmatrix}$$
et déterminer si $T$ est injective, surjective, bijective.
- [x] b) Même question (injective / surjective / bijective) pour les transformations linéaires associées aux matrices :
$$B = \begin{pmatrix} 1 & 1 & 1 & 1 \\ 2 & 2 & 3 & 4 \\ 2 & 2 & 2 & 2 \\ 0 & 0 & 1 & 2 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 4 & 5 & 0 & 9 \\ 2 & 3 & 5 & 1 & 8 \\ 3 & 1 & 4 & 6 & 7 \\ 1 & 0 & 1 & 0 & 1 \end{pmatrix}.$$

> [!success]- Correction détaillée — Exercice 6
> **Rappel clé** : pour $T(\mathbf{x}) = M\mathbf{x}$ ($m \times n$) :
> - **Injective** $\iff$ un pivot dans chaque **colonne** ($n$ pivots).
> - **Surjective** $\iff$ un pivot dans chaque **ligne** ($m$ pivots).
>
> a) $A = \begin{pmatrix} 1 & 3 & 5 & 7 \\ -1 & 3 & 0 & 0 \\ 1 & 2 & 3 & 7 \end{pmatrix} \xrightarrow{\text{RREF}} \begin{pmatrix} 1 & 0 & 0 & 6 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & -1 \end{pmatrix}$.
>    Il y a **3 pivots** (sur 3 lignes et 4 colonnes) :
>    - **Non injective** (colonne 4 sans pivot ; impossible de toute façon de $\mathbb{R}^4 \to \mathbb{R}^3$).
>    - **Surjective** (un pivot dans chacune des 3 lignes).
>    - **Non bijective**.
>
> b) **Matrice $B$** ($4 \times 4$) : $\operatorname{RREF}(B) = \begin{pmatrix} 1 & 1 & 0 & -1 \\ 0 & 0 & 1 & 2 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix}$.
>    Seulement **2 pivots** $\implies$ **ni injective, ni surjective, ni bijective**.
>
>    **Matrice $C$** ($4 \times 5$) : $\operatorname{RREF}(C) = \begin{pmatrix} 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}$.
>    **4 pivots** (un dans chaque ligne, mais pas dans la colonne 3) $\implies$ **surjective, non injective, non bijective**.

---

### Exercice 7 — Vrai / Faux : Indépendance linéaire `[HW2 Ex 8 & 9 sélection]`
- [x] Indiquer si chaque affirmation est Vraie ou Fausse et justifier brièvement :
  a) Si l'équation $A\mathbf{x} = \mathbf{0}$ admet la solution triviale, alors les colonnes de $A$ sont linéairement indépendantes.
  b) Si $A$ a des colonnes linéairement dépendantes, alors $A\mathbf{x} = \mathbf{0}$ admet une solution non triviale.
  c) Les colonnes de toute matrice $4 \times 5$ sont linéairement dépendantes.
  d) Deux vecteurs sont linéairement dépendants si et seulement s'ils appartiennent tous deux à une même droite passant par l'origine.
  e) Si $m < n$, tout ensemble de $m$ vecteurs de $\mathbb{R}^n$ est linéairement indépendant.
  f) Si $\mathbf{x}$ est une solution non triviale de $A\mathbf{x} = \mathbf{0}$, alors aucune coordonnée de $\mathbf{x}$ n'est égale à $0$.

> [!success]- Correction détaillée — Exercice 7
> - **a) FAUX.** $A\mathbf{x} = \mathbf{0}$ admet *toujours* la solution triviale $\mathbf{x} = \mathbf{0}$ ! Il faut qu'elle soit la **seule** solution.
> - **b) VRAI.** Par définition de la dépendance linéaire des colonnes.
> - **c) VRAI.** 5 vecteurs dans $\mathbb{R}^4$ ($5 > 4$) sont toujours linéairement dépendants (au plus 4 pivots, donc au moins 1 variable libre).
> - **d) VRAI.** Deux vecteurs sont liés $\iff$ l'un est multiple de l'autre (si l'un est nul, il est sur toute droite passant par l'origine).
> - **e) FAUX.** Contre-exemple : $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$ et $\mathbf{v}_2 = \begin{pmatrix} 2 \\ 0 \\ 0 \end{pmatrix}$ ($m=2 < n=3$) sont liés.
> - **f) FAUX.** "Non triviale" signifie $\mathbf{x} \neq \mathbf{0}$, donc **au moins une** coordonnée est non nulle (les autres peuvent valoir $0$, ex. $\mathbf{x} = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$).

---

### Exercice 8 — Vrai / Faux : Transformations linéaires `[HW3 Ex 5 & 6 sélection]`
- [x] Indiquer si chaque affirmation est Vraie ou Fausse et justifier brièvement :
  a) Pour une matrice $m \times n$, l'image de $\mathbf{x} \mapsto A\mathbf{x}$ est contenue dans $\mathbb{R}^n$.
  b) Toute transformation linéaire $T : \mathbb{R}^m \to \mathbb{R}^n$ est donnée par la multiplication à gauche par une matrice réelle.
  c) La fonction $f : \mathbb{R} \to \mathbb{R}$ définie par $f(x) = mx^2 + b$ est linéaire pour $b = 0$.
  d) Si $\{\mathbf{v}_1, \mathbf{v}_2\}$ est libre dans $\mathbb{R}^n$ et $T : \mathbb{R}^n \to \mathbb{R}^m$ est linéaire, alors $\{T(\mathbf{v}_1), T(\mathbf{v}_2)\}$ est libre dans $\mathbb{R}^m$.
  e) Si $\{\mathbf{v}_1, \mathbf{v}_2\}$ est liée dans $\mathbb{R}^n$ et $T : \mathbb{R}^n \to \mathbb{R}^m$ est linéaire, alors $\{T(\mathbf{v}_1), T(\mathbf{v}_2)\}$ est liée dans $\mathbb{R}^m$.
  f) Soit $T : \mathbb{R}^n \to \mathbb{R}^m$ linéaire. Si $\mathbf{v}_1, \dots, \mathbf{v}_k$ engendrent $\mathbb{R}^n$ et $T(\mathbf{v}_j) = \mathbf{0}$ pour tout $j$, alors $T(\mathbf{v}) = \mathbf{0}$ pour tout $\mathbf{v} \in \mathbb{R}^n$.
  g) Si $T : \mathbb{R}^n \to \mathbb{R}^m$ vérifie $T(\mathbf{0}) = \mathbf{0}$, alors $T$ est linéaire.

> [!success]- Correction détaillée — Exercice 8
> - **a) FAUX.** Le domaine est $\mathbb{R}^n$, le codomaine (et l'image) est dans **$\mathbb{R}^m$**.
> - **b) VRAI.** C'est la matrice standard $A = (T(\mathbf{e}_1)\; \dots\; T(\mathbf{e}_m))$ de taille $n \times m$.
> - **c) FAUX** (sauf si $m = 0$). Pour $m \neq 0$, $f(x) = mx^2$ n'est pas linéaire.
> - **d) FAUX.** Contre-exemple : $T = 0$ (transformation nulle), alors $T(\mathbf{v}_1) = T(\mathbf{v}_2) = \mathbf{0}$ est liée. (Ce serait vrai si $T$ est **injective**.)
> - **e) VRAI.** Si $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{0}$ avec $(c_1, c_2) \neq (0, 0)$, par linéarité $c_1 T(\mathbf{v}_1) + c_2 T(\mathbf{v}_2) = T(\mathbf{0}) = \mathbf{0}$.
> - **f) VRAI.** Tout $\mathbf{v} \in \mathbb{R}^n$ s'écrit $\sum c_j \mathbf{v}_j$, donc $T(\mathbf{v}) = \sum c_j T(\mathbf{v}_j) = \mathbf{0}$.
> - **g) FAUX.** Condition nécessaire mais **non suffisante** ! Contre-exemple : $T(x) = x^2$ vérifie $T(0) = 0$ mais n'est pas linéaire.

---

### Exercice 9 — QCM style Examen `[HW3 Ex 7 & 8]`
- [x] **QCM 1** `[HW3 Ex 7]` — Soient $\mathbf{v}_1 = \begin{pmatrix} 1 \\ 3 \\ -2 \end{pmatrix}$, $\mathbf{v}_2 = \begin{pmatrix} -2 \\ -6 \\ 4 \end{pmatrix}$, $\mathbf{v}_3 = \begin{pmatrix} 1 \\ 2 \\ h \end{pmatrix}$. Laquelle (ou lesquelles) des affirmations suivantes est vraie ?
  - [ ] $\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$ est linéairement indépendant pour $h = -2$.
  - [ ] $\mathbf{v}_2$ dépend linéairement de $\mathbf{v}_1$ et $\mathbf{v}_3$ pour $h \neq 2$.
  - [ ] $\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$ est linéairement indépendant pour $h \neq -2$.
  - [ ] $\mathbf{v}_3$ dépend linéairement de $\mathbf{v}_1$ et $\mathbf{v}_2$ pour $h = 2$.

- [x] **QCM 2** `[HW3 Ex 8]` :
  a) Combien de colonnes de pivots une matrice $7 \times 5$ doit-elle avoir pour que ses colonnes soient linéairement indépendantes ?
     - [ ] Moins de 5 · [ ] Exactement 5 · [ ] Exactement 7 · [ ] Entre 5 et 7
  b) Combien de colonnes de pivots une matrice $5 \times 7$ doit-elle avoir pour que ses colonnes engendrent $\mathbb{R}^5$ ?
     - [ ] Moins de 5 · [ ] Exactement 5 · [ ] Exactement 7 · [ ] Entre 5 et 7
  c) La transformation linéaire du plan $\mathbb{R}^2$ donnée par $\begin{pmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}$ est :
     - [ ] une rotation · [ ] une translation · [ ] une projection orthogonale · [ ] une homothétie

> [!success]- Correction détaillée — Exercice 9
> **QCM 1 :** On remarque immédiatement que $\mathbf{v}_2 = -2\mathbf{v}_1$ ! Donc la famille $\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$ n'est **jamais** libre (quelle que soit $h$). De plus $\mathbf{v}_2 = -2\mathbf{v}_1 + 0\cdot\mathbf{v}_3$ dépend linéairement de $\mathbf{v}_1$ et $\mathbf{v}_3$ pour **tout** $h$ (en particulier pour $h \neq 2$). Par contre $\mathbf{v}_3$ n'est jamais multiple de $\mathbf{v}_1$ (car $1/1 \neq 2/3$).
> $\implies$ **Réponse : 2ᵉ case** ($\mathbf{v}_2$ dépend linéairement de $\mathbf{v}_1$ et $\mathbf{v}_3$ pour $h \neq 2$).
>
> **QCM 2 :**
> - a) **Exactement 5** (un pivot dans chacune des 5 colonnes).
> - b) **Exactement 5** (un pivot dans chacune des 5 lignes).
> - c) **Une projection orthogonale** (sur la droite $y = x$ : $A^2 = A$ et $A^T = A$).
