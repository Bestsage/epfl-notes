---
title: "Exercices Corrigés — MATH-111 Semaines 1 à 6"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-6"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/systemes-lineaires
  - theme/determinants
  - theme/espaces-vectoriels
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Synthese_Theorie_S1-S6|Cours S1–S6]] · [[Resume_Examens_S1-S10|Résumé Examens]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exos S7–S12]]

# Exercices Corrigés — MATH-111 (Semaines 1 à 6)

> [!info] Mode d'emploi
> Essaie chaque question sur papier **avant** de déplier l'indice ou la correction. Coche la case une fois l'exercice maîtrisé sans aide.

---

## Partie A — Vrai / Faux style Examen EPFL ($+1 / 0 / -1$)

- [ ] **Échauffement Vrai / Faux** *(8 affirmations — justifier par un théorème ou un contre-exemple)*

1. Si un système linéaire homogène $A\mathbf{x} = \mathbf{0}$ possède plus d'inconnues que d'équations ($m > n$), il admet nécessairement une infinité de solutions.
2. Si $A, B \in \mathbb{M}_{n \times n}(\mathbb{R})$ sont deux matrices inversibles, alors $A + B$ est inversible.
3. Pour toute matrice $A \in \mathbb{M}_{3 \times 3}(\mathbb{R})$, on a $\det(-2A) = -2\det(A)$.
4. Si les colonnes de $A \in \mathbb{M}_{4 \times 3}(\mathbb{R})$ sont linéairement indépendantes, alors la transformation $T(\mathbf{x}) = A\mathbf{x}$ est injective.
5. Une transformation linéaire $T : \mathbb{R}^3 \to \mathbb{R}^4$ peut être surjective.
6. Les opérations élémentaires sur les lignes d'une matrice $A$ ne modifient pas son espace des colonnes $\operatorname{Col}(A)$.
7. L'ensemble $H = \left\{ \begin{pmatrix} x \\ y \end{pmatrix} \in \mathbb{R}^2 \;\middle|\; xy = 0 \right\}$ est un sous-espace vectoriel de $\mathbb{R}^2$.
8. Si $A$ est une matrice carrée telle que $A^3 = 0$, alors $A$ n'est pas inversible.

