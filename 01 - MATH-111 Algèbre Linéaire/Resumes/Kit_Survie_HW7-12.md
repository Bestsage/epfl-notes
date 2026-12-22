---
title: "Kit de survie : Algèbre Linéaire (HW 7 à 12)"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "7-12"
type: "resume"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/resume
  - theme/homework
  - theme/diagonalisation
  - theme/orthogonalite
  - theme/svd
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Cours_Complet_S7-S12|Cours détaillé S7–S12]] · [[Resume_Condense_S7-S12|Résumé condensé]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]

# Kit de survie : Homeworks 7 à 12

> [!info] Objectif de cette fiche
> Ce document regroupe uniquement les **définitions clés**, les **recettes de calcul** et les **pièges classiques (Vrai/Faux)** nécessaires pour résoudre les séries d'exercices 7 à 12.

## Homework 7 : Bases, $\text{Nul}$/$\text{Col}$, Coordonnées et Applications linéaires

### Les recettes à maîtriser

#### 1. Trouver une base de $\text{Col}(A)$ et $\text{Nul}(A)$

* $\text{Col}(A)$ **(Image) :** Échelonne $A$. Repère les **colonnes pivots**, puis prends les colonnes correspondantes dans la **matrice** $A$ **d'origine** (jamais dans la matrice réduite).

* $\text{Nul}(A)$ **(Noyau) :** Résous $A\mathbf{x} = \mathbf{0}$ en forme réduite (RREF), exprime les variables pivots en fonction des variables libres, puis sépare les vecteurs par variable libre.

#### 2. Applications linéaires sur des espaces abstraits (ex: $T: M_{2\times 2}(\mathbb{R}) \to M_{2\times 2}(\mathbb{R})$)

* **Linéarité :** Vérifie $T(A+B) = T(A)+T(B)$ et $T(\lambda A) = \lambda T(A)$.

* **Injectivité :** Teste si $\text{Ker}(T) = \{0\}$ (existe-t-il une matrice non nulle $A$ telle que $T(A) = 0$ ?).

* **Surjectivité :** Pour $T(A) = D \cdot A$ :

  * Si $D$ est inversible ($\det(D) \neq 0$), alors $T$ est bijective (solution unique $A = D^{-1}B$).

  * Si $\det(D) = 0$, les lignes de $D\cdot A$ sont liées, donc $T$ n'est ni injective ni surjective.

#### 3. Coordonnées $[\mathbf{x}]_{\mathcal{B}}$ dans une base $\mathcal{B} = \{\mathbf{b}_1, \dots, \mathbf{b}_n\}$

* **Passer de** $[\mathbf{x}]_{\mathcal{B}}$ **à** $\mathbf{x}$ **:** Fais simplement la combinaison linéaire $\mathbf{x} = c_1 \mathbf{b}_1 + \dots + c_n \mathbf{b}_n = P_{\mathcal{B}}[\mathbf{x}]_{\mathcal{B}}$.

* **Passer de** $\mathbf{x}$ **à** $[\mathbf{x}]_{\mathcal{B}}$ **:** Résous le système linéaire $P_{\mathcal{B}}[\mathbf{x}]_{\mathcal{B}} = \mathbf{x}$.

> [!warning] Pièges classiques
>
> * Un sous-espace vectoriel $H$ de $V$ est lui-même un espace vectoriel, et $V$ est un sous-espace de lui-même.
>
> * Attention aux dimensions des polynômes : $\dim(\mathbb{R}[t]_{\le n}) = n + 1$. Par exemple, 4 polynômes ne peuvent jamais former une base de $\mathbb{R}[t]_{\le 4}$ (qui est de dimension 5).

## Homework 8 : Rang, Changement de base et Matrice d'une application

### Les recettes à maîtriser

#### 1. Théorème du Rang (pour $A \in M_{m \times n}$)

$$
\text{rank}(A) + \dim(\text{Nul}(A)) = n \quad (\text{nombre de colonnes})
$$

* $\text{rank}(A) = \text{nombre de pivots} = \text{rank}(A^T)$.

* Le système $C\mathbf{x} = \mathbf{b}$ est compatible si et seulement si $\text{rank}(C \mid \mathbf{b}) = \text{rank}(C)$.

* $A\mathbf{x} = \mathbf{b}$ a une solution pour tout $\mathbf{b} \in \mathbb{R}^m \iff \text{rank}(A) = m \iff \text{rank}(A^T) = m \iff A^T\mathbf{y} = \mathbf{0}$ n'a que la solution triviale $\mathbf{y} = \mathbf{0}$.

#### 2. Matrice de changement de base $P_{\mathcal{B} \to \mathcal{C}}$

