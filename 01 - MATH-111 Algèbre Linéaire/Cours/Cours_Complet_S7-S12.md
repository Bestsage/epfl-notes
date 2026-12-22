---
title: "Algèbre Linéaire — Cours Complet & Rattrapage (Semaines 7 à 12)"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "7-12"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/cours
  - theme/bases-dimension
  - theme/diagonalisation
  - theme/orthogonalite
  - theme/svd
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Synthese_Theorie_S1-S6|Précédent : S1–S6]] · [[Resume_Condense_S7-S12|Version condensée]] · [[Kit_Survie_HW7-12|Kit de survie HW 7–12]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]

# Guide de Rattrapage : Algèbre Linéaire (Semaines 7 à 12)

> [!abstract] Le fil rouge de la deuxième moitié du semestre
>
> 1. **Semaines 7 & 8** : Comment traduire n'importe quel objet (polynômes, matrices, fonctions) en simples vecteurs de $\mathbb{R}^n$ grâce aux **bases** et aux **coordonnées**.
>
> 2. **Semaines 9 & 10** : Comment trouver la « meilleure » base possible pour qu'une matrice devienne **diagonale** (ultra simple à manipuler).
>
> 3. **Semaines 11 & 12** : Comment ajouter la géométrie (**angles, longueurs, perpendicularité**) pour projeter des vecteurs et résoudre au mieux des systèmes qui n'ont pas de solution.

## Semaine 7 : Indépendance linéaire, Bases et Coordonnées

Jusqu'à présent, un « vecteur » était une colonne de nombres dans $\mathbb{R}^n$. Désormais, on travaille dans un **espace vectoriel** $V$ général : ses « vecteurs » peuvent être des polynômes (ex: $\mathbb{R}[t]_{\le 2}$), des matrices, ou des fonctions.

### 1. Indépendance linéaire et Base

