---
title: "Série Condensée 3 — Produit Matriciel, Inverse & Matrices Élémentaires"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "4-5"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/matrices
  - theme/inverse
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Serie_Condensee_2_Span_Independance_Transformations|← Série Condensée 2]] · [[Serie_Condensee_4_Determinants_Espaces_Vectoriels|Série Condensée 4 →]]

# Série Condensée 3 — Produit Matriciel, Inverse & Matrices Élémentaires

**Au planning :** fait · [[Suivi_Revisions|Suivi]]

> [!info] Couverture & Sélection (HW4 + début HW5)
> - **Inclus (7 exercices)** : `HW4` Ex 1, 2, 3, 8, 9+10+11 (condensé), 12 (a, b, c, e, f, g) · `HW5` Ex 2.
> - **Skippés (redondants ou déplacés)** : `HW4` Ex 4 (remplacé par `HW5` Ex 2 qui couvre matrices élémentaires + inverses + déterminants), `HW4` Ex 5 (calcul direct $MN=MT$, déjà illustré par Ex 1a), `HW4` Ex 6 & 7 (doublons exacts de `HW6` Ex 8 & 9, placés en **Série Condensée 4**), `HW4` Ex 12d (trivial), `HW5` Ex 1 (preuves élémentaires de distributivité).

---

### Exercice 1 — Diviseurs de zéro, commutation & matrice nilpotente `[HW4 Ex 1]`
- [x] a) Soit $A = \begin{pmatrix} 1 & 2 \\ 3 & 6 \end{pmatrix}$. Trouver une matrice $2 \times 2$ non nulle $B$ (si elle existe) telle que $AB = 0$.
  *Indice : écrire $AB = (A\mathbf{b}_1\;\; A\mathbf{b}_2)$.*
- [x] b) Même question pour $A = \begin{pmatrix} 1 & 1 \\ 3 & 2 \end{pmatrix}$.
- [x] c) Soient $A = \begin{pmatrix} 3 & -4 \\ -5 & 1 \end{pmatrix}$ et $B = \begin{pmatrix} 7 & 4 \\ 5 & k \end{pmatrix}$. Pour quelle(s) valeur(s) de $k \in \mathbb{R}$ a-t-on $AB = BA$ ?
- [x] d) Trouver une matrice non nulle $A$ telle que $A^2 = 0$.

> [!success]- Correction détaillée — Exercice 1
> a) On cherche $\mathbf{b}_1 \neq \mathbf{0}$ tel que $A\mathbf{b}_1 = \mathbf{0}$. La RREF de $A$ est $\begin{pmatrix} 1 & 2 \\ 0 & 0 \end{pmatrix}$, donc $x_1 = -2x_2$. En prenant $x_2 = 1$, on a $\mathbf{b}_1 = \begin{pmatrix} -2 \\ 1 \end{pmatrix}$, d'où par exemple :
>    $$B = \begin{pmatrix} -2 & 0 \\ 1 & 0 \end{pmatrix} \neq 0 \quad \text{et} \quad AB = 0.$$
> b) $\det(A) = 2 - 3 = -1 \neq 0$, donc $A$ est **inversible**. Ainsi $AB = 0 \implies B = A^{-1} \cdot 0 = 0$. **Il n'existe aucune matrice non nulle $B$** vérifiant $AB = 0$.
> c) On calcule :
>    $$AB = \begin{pmatrix} 1 & 12 - 4k \\ -30 & -20 + k \end{pmatrix}, \qquad BA = \begin{pmatrix} 1 & -24 \\ 15 - 5k & -20 + k \end{pmatrix}.$$
>    L'égalité $AB = BA$ équivaut à $12 - 4k = -24$ et $-30 = 15 - 5k$, soit **$\mathbf{k = 9}$**.
> d) Par exemple $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \neq 0$, qui vérifie $A^2 = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$.

---

### Exercice 2 — Composition de transformations & produit matriciel `[HW4 Ex 2]`
- [x] Soient $T_1 : \mathbb{R}^2 \to \mathbb{R}^3$ et $T_2 : \mathbb{R}^3 \to \mathbb{R}$ définies par :
$$T_1\begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} x_1 \\ x_2 \\ x_1 \end{pmatrix}, \qquad T_2\begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = x_1 + x_2 + x_3.$$
  a) Écrire les matrices standard de $T_1$, de $T_2$, puis le produit matriciel associé à la composition $T_2 \circ T_1$ (telle que $(T_2 \circ T_1)(\mathbf{x}) = T_2(T_1(\mathbf{x}))$).
  b) Quels sont le domaine et le codomaine de $T_2 \circ T_1$ ?

