---
title: "Algèbre Linéaire — Résumé Condensé (Semaines 7 à 12)"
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
  - theme/bases-dimension
  - theme/diagonalisation
  - theme/orthogonalite
  - theme/svd
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Cours_Complet_S7-S12|Cours détaillé S7–S12]] · [[Kit_Survie_HW7-12|Kit de survie HW 7–12]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]

# Résumé Algèbre Linéaire — Semaines 7 à 12

---

## Semaine 7 : Indépendance linéaire, Bases et Coordonnées

### Formules clés
* **Indépendance linéaire** dans $V$ : $\{v_1, \dots, v_k\}$ est linéairement indépendant ssi $\alpha_1 v_1 + \dots + \alpha_k v_k = 0_V \implies \alpha_1 = \dots = \alpha_k = 0$.
* **Base** $\mathcal{B} = \{b_1, \dots, b_n\}$ d'un sous-espace $H$ : famille libre (linéairement indépendante) et génératrice ($\text{Span}(\mathcal{B}) = H$).
* **Vecteur de coordonnées** $[v]_{\mathcal{B}}$ dans $\mathbb{R}^n$ :
  $$v = P_{\mathcal{B}}[v]_{\mathcal{B}} \iff [v]_{\mathcal{B}} = P_{\mathcal{B}}^{-1}v \quad \text{où } P_{\mathcal{B}} = \begin{pmatrix} b_1 & \cdots & b_n \end{pmatrix}$$
* **Isomorphisme de coordonnées** : $v \mapsto [v]_{\mathcal{B}}$ est linéaire et bijectif ($V \cong \mathbb{R}^n$).

> [!tip] Procédure : Trouver une base de $\text{Col}(A)$ et $\text{Nul}(A)$
> 1. Échelonner $A$ en forme échelonnée réduite $R$.
> 2. **Base de $\text{Col}(A)$** : prendre les **colonnes pivots de la matrice originale $A$** (pas celles de $R$).
> 3. **Base de $\text{Nul}(A)$** : résoudre $Rx = 0$ sous forme vectorielle paramétrique. Les vecteurs associés aux variables libres forment une base.

---

## Semaine 8 : Matrices d'applications, Changement de base et Rang

### Formules clés
* **Matrice de $T: V \to W$** relative aux bases $\mathcal{B}$ (départ) et $\mathcal{C}$ (arrivée) :
  $$[T]_{\mathcal{B},\mathcal{C}} = \begin{pmatrix} [T(b_1)]_{\mathcal{C}} & \cdots & [T(b_m)]_{\mathcal{C}} \end{pmatrix} \quad \text{tel que } [T(x)]_{\mathcal{C}} = [T]_{\mathcal{B},\mathcal{C}}[x]_{\mathcal{B}}$$
* **Composition** : $[S \circ T]_{\mathcal{B},\mathcal{D}} = [S]_{\mathcal{C},\mathcal{D}} [T]_{\mathcal{B},\mathcal{C}}$.
* **Matrice de changement de base** de $\mathcal{B}$ vers $\mathcal{C}$ :
  $$P_{\mathcal{B} \to \mathcal{C}} = [\text{id}_V]_{\mathcal{B},\mathcal{C}} = \begin{pmatrix} [b_1]_{\mathcal{C}} & \cdots & [b_n]_{\mathcal{C}} \end{pmatrix}, \quad [x]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}}[x]_{\mathcal{B}}$$
  Dans $\mathbb{R}^n$ : $P_{\mathcal{B} \to \mathcal{C}} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}}$.
* **Changement de base pour $T: V \to V$** : avec $P = P_{\mathcal{B}' \to \mathcal{B}}$, on a $[T]_{\mathcal{B}'} = P^{-1}[T]_{\mathcal{B}}P$.
* **Théorème du Rang** pour $A \in \mathbb{M}_{n \times m}(\mathbb{R})$ :
  $$\text{rang}(A) = \dim(\text{Col}(A)) = \dim(\text{Row}(A))$$
  $$\text{rang}(A) + \dim(\text{Nul}(A)) = m \quad (\text{nombre de colonnes})$$
  Pour $T: V \to W$ : $\dim(\text{Im}(T)) + \dim(\text{Ker}(T)) = \dim(V)$.
* **Théorème de la Base** : si $\dim(V) = n$, toute famille de $n$ vecteurs qui est soit libre, soit génératrice, est automatiquement une base.