> [!success]- Correction détaillée — Vrai / Faux (S1–S6)
> 1. **VRAI.** Comme $A \in \mathbb{M}_{n \times m}$ avec $m > n$, le nombre de pivots est au plus $n < m$. Il y a donc au moins $m - n \ge 1$ variable libre. Un système homogène étant toujours compatible, il admet une infinité de solutions.
> 2. **FAUX.** Contre-exemple : $A = I_n$ et $B = -I_n$ sont inversibles, mais $A + B = 0$ ne l'est pas.
> 3. **FAUX.** Pour $A \in \mathbb{M}_{3 \times 3}$, $\det(-2A) = (-2)^3 \det(A) = -8\det(A)$.
> 4. **VRAI.** Par caractérisation de l'injectivité : colonnes de $A$ libres $\iff A\mathbf{x} = \mathbf{0}$ n'a que la solution triviale $\iff \operatorname{Ker}(T) = \{\mathbf{0}\} \iff T$ est injective.
> 5. **FAUX.** La surjectivité de $T : \mathbb{R}^3 \to \mathbb{R}^4$ exige un pivot dans chacune des $4$ lignes de sa matrice $4 \times 3$, impossible car il y a au plus $3$ pivots ($\dim(\operatorname{Im} T) \le 3 < 4$).
> 6. **FAUX.** Les opérations de lignes préservent $\operatorname{Row}(A)$ et $\operatorname{Nul}(A)$, mais **modifient** en général $\operatorname{Col}(A)$ (d'où la règle de toujours reprendre les colonnes pivots dans $A$ originale !).
> 7. **FAUX.** $H$ contient $\mathbf{0}$ et est stable par multiplication scalaire, mais **pas** par addition : $\mathbf{u} = \begin{pmatrix} 1 \\ 0 \end{pmatrix} \in H$ et $\mathbf{v} = \begin{pmatrix} 0 \\ 1 \end{pmatrix} \in H$, mais $\mathbf{u} + \mathbf{v} = \begin{pmatrix} 1 \\ 1 \end{pmatrix} \notin H$ car $1 \times 1 = 1 \neq 0$.
> 8. **VRAI.** En prenant le déterminant : $\det(A^3) = (\det A)^3 = \det(0) = 0 \implies \det(A) = 0$, donc $A$ n'est pas inversible.

---

## Partie B — Exercices Ouverts Progressifs

### Exercice 1 — Système linéaire à paramètre (Gauss-Jordan) `[Niveau 1 : Fondamental]`
- [ ] Résoudre et discuter selon les valeurs du paramètre réel $k \in \mathbb{R}$ le système :
$$\begin{cases} x + y + z = 2 \\ 2x + 3y + 2z = 5 \\ x + 2y + (k^2 - 3)z = k + 1 \end{cases}$$
Pour quelles valeurs de $k$ le système admet-il aucune solution, une solution unique, ou une infinité de solutions ? Donner l'ensemble des solutions dans chaque cas compatible.

> [!tip]- Indice
> Écris la matrice augmentée $(A \mid \mathbf{b})$ et fais apparaître des zéros sous le premier pivot ($R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - R_1$), puis sous le deuxième pivot. Factorise le coefficient de $z$ dans la dernière ligne.

> [!success]- Correction détaillée — Exercice 1
> On forme la matrice augmentée :
> $$\begin{pmatrix} 1 & 1 & 1 & \mid & 2 \\ 2 & 3 & 2 & \mid & 5 \\ 1 & 2 & k^2 - 3 & \mid & k + 1 \end{pmatrix}$$
> **Étape 1** ($R_2 \leftarrow R_2 - 2R_1$ et $R_3 \leftarrow R_3 - R_1$) :
> $$\sim \begin{pmatrix} 1 & 1 & 1 & \mid & 2 \\ 0 & 1 & 0 & \mid & 1 \\ 0 & 1 & k^2 - 4 & \mid & k - 1 \end{pmatrix}$$
> **Étape 2** ($R_3 \leftarrow R_3 - R_2$) :
> $$\sim \begin{pmatrix} 1 & 1 & 1 & \mid & 2 \\ 0 & 1 & 0 & \mid & 1 \\ 0 & 0 & k^2 - 4 & \mid & k - 2 \end{pmatrix}$$
> La dernière équation s'écrit $(k - 2)(k + 2)z = k - 2$. On distingue $3$ cas :
> 1. **$k = -2$** : la ligne 3 devient $(0\;\; 0\;\; 0 \mid -4)$, ce qui est contradictoire ($0 = -4$). **Aucune solution** ($S = \varnothing$).
> 2. **$k = 2$** : la ligne 3 devient $(0\;\; 0\;\; 0 \mid 0)$. La variable $z = t \in \mathbb{R}$ est libre, $y = 1$, et $x = 2 - y - z = 1 - t$.
>    **Infinité de solutions** :
>    $$S = \left\{ \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix} + t \begin{pmatrix} -1 \\ 0 \\ 1 \end{pmatrix} \;\middle|\; t \in \mathbb{R} \right\}$$
> 3. **$k \neq 2$ et $k \neq -2$** : on divise la ligne 3 par $(k-2)(k+2) \neq 0$, ce qui donne $z = \dfrac{1}{k+2}$, $y = 1$, et $x = 2 - 1 - \dfrac{1}{k+2} = \dfrac{k+1}{k+2}$.
>    **Solution unique** : $\mathbf{x} = \begin{pmatrix} \frac{k+1}{k+2} \\[4pt] 1 \\[4pt] \frac{1}{k+2} \end{pmatrix}$.

---

### Exercice 2 — Déterminant $4 \times 4$ & Propriétés algébriques `[Niveau 2 : Série / Examen]`
- [ ] Soit la matrice :
$$A = \begin{pmatrix} 2 & -1 & 0 & 3 \\ 0 & 3 & 1 & -2 \\ 4 & -2 & 1 & 5 \\ 0 & 6 & 2 & -3 \end{pmatrix}$$
1. Calculer $\det(A)$ par réduction en forme triangulaire (sans développer brutalement par cofacteurs).
2. En déduire que $A$ est inversible, puis calculer sans trouver $A^{-1}$ :
   - $\det\big(2 A^T A^{-1}\big)$
   - $\det\big(-3 A^2\big)$

