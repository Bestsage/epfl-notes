---
title: "Série Condensée 4 — Déterminants, Espaces Vectoriels, Noyau & Image"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "5-6"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/determinants
  - theme/espaces-vectoriels
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Serie_Condensee_3_Matrices_Inverses|← Série Condensée 3]] · [[Serie_Condensee_5_Bases_Changement_Rang|Série Condensée 5 →]]

# Série Condensée 4 — Déterminants, Espaces Vectoriels, Noyau & Image

**Au planning :** fait · [[Suivi_Revisions|Suivi]]

> [!info] Couverture & Sélection (reste HW5 + tout HW6)
> - **Inclus (10 exercices)** : `HW5` Ex 3, 4, 7, 8+9 (combinés), 10+11 (condensé) · `HW6` Ex 2, 3, 4, 5, 6, 8, 9, 10.
> - **Skippés (redondants ou peu rentables)** : `HW5` Ex 5 & 6 (courtes preuves de cours), `HW6` Ex 1 (vérification mécanique des 10 axiomes d'espace vectoriel — le critère de sous-espace est mieux testé en Ex 5 et Ex 8), `HW6` Ex 7 (redondant avec `HW1` Ex 8 et `HW2` Ex 7).
> - *Note :* `HW6` Ex 8 & 9 reprennent `HW4` Ex 6 & 7 avec une question bonus sur le noyau — ils sont traités ici une seule fois !

---

### Exercice 1 — Calcul rapide de déterminants par propriétés `[HW5 Ex 3]`
- [x] Calculer les déterminants des 4 matrices suivantes en utilisant les propriétés du déterminant pour éviter les calculs longs :
$$A = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 4 & 1 \\ 1 & 3 & 1 \end{pmatrix}, \quad B = \begin{pmatrix} 2 & 4 & 6 \\ 0 & 4 & 1 \\ 1 & 3 & 1 \end{pmatrix}, \quad C = \begin{pmatrix} 0 & 4 & 1 \\ 1 & 2 & 3 \\ 1 & 3 & 1 \end{pmatrix}, \quad D = \begin{pmatrix} 1 & 6 & 4 \\ 0 & 4 & 1 \\ 1 & 3 & 1 \end{pmatrix}.$$

> [!success]- Correction détaillée — Exercice 1
> - **$\det(A)$** : on fait $L_3 \leftarrow L_3 - L_1$ (ne change pas le déterminant) :
>   $$\det(A) = \det\begin{pmatrix} 1 & 2 & 3 \\ 0 & 4 & 1 \\ 0 & 1 & -2 \end{pmatrix} = 1 \cdot (4(-2) - 1\cdot 1) = \mathbf{-9}.$$
> - **$\det(B)$** : $B$ est obtenue en multipliant la ligne 1 de $A$ par $2 \implies \det(B) = 2\det(A) = \mathbf{-18}$.
> - **$\det(C)$** : $C$ est obtenue en échangeant les lignes 1 et 2 de $A \implies \det(C) = -\det(A) = \mathbf{9}$.
> - **$\det(D)$** : $D$ est obtenue en faisant $L_1 \leftarrow L_1 + L_2$ sur $A \implies \det(D) = \det(A) = \mathbf{-9}$.

---

### Exercice 2 — Déterminant de Vandermonde ($3 \times 3$ et $4 \times 4$) `[HW5 Ex 4]`
- [x] Soient $a, b, c \in \mathbb{R}$ et $A = \begin{pmatrix} 1 & 1 & 1 \\ a & b & c \\ a^2 & b^2 & c^2 \end{pmatrix}$.
  1. Prouver que $\det(A) = (b - a)(c - a)(c - b)$. Pour quels triplets $(a, b, c)$ la matrice $A$ est-elle inversible ?
  2. Par la même méthode, trouver la formule analogue pour la matrice $4 \times 4$ :
     $$V_4 = \begin{pmatrix} 1 & 1 & 1 & 1 \\ a & b & c & d \\ a^2 & b^2 & c^2 & d^2 \\ a^3 & b^3 & c^3 & d^3 \end{pmatrix}.$$

> [!success]- Correction détaillée — Exercice 2
> 1. On applique $L_3 \leftarrow L_3 - aL_2$, puis $L_2 \leftarrow L_2 - aL_1$ (opérations de Type III, $\det$ inchangé) :
>    $$\det(A) = \det\begin{pmatrix} 1 & 1 & 1 \\ 0 & b - a & c - a \\ 0 & b(b - a) & c(c - a) \end{pmatrix} = (b - a)(c - a)\det\begin{pmatrix} 1 & 1 \\ b & c \end{pmatrix} = \mathbf{(b - a)(c - a)(c - b)}.$$
>    $A$ est inversible $\iff \det(A) \neq 0 \iff$ **$a, b, c$ sont deux à deux distincts** ($a \neq b$, $a \neq c$, $b \neq c$).
>
> 2. En appliquant $L_4 \leftarrow L_4 - aL_3$, $L_3 \leftarrow L_3 - aL_2$, $L_2 \leftarrow L_2 - aL_1$, on factorise $(b-a)(c-a)(d-a)$ et on se ramène au Vandermonde $3 \times 3$ en $(b, c, d)$ :
>    $$\det(V_4) = \mathbf{(b - a)(c - a)(d - a)(c - b)(d - b)(d - c)} = \prod_{1 \le i < j \le 4} (x_j - x_i).$$

---

### Exercice 3 — Preuves algébriques sur le déterminant `[HW5 Ex 7]`
- [x] Prouver les quatre propriétés suivantes :
  a) Si $A$ est inversible, alors $\det(A^{-1}) = \dfrac{1}{\det A}$.
  b) Si $A$ et $Q$ sont deux matrices $n \times n$ inversibles, alors $\det(Q A Q^{-1}) = \det A$.
  c) Si $U$ est une matrice $n \times n$ telle que $U^T U = I_n$, alors $\det(U) = \pm 1$.
  d) Si $A$ est carrée telle que $\det(A^3) = 0$, alors $A$ n'est pas inversible.