* Ses colonnes sont les coordonnées des vecteurs de l'ancienne base $\mathcal{B}$ exprimés dans la nouvelle base $\mathcal{C}$ :
  

  $$
  P_{\mathcal{B} \to \mathcal{C}} = \begin{pmatrix} [\mathbf{b}_1]_{\mathcal{C}} & \dots & [\mathbf{b}_n]_{\mathcal{C}} \end{pmatrix}
  $$

* **Formule de conversion :** $[\mathbf{x}]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}} [\mathbf{x}]_{\mathcal{B}}$.

* **Astuce dans** $\mathbb{R}^n$ **:** Pour éviter d'inverser $P_{\mathcal{C}}$, réduis la matrice augmentée $(P_{\mathcal{C}} \mid P_{\mathcal{B}}) \sim (I_n \mid P_{\mathcal{B} \to \mathcal{C}})$.

#### 3. Matrice de $T: V \to W$ relative aux bases $\mathcal{B}$ (départ) et $\mathcal{C}$ (arrivée)

* La $j$-ème colonne de la matrice $[T]_{\mathcal{C} \leftarrow \mathcal{B}}$ est le vecteur de coordonnées $[T(\mathbf{b}_j)]_{\mathcal{C}}$.

* Elle vérifie : $[T(\mathbf{x})]_{\mathcal{C}} = [T]_{\mathcal{C} \leftarrow \mathcal{B}} [\mathbf{x}]_{\mathcal{B}}$.

#### 4. Puissances de matrices semblables

* Si $A = PDP^{-1}$, alors par télescopage ($P^{-1}P = I$), on a :
  

  $$
  A^k = P D^k P^{-1}
  $$

## Homework 9 : Valeurs propres, Vecteurs propres et Diagonalisation

### Les recettes à maîtriser

#### 1. Trouver les valeurs propres ($\lambda$)

* Résous l'équation caractéristique : $c_A(\lambda) = \det(A - \lambda I_n) = 0$.

* **Raccourci** $2\times 2$ **:** $c_A(\lambda) = \lambda^2 - \text{tr}(A)\lambda + \det(A)$.

* **Raccourci matrice triangulaire / diagonale :** Les valeurs propres sont directement les éléments de la diagonale.

#### 2. Trouver les vecteurs propres ($\mathbf{v} \neq \mathbf{0}$)

* Pour chaque $\lambda$, trouve une base de l'espace propre $E_\lambda = \text{Nul}(A - \lambda I_n)$.

#### 3. Diagonaliser $A = P D P^{-1}$

* **Condition :** $A$ est diagonalisable $\iff$ on trouve $n$ vecteurs propres linéairement indépendants $\iff$ pour chaque $\lambda$, la multiplicité géométrique ($\dim E_\lambda$) égale la multiplicité algébrique.

* **Construction :** Mets les vecteurs propres en colonnes dans $P$, et les valeurs propres correspondantes (**dans le même ordre**) sur la diagonale de $D$.

* **Calculer** $A^{1000}$ **:** $A^{1000} = P D^{1000} P^{-1}$, où $D^{1000}$ s'obtient en élevant chaque élément diagonal à la puissance $1000$.

> [!warning] Pièges classiques (Vrai/Faux du HW 9)
>
> * $0$ **est valeur propre** $\iff A$ **n'est pas inversible :** **VRAI**.
>
> * **Inversible** $\iff$ **Diagonalisable :** **FAUX** ! La matrice nulle est diagonalisable mais non inversible ; $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ est inversible mais non diagonalisable.
>
> * **Échelonner** $A$ **donne les valeurs propres :** **FAUX** ! Les opérations élémentaires sur les lignes changent les valeurs propres.
>
> * **Matrices semblables (**$B = P^{-1}AP$**) :** Elles ont exactement le même polynôme caractéristique et les mêmes valeurs propres (**VRAI**).
>
> * **Valeurs propres de** $A^{-1}$ **:** Si $\lambda$ est valeur propre de $A$ (inversible), alors $\lambda^{-1}$ est valeur propre de $A^{-1}$.
>
> * **Si** $A^2 = 0$ **:** La seule valeur propre possible est $0$ (car $A\mathbf{v} = \lambda \mathbf{v} \implies A^2\mathbf{v} = \lambda^2\mathbf{v} = \mathbf{0} \implies \lambda = 0$).

## Homework 10 : Produit scalaire, Orthogonalité et Projections

### Les recettes à maîtriser

#### 1. Outils de base dans $\mathbb{R}^n$

* **Produit scalaire :** $\langle \mathbf{u}, \mathbf{v} \rangle = \mathbf{u}^T \mathbf{v} = \sum u_i v_i$.

