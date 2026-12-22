---
title: "Algèbre Linéaire — Synthèse Théorique (Semaines 1 à 6)"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-6"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/cours
  - theme/systemes-lineaires
  - theme/determinants
  - theme/espaces-vectoriels
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Cours_Complet_S7-S12|Suite : Semaines 7 à 12]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S1-S6_Systemes_Determinants_Espaces|Exercices S1–S6]]

# Algèbre Linéaire — Compilation de la Théorie (Semaines 1 à 6)

> [!info] À propos de ce document
> Ce document regroupe l'ensemble des définitions, théorèmes, propriétés et interprétations géométriques vus dans le cours **Math 111 (Linear Algebra)**. Dans tout le cours, nous travaillons sur le corps des nombres réels $\mathbb{R}$.

---

## 1. Systèmes d'Équations Linéaires et Matrices (Semaines 1 & 2)

### 1.1 Définitions de base

> [!info] Définition : Équation linéaire
> Une **équation linéaire** dans les variables $x_1, x_2, \dots, x_m$ est une équation qui peut s'écrire sous la forme :
> $$a_1x_1 + a_2x_2 + \dots + a_mx_m = b$$
> où $a_1, \dots, a_m, b \in \mathbb{R}$ sont des constantes données (les coefficients).

> [!info] Définition : Système linéaire et Ensemble de solutions
> - Un **système d'équations linéaires** (ou système linéaire) est une collection d'une ou plusieurs équations linéaires impliquant les mêmes variables.
> - Une **solution** d'un système est un $m$-uplet $(s_1, s_2, \dots, s_m) \in \mathbb{R}^m$ qui vérifie toutes les équations du système simultanément.
> - L'**ensemble des solutions** est l'ensemble de toutes les solutions possibles.
> - Un système est dit **compatible** (*consistent*) s'il possède au moins une solution, et **incompatible** (*inconsistent*) s'il n'en possède aucune.

> [!abstract] Théorème : Nombre de solutions
> Tout système d'équations linéaires possède :
> 1. **Aucune solution** (système incompatible),
> 2. **Une unique solution**, ou
> 3. **Une infinité de solutions**.

### 1.2 Représentation Matricielle

Pour un système général de $n$ équations à $m$ inconnues :
$$\begin{cases} a_{11}x_1 + a_{12}x_2 + \dots + a_{1m}x_m = b_1 \\ a_{21}x_1 + a_{22}x_2 + \dots + a_{2m}x_m = b_2 \\ \vdots \\ a_{n1}x_1 + a_{n2}x_2 + \dots + a_{nm}x_m = b_n \end{cases}$$

On associe deux matrices :
- **La matrice des coefficients** $A = (a_{ij}) \in \mathcal{M}_{n \times m}(\mathbb{R})$ de taille $n \times m$ ($n$ lignes, $m$ colonnes).
- **La matrice augmentée** $(A \mid \mathbf{b})$ de taille $n \times (m+1)$ :
$$(A \mid \mathbf{b}) = \begin{pmatrix} a_{11} & a_{12} & \dots & a_{1m} & \bigm| & b_1 \\ a_{21} & a_{22} & \dots & a_{2m} & \bigm| & b_2 \\ \vdots & \vdots & \ddots & \vdots & \bigm| & \vdots \\ a_{n1} & a_{n2} & \dots & a_{nm} & \bigm| & b_n \end{pmatrix}$$

### 1.3 Opérations Élémentaires et Échelonnement (Pivot de Gauss)