> [!success]- Correction détaillée — Exercice 3
> a) $A A^{-1} = I_n \implies \det(A)\det(A^{-1}) = \det(I_n) = 1 \implies \det(A^{-1}) = \dfrac{1}{\det A}$.
> b) $\det(QAQ^{-1}) = \det(Q)\det(A)\det(Q^{-1}) = \det(Q)\det(A)\dfrac{1}{\det Q} = \det(A)$.
> c) $1 = \det(I_n) = \det(U^T U) = \det(U^T)\det(U) = (\det U)^2 \implies \det(U) = \pm 1$.
> d) $0 = \det(A^3) = (\det A)^3 \implies \det(A) = 0 \implies A$ n'est pas inversible.

---

### Exercice 4 — Opérations de lignes & volume d'un parallélépipède `[HW5 Ex 8 & 9]`
- [x] a) Sachant que $\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = 7$, calculer :
$$t = \begin{vmatrix} a + d & b + e & c + f \\ d & e & f \\ g & h & i \end{vmatrix}, \qquad s = \begin{vmatrix} a & b & c \\ 2d + a & 2e + b & 2f + c \\ g & h & i \end{vmatrix}.$$
- [x] b) Calculer le volume du parallélépipède ayant un sommet à l'origine et ses sommets adjacents en $(1, 4, 0)$, $(-2, -5, 2)$ et $(-1, 2, -1)$.

> [!success]- Correction détaillée — Exercice 4
> a) - $t$ s'obtient par $L_1 \leftarrow L_1 + L_2 \implies \mathbf{t = 7}$.
>    - $s$ s'obtient par $L_2 \leftarrow 2L_2$ (multiplie le $\det$ par $2$) puis $L_2 \leftarrow L_2 + L_1$ (ne change pas le $\det$) $\implies \mathbf{s = 2 \times 7 = 14}$.
>
> b) Le volume vaut $\left|\det\begin{pmatrix} 1 & -2 & -1 \\ 4 & -5 & 2 \\ 0 & 2 & -1 \end{pmatrix}\right|$.
>    Par $L_2 \leftarrow L_2 - 4L_1$ :
>    $$\det\begin{pmatrix} 1 & -2 & -1 \\ 0 & 3 & 6 \\ 0 & 2 & -1 \end{pmatrix} = 1 \cdot (3(-1) - 6\cdot 2) = -15.$$
>    Donc le volume vaut $|-15| = \mathbf{15}$.