* **Famille linéairement indépendante (libre)** : Aucun vecteur ne fait doublon (aucun ne peut s'écrire comme combinaison linéaire des autres). Formellement :
  

  $$
  \alpha_1 v_1 + \alpha_2 v_2 + \dots + \alpha_k v_k = 0_V \implies \alpha_1 = \alpha_2 = \dots = \alpha_k = 0
  $$

* **Base** $\mathcal{B} = \{b_1, \dots, b_n\}$ d'un sous-espace $H$ : C'est un ensemble de briques élémentaires **minimal**. Elle doit être :

  1. **Génératrice** ($\text{Span}(\mathcal{B}) = H$) : on peut tout construire avec.

  2. **Linéairement indépendante** : aucune brique n'est inutile.

### 2. Le vecteur de coordonnées $[v]_{\mathcal{B}}$

Si $\mathcal{B} = \{b_1, \dots, b_n\}$ est une base de $V$, alors tout vecteur $v \in V$ s'écrit d'une **unique** façon :

$$
v = c_1 b_1 + c_2 b_2 + \dots + c_n b_n
$$


Le vecteur colonne $[v]_{\mathcal{B}} = \begin{pmatrix} c_1 \\ \vdots \\ c_n \end{pmatrix} \in \mathbb{R}^n$ s'appelle le **vecteur de coordonnées** de $v$ dans la base $\mathcal{B}$.

> [!info] Pourquoi c'est un super-pouvoir ?
> L'application $v \mapsto [v]_{\mathcal{B}}$ est un **isomorphisme** (une traduction parfaite, linéaire et bijective) entre $V$ et $\mathbb{R}^n$.
> **Exemple** : Dans l'espace des polynômes $\mathbb{R}[t]_{\le 2}$ avec la base $\mathcal{B} = \{1, t, t^2\}$, le polynôme $p(t) = 3 - 2t + 5t^2$ devient simplement $[p]_{\mathcal{B}} = \begin{pmatrix} 3 \\ -2 \\ 5 \end{pmatrix}$. Tu peux faire tous tes calculs dans $\mathbb{R}^3$ !

Dans $\mathbb{R}^n$, si tu ranges les vecteurs de $\mathcal{B}$ en colonnes dans une matrice $P_{\mathcal{B}} = \begin{pmatrix} b_1 & \cdots & b_n \end{pmatrix}$ :

$$
v = P_{\mathcal{B}}[v]_{\mathcal{B}} \iff [v]_{\mathcal{B}} = P_{\mathcal{B}}^{-1}v
$$

> [!tip] Procédure : Trouver une base de $\text{Col}(A)$ et de $\text{Nul}(A)$
>
> 1. Échelonner la matrice $A$ jusqu'à sa forme échelonnée réduite $R$.
>
> 2. **Pour** $\text{Col}(A)$ : Repérer quelles colonnes ont un pivot dans $R$, puis prendre ces **mêmes colonnes dans la matrice originale** $A$.
>
> 3. **Pour** $\text{Nul}(A)$ : Résoudre $Rx = 0$ en exprimant les variables pivots en fonction des variables libres. Écrire la solution sous forme vectorielle paramétrique : les vecteurs qui multiplient chaque variable libre forment une base de $\text{Nul}(A)$.

> [!warning] Piège classique
> Ne prends **jamais** les colonnes de la matrice échelonnée $R$ pour former une base de $\text{Col}(A)$ ! Les opérations sur les lignes changent l'espace des colonnes. Prends toujours les colonnes de $A$.

## Semaine 8 : Matrices d'applications, Changement de base et Rang

### 1. Matrice d'une application linéaire $[T]_{\mathcal{B},\mathcal{C}}$

Soit $T : V \to W$ une application linéaire, $\mathcal{B} = \{b_1, \dots, b_m\}$ une base de **départ** ($V$) et $\mathcal{C} = \{c_1, \dots, c_n\}$ une base d'**arrivée** ($W$).
On veut une matrice qui fasse le même travail que $T$, mais sur les coordonnées :

$$
[T(x)]_{\mathcal{C}} = [T]_{\mathcal{B},\mathcal{C}} [x]_{\mathcal{B}}
$$

> [!tip] Procédure : Construire $[T]_{\mathcal{B},\mathcal{C}}$
>
> 1. Calcule l'image de chaque vecteur de la base de départ : $T(b_1), T(b_2), \dots, T(b_m)$.
>
> 2. Exprime chaque résultat dans la base d'arrivée $\mathcal{C}$ pour obtenir $[T(b_1)]_{\mathcal{C}}, \dots, [T(b_m)]_{\mathcal{C}}$.
>
> 3. Mets ces vecteurs de coordonnées en **colonnes** :
>    
>
>    $$
>    [T]_{\mathcal{B},\mathcal{C}} = \begin{pmatrix} [T(b_1)]_{\mathcal{C}} & [T(b_2)]_{\mathcal{C}} & \cdots & [T(b_m)]_{\mathcal{C}} \end{pmatrix}
>    $$

* Si $V = W$ et $\mathcal{B} = \mathcal{C}$, on note simplement $[T]_{\mathcal{B}}$.

* **Composition** : $[S \circ T]_{\mathcal{B},\mathcal{D}} = [S]_{\mathcal{C},\mathcal{D}} [T]_{\mathcal{B},\mathcal{C}}$.

### 2. Changement de base $P_{\mathcal{B} \to \mathcal{C}}$

Tu connais les coordonnées d'un vecteur $x$ dans une base $\mathcal{B}$, et tu veux ses coordonnées dans une autre base $\mathcal{C}$. La matrice de passage $P_{\mathcal{B} \to \mathcal{C}}$ fait cette conversion :

$$
[x]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}} [x]_{\mathcal{B}}
$$


C'est en fait la matrice de l'application identité : ses colonnes sont les coordonnées des vecteurs de $\mathcal{B}$ écrits dans $\mathcal{C}$, soit $P_{\mathcal{B} \to \mathcal{C}} = \begin{pmatrix} [b_1]_{\mathcal{C}} & \cdots & [b_n]_{\mathcal{C}} \end{pmatrix}$.

> [!tip] Procédure : Calculer $P_{\mathcal{B} \to \mathcal{C}}$ dans $\mathbb{R}^n$
> Dans $\mathbb{R}^n$, on a $P_{\mathcal{B} \to \mathcal{C}} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}}$. Pour éviter de calculer l'inverse à la main :
>
> 1. Forme la matrice augmentée $\begin{pmatrix} P_{\mathcal{C}} & \vert & P_{\mathcal{B}} \end{pmatrix}$.
>
> 2. Réduis par Gauss-Jordan jusqu'à avoir l'identité à gauche : $\begin{pmatrix} I_n & \vert & P_{\mathcal{B} \to \mathcal{C}} \end{pmatrix}$.