> [!tip] Opérations élémentaires sur les lignes
> Ces opérations transforment un système en un système **équivalent** (ayant exactement le même ensemble de solutions) et sont toutes **inversibles** :
> - **Type I (Échange) :** Échanger deux lignes ($R_i \leftrightarrow R_j$).
> - **Type II (Mise à l'échelle) :** Multiplier une ligne par un scalaire non nul $\lambda \in \mathbb{R} \setminus \{0\}$ ($R_i \leftarrow \lambda R_i$).
> - **Type III (Combinaison) :** Ajouter un multiple d'une ligne à une autre ligne ($R_i \leftarrow R_i + \alpha R_j$).

> [!warning] Unicité de la forme échelonnée
> - Une forme échelonnée (*Row Echelon Form - REF*) d'une matrice $A$ **n'est pas unique**.
> - En revanche, la **forme échelonnée réduite** (*Reduced Row Echelon Form - RREF*) est **unique**.

> [!info] Définition : Variables de base et variables libres
> - Les variables correspondant aux colonnes ayant un pivot sont appelées **variables de base** (*basic variables* ou variables principales).
> - Les autres variables sont appelées **variables libres** (*free variables*) et servent de paramètres.
> 
> **Relation fondamentale :**
> $$\text{Nombre de pivots} + \text{Nombre de variables libres} = \text{Nombre de colonnes de } A = m \text{ (nombre d'inconnues)}$$

> [!abstract] Théorème d'Existence et d'Unicité
> Un système linéaire est **compatible** si et seulement si la dernière colonne de sa matrice augmentée $(A \mid \mathbf{b})$ **n'est pas une colonne pivot** (c'est-à-dire que sa forme échelonnée ne contient aucune ligne de la forme $(0 \quad 0 \dots 0 \mid b)$ avec $b \neq 0$).
> 
> S'il est compatible, le système admet :
> 1. **Une solution unique** $\iff$ il n'y a **aucune variable libre** (toutes les colonnes de $A$ ont un pivot).
> 2. **Une infinité de solutions** $\iff$ il y a **au moins une variable libre**.

---

## 2. Vecteurs dans $\mathbb{R}^n$, Combinaisons Linéaires et Indépendance (Semaines 2 & 3)

### 2.1 Combinaisons linéaires et Enveloppe linéaire (Span)

> [!info] Définition : Combinaison linéaire et Span
> Soient $\mathbf{v}_1, \dots, \mathbf{v}_k \in \mathbb{R}^n$.
> - Un vecteur $\mathbf{u} \in \mathbb{R}^n$ est une **combinaison linéaire** de $\mathbf{v}_1, \dots, \mathbf{v}_k$ s'il existe des scalaires (poids) $\alpha_1, \dots, \alpha_k \in \mathbb{R}$ tels que :
> $$\mathbf{u} = \alpha_1\mathbf{v}_1 + \alpha_2\mathbf{v}_2 + \dots + \alpha_k\mathbf{v}_k$$
> - L'**enveloppe linéaire** (ou sous-espace engendré), notée $\text{Span}\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$, est l'ensemble de toutes les combinaisons linéaires possibles de ces vecteurs :
> $$\text{Span}\{\mathbf{v}_1, \dots, \mathbf{v}_k\} = \{\alpha_1\mathbf{v}_1 + \dots + \alpha_k\mathbf{v}_k \mid \alpha_1, \dots, \alpha_k \in \mathbb{R}\}$$
> *(Note : $\text{Span}\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ contient toujours le vecteur nul $\mathbf{0}$).*

> [!tip] Interprétation géométrique du Span dans $\mathbb{R}^2$ et $\mathbb{R}^3$
> - **1 vecteur non nul :** $\text{Span}\{\mathbf{u}\}$ est une **droite** passant par l'origine $\mathbf{0}$.
> - **2 vecteurs non colinéaires :** $\text{Span}\{\mathbf{u}, \mathbf{v}\}$ est un **plan** passant par l'origine $\mathbf{0}$ (qui couvre tout $\mathbb{R}^2$ si on est dans $\mathbb{R}^2$).

> [!abstract] Théorème Fondamental des Équations Linéaires (Cycle de 3 équivalences)
> Soit $A = (\mathbf{a}_1 \quad \mathbf{a}_2 \dots \mathbf{a}_m) \in \mathcal{M}_{n \times m}(\mathbb{R})$ et $\mathbf{b} \in \mathbb{R}^n$. Les trois affirmations suivantes sont **logiquement équivalentes** :
> 1. **Équation matricielle :** $A\mathbf{x} = \mathbf{b}$ possède au moins une solution $\mathbf{x} \in \mathbb{R}^m$.
> 2. **Équation vectorielle :** $\mathbf{b}$ est une combinaison linéaire des colonnes de $A$, c'est-à-dire $\mathbf{b} \in \text{Span}\{\mathbf{a}_1, \dots, \mathbf{a}_m\}$.
> 3. **Système linéaire :** Le système linéaire de matrice augmentée $(A \mid \mathbf{b})$ est compatible.

### 2.2 Systèmes Homogènes vs Non-homogènes

> [!info] Définition : Système homogène
> Un système est **homogène** s'il s'écrit $A\mathbf{x} = \mathbf{0}$.
> - Il est **toujours compatible** car il admet toujours la **solution triviale** $\mathbf{x} = \mathbf{0}$.
> - Il admet des **solutions non-triviales** ($\mathbf{x} \neq \mathbf{0}$) $\iff$ il possède **au moins une variable libre**.

> [!tip] Structure de l'ensemble des solutions de $A\mathbf{x} = \mathbf{b}$
> Si $A\mathbf{x} = \mathbf{b}$ est compatible et $\mathbf{s}_p$ est une **solution particulière** quelconque ($A\mathbf{s}_p = \mathbf{b}$), alors l'ensemble complet des solutions $S$ s'obtient en translatant l'ensemble des solutions $S_h$ du système homogène $A\mathbf{x} = \mathbf{0}$ :
> $$S = \mathbf{s}_p + S_h = \{\mathbf{s}_p + \mathbf{s}_h \mid A\mathbf{s}_h = \mathbf{0}\}$$
> Géométriquement, c'est un sous-espace vectoriel décalé (translaté) par le vecteur $\mathbf{s}_p$.

### 2.3 Indépendance Linéaire

> [!info] Définition : Indépendance et dépendance linéaire
> Une famille finie de vecteurs $\{\mathbf{v}_1, \dots, \mathbf{v}_m\}$ dans $\mathbb{R}^n$ est dite :
> - **Linéairement indépendante (l.i.)** (ou libre) si l'équation vectorielle :
> $$x_1\mathbf{v}_1 + x_2\mathbf{v}_2 + \dots + x_m\mathbf{v}_m = \mathbf{0}$$
> admet **uniquement la solution triviale** $x_1 = x_2 = \dots = x_m = 0$.
> - **Linéairement dépendante (l.d.)** (ou liée) s'il existe des scalaires $x_1, \dots, x_m$ **non tous nuls** vérifiant l'équation.

> [!abstract] Lien avec la matrice $A = (\mathbf{v}_1 \dots \mathbf{v}_m)$
> Les colonnes de $A$ sont **linéairement indépendantes** $\iff$ l'équation $A\mathbf{x} = \mathbf{0}$ n'admet que la solution triviale $\mathbf{x} = \mathbf{0}$ $\iff$ **chaque colonne de $A$ possède un pivot** (aucune variable libre).

> [!abstract] Théorème : Caractérisation des ensembles linéairement dépendants
> Soit $S = \{\mathbf{v}_1, \dots, \mathbf{v}_m\} \subset \mathbb{R}^n$.
> 1. **Combinaison des autres :** $S$ est linéairement dépendant $\iff$ au moins un des vecteurs $\mathbf{v}_j$ est combinaison linéaire des autres vecteurs de $S$.
> 2. **Plus de vecteurs que la dimension ($m > n$) :** Si $m > n$, alors tout ensemble de $m$ vecteurs dans $\mathbb{R}^n$ est **automatiquement linéairement dépendant**.
> 3. **Vecteur nul :** Tout ensemble contenant le vecteur nul $\mathbf{0}$ est **linéairement dépendant**.

---

## 3. Transformations Linéaires et Calcul Matriciel (Semaines 3 & 4)

### 3.1 Transformations de $\mathbb{R}^m \to \mathbb{R}^n$

> [!info] Définition : Transformation linéaire
> Une application $T : \mathbb{R}^m \to \mathbb{R}^n$ est une **transformation linéaire** si pour tous $\mathbf{x}, \mathbf{y} \in \mathbb{R}^m$ et tout scalaire $\lambda \in \mathbb{R}$ :
> 1. $T(\mathbf{x} + \mathbf{y}) = T(\mathbf{x}) + T(\mathbf{y})$
> 2. $T(\lambda\mathbf{x}) = \lambda T(\mathbf{x})$
> 
> **Propriétés immédiates :**
> - $T(\mathbf{0}) = \mathbf{0}$ *(Attention : $T(\mathbf{0}) = \mathbf{0}$ est une condition nécessaire mais **pas suffisante** pour être linéaire !)*
> - $T(\lambda\mathbf{u} + \mu\mathbf{v}) = \lambda T(\mathbf{u}) + \mu T(\mathbf{v})$.

> [!abstract] Théorème : Matrice standard d'une transformation linéaire
> Toute transformation linéaire $T : \mathbb{R}^m \to \mathbb{R}^n$ peut s'écrire comme une transformation matricielle $T(\mathbf{x}) = A\mathbf{x}$, où l'unique **matrice standard** $A \in \mathcal{M}_{n \times m}(\mathbb{R})$ a pour colonnes les images des vecteurs de la base canonique $(\mathbf{e}_1, \dots, \mathbf{e}_m)$ de $\mathbb{R}^m$ :
> $$A = \begin{pmatrix} T(\mathbf{e}_1) & \bigm| & T(\mathbf{e}_2) & \bigm| & \dots & \bigm| & T(\mathbf{e}_m) \end{pmatrix}$$

### 3.2 Injectivité, Surjectivité et Bijectivité

| Propriété de $T_A : \mathbb{R}^m \to \mathbb{R}^n$ | Définition fonctionnelle | Caractérisation via la matrice $A \in \mathcal{M}_{n \times m}(\mathbb{R})$ | Condition sur les dimensions |
| :--- | :--- | :--- | :--- |
| **Injective** (*one-to-one*) | $T(\mathbf{x}) = T(\mathbf{y}) \implies \mathbf{x} = \mathbf{y}$ | • $A\mathbf{x} = \mathbf{0}$ n'a que la solution triviale $\mathbf{x} = \mathbf{0}$<br>• Colonnes de $A$ sont **linéairement indépendantes**<br>• **Pivot dans chaque colonne** | Impossible si $m > n$ |
| **Surjective** (*onto*) | $\text{Im}(T) = \mathbb{R}^n$ | • $A\mathbf{x} = \mathbf{b}$ a une solution pour **tout** $\mathbf{b} \in \mathbb{R}^n$<br>• Colonnes de $A$ **engendrent** ($\text{Span}$) $\mathbb{R}^n$<br>• **Pivot dans chaque ligne** | Impossible si $m < n$ |
| **Bijective** (Inversible) | Injective **et** Surjective | • $A$ est une matrice carrée **inversible**<br>• Pivot dans chaque ligne et chaque colonne | Requiert $m = n$ |

> [!tip] Lien entre transformation linéaire et indépendance linéaire
> - L'image d'une famille **linéairement dépendante** par une application linéaire $T$ est **toujours linéairement dépendante**.
> - L'image d'une famille **linéairement indépendante** par $T$ reste linéairement indépendante **si et seulement si $T$ est injective**.

### 3.3 Opérations sur les Matrices et Inverse

> [!info] Matrices particulières (carrées $n \times n$)
> - **Triangulaire supérieure ($U$) :** Tous les coefficients sous la diagonale principale sont nuls ($a_{ij} = 0$ pour $i > j$).
> - **Triangulaire inférieure ($L$) :** Tous les coefficients au-dessus de la diagonale principale sont nuls ($a_{ij} = 0$ pour $i < j$).
> - **Diagonale ($D$) :** À la fois triangulaire supérieure et inférieure ($a_{ij} = 0$ pour $i \neq j$).

> [!abstract] Propriétés de la Transposée ($A^t$)
> Si $A \in \mathcal{M}_{n \times m}(\mathbb{R})$, sa transposée $A^t \in \mathcal{M}_{m \times n}(\mathbb{R})$ échange lignes et colonnes : $(A^t)_{ij} = A_{ji}$.
> 1. $(A^t)^t = A$
> 2. $(A + B)^t = A^t + B^t$
> 3. $(\lambda A)^t = \lambda A^t$
> 4. **Attention à l'ordre :** $(AB)^t = B^t A^t$

> [!info] Définition et Propriétés de l'Inverse ($A^{-1}$)
> Une matrice carrée $A \in \mathcal{M}_{n \times n}(\mathbb{R})$ est **inversible** s'il existe une matrice $C \in \mathcal{M}_{n \times n}(\mathbb{R})$ telle que :
> $$CA = I_n \quad \text{et} \quad AC = I_n$$
> Cette matrice $C$ est unique et notée $A^{-1}$.
> - $(A^{-1})^{-1} = A$
> - $(AB)^{-1} = B^{-1}A^{-1}$ *(ordre inversé)*
> - $(A^t)^{-1} = (A^{-1})^t$
> 
> **Cas $2 \times 2$ :** Pour $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$, $A$ est inversible $\iff ad - bc \neq 0$, et :
> $$A^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$
> 
> **Algorithme de Gauss-Jordan pour $A^{-1}$ :** Échelonner la matrice augmentée $(A \mid I_n)$ jusqu'à obtenir $(I_n \mid A^{-1})$.

---

## 4. Déterminants (Semaine 5)

### 4.1 Calcul du Déterminant

- **Matrice $2 \times 2$ :** $\det \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{pmatrix} = a_{11}a_{22} - a_{12}a_{21}$.
- **Matrice $3 \times 3$ (Règle de Sarrus) :**
  $$\det(A) = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31} - a_{11}a_{23}a_{32} - a_{12}a_{21}a_{33}$$
- **Développement par cofacteurs** (selon la ligne $i$ ou la colonne $j$) :
  $$\det(A) = \sum_{j=1}^n a_{ij} C_{ij} \quad \text{où le cofacteur est } C_{ij} = (-1)^{i+j} \det(A_{ij})$$
  ($A_{ij}$ étant la sous-matrice obtenue en supprimant la $i$-ème ligne et la $j$-ème colonne).

> [!abstract] Théorème : Matrices triangulaires
> Si $A \in \mathcal{M}_{n \times n}(\mathbb{R})$ est une matrice triangulaire (supérieure, inférieure, ou diagonale), son déterminant est le **produit de ses éléments diagonaux** :
> $$\det(A) = \prod_{i=1}^n a_{ii} = a_{11}a_{22}\dots a_{nn}$$

### 4.2 Propriétés Algébriques du Déterminant

> [!tip] Effet des opérations élémentaires sur les lignes (ou colonnes)
> Soit $A \in \mathcal{M}_{n \times n}(\mathbb{R})$ :
> 1. **Échange de deux lignes ($R_i \leftrightarrow R_j$) :** Change le signe du déterminant $\implies \det(B) = -\det(A)$.
> 2. **Multiplication d'UNE ligne par $\lambda \neq 0$ ($R_i \leftarrow \lambda R_i$) :** Multiplie le déterminant par $\lambda \implies \det(B) = \lambda\det(A)$.
> 3. **Ajout d'un multiple d'une ligne à une autre ($R_i \leftarrow R_i + \alpha R_j$) :** Le déterminant **ne change pas** $\implies \det(B) = \det(A)$.

> [!warning] Pièges classiques à éviter !
> - **Multiplication de toute la matrice par un scalaire $k \in \mathbb{R}$ :** Si $A$ est de taille $n \times n$, alors :
>   $$\det(kA) = k^n \det(A) \quad (\text{et NON } k\det(A) !)$$
> - **Somme de matrices :** En général, $\det(A + B) \neq \det(A) + \det(B)$.

> [!abstract] Autres propriétés fondamentales ($A, B \in \mathcal{M}_{n \times n}(\mathbb{R})$)
> - **Critère d'inversibilité :** $A$ est inversible $\iff \det(A) \neq 0 \iff$ les colonnes (et lignes) de $A$ sont linéairement indépendantes.
> - **Déterminant nul :** $\det(A) = 0$ si $A$ contient une ligne/colonne de zéros, ou deux lignes/colonnes identiques ou proportionnelles.
> - **Multiplicativité :** $\det(AB) = \det(A)\det(B)$.
> - **Inverse :** Si $A$ est inversible, $\det(A^{-1}) = \frac{1}{\det(A)}$.
> - **Transposée :** $\det(A^t) = \det(A)$ *(toute propriété vraie sur les lignes est donc vraie sur les colonnes)*.
> - **Matrices semblables :** Si $B = P^{-1}AP$, alors $\det(B) = \det(A)$.

### 4.3 Formules Optionnelles et Interprétation Géométrique

- **Règle de Cramer (Optionnel) :** Si $A$ est inversible, l'unique solution de $A\mathbf{x} = \mathbf{b}$ a pour composantes $x_i = \frac{\det(A_i(\mathbf{b}))}{\det(A)}$, où $A_i(\mathbf{b})$ est la matrice $A$ dont la $i$-ème colonne a été remplacée par $\mathbf{b}$.
- **Formule de la comatrice (Optionnel) :** $A^{-1} = \frac{1}{\det(A)} \text{adj}(A) = \frac{1}{\det(A)} C^t$.
- **Interprétation géométrique :**
  - Dans $\mathbb{R}^2$, l'**aire du parallélogramme** engendré par les colonnes de $A = (\mathbf{a}_1 \quad \mathbf{a}_2)$ vaut $|\det(A)|$.
  - Dans $\mathbb{R}^3$, le **volume du parallélépipède** engendré par les colonnes de $A = (\mathbf{a}_1 \quad \mathbf{a}_2 \quad \mathbf{a}_3)$ vaut $|\det(A)|$.

---

## 5. Théorème des Matrices Inversibles (Récapitulatif Global)

> [!abstract] Le Grand Théorème d'Équivalence (Matrice carrée $A \in \mathcal{M}_{n \times n}(\mathbb{R})$)
> Soit $A$ une matrice carrée de taille $n \times n$. Les affirmations suivantes sont **toutes équivalentes** :
> - **(a)** $A$ est une matrice **inversible**.
> - **(b)** $A$ est équivalente par lignes à la matrice identité $I_n$ ($\text{RREF}(A) = I_n$).
> - **(c)** $A$ possède **$n$ pivots**.
> - **(d)** L'équation homogène $A\mathbf{x} = \mathbf{0}$ admet **uniquement la solution triviale** $\mathbf{x} = \mathbf{0}$.
> - **(e)** Les colonnes de $A$ forment une famille **linéairement indépendante** dans $\mathbb{R}^n$.
> - **(f)** La transformation linéaire $\mathbf{x} \mapsto A\mathbf{x}$ est **injective** (*one-to-one*).
> - **(g)** L'équation $A\mathbf{x} = \mathbf{b}$ admet au moins une solution pour **tout** $\mathbf{b} \in \mathbb{R}^n$.
> - **(h)** Les colonnes de $A$ **engendrent** ($\text{Span}$) tout $\mathbb{R}^n$.
> - **(i)** La transformation linéaire $\mathbf{x} \mapsto A\mathbf{x}$ est **surjective** (*onto*).
> - **(j)** Il existe une matrice $C \in \mathcal{M}_{n \times n}(\mathbb{R})$ telle que $CA = I_n$.
> - **(k)** Il existe une matrice $D \in \mathcal{M}_{n \times n}(\mathbb{R})$ telle que $AD = I_n$.
> - **(l)** La transposée $A^t$ est une matrice inversible.
> - **(m)** $\det(A) \neq 0$.

---

## 6. Espaces Vectoriels Abstraits et Sous-espaces (Semaine 6)

### 6.1 Espaces Vectoriels et Sous-espaces

> [!info] Définition : Espace vectoriel réel ($V$)
> Un **espace vectoriel** sur $\mathbb{R}$ est un ensemble non vide $V$ muni d'une addition interne ($\mathbf{u} + \mathbf{v} \in V$) et d'une multiplication par un scalaire ($\alpha\mathbf{u} \in V$) vérifiant les 8 axiomes standards (associativité, commutativité, élément neutre $\mathbf{0}$, opposé $-\mathbf{u}$, distributivités, et $1\mathbf{u} = \mathbf{u}$).
> 
> **Propriétés arithmétiques de base :**
> 1. $0\mathbf{u} = \mathbf{0}$
> 2. $\alpha\mathbf{0} = \mathbf{0}$
> 3. $-\mathbf{u} = (-1)\mathbf{u}$
> 
> **Exemples classiques d'espaces vectoriels :**
> - $\mathbb{R}^n$ (vecteurs colonnes)
> - $\mathcal{M}_{n \times m}(\mathbb{R})$ (matrices de taille $n \times m$)
> - $\mathbb{R}[x]_{\le n}$ (polynômes de degré au plus $n$) et $\mathbb{R}[x]$ (tous les polynômes)
> - $\mathcal{C}(\mathbb{R})$ (fonctions continues de $\mathbb{R} \to \mathbb{R}$)

> [!abstract] Définition : Sous-espace vectoriel ($H \subseteq V$)
> Un sous-ensemble $H \subseteq V$ est un **sous-espace vectoriel** de $V$ s'il vérifie les **3 conditions suivantes** :
> 1. **Vecteur nul :** Le vecteur nul de $V$ appartient à $H$ ($\mathbf{0}_V \in H$).
> 2. **Stabilité par addition :** Pour tous $\mathbf{u}, \mathbf{v} \in H$, on a $\mathbf{u} + \mathbf{v} \in H$.
> 3. **Stabilité par multiplication scalaire :** Pour tout $\mathbf{u} \in H$ et tout $\alpha \in \mathbb{R}$, on a $\alpha\mathbf{u} \in H$.
> 
> *(Note : Tout sous-espace $H$ est lui-même un espace vectoriel. Les sous-espaces triviaux de $V$ sont $\{\mathbf{0}\}$ et $V$ lui-même).*

> [!abstract] Théorème : Sous-espace engendré
> Si $\mathbf{v}_1, \dots, \mathbf{v}_r$ sont des vecteurs d'un espace vectoriel $V$, alors $\text{Span}\{\mathbf{v}_1, \dots, \mathbf{v}_r\}$ est toujours un **sous-espace vectoriel** de $V$.

### 6.2 Espace Nul ($\text{Nul}(A)$) et Espace des Colonnes ($\text{Col}(A)$)

Soit $A = (\mathbf{a}_1 \dots \mathbf{a}_m) \in \mathcal{M}_{n \times m}(\mathbb{R})$ ($n$ lignes, $m$ colonnes).

| Sous-espace associé à $A$ | Définition formelle | Espace ambiant | Méthode de détermination / Description |
| :--- | :--- | :--- | :--- |
| **Espace Nul**<br>$\text{Nul}(A)$ | $\text{Nul}(A) = \{\mathbf{x} \in \mathbb{R}^m \mid A\mathbf{x} = \mathbf{0}\}$<br>*(Ensemble des solutions du système homogène)* | Sous-espace de **$\mathbb{R}^m$**<br>*(Domaine)* | **Implicite** : Il faut résoudre $A\mathbf{x} = \mathbf{0}$ par réduction de Gauss (RREF) et exprimer la solution générale sous forme vectorielle paramétrique via les variables libres. |
| **Espace des Colonnes**<br>$\text{Col}(A)$ | $\text{Col}(A) = \text{Span}\{\mathbf{a}_1, \dots, \mathbf{a}_m\}$<br>$= \{\mathbf{b} \in \mathbb{R}^n \mid \mathbf{b} = A\mathbf{x} \text{ pour un } \mathbf{x} \in \mathbb{R}^m\}$ | Sous-espace de **$\mathbb{R}^n$**<br>*(Codomaine)* | **Explicite** : Engendré directement par les colonnes de $A$.<br>$\mathbf{b} \in \text{Col}(A) \iff (A \mid \mathbf{b})$ est compatible. |

### 6.3 Transformations Linéaires Générales : Noyau et Image

> [!info] Définition : Transformation linéaire générale, Noyau ($\text{Ker}$) et Image ($\text{Im}$)
> Soient $V$ et $W$ deux espaces vectoriels quelconques, et $T : V \to W$ une application linéaire ($T(\mathbf{u}+\mathbf{v}) = T(\mathbf{u})+T(\mathbf{v})$ et $T(\alpha\mathbf{u}) = \alpha T(\mathbf{u})$).
> 
> - **Le Noyau (*Kernel*) de $T$ :** Ensemble des vecteurs de $V$ qui sont envoyés sur le vecteur nul de $W$ :
>   $$\text{Ker}(T) = \{\mathbf{u} \in V \mid T(\mathbf{u}) = \mathbf{0}_W\}$$
>   $\implies \text{Ker}(T)$ est un **sous-espace vectoriel de $V$** (le domaine).
> 
> - **L'Image de $T$ :** Ensemble des vecteurs de $W$ atteints par $T$ :
>   $$\text{Im}(T) = \{T(\mathbf{u}) \in W \mid \mathbf{u} \in V\}$$
>   $\implies \text{Im}(T)$ est un **sous-espace vectoriel de $W$** (le codomaine). Plus généralement, si $U \subseteq V$ est un sous-espace de $V$, alors $T(U)$ est un sous-espace de $W$.

> [!tip] Correspondance pour une transformation matricielle $T_A(\mathbf{x}) = A\mathbf{x}$
> Pour $T_A : \mathbb{R}^m \to \mathbb{R}^n$ :
> $$\text{Ker}(T_A) = \text{Nul}(A) \subseteq \mathbb{R}^m \qquad \text{et} \qquad \text{Im}(T_A) = \text{Col}(A) \subseteq \mathbb{R}^n$$
> - $T$ est **injective** $\iff \text{Ker}(T) = \{\mathbf{0}_V\}$.
> - $T$ est **surjective** $\iff \text{Im}(T) = W$.

---

## Pour aller plus loin
- **Suite du cours** : [[Cours_Complet_S7-S12|Guide Complet — Semaines 7 à 12]]
- **Révision orientée examen** : [[Resume_Examens_S1-S10|Résumé pondéré Examens (S1–S10)]] · [[Formulaire_Algebre_Lineaire|Formulaire Algèbre Linéaire]]
- **Mise en pratique** : [[Exos_S1-S6_Systemes_Determinants_Espaces|Série d'exercices corrigés — Semaines 1 à 6]]
- **Pont inter-cours** : Les systèmes linéaires et déterminants servent directement en [[Guide_Revision_S1-S8|Physique I (coplanarité, systèmes 2×2 forcés)]] !