---

### Exercice 5 — Preuve théorique : image d'un sous-espace `[HW6 Ex 2]`
- [x] Soient $V$ et $W$ deux espaces vectoriels et $T : V \to W$ une transformation linéaire.
  Montrer que si $U \subset V$ est un sous-espace vectoriel de $V$, alors son image $T(U) = \{T(\mathbf{u}) \mid \mathbf{u} \in U\}$ est un sous-espace vectoriel de $W$.

> [!success]- Correction détaillée — Exercice 5
> On vérifie les **3 axiomes** d'un sous-espace vectoriel de $W$ :
> 1. **Élément nul** : comme $U$ est un sous-espace de $V$, $\mathbf{0}_V \in U$. Par linéarité, $\mathbf{0}_W = T(\mathbf{0}_V) \in T(U)$.
> 2. **Stabilité par addition** : soient $\mathbf{w}_1, \mathbf{w}_2 \in T(U)$. Il existe $\mathbf{u}_1, \mathbf{u}_2 \in U$ tels que $\mathbf{w}_1 = T(\mathbf{u}_1)$ et $\mathbf{w}_2 = T(\mathbf{u}_2)$. Comme $U$ est stable par addition, $\mathbf{u}_1 + \mathbf{u}_2 \in U$, donc par linéarité :
>    $$\mathbf{w}_1 + \mathbf{w}_2 = T(\mathbf{u}_1) + T(\mathbf{u}_2) = T(\mathbf{u}_1 + \mathbf{u}_2) \in T(U).$$
> 3. **Stabilité par multiplication scalaire** : soient $\mathbf{w} = T(\mathbf{u}) \in T(U)$ ($\mathbf{u} \in U$) et $\lambda \in \mathbb{R}$. Alors $\lambda \mathbf{u} \in U$, donc :
>    $$\lambda \mathbf{w} = \lambda T(\mathbf{u}) = T(\lambda \mathbf{u}) \in T(U).$$
> Donc $T(U)$ est bien un sous-espace vectoriel de $W$.

---

### Exercice 6 — Appartenance à $\operatorname{Im}(A)$ et $\operatorname{Ker}(A)$ `[HW6 Ex 3]`
- [x] Soient $\mathbf{w} = \begin{pmatrix} 2 \\ 1 \\ 2 \end{pmatrix}$ et $A = \begin{pmatrix} 1 & 3 & -5/2 \\ -3 & -2 & 4 \\ 2 & 4 & -4 \end{pmatrix}$.
  Déterminer si $\mathbf{w} \in \operatorname{Im}(A)$ et si $\mathbf{w} \in \operatorname{Ker}(A)$.

> [!success]- Correction détaillée — Exercice 6
> - **Test pour $\operatorname{Ker}(A)$** (calcul direct $A\mathbf{w} \stackrel{?}{=} \mathbf{0}$) :
>   $$A\mathbf{w} = \begin{pmatrix} 2 + 3 - 5 \\ -6 - 2 + 8 \\ 4 + 4 - 8 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} \implies \mathbf{w \in \operatorname{Ker}(A)}.$$
> - **Test pour $\operatorname{Im}(A)$** (le système $A\mathbf{x} = \mathbf{w}$ est-il compatible ?) :
>   $$\operatorname{RREF}(A \mid \mathbf{w}) = \begin{pmatrix} 1 & 0 & -1 & \mid & -1 \\ 0 & 1 & -1/2 & \mid & 1 \\ 0 & 0 & 0 & \mid & 0 \end{pmatrix}$$
>   Pas de ligne contradictoire (par exemple $\mathbf{x} = \begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}$ vérifie $A\mathbf{x} = \mathbf{w}$) $\implies \mathbf{w \in \operatorname{Im}(A)}$.