* **Changement de base pour une application** $T : V \to V$ : Si tu passes de la base $\mathcal{B}$ à $\mathcal{B}'$, avec $P = P_{\mathcal{B}' \to \mathcal{B}}$, alors :
  

  $$
  [T]_{\mathcal{B}'} = P^{-1}[T]_{\mathcal{B}}P
  $$

### 3. Dimension, Espace des lignes et Théorème du Rang

* La **dimension** $\dim(V)$ est le nombre de vecteurs dans n'importe quelle base de $V$.

  * $\dim(\mathbb{R}^n) = n$

  * $\dim(\mathbb{R}[t]_{\le n}) = n + 1$ *(attention au terme constant* $1$ *!)*

  * $\dim(\mathbb{M}_{n \times m}(\mathbb{R})) = n \cdot m$

* **Théorème de la Base** : Si $\dim(V) = n$, toute famille de **exactement** $n$ **vecteurs** qui est *soit* libre, *soit* génératrice est automatiquement une base. (Tu n'as qu'une seule condition à vérifier).

* **Espace des lignes** $\text{Row}(A) = \text{Col}(A^T)$ : Contrairement aux colonnes, les opérations sur les lignes ne changent **pas** l'espace des lignes. Une base de $\text{Row}(A)$ est donc donnée directement par les **lignes non nulles** de n'importe quelle forme échelonnée $U$ de $A$.

* **Théorème du Rang** : Pour une matrice $A$ de taille $n \times m$ :
  

  $$
  \text{rang}(A) = \dim(\text{Col}(A)) = \dim(\text{Row}(A)) = \text{nombre de pivots}
  $$

  $$
  \text{rang}(A) + \dim(\text{Nul}(A)) = m \quad (\text{nombre de colonnes})
  $$

  
  Pour une application linéaire $T : V \to W$ :
  

  $$
  \dim(\text{Im}(T)) + \dim(\text{Ker}(T)) = \dim(V)
  $$

## Semaine 9 : Valeurs propres, Vecteurs propres et Diagonalisation

### 1. L'intuition géométrique

Quand une matrice carrée $A$ ($n \times n$) multiplie un vecteur $x$, en général elle change à la fois sa longueur et sa direction.
Un **vecteur propre** $x \neq 0$ est une direction spéciale qui **ne tourne pas** : $A$ ne fait que l'étirer, le rétrécir ou le retourner d'un facteur $\lambda$ (la **valeur propre**) :

$$
Ax = \lambda x \iff (A - \lambda I_n)x = 0
$$

* L'**espace propre** associé à $\lambda$ est $E_\lambda = \text{Nul}(A - \lambda I_n)$ (tous les vecteurs propres de $\lambda$, plus le vecteur nul).

* Pour qu'il existe une solution non nulle $x \neq 0$, la matrice $A - \lambda I_n$ ne doit pas être inversible, donc son déterminant doit être nul :
  

  $$
  c_A(\lambda) = \det(A - \lambda I_n) = 0 \quad (\text{Polynôme caractéristique})
  $$

### 2. Diagonalisation ($A = PDP^{-1}$)

Diagonaliser $A$, c'est changer de base pour passer dans une **base de vecteurs propres**. Dans cette nouvelle base, la matrice devient diagonale ($D$), ce qui rend les calculs triviaux (par exemple $A^k = PD^kP^{-1}$).

> [!tip] Procédure : Diagonaliser une matrice $A$ ($n \times n$)
>
> 1. **Trouver les valeurs propres** : Calcule $c_A(\lambda) = \det(A - \lambda I_n) = 0$ et trouve ses racines $\lambda_1, \dots, \lambda_p$.
>
>    * *Astuce* : Si $A$ est triangulaire, les valeurs propres sont directement les nombres sur la diagonale.
>
> 2. **Trouver les vecteurs propres** : Pour chaque $\lambda_k$, résous $(A - \lambda_k I_n)x = 0$ pour trouver une base de $E_{\lambda_k}$.
>
> 3. **Vérifier si c'est diagonalisable** : Compte le nombre total de vecteurs propres trouvés.
>
>    * Si tu en as **strictement moins que** $n$ : $A$ n'est **pas** diagonalisable.
>
>    * Si tu en as **exactement** $n$ : $A$ est diagonalisable !
>
> 4. **Écrire** $P$ **et** $D$ : Mets les $n$ vecteurs propres en colonnes dans $P$, et les valeurs propres correspondantes **dans le même ordre** sur la diagonale de $D$. Tu as alors $A = PDP^{-1}$.

> [!info] Critère des multiplicités
> Pour chaque valeur propre $\lambda$, on a toujours $1 \le \dim(E_\lambda) \le \text{multiplicité algébrique de } \lambda$.
> $A$ est diagonalisable sur $\mathbb{R}$ ssi $c_A(\lambda)$ n'a que des racines réelles **et** $\dim(E_\lambda) = \text{multiplicité algébrique}$ pour chaque $\lambda$.

## Semaine 10 : Applications linéaires et Valeurs propres complexes

### 1. Diagonaliser une application linéaire $T : V \to V$

Les valeurs propres sont une propriété intrinsèque de $T$ (elles ne dépendent pas de la base choisie, car deux matrices semblables $B = P^{-1}AP$ ont le même polynôme caractéristique).

* Pour trouver les valeurs/vecteurs propres de $T$ : choisis une base simple $\mathcal{B}$, calcule $M = [T]_{\mathcal{B}}$, trouve les valeurs/vecteurs propres de $M$, puis retraduis les vecteurs propres en éléments de $V$.

### 2. Valeurs propres complexes (pour une matrice réelle $A$)

Certaines matrices réelles, comme une rotation dans $\mathbb{R}^2$, n'ont aucune direction fixe, donc aucune valeur propre réelle (ex: $\lambda^2 + 1 = 0 \implies \lambda = \pm i$).

* Les valeurs propres complexes non réelles viennent toujours par **paires conjuguées** : $\lambda = a - bi$ et $\bar{\lambda} = a + bi$.

* Si $v$ est un vecteur propre pour $\lambda$, alors son conjugué $\bar{v}$ est automatiquement un vecteur propre pour $\bar{\lambda}$ (pas besoin de refaire le système !).

* **Interprétation géométrique (**$2 \times 2$**)** : Une matrice $A$ ($2 \times 2$) avec valeurs propres $a \pm bi$ ($b \neq 0$) est semblable à une matrice de **rotation-homothétie** :
  

  $$
  A = P C P^{-1} \quad \text{avec } C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix} \text{ et } P = \begin{pmatrix} \text{Re}(v) & \text{Im}(v) \end{pmatrix}
  $$

  
  où $v$ est un vecteur propre associé à $\lambda = a - bi$. Le facteur d'agrandissement est $r = \sqrt{a^2 + b^2}$.