> [!tip]- Indice
> Utilise uniquement des opérations de Type III ($R_i \leftarrow R_i + \alpha R_j$), qui **ne modifient pas** le déterminant ! Ensuite rappelle-toi que $A$ est de taille $4 \times 4$ pour le facteur $k^4$.

> [!success]- Correction détaillée — Exercice 2
> 1. **Calcul de $\det(A)$ par opérations de Type III** (qui conservent exactement $\det$) :
>    - $R_3 \leftarrow R_3 - 2R_1$ : la ligne 3 devient $(0,\; 0,\; 1,\; -1)$.
>    - $R_4 \leftarrow R_4 - 2R_2$ : la ligne 4 devient $(0,\; 0,\; 0,\; 1)$.
>    On obtient la matrice triangulaire supérieure :
>    $$U = \begin{pmatrix} 2 & -1 & 0 & 3 \\ 0 & 3 & 1 & -2 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$
>    Donc $\det(A) = \det(U) = 2 \times 3 \times 1 \times 1 = \mathbf{6}$.
> 2. Comme $\det(A) = 6 \neq 0$, $A$ est **inversible** (IMT). Comme $n = 4$ :
>    - $\det(2 A^T A^{-1}) = 2^4 \cdot \det(A^T) \cdot \det(A^{-1}) = 16 \cdot \det(A) \cdot \dfrac{1}{\det(A)} = \mathbf{16}$.
>    - $\det(-3 A^2) = (-3)^4 \cdot (\det A)^2 = 81 \times 6^2 = 81 \times 36 = \mathbf{2916}$.

---

### Exercice 3 — Transformations linéaires : Matrice standard, Injectivité, Surjectivité `[Niveau 1 : Fondamental]`
- [ ] Soit $T : \mathbb{R}^3 \to \mathbb{R}^2$ définie par $T(x_1, x_2, x_3) = \begin{pmatrix} x_1 - 2x_2 + 3x_3 \\ 2x_1 - 4x_2 + 5x_3 \end{pmatrix}$.
1. Écrire la matrice standard $A$ de $T$.
2. $T$ est-elle injective ? Surjective ? Justifier sans calcul superflu puis vérifier par les pivots.
3. Déterminer une base de $\operatorname{Ker}(T)$ et de $\operatorname{Im}(T)$.

> [!tip]- Indice
> Les colonnes de $A$ sont $T(\mathbf{e}_1), T(\mathbf{e}_2), T(\mathbf{e}_3)$. Pense aux dimensions du domaine ($\mathbb{R}^3$) et du codomaine ($\mathbb{R}^2$) !

> [!success]- Correction détaillée — Exercice 3
> 1. **Matrice standard** :
>    $$A = \begin{pmatrix} 1 & -2 & 3 \\ 2 & -4 & 5 \end{pmatrix}$$
> 2. **Injectivité / Surjectivité** :
>    - $T$ va de $\mathbb{R}^3 \to \mathbb{R}^2$ avec $3 > 2$, donc $T$ ne peut **pas être injective** (il y a au moins une variable libre).
>    - Réduisons $A$ en RREF :
>      $R_2 \leftarrow R_2 - 2R_1 \implies \begin{pmatrix} 1 & -2 & 3 \\ 0 & 0 & -1 \end{pmatrix} \sim \begin{pmatrix} 1 & -2 & 0 \\ 0 & 0 & 1 \end{pmatrix}$.
>    - Chaque **ligne** possède un pivot ($2$ pivots sur $2$ lignes), donc $\operatorname{Im}(T) = \operatorname{Col}(A) = \mathbb{R}^2$ : $T$ est **surjective**.
> 3. **Bases** :
>    - $\operatorname{Ker}(T) = \operatorname{Nul}(A)$ : la RREF donne $x_1 = 2x_2$ et $x_3 = 0$ ($x_2$ libre).
>      Base de $\operatorname{Ker}(T)$ : $\left\{ \begin{pmatrix} 2 \\ 1 \\ 0 \end{pmatrix} \right\}$ ($\dim = 1$).
>    - $\operatorname{Im}(T) = \operatorname{Col}(A) = \mathbb{R}^2$ : les colonnes pivots sont les colonnes 1 et 3 de $A$, donc $\left\{ \begin{pmatrix} 1 \\ 2 \end{pmatrix}, \begin{pmatrix} 3 \\ 5 \end{pmatrix} \right\}$ (ou simplement la base canonique de $\mathbb{R}^2$).