---

### Exercice 7 — Noyau, Image & inversibilité à paramètre `[HW6 Ex 4]`
- [x] Soit $A = \begin{pmatrix} 1 & a - 1 \\ a & 6 \end{pmatrix}$, où $a \in \mathbb{R}$.
  Déterminer $\operatorname{Ker}(A)$ et $\operatorname{Im}(A)$ en fonction de la valeur du paramètre $a$. Pour quelles valeurs de $a$ la matrice $A$ est-elle inversible ?

> [!success]- Correction détaillée — Exercice 7
> On calcule $\det(A) = 6 - a(a - 1) = -a^2 + a + 6 = -(a - 3)(a + 2)$.
> - **Cas 1 : $a \notin \{-2, 3\}$** : $\det(A) \neq 0$, donc **$A$ est inversible**. On a immédiatement :
>   $$\operatorname{Ker}(A) = \{\mathbf{0}\}, \qquad \operatorname{Im}(A) = \mathbb{R}^2.$$
> - **Cas 2 : $a = -2$** : $A = \begin{pmatrix} 1 & -3 \\ -2 & 6 \end{pmatrix}$ (non inversible).
>   - $\operatorname{Im}(A) = \operatorname{span}\left\{\begin{pmatrix} 1 \\ -2 \end{pmatrix}\right\}$.
>   - $x_1 - 3x_2 = 0 \implies \operatorname{Ker}(A) = \operatorname{span}\left\{\begin{pmatrix} 3 \\ 1 \end{pmatrix}\right\}$.
> - **Cas 3 : $a = 3$** : $A = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$ (non inversible).
>   - $\operatorname{Im}(A) = \operatorname{span}\left\{\begin{pmatrix} 1 \\ 3 \end{pmatrix}\right\}$.
>   - $x_1 + 2x_2 = 0 \implies \operatorname{Ker}(A) = \operatorname{span}\left\{\begin{pmatrix} 2 \\ -1 \end{pmatrix}\right\}$.

---

### Exercice 8 — Sous-espaces & Span dans les polynômes `[HW6 Ex 5 & 6]`
- [x] a) Parmi les sous-ensembles suivants de $\mathbb{R}[x]_{\le 2}$, lesquels sont des sous-espaces vectoriels de $\mathbb{R}[x]_{\le 2}$ ?
  - $E_1 = \{p(t) = a_0 + a_1 t + a_2 t^2 \mid a_0 = a_2^2\}$
  - $E_2 = \{p(t) = a_0 + a_1 t + a_2 t^2 \mid p(0) = 1\}$
  - $E_3 = \{p(t) = a_0 + a_1 t + a_2 t^2 \mid p(0) = p(1)\}$
  - $E_4 = \{p(t) = a_0 + a_1 t + a_2 t^2 \mid a_0 = a_1 = a_2\}$

- [x] b) Soient $p_1(t) = 1 - t$, $p_2(t) = t^3$, $p_3(t) = t^2 - t + 1$ dans $\mathbb{R}[t]$.
  Le polynôme $q(t) = t^3 - 2t + 1$ appartient-il à $\operatorname{Span}\{p_1(t), p_2(t), p_3(t)\}$ ?