> [!success]- Correction détaillée — Exercice 2
> a) Matrices standard :
>    $$A_1 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 0 \end{pmatrix} \in \mathbb{M}_{3\times 2}, \qquad A_2 = \begin{pmatrix} 1 & 1 & 1 \end{pmatrix} \in \mathbb{M}_{1\times 3}.$$
>    La matrice standard de $T_2 \circ T_1$ est le produit :
>    $$A_2 A_1 = \begin{pmatrix} 1 & 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 2 & 1 \end{pmatrix}.$$
>    (Vérification directe : $T_2(T_1(x_1, x_2)) = T_2(x_1, x_2, x_1) = 2x_1 + x_2$.)
> b) Domaine : **$\mathbb{R}^2$**, codomaine : **$\mathbb{R}$**.

---

### Exercice 3 — Calcul d'inverses ($2 \times 2$ et $3 \times 3$) `[HW4 Ex 3]`
- [x] a) Calculer l'inverse de $A = \begin{pmatrix} 2 & 2 \\ 2 & 4 \end{pmatrix}$ :
  (i) par la formule générale d'une matrice $2 \times 2$ ;
  (ii) en réduisant $(A \mid I_2)$ en RREF.
- [x] b) Calculer l'inverse de $B = \begin{pmatrix} 1 & 0 & -2 \\ -3 & 1 & 4 \\ 2 & -3 & 4 \end{pmatrix}$ en réduisant $(B \mid I_3)$ en RREF.

> [!success]- Correction détaillée — Exercice 3
> a) $\det(A) = 2\cdot 4 - 2\cdot 2 = 4 \neq 0$, donc :
>    $$A^{-1} = \frac{1}{4}\begin{pmatrix} 4 & -2 \\ -2 & 2 \end{pmatrix} = \begin{pmatrix} 1 & -1/2 \\ -1/2 & 1/2 \end{pmatrix}.$$
>    Par Gauss-Jordan :
>    $$\begin{pmatrix} 2 & 2 & \mid & 1 & 0 \\ 2 & 4 & \mid & 0 & 1 \end{pmatrix} \xrightarrow{L_2 \leftarrow L_2 - L_1} \begin{pmatrix} 2 & 2 & \mid & 1 & 0 \\ 0 & 2 & \mid & -1 & 1 \end{pmatrix} \xrightarrow{L_1 \leftarrow L_1 - L_2} \begin{pmatrix} 2 & 0 & \mid & 2 & -1 \\ 0 & 2 & \mid & -1 & 1 \end{pmatrix} \xrightarrow{\div 2} \begin{pmatrix} 1 & 0 & \mid & 1 & -1/2 \\ 0 & 1 & \mid & -1/2 & 1/2 \end{pmatrix}.$$
>
> b) Réduction de $(B \mid I_3)$ :
>    $$\begin{pmatrix} 1 & 0 & -2 & \mid & 1 & 0 & 0 \\ -3 & 1 & 4 & \mid & 0 & 1 & 0 \\ 2 & -3 & 4 & \mid & 0 & 0 & 1 \end{pmatrix} \xrightarrow[L_3 \leftarrow L_3 - 2L_1]{L_2 \leftarrow L_2 + 3L_1} \begin{pmatrix} 1 & 0 & -2 & \mid & 1 & 0 & 0 \\ 0 & 1 & -2 & \mid & 3 & 1 & 0 \\ 0 & -3 & 8 & \mid & -2 & 0 & 1 \end{pmatrix}$$
>    $$\xrightarrow{L_3 \leftarrow L_3 + 3L_2} \begin{pmatrix} 1 & 0 & -2 & \mid & 1 & 0 & 0 \\ 0 & 1 & -2 & \mid & 3 & 1 & 0 \\ 0 & 0 & 2 & \mid & 7 & 3 & 1 \end{pmatrix} \xrightarrow{\text{RREF}} \begin{pmatrix} 1 & 0 & 0 & \mid & 8 & 3 & 1 \\ 0 & 1 & 0 & \mid & 10 & 4 & 1 \\ 0 & 0 & 1 & \mid & 7/2 & 3/2 & 1/2 \end{pmatrix}$$
>    D'où :
>    $$B^{-1} = \begin{pmatrix} 8 & 3 & 1 \\ 10 & 4 & 1 \\ 7/2 & 3/2 & 1/2 \end{pmatrix}.$$

---

### Exercice 4 — Preuve classique d'examen : inverse de $I_n - A$ `[HW4 Ex 8]`
- [x] Soit $A \in \mathbb{M}_{n\times n}(\mathbb{R})$ telle que $A^3 = 0$.
  Prouver que la matrice $I_n - A$ est inversible et que son inverse est donné par :
$$(I_n - A)^{-1} = I_n + A + A^2.$$