* **Norme :** $\|\mathbf{u}\| = \sqrt{\langle \mathbf{u}, \mathbf{u} \rangle}$. **Vecteur unitaire :** $\frac{\mathbf{u}}{\|\mathbf{u}\|}$.

* **Distance :** $d(\mathbf{u}, \mathbf{v}) = \|\mathbf{u} - \mathbf{v}\|$.

* **Orthogonalité :** $\mathbf{u} \perp \mathbf{v} \iff \langle \mathbf{u}, \mathbf{v} \rangle = 0$.

#### 2. Projection orthogonale sur un sous-espace $W$

Si $\{\mathbf{u}_1, \dots, \mathbf{u}_p\}$ est une **base orthogonale** de $W$ :

$$
\text{proj}_W(\mathbf{v}) = \frac{\langle \mathbf{v}, \mathbf{u}_1 \rangle}{\langle \mathbf{u}_1, \mathbf{u}_1 \rangle}\mathbf{u}_1 + \dots + \frac{\langle \mathbf{v}, \mathbf{u}_p \rangle}{\langle \mathbf{u}_p, \mathbf{u}_p \rangle}\mathbf{u}_p
$$

* **Décomposition orthogonale :** $\mathbf{v} = \hat{\mathbf{v}} + \mathbf{z}$ avec $\hat{\mathbf{v}} = \text{proj}_W(\mathbf{v}) \in W$ et $\mathbf{z} = \mathbf{v} - \hat{\mathbf{v}} \in W^\perp$.

#### 3. Propriétés de $A^T A$

* $\text{Ker}(A) = \text{Ker}(A^T A)$ *(preuve :* $A^T A\mathbf{x} = \mathbf{0} \implies \mathbf{x}^T A^T A \mathbf{x} = \|A\mathbf{x}\|^2 = 0 \implies A\mathbf{x} = \mathbf{0}$*)*.

* $A^T A$ est inversible $\iff$ les colonnes de $A$ sont linéairement indépendantes.

#### 4. Matrices orthogonales ($Q \in M_{n\times n}$ telle que $Q^T Q = I_n$, donc $Q^{-1} = Q^T$)

* Les colonnes de $Q$ forment une base orthonormée de $\mathbb{R}^n$.

* $Q$ préserve les produits scalaires, les normes et les bases orthogonales : $\langle Q\mathbf{u}, Q\mathbf{v} \rangle = \langle \mathbf{u}, \mathbf{v} \rangle$.

* Toute valeur propre réelle d'une matrice orthogonale vaut $\lambda = \pm 1$ (car $\|Q\mathbf{v}\| = \|\mathbf{v}\| \implies |\lambda| = 1$).

* Si $U$ et $V$ sont orthogonales, alors $U^T$ et $UV$ le sont aussi.

## Homework 11 : Gram-Schmidt, $QR$ et Moindres carrés

### Les recettes à maîtriser

#### 1. Procédé de Gram-Schmidt

Transforme une base quelconque $\{\mathbf{x}_1, \dots, \mathbf{x}_p\}$ de $W$ en une **base orthogonale** $\{\mathbf{v}_1, \dots, \mathbf{v}_p\}$ :

$$
\mathbf{v}_1 = \mathbf{x}_1
$$

$$
\mathbf{v}_2 = \mathbf{x}_2 - \frac{\langle \mathbf{x}_2, \mathbf{v}_1 \rangle}{\langle \mathbf{v}_1, \mathbf{v}_1 \rangle}\mathbf{v}_1
$$

$$
\mathbf{v}_k = \mathbf{x}_k - \sum_{i=1}^{k-1} \frac{\langle \mathbf{x}_k, \mathbf{v}_i \rangle}{\langle \mathbf{v}_i, \mathbf{v}_i \rangle}\mathbf{v}_i
$$

* Pour une base **orthonormée**, normalise chaque $\mathbf{v}_k$ à la fin : $\mathbf{u}_k = \frac{\mathbf{v}_k}{\|\mathbf{v}_k\|}$.

#### 2. Décomposition $A = QR$ (colonnes de $A$ indépendantes)

* $Q$ contient les colonnes orthonormées issues de Gram-Schmidt sur les colonnes de $A$.

* $R$ est triangulaire supérieure et se calcule directement par :
  

  $$
  R = Q^T A
  $$

#### 3. Meilleure approximation & Distance à un sous-espace

* Le vecteur de $W$ le plus proche de $\mathbf{v}$ est $\hat{\mathbf{v}} = \text{proj}_W(\mathbf{v})$.

* La distance de $\mathbf{v}$ à $W$ est $\|\mathbf{v} - \text{proj}_W(\mathbf{v})\|$.

#### 4. Moindres carrés (Least Squares) pour $A\mathbf{x} = \mathbf{b}$ sans solution