> [!success]- Correction détaillée — Exercice 8
> a) - **$E_1$ : NON.** Non stable par multiplication scalaire : $p(t) = 1 + t^2 \in E_1$ ($a_0 = 1 = 1^2$), mais $2p(t) = 2 + 2t^2 \notin E_1$ car $2 \neq 2^2 = 4$.
>    - **$E_2$ : NON.** Le polynôme nul $0$ n'est pas dans $E_2$ car $0(0) = 0 \neq 1$.
>    - **$E_3$ : OUI.** $0(0) = 0(1) = 0$ ; si $p(0) = p(1)$ et $q(0) = q(1)$, alors $(p+q)(0) = (p+q)(1)$ et $(\lambda p)(0) = (\lambda p)(1)$.
>    - **$E_4$ : OUI.** $E_4 = \{a_0(1 + t + t^2) \mid a_0 \in \mathbb{R}\} = \operatorname{Span}\{1 + t + t^2\}$.
>
> b) On écrit $c_1 p_1(t) + c_2 p_2(t) + c_3 p_3(t) = q(t)$ et on identifie les coefficients de $(1, t, t^2, t^3)$ :
>    $$\begin{cases} c_1 + c_3 = 1 & (1) \\ -c_1 - c_3 = -2 & (t) \\ c_3 = 0 & (t^2) \\ c_2 = 1 & (t^3) \end{cases}$$
>    Les deux premières équations donnent $c_1 + c_3 = 1$ et $c_1 + c_3 = 2$ : **contradiction** !
>    Donc **$q(t) \notin \operatorname{Span}\{p_1, p_2, p_3\}$**.

---

### Exercice 9 — Transformations linéaires sur $\mathbb{M}_{2\times 2}(\mathbb{R})$ `[HW6 Ex 8 & 9 (= HW4 Ex 6 & 7)]`
- [x] **Partie A** `[HW6 Ex 8]` — Soit $T : \mathbb{M}_{2\times 2}(\mathbb{R}) \to \mathbb{M}_{2\times 2}(\mathbb{R})$ définie par $T(A) = A + A^T$.
  1. $T$ est-elle linéaire ?
  2. $T$ est-elle surjective ?
  3. $T$ est-elle injective ?
  4. Déterminer l'ensemble $W = \{A \in \mathbb{M}_{2\times 2}(\mathbb{R}) \mid T(A) = 0\}$ et montrer que c'est un sous-espace vectoriel de $\mathbb{M}_{2\times 2}(\mathbb{R})$.

- [x] **Partie B** `[HW6 Ex 9]` — Soit $h \in \mathbb{R}$ et $D = \begin{pmatrix} 1 & -2 \\ 2 & h \end{pmatrix}$. On définit $T : \mathbb{M}_{2\times 2}(\mathbb{R}) \to \mathbb{M}_{2\times 2}(\mathbb{R})$ par $T(A) = D \cdot A$.
  1. Déterminer si $T$ est linéaire (discuter selon $h$ si nécessaire).
  2. Déterminer si $T$ est surjective selon $h$.
  3. Déterminer si $T$ est injective selon $h$.

> [!success]- Correction détaillée — Exercice 9
> **Partie A :**
> 1. **Linéaire** : $T(A + B) = (A+B) + (A+B)^T = (A+A^T) + (B+B^T) = T(A) + T(B)$, et $T(\lambda A) = \lambda A + (\lambda A)^T = \lambda T(A)$.
> 2. **Non surjective** : pour toute matrice $A$, $T(A)^T = (A + A^T)^T = A^T + A = T(A)$, donc toute matrice dans $\operatorname{Im}(T)$ est **symétrique**. Une matrice non symétrique comme $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ n'a aucun antécédent.
> 3. **Non injective** : $T\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} = T(0)$, donc $\operatorname{Ker}(T) \neq \{0\}$.
> 4. $T(A) = 0 \iff A^T = -A$ (matrices **antisymétriques**), donc :
>    $$W = \left\{\begin{pmatrix} 0 & b \\ -b & 0 \end{pmatrix} \;\middle|\; b \in \mathbb{R}\right\} = \operatorname{Span}\left\{\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}\right\}.$$
>    Comme $W = \operatorname{Ker}(T)$ (ou en vérifiant les 3 axiomes : $0 \in W$, stabilité par somme et produit par scalaire), $W$ est un sous-espace vectoriel de $\mathbb{M}_{2\times 2}(\mathbb{R})$.
>
> **Partie B :**
> 1. **Linéaire pour tout $h \in \mathbb{R}$** : $D(A + B) = DA + DB$ et $D(\lambda A) = \lambda(DA)$.
> 2. On calcule $\det(D) = h + 4$.
>    - **Si $h \neq -4$** : $D$ est inversible. Pour toute $B \in \mathbb{M}_{2\times 2}(\mathbb{R})$, l'équation $DA = B$ admet l'**unique** solution $A = D^{-1}B$. Donc $T$ est **bijective** (à la fois **surjective** et **injective**).
>    - **Si $h = -4$** : $D = \begin{pmatrix} 1 & -2 \\ 2 & -4 \end{pmatrix}$ n'est pas inversible (ligne 2 $= 2 \times$ ligne 1).
>      - **Non surjective** : pour tout $A$, la ligne 2 de $DA$ est $2 \times$ sa ligne 1, donc $I_2 \notin \operatorname{Im}(T)$.
>      - **Non injective** : $A = \begin{pmatrix} 2 & 0 \\ 1 & 0 \end{pmatrix} \neq 0$ vérifie $DA = 0$, donc $\operatorname{Ker}(T) \neq \{0\}$.