> [!success]- Correction détaillée — Exercice 4
> On développe directement le produit :
> $$(I_n - A)(I_n + A + A^2) = I_n + A + A^2 - A - A^2 - A^3 = I_n - A^3 = I_n - 0 = I_n.$$
> De même, $(I_n + A + A^2)(I_n - A) = I_n - A^3 = I_n$ (pour les matrices carrées, un seul côté suffit par le théorème des matrices inversibles).
> Donc $I_n - A$ est inversible et **$(I_n - A)^{-1} = I_n + A + A^2$**.

---

### Exercice 5 — Matrices élémentaires, inverses & déterminants `[HW5 Ex 2]`
- [x] 1. Déterminer les matrices élémentaires $3 \times 3$ suivantes :
     - $E_1$ qui échange les lignes 2 et 3 ;
     - $E_2$ qui multiplie la ligne 2 par $8$ ;
     - $E_3$ qui ajoute $7$ fois la ligne 1 à la ligne 3.
- [x] 2. Les matrices $E_1, E_2, E_3$ sont-elles inversibles ? Si oui, déterminer $E_1^{-1}, E_2^{-1}, E_3^{-1}$ et **$(E_1 E_2 E_3)^{-1}$**.
- [x] 3. Calculer les déterminants des matrices élémentaires suivantes et préciser l'opération de ligne correspondante :
$$F_1 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & k & 1 \end{pmatrix}, \quad F_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & k & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad F_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad F_4 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix}.$$

> [!success]- Correction détaillée — Exercice 5
> 1. On applique chaque opération à $I_3$ :
>    $$E_1 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad E_2 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 8 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad E_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 7 & 0 & 1 \end{pmatrix}.$$
> 2. Toute matrice élémentaire est inversible (son inverse correspond à l'opération inverse) :
>    $$E_1^{-1} = E_1 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad E_2^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1/8 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad E_3^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -7 & 0 & 1 \end{pmatrix}.$$
>    Attention à l'ordre inversé !
>    $$(E_1 E_2 E_3)^{-1} = E_3^{-1} E_2^{-1} E_1^{-1} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -7 & 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1/8 & 0 \\ 0 & 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1/8 \\ -7 & 1 & 0 \end{pmatrix}.$$
> 3. Opérations et déterminants :
>    - $F_1$ : $L_3 \leftarrow L_3 + kL_2$ $\implies \det(F_1) = \mathbf{1}$.
>    - $F_2$ : $L_2 \leftarrow kL_2$ $\implies \det(F_2) = \mathbf{k}$.
>    - $F_3$ : $L_1 \leftrightarrow L_2$ $\implies \det(F_3) = \mathbf{-1}$.
>    - $F_4$ : $L_1 \leftrightarrow L_3$ $\implies \det(F_4) = \mathbf{-1}$.

---

### Exercice 6 — Vrai / Faux : Algèbre matricielle `[HW4 Ex 9, 10, 11 sélection]`
- [x] Indiquer si chaque affirmation est Vraie ou Fausse et justifier brièvement :
  a) Si $A$ et $B$ sont deux matrices $2 \times 2$ de colonnes $\mathbf{a}_1, \mathbf{a}_2$ et $\mathbf{b}_1, \mathbf{b}_2$, alors $AB = (\mathbf{a}_1 \cdot \mathbf{b}_1 \;\; \mathbf{a}_2 \cdot \mathbf{b}_2)$.
  b) Pour $A, B, C \in \mathbb{M}_{3\times 3}$, on a $AB + AC = (B + C)A$.
  c) La transposée d'un produit de matrices est égale au produit de leurs transposées dans le même ordre.
  d) Pour trois matrices $A, B, C$ de tailles compatibles, $(AB)C = (AC)B$.
  e) Si $A$ est une matrice carrée $n \times n$ inversible, alors $A\mathbf{x} = \mathbf{b}$ est compatible pour tout $\mathbf{b} \in \mathbb{R}^n$.
  f) Une matrice $m \times n$ peut être multipliée à gauche uniquement par une matrice $p \times m$ (pour un entier $p$).
  g) Si $AB = 0$, alors $A = 0$ ou $B = 0$.
  h) Dès que le produit $ABC$ est défini, on a $(ABC)^T = C^T B^T A^T$.

> [!success]- Correction détaillée — Exercice 6
> - **a) FAUX.** On a $AB = (A\mathbf{b}_1 \;\; A\mathbf{b}_2)$ (et non le produit scalaire des colonnes).
> - **b) FAUX.** $AB + AC = A(B + C)$, qui diffère en général de $(B + C)A$ car le produit matriciel n'est pas commutatif.
> - **c) FAUX.** L'ordre s'inverse : $(AB)^T = B^T A^T$.
> - **d) FAUX.** Le produit est associatif ($(AB)C = A(BC)$), mais pas commutatif ($BC \neq CB$).
> - **e) VRAI.** La solution unique est $\mathbf{x} = A^{-1}\mathbf{b}$.
> - **f) VRAI.** Pour que $MA$ soit défini avec $A$ de taille $m \times n$, $M$ doit avoir $m$ colonnes, donc taille $p \times m$.
> - **g) FAUX.** Voir Exercice 1a ou 1d ($A^2 = 0$ avec $A \neq 0$).
> - **h) VRAI.** En appliquant deux fois $(XY)^T = Y^T X^T$ : $((AB)C)^T = C^T(AB)^T = C^T B^T A^T$.