---

### Exercice 4 — Sous-espaces fondamentaux : $\operatorname{Nul}(A)$, $\operatorname{Col}(A)$ et $\operatorname{Row}(A)$ `[Niveau 2 : Série / Examen]`
- [ ] On considère la matrice $A \in \mathbb{M}_{3 \times 5}(\mathbb{R})$ :
$$A = \begin{pmatrix} 1 & 2 & -1 & 0 & 3 \\ 2 & 4 & -1 & 2 & 8 \\ -1 & -2 & 2 & 2 & -1 \end{pmatrix}$$
1. Calculer $\operatorname{RREF}(A)$.
2. Donner une base de $\operatorname{Nul}(A)$, une base de $\operatorname{Col}(A)$ et une base de $\operatorname{Row}(A)$, en précisant dans quel espace $\mathbb{R}^k$ vit chacun de ces sous-espaces.
3. Vérifier le théorème du rang.

> [!tip]- Indice
> Attention : $\operatorname{Col}(A)$ se lit dans **$A$ originale**, tandis que $\operatorname{Row}(A)$ se lit dans les lignes non nulles de $\operatorname{RREF}(A)$.

> [!success]- Correction détaillée — Exercice 4
> 1. **Réduction en RREF** :
>    - $R_2 \leftarrow R_2 - 2R_1$ et $R_3 \leftarrow R_3 + R_1$ :
>      $$\begin{pmatrix} 1 & 2 & -1 & 0 & 3 \\ 0 & 0 & 1 & 2 & 2 \\ 0 & 0 & 1 & 2 & 2 \end{pmatrix}$$
>    - $R_3 \leftarrow R_3 - R_2$, puis $R_1 \leftarrow R_1 + R_2$ :
>      $$\operatorname{RREF}(A) = \begin{pmatrix} 1 & 2 & 0 & 2 & 5 \\ 0 & 0 & 1 & 2 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{pmatrix}$$
>    Les colonnes pivots sont les **colonnes 1 et 3**.
> 2. **Bases et espaces ambiants** :
>    - **$\operatorname{Nul}(A) \subseteq \mathbb{R}^5$** : variables libres $x_2, x_4, x_5$ ; $x_1 = -2x_2 - 2x_4 - 5x_5$, $x_3 = -2x_4 - 2x_5$.
>      $$\text{Base de } \operatorname{Nul}(A) = \left\{ \begin{pmatrix} -2 \\ 1 \\ 0 \\ 0 \\ 0 \end{pmatrix}, \begin{pmatrix} -2 \\ 0 \\ -2 \\ 1 \\ 0 \end{pmatrix}, \begin{pmatrix} -5 \\ 0 \\ -2 \\ 0 \\ 1 \end{pmatrix} \right\} \quad (\dim = 3)$$
>    - **$\operatorname{Col}(A) \subseteq \mathbb{R}^3$** : colonnes 1 et 3 de **$A$ originale** :
>      $$\text{Base de } \operatorname{Col}(A) = \left\{ \begin{pmatrix} 1 \\ 2 \\ -1 \end{pmatrix}, \begin{pmatrix} -1 \\ -1 \\ 2 \end{pmatrix} \right\} \quad (\dim = 2)$$
>    - **$\operatorname{Row}(A) \subseteq \mathbb{R}^5$** : lignes non nulles de $\operatorname{RREF}(A)$ :
>      $$\text{Base de } \operatorname{Row}(A) = \left\{ \begin{pmatrix} 1 \\ 2 \\ 0 \\ 2 \\ 5 \end{pmatrix}, \begin{pmatrix} 0 \\ 0 \\ 1 \\ 2 \\ 2 \end{pmatrix} \right\} \quad (\dim = 2)$$
> 3. **Théorème du rang** : $\operatorname{rang}(A) + \dim(\operatorname{Nul} A) = 2 + 3 = 5$ (nombre de colonnes). Vérifié !

---