---

### Exercice 10 — Vrai / Faux : Déterminants & Espaces Vectoriels `[HW5 Ex 10-11 & HW6 Ex 10]`
- [x] Indiquer si chaque affirmation est Vraie ou Fausse et justifier brièvement :
  a) Si une matrice carrée $B$ est obtenue à partir de $A$ en échangeant deux lignes, alors $\det(B) = \det(A)$.
  b) Si les colonnes de $A$ sont linéairement dépendantes, alors $\det(A) = 0$.
  c) Le déterminant de $A$ est toujours égal au produit des éléments diagonaux de $A$.
  d) Si $A$ est carrée telle que $\det(A^{13}) = 0$, alors $A$ est inversible.
  e) Pour toute matrice carrée $A$, $\det(A^T) = -\det(A)$.
  f) Pour $A \in \mathbb{M}_{n\times n}$ et $k \in \mathbb{R}$, on a $\det(kA) = k^n \det(A)$.
  g) Soient $V$ un espace vectoriel et $H$ un sous-espace vectoriel de $V$. Alors $V$ est un sous-espace de lui-même, et $H$ est un espace vectoriel.
  h) Si $H$ est un sous-ensemble d'un espace vectoriel $V$ tel que $\mathbf{0}_V \in H$, alors $H$ est un sous-espace vectoriel de $V$.
  i) Une matrice carrée $A$ est inversible si et seulement si $\operatorname{Ker}(A) = \{\mathbf{0}\}$.
  j) Le noyau d'une matrice $A$ n'est pas nécessairement un espace vectoriel.

> [!success]- Correction détaillée — Exercice 10
> - **a) FAUX.** Échanger deux lignes change le signe : $\det(B) = -\det(A)$.
> - **b) VRAI.** Colonnes liées $\iff A$ non inversible $\iff \det(A) = 0$.
> - **c) FAUX.** C'est vrai uniquement pour les matrices **triangulaires** (supérieures, inférieures ou diagonales). Contre-exemple : $\det\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = -1 \neq 0$.
> - **d) FAUX.** $\det(A^{13}) = (\det A)^{13} = 0 \implies \det(A) = 0 \implies A$ n'est **pas** inversible.
> - **e) FAUX.** $\det(A^T) = \det(A)$ (pas de signe moins).
> - **f) VRAI.** Chacune des $n$ lignes est multipliée par $k$.
> - **g) VRAI.** Par définition d'un sous-espace vectoriel.
> - **h) FAUX.** Il faut aussi la stabilité par addition et par multiplication scalaire. Contre-exemple : $H = \{\mathbf{0}, \mathbf{e}_1\} \subset \mathbb{R}^2$.
> - **i) VRAI.** Théorème des matrices inversibles (IMT) : $A\mathbf{x} = \mathbf{0}$ n'a que la solution triviale $\iff A$ est inversible.
> - **j) FAUX.** $\operatorname{Ker}(A) = \operatorname{Nul}(A)$ est **toujours** un sous-espace vectoriel de $\mathbb{R}^n$, donc un espace vectoriel.