---

### Exercice 7 — QCM style Examen : Propriétés avancées `[HW4 Ex 12 a, b, c, e, f, g]`
- [x] Pour chaque point, cocher l'unique affirmation **vraie** :

  **a)** Toutes les matrices sont de taille $n \times n$.
  - [ ] Si $A$ ou $B$ n'est pas inversible, alors $AB$ n'est pas inversible.
  - [ ] Il existe $A$ inversible et $B$ non inversible telles que $AB$ soit inversible.
  - [ ] Si $A, B$ sont inversibles, alors $A + B$ est inversible.
  - [ ] Si $A, B$ sont inversibles, alors $(AB)^{-1} = A^{-1}B^{-1}$.

  **b)** Soient $A \in \mathbb{M}_{m\times n}$ et $B \in \mathbb{M}_{n\times p}$.
  - [ ] $(AB)^T = A^T B^T$.
  - [ ] $(A^{-1})^T = (A^T)^{-1}$ si $A$ est inversible.
  - [ ] Si $m = n$ et $A = A^T$, alors $A$ est diagonale.
  - [ ] Si $m = n = p$, $A = A^T$ et $B = B^T$, alors $(AB)^T = AB$.

  **c)** Matrices $2 \times 2$ qui commutent :
  - [ ] $C$ vérifie $AC = CA$ pour toute $A$ ssi $C$ est diagonale.
  - [ ] $C$ vérifie $AC = CA$ pour toute $A$ ssi $C$ est une matrice scalaire ($C = \lambda I$, $\lambda \in \mathbb{R}$).
  - [ ] Si $AC = CA$, alors $A$ est diagonale ou $C$ est diagonale.
  - [ ] Si $AC = CA$, alors $A$ est scalaire ou $C$ est scalaire.

  **d)** Soient $A \in \mathbb{M}_{m\times n}$ et $B \in \mathbb{M}_{n\times p}$.
  - [ ] $BA$ est une matrice $n \times n$.
  - [ ] $A^T$ est une matrice $m \times n$.
  - [ ] $A$ représente une transformation linéaire $\mathbb{R}^m \to \mathbb{R}^n$.
  - [ ] $(AB)^T$ est une matrice $p \times m$.

  **e)** Soient $A, B, C \in \mathbb{M}_{n\times n}$.
  - [ ] Si $AC = BC$, alors $A = B$.
  - [ ] Si $A$ est inversible et $AC = BC$, alors $A = B$.
  - [ ] Si $C = C^{-1}$ et $AC = BC$, alors $A = B$.
  - [ ] Si $C = C^T$ et $AC = BC$, alors $A = B$.

  **f)** Soit $A$ une matrice carrée et $a \in \mathbb{R}$.
  - [ ] $A + I$ est inversible.
  - [ ] $(A - I)(A + I) = A^2 - I$.
  - [ ] $(A + I)(A + I) = A^2 + I$.
  - [ ] $(aA)^2 = a(A^2)$.

> [!success]- Correction détaillée — Exercice 7
> - **a) Case 1.** Si $AB$ était inversible, alors $\det(AB) = \det(A)\det(B) \neq 0$, donc $A$ et $B$ seraient toutes deux inversibles. (Pièges : $(AB)^{-1} = B^{-1}A^{-1}$ ; $I + (-I) = 0$.)
> - **b) Case 2.** $(A^{-1})^T = (A^T)^{-1}$ car $A^T (A^{-1})^T = (A^{-1}A)^T = I^T = I$. (Piège case 4 : $(AB)^T = B^T A^T = BA \neq AB$ en général.)
> - **c) Case 2.** Seules les matrices scalaires $\lambda I$ commutent avec toutes les matrices.
> - **d) Case 4.** $AB$ est de taille $m \times p$, donc $(AB)^T$ est de taille **$p \times m$**.
> - **e) Case 3.** Si $C = C^{-1}$, alors en particulier $C$ est inversible, donc on peut multiplier à droite par $C^{-1}$ : $A = B$. (Piège case 2 : c'est $C$ qu'il faut inversible, pas $A$ !)
> - **f) Case 2.** Comme $A$ et $I$ commutent ($AI = IA = A$), on a bien $(A - I)(A + I) = A^2 + AI - IA - I^2 = A^2 - I$. (Pièges : $A = -I \implies A+I = 0$ ; $(aA)^2 = a^2 A^2$.)