> [!tip] Procédures : Changement de base & $\text{Ker}(T) / \text{Im}(T)$
> * **Calculer $P_{\mathcal{B} \to \mathcal{C}}$ dans $\mathbb{R}^n$** : échelonner la matrice augmentée $\begin{pmatrix} P_{\mathcal{C}} & \vert & P_{\mathcal{B}} \end{pmatrix} \sim \begin{pmatrix} I_n & \vert & P_{\mathcal{B} \to \mathcal{C}} \end{pmatrix}$.
> * **Base de $\text{Row}(A)$** : prendre les lignes non nulles de n'importe quelle forme échelonnée $U$ de $A$.
> * **Base de $\text{Ker}(T)$ / $\text{Im}(T)$** : calculer $M = [T]_{\mathcal{B},\mathcal{C}}$, trouver les bases de $\text{Nul}(M)$ / $\text{Col}(M)$, puis **reconvertir** les vecteurs de coordonnées en éléments de $V$ (via $\mathcal{B}$) ou $W$ (via $\mathcal{C}$).

---

## Semaine 9 : Valeurs propres, Vecteurs propres et Diagonalisation

### Formules clés
* **Valeur propre $\lambda$ et vecteur propre $x \neq 0$** : $Ax = \lambda x \iff (A - \lambda I_n)x = 0$.
* **Polynôme caractéristique** : $c_A(\lambda) = \det(A - \lambda I_n) = 0$.
* **Espace propre** : $E_\lambda = \text{Nul}(A - \lambda I_n)$.
* **Matrices semblables** : $B = P^{-1}AP$ (mêmes déterminant, polynôme caractéristique et valeurs propres).
* **Diagonalisation** : $A = PDP^{-1}$ où $D$ est diagonale (valeurs propres) et les colonnes de $P$ sont les vecteurs propres correspondants.
* **Critère** : $A$ est diagonalisable ssi $c_A(\lambda)$ est scindé sur $\mathbb{R}$ et $\dim(E_\lambda) = \text{multiplicité algébrique de } \lambda$ pour tout $\lambda$ (i.e. $\sum \dim(E_{\lambda_k}) = n$).

> [!tip] Procédure : Diagonaliser une matrice $A$ ($n \times n$)
> 1. Calculer les valeurs propres en résolvant $\det(A - \lambda I_n) = 0$.
> 2. Pour chaque $\lambda$, trouver une base de $E_\lambda = \text{Nul}(A - \lambda I_n)$.
> 3. Si le nombre total de vecteurs propres trouvés est $< n$, $A$ n'est **pas** diagonalisable.
> 4. Sinon, placer ces $n$ vecteurs en colonnes dans $P$, et les valeurs propres correspondantes (dans le même ordre) sur la diagonale de $D$. On a $A = PDP^{-1}$.

---

## Semaine 10 : Applications linéaires et Valeurs propres complexes

### Formules clés
* **Valeurs propres de $T: V \to V$** : ce sont celles de $[T]_{\mathcal{B}}$ (indépendantes de la base $\mathcal{B}$).
* **$T$ est diagonalisable** ssi il existe une base $\mathcal{B}'$ de vecteurs propres de $V$ telle que $[T]_{\mathcal{B}'}$ soit diagonale.
* **Valeurs propres complexes** (pour $A$ réelle) : si $\lambda = a - bi$ ($b \neq 0$) est valeur propre avec vecteur propre $v = \text{Re}(v) + i\text{Im}(v)$, alors $\bar{\lambda} = a + bi$ est aussi valeur propre avec vecteur propre $\bar{v}$.
* **Matrice de rotation-homothétie** ($2 \times 2$) :
  $$C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix} = r \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}, \quad r = \sqrt{a^2+b^2}$$
  Si $A$ ($2 \times 2$) a des valeurs propres $a \pm bi$, alors $A = PCP^{-1}$ avec $P = \begin{pmatrix} \text{Re}(v) & \text{Im}(v) \end{pmatrix}$ pour un vecteur propre $v$ associé à $\lambda = a - bi$.

---

## Semaine 11 : Produit scalaire, Orthogonalité et Projections

### Formules clés
* **Produit scalaire, norme et distance** dans $\mathbb{R}^n$ :
  $$\langle u, v \rangle = u^T v = \sum_{i=1}^n u_i v_i, \quad \|v\| = \sqrt{\langle v, v \rangle}, \quad \text{dist}(u,v) = \|u - v\|$$