### Exercice 5 — Espaces vectoriels abstraits : Sous-espaces de polynômes & matrices `[Niveau 2 : Série / Examen]`
- [ ] Déterminer si chacun des ensembles suivants est un sous-espace vectoriel. Si oui, donner sa dimension et une base.
1. $W_1 = \{ p \in \mathbb{R}[t]_{\le 3} \mid p(1) = 0 \text{ et } p'(0) = 0 \}$ dans $\mathbb{R}[t]_{\le 3}$.
2. $W_2 = \{ p \in \mathbb{R}[t]_{\le 2} \mid p(0) = 1 \}$ dans $\mathbb{R}[t]_{\le 2}$.
3. $W_3 = \{ M \in \mathbb{M}_{2 \times 2}(\mathbb{R}) \mid M^T = -M \}$ (matrices antisymétriques $2 \times 2$) dans $\mathbb{M}_{2 \times 2}(\mathbb{R})$.

> [!tip]- Indice
> Vérifie d'abord si le vecteur nul appartient à l'ensemble ! Pour $W_1$, écris $p(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$ et traduis les conditions en équations linéaires sur $(a_0, a_1, a_2, a_3)$.

> [!success]- Correction détaillée — Exercice 5
> 1. **$W_1$ : OUI.**
>    Écrivons $p(t) = a_0 + a_1 t + a_2 t^2 + a_3 t^3$.
>    - $p'(0) = 0 \iff a_1 = 0$.
>    - $p(1) = 0 \iff a_0 + a_1 + a_2 + a_3 = 0 \iff a_0 = -a_2 - a_3$.
>    $W_1$ est le noyau de l'application linéaire $p \mapsto (p(1), p'(0))$, donc c'est un sous-espace vectoriel.
>    Tout $p \in W_1$ s'écrit :
>    $$p(t) = (-a_2 - a_3) + a_2 t^2 + a_3 t^3 = a_2(t^2 - 1) + a_3(t^3 - 1)$$
>    Base de $W_1$ : $\{ t^2 - 1,\; t^3 - 1 \}$ (libre car degrés différents) $\implies \dim(W_1) = 2$.
> 2. **$W_2$ : NON.** Le polynôme nul $0$ vérifie $0(0) = 0 \neq 1$, donc $0 \notin W_2$.
> 3. **$W_3$ : OUI.**
>    - $0^T = -0 \implies 0 \in W_3$.
>    - Si $M^T = -M$ et $N^T = -N$, alors $(M + \alpha N)^T = M^T + \alpha N^T = -(M + \alpha N) \implies M + \alpha N \in W_3$.
>    - Pour $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $M^T = -M \iff a = -a,\; d = -d,\; c = -b \iff M = b \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.
>    Base de $W_3$ : $\left\{ \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \right\} \implies \dim(W_3) = 1$.

---

### Exercice 6 — Défi IMT & Matrices par blocs / Puissances `[Niveau 3 : Défi EPFL]`
- [ ] Soit $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ telle que $A^2 - 3A + 2I_n = 0$.
1. Montrer que $A$ est inversible et exprimer $A^{-1}$ comme un polynôme en $A$.
2. Montrer que si $B \in \mathbb{M}_{n \times n}(\mathbb{R})$ vérifie $B^2 = I_n$ et $B \neq I_n$, alors $B + I_n$ et $B - I_n$ ne peuvent pas être toutes les deux inversibles.

> [!tip]- Indice
> 1. Isole $2I_n$ d'un côté et factorise $A$ de l'autre !
> 2. Factorise $B^2 - I_n = 0$ en $(B - I_n)(B + I_n) = 0$.

> [!success]- Correction détaillée — Exercice 6
> 1. On réécrit $A^2 - 3A + 2I_n = 0$ en :
>    $$3A - A^2 = 2I_n \iff A\left(\frac{1}{2}(3I_n - A)\right) = I_n$$
>    Par le Théorème des Matrices Inversibles (IMT), l'existence d'un inverse à droite pour une matrice carrée suffit à prouver que $A$ est inversible, et :
>    $$A^{-1} = \frac{1}{2}(3I_n - A)$$
> 2. Puisque $B^2 = I_n$, on a $(B - I_n)(B + I_n) = B^2 - I_n = 0$.
>    Supposons par l'absurde que $B + I_n$ soit inversible. En multipliant à droite par $(B + I_n)^{-1}$, on obtient :
>    $$B - I_n = 0 \cdot (B + I_n)^{-1} = 0 \implies B = I_n$$
>    Contradiction avec l'hypothèse $B \neq I_n$ ! Donc $B + I_n$ n'est pas inversible (et donc les deux ne peuvent pas être inversibles simultanément).