![[math111_vecteurs_propres_diag.png]]

## Semaine 11 : Produit scalaire, Orthogonalité et Projections

On introduit la géométrie euclidienne dans $\mathbb{R}^n$ : longueurs, distances et angles droits.

### 1. Définitions de base

* **Produit scalaire** : $\langle u, v \rangle = u^T v = u_1 v_1 + \dots + u_n v_n$ (c'est un nombre réel, pas un vecteur).

* **Norme (longueur)** : $\|v\| = \sqrt{\langle v, v \rangle}$. **Distance** : $\text{dist}(u, v) = \|u - v\|$.

* **Orthogonalité** : $u \perp v \iff \langle u, v \rangle = 0$.

* **Complément orthogonal** $W^\perp$ : L'ensemble de tous les vecteurs de $\mathbb{R}^n$ qui sont orthogonaux à tous les vecteurs de $W$.

  * Liens fondamentaux : $(\text{Row}(A))^\perp = \text{Nul}(A)$ et $(\text{Col}(A))^\perp = \text{Nul}(A^T)$.

### 2. Bases orthogonales et orthonormales

* Une famille $\{u_1, \dots, u_p\}$ est **orthogonale** si les vecteurs sont deux à deux perpendiculaires ($\langle u_i, u_j \rangle = 0$ pour $i \neq j$).

* Elle est **orthonormale** si en plus chaque vecteur est de longueur $1$ ($\|u_i\| = 1$).

* **Matrice à colonnes orthonormales** $Q$ : Elle vérifie $Q^T Q = I$. Si $Q$ est carrée, on dit qu'elle est **orthogonale** et son inverse est gratuit : $Q^{-1} = Q^T$.

> [!info] L'avantage énorme des bases orthogonales
> Pour trouver les coordonnées d'un vecteur $y$ dans une base orthogonale $\{u_1, \dots, u_p\}$, plus besoin de résoudre un système linéaire ! Chaque coefficient se calcule directement par un produit scalaire :
> 
>
> $$
> c_i = \frac{\langle y, u_i \rangle}{\langle u_i, u_i \rangle}
> $$

### 3. Projection orthogonale et Meilleure Approximation

Soit $W$ un sous-espace de $\mathbb{R}^n$ muni d'une **base orthogonale** $\{u_1, \dots, u_p\}$.
Tout vecteur $y \in \mathbb{R}^n$ se décompose de manière unique en $y = y^* + z$, avec $y^* \in W$ (l'ombre de $y$ sur $W$) et $z \in W^\perp$ (la composante perpendiculaire à $W$).

* **Formule de la projection** :
  

  $$
  y^* = \text{proj}_W(y) = \frac{\langle y, u_1 \rangle}{\langle u_1, u_1 \rangle} u_1 + \frac{\langle y, u_2 \rangle}{\langle u_2, u_2 \rangle} u_2 + \dots + \frac{\langle y, u_p \rangle}{\langle u_p, u_p \rangle} u_p
  $$

  
  *(Si la base est orthonormale et rangée dans* $Q$*, la formule se simplifie en* $\text{proj}_W(y) = QQ^T y$*).*

* **Théorème de la Meilleure Approximation** : $y^* = \text{proj}_W(y)$ est le point de $W$ le **plus proche** de $y$. La distance entre $y$ et $W$ est $\|y - y^*\|$.

> [!warning] Piège classique
> La formule de projection $\sum \frac{\langle y, u_i \rangle}{\langle u_i, u_i \rangle} u_i$ ne fonctionne **QUE** si $\{u_1, \dots, u_p\}$ est une base **orthogonale** de $W$ ! Si elle ne l'est pas, il faut d'abord appliquer Gram-Schmidt (Semaine 12).

## Semaine 12 : Gram-Schmidt, Factorisation QR et Moindres carrés

### 1. L'algorithme de Gram-Schmidt

Tu as une base quelconque $\{x_1, \dots, x_p\}$ d'un sous-espace $W$, et tu veux la transformer en une **base orthogonale** $\{v_1, \dots, v_p\}$.

**L'idée** : Tu gardes le premier vecteur tel quel. Pour le deuxième, tu lui soustrais sa projection sur le premier (pour ne garder que la partie perpendiculaire). Pour le troisième, tu lui soustrais ses projections sur les deux premiers, etc.

> [!tip] Procédure : Gram-Schmidt
>
> 1. $v_1 = x_1$
>
> 2. $v_2 = x_2 - \frac{\langle x_2, v_1 \rangle}{\langle v_1, v_1 \rangle} v_1$
>
> 3. $v_3 = x_3 - \frac{\langle x_3, v_1 \rangle}{\langle v_1, v_1 \rangle} v_1 - \frac{\langle x_3, v_2 \rangle}{\langle v_2, v_2 \rangle} v_2$
>
> 4. Et ainsi de suite jusqu'à $v_p$.
>
> 5. *(Optionnel)* Si on demande une base **orthonormale**, divise chaque vecteur par sa norme à la fin : $u_k = \frac{v_k}{\|v_k\|}$.

![[math111_projection_gram_schmidt.png]]

### 2. Factorisation $QR$

Si une matrice $A$ ($n \times m$) a des colonnes linéairement indépendantes, on peut la factoriser en $A = QR$ :

* $Q$ ($n \times m$) : Ses colonnes sont les vecteurs de la base **orthonormale** de $\text{Col}(A)$ obtenue par Gram-Schmidt sur les colonnes de $A$.

* $R$ ($m \times m$) : Matrice triangulaire supérieure inversible (avec des éléments positifs sur la diagonale). Puisque $Q^T Q = I_m$, on la calcule instantanément par :
  

  $$
  R = Q^T A
  $$

### 3. Solutions au sens des moindres carrés (Least-Squares)

Tu veux résoudre un système $Ax = b$, mais il est **incompatible** (aucune solution exacte, car $b \notin \text{Col}(A)$).
On cherche alors la meilleure solution approchée $x^*$ qui **minimise l'erreur** $\|b - Ax\|$.

**L'idée** : On remplace $b$ par son ombre $b^* = \text{proj}_{\text{Col}(A)}(b)$, et on résout $Ax^* = b^*$.

> [!tip] Procédure : Trouver la solution aux moindres carrés
> **Méthode 1 : Les équations normales (la plus utilisée)**
> Résous simplement le système linéaire (toujours compatible !) :
> 
>
> $$
> A^T A x^* = A^T b
> $$
>
> 
> *Si les colonnes de* $A$ *sont indépendantes,* $A^T A$ *est inversible et la solution est unique.*
>
> **Méthode 2 : Si tu as déjà la factorisation** $A = QR$
> Résous le système triangulaire (très rapide par substitution) :
> 
>
> $$
> R x^* = Q^T b
> $$

> [!example] Application classique : Droite de régression (Line of best fit)
> On te donne des points $(t_1, y_1), \dots, (t_n, y_n)$ et on veut la droite $y = \beta_0 + \beta_1 t$ qui passe au plus près de tous les points.
>
> 1. Écris le système idéal $\beta_0 + \beta_1 t_i = y_i$ sous forme matricielle $Ax = b$ :
>    
>
>    $$
>    A = \begin{pmatrix} 1 & t_1 \\ 1 & t_2 \\ \vdots & \vdots \\ 1 & t_n \end{pmatrix}, \quad x = \begin{pmatrix} \beta_0 \\ \beta_1 \end{pmatrix}, \quad b = \begin{pmatrix} y_1 \\ y_2 \\ \vdots \\ y_n \end{pmatrix}
>    $$
>
> 2. Résous les équations normales $A^T A x^* = A^T b$ pour trouver $\beta_0$ et $\beta_1$.

![[math111_moindres_carres.png]]

---

## Complément Semaine 12 : Matrices Symétriques, Théorème Spectral et SVD

*(Voir aussi les recettes pratiques détaillées dans [[Kit_Survie_HW7-12#Homework 12 : Matrices symétriques, Théorème spectral et SVD|Kit de survie HW 12]].)*

### 1. Matrices symétriques et Théorème spectral
Une matrice carrée $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ est **symétrique** si $A^T = A$.
* **Valeurs propres réelles** : Toutes les valeurs propres d'une matrice symétrique réelle sont réelles.
* **Orthogonalité automatique** : Deux vecteurs propres associés à des valeurs propres **distinctes** sont automatiquement orthogonaux.
* **Théorème spectral** : $A$ est symétrique $\iff$ $A$ est **orthogonalement diagonalisable**, c'est-à-dire $A = P D P^T$ avec $P$ orthogonale ($P^{-1} = P^T$) et $D$ diagonale.
* **Décomposition spectrale** (somme de matrices de rang 1) :
  $$A = \lambda_1 u_1 u_1^T + \lambda_2 u_2 u_2^T + \dots + \lambda_n u_n u_n^T$$

### 2. Décomposition en Valeurs Singulières (SVD)
Toute matrice rectangulaire $A \in \mathbb{M}_{m \times n}(\mathbb{R})$ (même non carrée, même non diagonalisable !) admet une factorisation :
$$A = U \Sigma V^T$$
avec $U \in \mathbb{M}_{m \times m}$ orthogonale, $V \in \mathbb{M}_{n \times n}$ orthogonale, et $\Sigma \in \mathbb{M}_{m \times n}$ diagonale contenant les **valeurs singulières** $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$ (où $\sigma_i = \sqrt{\lambda_i(A^T A)}$ et $r = \operatorname{rang}(A)$).

![[math111_svd_geometrie.png]]

---

## Pour aller plus loin
- **Version express** : [[Resume_Condense_S7-S12|Résumé Condensé S7–S12]] · [[Kit_Survie_HW7-12|Kit de Survie HW 7–12]] · [[Formulaire_Algebre_Lineaire|Formulaire Algèbre Linéaire]]
- **Entraînement** : [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Série d'exercices corrigés — Semaines 7 à 12]]
- **Pont inter-cours** : Le théorème spectral garantit que le **tenseur d'inertie** $\mathbf{I}_G$ (symétrique !) en [[Guide_Revision_S1-S8#Semaine 7 : Dynamique et Cinématique du Corps Solide|Physique I — Corps Solide]] possède toujours une base orthonormée d'axes principaux d'inertie !