* **Orthogonalité** : $u \perp v \iff \langle u, v \rangle = 0$.
* **Compléments orthogonaux fondamentaux** :
  $$(\text{Row}(A))^\perp = \text{Nul}(A), \qquad (\text{Col}(A))^\perp = \text{Nul}(A^T)$$
* **Matrice à colonnes orthonormales** $Q$ : $Q^T Q = I_m$. Si $Q$ est carrée (orthogonale), $Q^{-1} = Q^T$.
* **Projection orthogonale sur une droite** $L = \text{Span}\{u\}$ :
  $$\text{proj}_L(y) = \frac{\langle y, u \rangle}{\langle u, u \rangle} u$$
* **Projection orthogonale sur un sous-espace** $W$ de base **orthogonale** $\{u_1, \dots, u_p\}$ :
  $$\text{proj}_W(y) = \sum_{i=1}^p \frac{\langle y, u_i \rangle}{\langle u_i, u_i \rangle} u_i$$
  Si la base est **orthonormale** (colonnes de $Q$) : $\text{proj}_W(y) = QQ^T y$.
* **Théorème de la Meilleure Approximation** : $y^* = \text{proj}_W(y)$ est le vecteur de $W$ le plus proche de $y$, et la distance de $y$ à $W$ est $\|y - y^*\|$.

---

## Semaine 12 : Gram-Schmidt, Factorisation QR et Moindres carrés

### Formules clés
* **Algorithme de Gram-Schmidt** : à partir d'une base $\{x_1, \dots, x_p\}$ de $W$, on construit une base orthogonale $\{v_1, \dots, v_p\}$ :
  $$v_1 = x_1$$
  $$v_k = x_k - \sum_{i=1}^{k-1} \frac{\langle x_k, v_i \rangle}{\langle v_i, v_i \rangle} v_i \quad (k = 2, \dots, p)$$
  *Pour une base orthonormale*, normaliser : $u_k = \frac{v_k}{\|v_k\|}$.
* **Factorisation $QR$** (pour $A$ à colonnes linéairement indépendantes) :
  $$A = QR, \quad \text{où } Q = \begin{pmatrix} u_1 & \cdots & u_m \end{pmatrix} \text{ et } R = Q^T A \text{ (triangulaire sup., diag. } > 0\text{)}$$
* **Moindres carrés** : $x^*$ minimise $\|b - Ax\|$ ssi $Ax^* = \text{proj}_{\text{Col}(A)}(b)$.
  * **Équations normales** :
    $$A^T A x^* = A^T b$$
  * **Via $QR$** (si colonnes de $A$ indépendantes) :
    $$R x^* = Q^T b$$

> [!tip] Procédure : Droite de régression (Line of best fit)
> Pour ajuster une droite $y = \beta_0 + \beta_1 t$ à des points $(t_1, y_1), \dots, (t_n, y_n)$ :
> 1. Poser la matrice de design $A = \begin{pmatrix} 1 & t_1 \\ \vdots & \vdots \\ 1 & t_n \end{pmatrix}$, le vecteur $b = \begin{pmatrix} y_1 \\ \vdots \\ y_n \end{pmatrix}$ et l'inconnue $x = \begin{pmatrix} \beta_0 \\ \beta_1 \end{pmatrix}$.
> 2. Résoudre les équations normales $A^T A x^* = A^T b$ pour trouver $\beta_0$ et $\beta_1$.

---

## Complément S12 (HW 12) : Matrices Symétriques, Théorème Spectral et SVD
* **Théorème spectral** : $A = A^T \iff A = PDP^T$ avec $P$ orthogonale ($P^{-1} = P^T$). Les vecteurs propres de valeurs propres distinctes sont automatiquement orthogonaux.
* **Décomposition spectrale** : $A = \sum_{i=1}^n \lambda_i u_i u_i^T$.
* **SVD** ($A \in \mathbb{M}_{m \times n}$) : $A = U \Sigma V^T$ avec $\sigma_i = \sqrt{\lambda_i(A^T A)}$, $V$ vecteurs propres orthonormés de $A^T A$, et $u_i = \frac{1}{\sigma_i} A v_i$ pour $i = 1, \dots, r = \operatorname{rang}(A)$ (compléter si $r < m$).

---

## Voir aussi
- [[Kit_Survie_HW7-12|Kit de Survie HW 7–12 (Pièges Vrai/Faux & Recettes)]]
- [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices corrigés S7–S12]]