* On cherche $\hat{\mathbf{x}}$ qui minimise $\|A\mathbf{x} - \mathbf{b}\|$.

* **Équations normales :** Résous le système (qui admet **toujours** au moins une solution) :
  

  $$
  A^T A \hat{\mathbf{x}} = A^T \mathbf{b}
  $$

#### 5. Droite de régression ($y = ax + b$) pour des points $(x_1, y_1), \dots, (x_m, y_m)$

* Pose $A = \begin{pmatrix} x_1 & 1 \\ \vdots & \vdots \\ x_m & 1 \end{pmatrix}$, $\mathbf{y} = \begin{pmatrix} y_1 \\ \vdots \\ y_m \end{pmatrix}$ et $\mathbf{c} = \begin{pmatrix} a \\ b \end{pmatrix}$.

* Résous $A^T A \mathbf{c} = A^T \mathbf{y}$.

> [!warning] Pièges classiques
>
> * La projection orthogonale $\text{proj}_W(\mathbf{y})$ ne dépend **pas** du choix de la base de $W$.
>
> * Si $\mathbf{y} \in W$, alors $\text{proj}_W(\mathbf{y}) = \mathbf{y}$.

![[math111_projection_gram_schmidt.png]]

## Homework 12 : Matrices symétriques, Théorème spectral et SVD

### Les recettes à maîtriser

#### 1. Diagonalisation orthogonale ($A = P D P^T$) d'une matrice symétrique ($A = A^T$)

* **Théorème spectral :** Toute matrice symétrique réelle est orthogonalement diagonalisable.

* Les vecteurs propres associés à des valeurs propres **distinctes** sont **automatiquement orthogonaux**.

* **Méthode :**

  1. Trouve les valeurs propres et les espaces propres.

  2. Si un espace propre est de dimension $\ge 2$, applique Gram-Schmidt à l'intérieur.

  3. Normalise tous les vecteurs propres et mets-les en colonnes dans $P$. Alors $P^{-1} = P^T$ et $A = PDP^T$.

* **Décomposition spectrale :**
  

  $$
  A = \lambda_1 \mathbf{u}_1 \mathbf{u}_1^T + \dots + \lambda_n \mathbf{u}_n \mathbf{u}_n^T
  $$

#### 2. Décomposition en Valeurs Singulières (SVD) : $A = U \Sigma V^T$ pour $A \in M_{m \times n}$

* **Tailles des matrices :** $U$ est $m \times m$ (orthogonale), $\Sigma$ est $m \times n$ (diagonale rectangulaire), $V$ est $n \times n$ (orthogonale).

* **Recette en 4 étapes :**

  1. Calcule la matrice symétrique $A^T A$ ($n \times n$) et trouve ses valeurs propres $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n \ge 0$ ainsi qu'une base orthonormée de vecteurs propres $\{\mathbf{v}_1, \dots, \mathbf{v}_n\}$. Cela donne $V = (\mathbf{v}_1 \dots \mathbf{v}_n)$.

  2. Les **valeurs singulières** sont $\sigma_i = \sqrt{\lambda_i}$. Le nombre $r$ de valeurs singulières non nulles est le **rang** de $A$. Place $\sigma_1, \dots, \sigma_r$ sur la diagonale de $\Sigma$ (le reste est des $0$).

  3. Pour chaque $i = 1, \dots, r$, calcule $\mathbf{u}_i = \frac{1}{\sigma_i} A \mathbf{v}_i$ (ils sont automatiquement orthonormés).

  4. Si $r < m$, complète $\{\mathbf{u}_1, \dots, \mathbf{u}_r\}$ en une base orthonormée de $\mathbb{R}^m$ (trouve des vecteurs orthogonaux à ceux déjà trouvés, puis Gram-Schmidt + normalisation). Cela donne $U = (\mathbf{u}_1 \dots \mathbf{u}_m)$.

> [!warning] Pièges classiques
>
> * Dans la SVD, le(s) vecteur(s) complétés ($\mathbf{u}_{r+1}, \dots, \mathbf{u}_m$) ne sont **pas uniques** (on peut au minimum prendre $-\mathbf{u}_m$).
>
> * Ne confonds pas le produit externe $\mathbf{u}_1 \mathbf{u}_1^T$ (matrice $n \times n$) avec le produit scalaire $\mathbf{u}_1^T \mathbf{u}_1$ (scalaire) dans la décomposition spectrale.

![[math111_svd_geometrie.png]]

---

## Pour passer à l'action
- [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Série d'exercices corrigés S7–S12 (avec Vrai/Faux, Gram-Schmidt, QR, Moindres carrés & SVD)]]
- [[Formulaire_Algebre_Lineaire|Formulaire & Arbre de décision MATH-111]]