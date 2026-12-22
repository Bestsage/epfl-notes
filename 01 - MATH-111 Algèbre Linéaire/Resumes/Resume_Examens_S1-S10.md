---
title: "Algèbre Linéaire — Résumé Théorique Pondéré Examens (S1–S10)"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-10"
type: "resume"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/resume
  - theme/examens
  - theme/diagonalisation
  - theme/bases-dimension
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Synthese_Theorie_S1-S6|Cours S1–S6]] · [[Cours_Complet_S7-S12|Cours S7–S12]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S1-S6_Systemes_Determinants_Espaces|Exos S1–S6]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exos S7–S12]]

# Algèbre Linéaire — Résumé théorique (Semaines 1 à 10)

> [!abstract] Pondération basée sur les examens à blanc (sans spoiler)
> L'analyse thématique des examens (format QCM à $+3$ / $0$ / $-1$, Vrai/Faux à $+1$ / $0$ / $-1$ et questions ouvertes) permet de hiérarchiser la matière jusqu'à la semaine 10.
> *(Les sujets des semaines suivantes — orthogonalité, projections, Gram-Schmidt, QR, moindres carrés, diagonalisation orthogonale — sont volontairement exclus.)*

| Bloc théorique (Semaines) | Poids aux examens | Niveau de détail |
| :--- | :--- | :--- |
| **Valeurs propres, similitude & diagonalisation** (S9-S10) | **Très élevé** (QCM, V/F, ouvertes) | Complet (théorèmes, critères, pièges) |
| **Rang, noyaux/images, bases & changements de base** (S3, S6-S8) | **Très élevé** (QCM, V/F, ouvertes) | Complet (formules, dimensions, isomorphismes) |
| **Inversibilité & déterminants** (S4-S5) | **Élevé** (souvent couplé au reste) | Synthétique et ciblé sur les propriétés clés |
| **Systèmes linéaires, Gauss & $\operatorname{Span}$** (S1-S2) | **Socle opératoire** (QCM + moteur de calcul) | Condensé à l'essentiel |
| **Valeurs propres complexes & points optionnels** (S5, S10) | **Faible / ciblé** | Résumé court des résultats à connaître |

---

## 1. Valeurs propres, similitude et diagonalisation (S9-S10) — *Priorité maximale*

### 1.1 Valeurs propres, vecteurs propres et espaces propres

Pour une matrice carrée $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ (ou un endomorphisme $T : V \to V$), un scalaire $\lambda$ est une **valeur propre** s'il existe un vecteur **non nul** $x$ tel que $Ax = \lambda x$ (resp. $T(v) = \lambda v$).

* **Espace propre** :
  $$E_\lambda = \operatorname{Nul}(A - \lambda I_n) = \{x \in \mathbb{R}^n \mid Ax = \lambda x\} \quad \text{(resp. } \operatorname{Ker}(T - \lambda\,\mathrm{id}_V)\text{)}$$
  C'est un sous-espace vectoriel contenant $0$ et tous les vecteurs propres associés à $\lambda$.
* **Polynôme caractéristique** : $c_A(\lambda) = \det(A - \lambda I_n)$ (degré $n$). On a : $\lambda$ est valeur propre de $A \iff c_A(\lambda) = 0$.

> [!tip] Cas particuliers rapides
> * **Matrice triangulaire ou diagonale** : les valeurs propres sont directement les entrées diagonales.
> * **Matrice $2 \times 2$** : $c_A(\lambda) = \lambda^2 - \operatorname{tr}(A)\lambda + \det(A)$, d'où $\lambda_1 + \lambda_2 = \operatorname{tr}(A)$ et $\lambda_1 \lambda_2 = \det(A)$.
> * **Valeur propre $0$** : $0$ est valeur propre de $A \iff \det(A) = 0 \iff A$ n'est **pas** inversible.

### 1.2 Multiplicité algébrique vs multiplicité géométrique

* **Multiplicité algébrique** ($m_{\text{alg}}(\lambda_0)$) : multiplicité de $\lambda_0$ comme racine de $c_A(\lambda)$, soit le plus grand $k$ tel que $(\lambda - \lambda_0)^k$ divise $c_A(\lambda)$.
* **Multiplicité géométrique** : $\dim(E_{\lambda_0}) = \dim(\operatorname{Nul}(A - \lambda_0 I_n))$.

> [!important] Encadrement fondamental
> Pour toute valeur propre $\lambda_k$, on a toujours :
> $$1 \le \dim(E_{\lambda_k}) \le m_{\text{alg}}(\lambda_k)$$

### 1.3 Diagonalisation ($A = PDP^{-1}$)

Une matrice $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ est **diagonalisable sur $\mathbb{R}$** s'il existe $P \in \mathbb{M}_{n \times n}(\mathbb{R})$ inversible et $D \in \mathbb{M}_{n \times n}(\mathbb{R})$ diagonale telles que :
$$A = PDP^{-1} \iff P^{-1}AP = D$$
Cela équivaut à l'existence d'une **base de $\mathbb{R}^n$ formée de vecteurs propres de $A$** (les colonnes de $P$ sont ces vecteurs propres, dans le même ordre que les valeurs propres sur la diagonale de $D$).

> [!important] Critère de diagonalisabilité sur $\mathbb{R}$
> $A$ est diagonalisable sur $\mathbb{R}$ si et seulement si l'une des conditions équivalentes est vérifiée :
> 1. $\sum_k \dim(E_{\lambda_k}) = n$ (somme sur toutes les valeurs propres réelles distinctes).
> 2. $c_A(\lambda)$ se factorise complètement en facteurs linéaires sur $\mathbb{R}$ **et** $\dim(E_{\lambda_k}) = m_{\text{alg}}(\lambda_k)$ pour chaque valeur propre $\lambda_k$.
>
> **Condition suffisante (non nécessaire)** : si $A$ possède $n$ valeurs propres réelles **distinctes**, alors $A$ est automatiquement diagonalisable.

* **Puissances et opérations** :
  * Si $A = PDP^{-1}$, alors $A^k = PD^kP^{-1}$ (où $D^k$ s'obtient en élevant chaque entrée diagonale à la puissance $k$).
  * $A^T$ est aussi diagonalisable : $A^T = (P^{-1})^T D P^T$.
  * Si $A$ est en plus inversible, $A^{-1} = PD^{-1}P^{-1}$ est diagonalisable de valeurs propres $\lambda_i^{-1}$.

> [!warning] Piège classique : inversibilité vs diagonalisabilité
> Ces deux propriétés sont **totalement indépendantes** :
> * $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ est diagonalisable mais **non** inversible.
> * $\begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$ est inversible mais **non** diagonalisable.

### 1.4 Similitude et endomorphismes $T : V \to V$

Deux matrices $A, B \in \mathbb{M}_{n \times n}(\mathbb{R})$ sont **semblables** s'il existe $P$ inversible telle que $B = P^{-1}AP$.
Géométriquement, elles représentent la **même** application linéaire $T : V \to V$ dans deux bases différentes $\mathcal{B}$ et $\mathcal{B}'$ :
$$[T]_{\mathcal{B}'} = P_{\mathcal{B}' \to \mathcal{B}}^{-1} [T]_{\mathcal{B}} P_{\mathcal{B}' \to \mathcal{B}}$$

* **Invariants de similitude** : deux matrices semblables partagent :
  * le même polynôme caractéristique $c_A(\lambda) = c_B(\lambda)$,
  * les mêmes valeurs propres avec les mêmes multiplicités algébriques **et** géométriques,
  * le même déterminant, le même rang et la même trace,
  * le même statut vis-à-vis de la diagonalisabilité.
* **Calcul pour un endomorphisme abstrait $T : V \to V$** : on fixe une base $\mathcal{B}$ de $V$ ; alors $\lambda$ est valeur propre de $T \iff c_{[T]_{\mathcal{B}}}(\lambda) = 0$, et :
  $$v \in \operatorname{Ker}(T - \lambda\,\mathrm{id}_V) \iff [v]_{\mathcal{B}} \in \operatorname{Nul}([T]_{\mathcal{B}} - \lambda I_n)$$

> [!warning] Pièges classiques sur la similitude
> * **Réciproque fausse** : avoir le même polynôme caractéristique n'implique pas d'être semblables (ni d'avoir les mêmes dimensions d'espaces propres).
> * **Similitude $\ne$ équivalence par lignes** : les opérations élémentaires sur les lignes modifient les valeurs propres.
> * **Vecteurs propres différents** : si $Av = \lambda v$ et $B = P^{-1}AP$, le vecteur propre correspondant de $B$ est $P^{-1}v$ (pas $v$ en général).

### 1.5 Valeurs propres complexes et rotation-homothétie (S10)

> [!note] Résultats ciblés à retenir
> * Toute matrice réelle $n \times n$ possède exactement $n$ valeurs propres dans $\mathbb{C}$ (comptées avec multiplicité algébrique). Les valeurs propres non réelles apparaissent par **paires conjuguées** $\lambda, \bar{\lambda}$ avec vecteurs propres conjugués $x, \bar{x}$ (conséquence : si $n$ est impair, $A$ a au moins une valeur propre réelle).
> * **Matrice de rotation-homothétie** : $C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ ($b \ne 0$) a pour valeurs propres $a \pm bi$. Elle agit comme une rotation d'angle $\varphi$ ($\cos\varphi = a/r$, $\sin\varphi = b/r$) composée avec une homothétie de facteur $r = |\lambda| = \sqrt{a^2 + b^2}$.
> * **Forme réelle $2 \times 2$** : si $A \in \mathbb{M}_{2 \times 2}(\mathbb{R})$ admet une valeur propre non réelle $\lambda = a - bi$ ($b \ne 0$) associée au vecteur propre $v = u + iw$ ($u, w \in \mathbb{R}^2$), alors :
> $$A = PCP^{-1} \quad \text{avec} \quad P = \begin{pmatrix} u & w \end{pmatrix}, \quad C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}$$

![[math111_vecteurs_propres_diag.png]]

---

## 2. Espaces vectoriels, bases, rang et applications linéaires (S3, S6-S8) — *Priorité maximale*

### 2.1 Espaces et sous-espaces vectoriels

Un espace vectoriel réel $V$ satisfait les 8 axiomes d'addition et de multiplication scalaire.
**Exemples standards et dimensions** :
* $\dim(\mathbb{R}^n) = n$
* Polynômes $\mathbb{P}_n = \mathbb{R}[t]_{\le n}$ : $\dim(\mathbb{P}_n) = n + 1$
* Matrices $\mathbb{M}_{n \times m}(\mathbb{R})$ : $\dim(\mathbb{M}_{n \times m}(\mathbb{R})) = nm$
* Espace trivial $\{0_V\}$ : $\dim(\{0_V\}) = 0$

**Critère de sous-espace** : $H \subseteq V$ est un sous-espace vectoriel si et seulement si :
1. $0_V \in H$,
2. $\forall u, v \in H,\ u + v \in H$ (stabilité par addition),
3. $\forall u \in H,\ \forall \alpha \in \mathbb{R},\ \alpha u \in H$ (stabilité par multiplication scalaire).

**Sous-espaces fondamentaux d'une matrice $A \in \mathbb{M}_{n \times m}(\mathbb{R})$** *(attention aux espaces ambiants !)* :
* $\operatorname{Nul}(A) = \{x \in \mathbb{R}^m \mid Ax = 0\} \subseteq \mathbb{R}^m$ (domaine)
* $\operatorname{Col}(A) = \operatorname{Span}\{\text{colonnes de } A\} \subseteq \mathbb{R}^n$ (codomaine)
* $\operatorname{Row}(A) = \operatorname{Col}(A^T) \subseteq \mathbb{R}^m$ (domaine)

### 2.2 Indépendance linéaire, bases et dimension

* **Famille libre** : $\{v_1, \dots, v_k\} \subset V$ est linéairement indépendante si $\alpha_1 v_1 + \dots + \alpha_k v_k = 0_V$ n'admet que la solution triviale $\alpha_1 = \dots = \alpha_k = 0$.
* **Base** : famille à la fois libre et génératrice. Toutes les bases d'un espace $V$ ont le même cardinal, noté $\dim(V)$.

> [!important] Théorème de la Base (très testé en Vrai/Faux)
> Si $\dim(V) = n$, alors pour toute famille $\mathcal{F}$ de **exactement $n$ vecteurs** de $V$ :
> $$\mathcal{F} \text{ est libre} \iff \mathcal{F} \text{ engendre } V \iff \mathcal{F} \text{ est une base de } V$$
> * Plus de $n$ vecteurs dans $V$ sont **toujours liés**.
> * Moins de $n$ vecteurs dans $V$ ne peuvent **jamais engendrer** $V$.

> [!tip] Construire des bases via une forme échelonnée $U$ (ou $\mathrm{REF}$ $R$) de $A$
> * **Base de $\operatorname{Nul}(A)$** : les vecteurs de la forme vectorielle paramétrique des solutions de $Ax = 0$ (un vecteur par variable libre).
> * **Base de $\operatorname{Col}(A)$** : les **colonnes pivots de la matrice originale $A$**.
> * **Base de $\operatorname{Row}(A)$** : les **lignes non nulles de $U$ ou $R$**.

> [!warning] Piège classique sur $\operatorname{Col}(A)$ et $\operatorname{Row}(A)$
> * Ne **jamais** prendre les colonnes de $U$ ou $R$ pour former une base de $\operatorname{Col}(A)$ : les opérations de lignes changent l'espace colonne (mais préservent les relations de dépendance linéaire entre colonnes).
> * À l'inverse, les opérations de lignes préservent $\operatorname{Row}(A)$, mais ne préservent **pas** les relations de dépendance entre les lignes d'origine de $A$.

### 2.3 Applications linéaires, noyau, image et Théorème du Rang

Pour $T : V \to W$ linéaire ($T(u+v) = T(u) + T(v)$ et $T(\alpha u) = \alpha T(u)$) :
* $\operatorname{Ker}(T) = \{u \in V \mid T(u) = 0_W\} \subseteq V$ et $\operatorname{Im}(T) = \{T(u) \mid u \in V\} \subseteq W$ sont des sous-espaces.
* **Injectivité** : $T$ injective $\iff \operatorname{Ker}(T) = \{0_V\} \iff T$ envoie toute famille libre sur une famille libre $\iff$ (pour $T(x) = Ax$) chaque **colonne** de $A$ a un pivot.
* **Surjectivité** : $T$ surjective $\iff \operatorname{Im}(T) = W \iff$ (pour $T(x) = Ax$) chaque **ligne** de $A$ a un pivot.

> [!important] Théorème du Rang (incontournable)
> * **Pour une matrice $A \in \mathbb{M}_{n \times m}(\mathbb{R})$** :
> $$\operatorname{rank}(A) = \dim(\operatorname{Col}(A)) = \dim(\operatorname{Row}(A)) = \text{nombre de pivots}$$
> $$\operatorname{rank}(A) + \dim(\operatorname{Nul}(A)) = m \quad (\text{nombre de colonnes})$$
> Conséquences : $\operatorname{rank}(A^T) = \operatorname{rank}(A)$ et $\operatorname{rank}(A) \le \min(n, m)$.
>
> * **Pour une application linéaire $T : V \to W$** ($\dim(V) < \infty$) :
> $$\dim(\operatorname{Ker}(T)) + \dim(\operatorname{Im}(T)) = \dim(V)$$

**Corollaires immédiats sur les dimensions** :
* Si $\dim(V) > \dim(W)$, $T$ ne peut **pas** être injective.
* Si $\dim(V) < \dim(W)$, $T$ ne peut **pas** être surjective.
* Si $\dim(V) = \dim(W)$, alors $T$ injective $\iff T$ surjective $\iff T$ bijective (isomorphisme).

### 2.4 Coordonnées, matrices $[T]_{\mathcal{B},\mathcal{C}}$ et changements de base

* **Application coordonnée** : si $\mathcal{B} = \{b_1, \dots, b_n\}$ est une base ordonnée de $V$, l'application $v \mapsto [v]_{\mathcal{B}} \in \mathbb{R}^n$ est un **isomorphisme**. Elle ramène tout problème dans un espace abstrait à un calcul matriciel dans $\mathbb{R}^n$.
* **Matrice de $T : V \to W$ relativement aux bases $\mathcal{B}$ (départ) et $\mathcal{C}$ (arrivée)** :
  $$[T]_{\mathcal{B},\mathcal{C}} = \begin{pmatrix} [T(b_1)]_{\mathcal{C}} & [T(b_2)]_{\mathcal{C}} & \cdots & [T(b_m)]_{\mathcal{C}} \end{pmatrix}$$
  Elle est l'unique matrice vérifiant $[T(x)]_{\mathcal{C}} = [T]_{\mathcal{B},\mathcal{C}}[x]_{\mathcal{B}}$ pour tout $x \in V$.
  Si $M = [T]_{\mathcal{B},\mathcal{C}}$, alors :
  $$v \in \operatorname{Ker}(T) \iff [v]_{\mathcal{B}} \in \operatorname{Nul}(M), \qquad w \in \operatorname{Im}(T) \iff [w]_{\mathcal{C}} \in \operatorname{Col}(M)$$
* **Composition** : $[S \circ T]_{\mathcal{B},\mathcal{D}} = [S]_{\mathcal{C},\mathcal{D}} [T]_{\mathcal{B},\mathcal{C}}$.
* **Matrice de changement de base $P_{\mathcal{B} \to \mathcal{C}}$** (de $\mathcal{B}$ vers $\mathcal{C}$) : c'est $[\mathrm{id}_V]_{\mathcal{B},\mathcal{C}}$.
  $$P_{\mathcal{B} \to \mathcal{C}} = \begin{pmatrix} [b_1]_{\mathcal{C}} & \cdots & [b_n]_{\mathcal{C}} \end{pmatrix}, \qquad [x]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}}[x]_{\mathcal{B}}, \qquad P_{\mathcal{C} \to \mathcal{B}} = (P_{\mathcal{B} \to \mathcal{C}})^{-1}$$

> [!tip] Calcul rapide de $P_{\mathcal{B} \to \mathcal{C}}$ dans $\mathbb{R}^n$
> En posant $P_{\mathcal{B}} = \begin{pmatrix} b_1 & \dots & b_n \end{pmatrix}$ et $P_{\mathcal{C}} = \begin{pmatrix} c_1 & \dots & c_n \end{pmatrix}$, on a $P_{\mathcal{B} \to \mathcal{C}} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}}$, que l'on calcule directement en réduisant :
> $$\begin{pmatrix} P_{\mathcal{C}} & \mid & P_{\mathcal{B}} \end{pmatrix} \sim \begin{pmatrix} I_n & \mid & P_{\mathcal{B} \to \mathcal{C}} \end{pmatrix}$$

* **Changement de base pour un endomorphisme $T : V \to V$** : avec $P = P_{\mathcal{B}' \to \mathcal{B}}$, on a :
  $$[T]_{\mathcal{B}'} = P^{-1} [T]_{\mathcal{B}} P$$

---

## 3. Inversibilité, déterminants et systèmes linéaires (S1-S2, S4-S5) — *Priorité haute & socle*

### 3.1 Théorème des Matrices Inversibles (synthèse S4, S5, S8, S9)

> [!important] Équivalences fondamentales pour $A \in \mathbb{M}_{n \times n}(\mathbb{R})$
> Toutes les affirmations suivantes sont équivalentes :
> 1. $A$ est inversible ($\exists A^{-1}$ telle que $AA^{-1} = A^{-1}A = I_n$ ; il suffit d'un inverse à gauche $CA = I_n$ ou à droite $AD = I_n$).
> 2. $\mathrm{REF}(A) = I_n \iff A$ possède $n$ positions pivots.
> 3. $Ax = 0$ n'a que la solution triviale $x = 0 \iff \operatorname{Nul}(A) = \{0\} \iff \dim(\operatorname{Nul}(A)) = 0$.
> 4. Les colonnes de $A$ sont libres $\iff$ elles engendrent $\mathbb{R}^n \iff$ elles forment une base de $\mathbb{R}^n \iff \operatorname{Col}(A) = \mathbb{R}^n \iff \operatorname{rank}(A) = n$.
> 5. $Ax = b$ admet une solution (en fait unique) pour tout $b \in \mathbb{R}^n$.
> 6. $x \mapsto Ax$ est injective $\iff$ surjective $\iff$ bijective.
> 7. $A^T$ est inversible.
> 8. $\det(A) \ne 0 \iff 0$ n'est pas valeur propre de $A$.

**Calcul d'inverse et identités algébriques** :
* **Gauss-Jordan** : réduire $\begin{pmatrix} A & \mid & I_n \end{pmatrix} \sim \begin{pmatrix} I_n & \mid & A^{-1} \end{pmatrix}$.
* **Cas $2 \times 2$** : $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ (si $ad - bc \ne 0$).
* **Règles clés** : $(AB)^{-1} = B^{-1}A^{-1}$ *(ordre inversé)*, $(A^T)^{-1} = (A^{-1})^T$, $(AB)^T = B^T A^T$.

> [!warning] Pièges classiques sur l'inversibilité
> * La somme $A + B$ de deux matrices inversibles n'est **pas** nécessairement inversible (ex. $I_n + (-I_n) = 0$).
> * Si $AB$ est inversible avec $A \in \mathbb{M}_{m \times n}(\mathbb{R})$ et $B \in \mathbb{M}_{n \times m}(\mathbb{R})$ non carrées ($m \ne n$), alors $A$ et $B$ ne sont **pas** inversibles (elles ne sont même pas carrées).

### 3.2 Déterminants (S5)

* **Calcul** : développement par cofacteurs ($C_{ij} = (-1)^{i+j} M_{ij}$) le long de la ligne ou colonne contenant le plus de zéros. Pour une matrice triangulaire : $\det(A) = \prod_{i=1}^n a_{ii}$.
* **Effet des opérations élémentaires sur les lignes (et sur les colonnes par transposition)** :

| Opération élémentaire | Effet sur $\det(A)$ |
| :--- | :--- |
| Échange $R_i \leftrightarrow R_j$ | Multiplié par $-1$ |
| Multiplication $R_i \to \lambda R_i$ ($\lambda \ne 0$) | Multiplié par $\lambda$ |
| Ajout $R_i \to R_i + \alpha R_j$ | **Inchangé** ($\times 1$) |

* **Propriétés opératoires indispensables** :
  * $\det(AB) = \det(A)\det(B)$
  * $\det(A^T) = \det(A)$
  * $\det(A^{-1}) = \dfrac{1}{\det(A)}$
  * $\det(P^{-1}AP) = \det(A)$
  * **Homogénéité** : pour $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ et $k \in \mathbb{R}$, $\det(kA) = k^n \det(A)$.
  * $\det(A) = 0$ dès qu'une ligne/colonne est nulle ou que les lignes/colonnes sont linéairement dépendantes.

> [!warning] Pièges classiques sur les déterminants
> * **Exposant $n$** : $\det(kA) = k^n \det(A)$ et **non** $k \det(A)$.
> * **Non-additivité** : en général $\det(A + B) \ne \det(A) + \det(B)$.
> * **Réduction** : en général $\det(A) \ne \det(\mathrm{REF}(A))$ (car les échanges et multiplications de lignes modifient le déterminant).

> [!note] Points mineurs / optionnels (S5)
> * **Interprétation géométrique** : $|\det(A)|$ mesure l'aire (en $\mathbb{R}^2$) ou le volume (en $\mathbb{R}^3$) du parallélépipède formé par les colonnes, et $\operatorname{Area}(T(S)) = |\det(A)| \cdot \operatorname{Area}(S)$.
> * **Règle de Cramer** : $x_i = \dfrac{\det(A_i(b))}{\det(A)}$ (où $A_i(b)$ remplace la $i$-ème colonne de $A$ par $b$).

### 3.3 Systèmes linéaires et élimination de Gauss (S1-S2)

* **Unicité de la $\mathrm{REF}$** : toute matrice est équivalente par lignes à une **unique** matrice en forme échelonnée réduite.
* **Existence et unicité des solutions** :
  * $Ax = b$ est **compatible** $\iff$ la dernière colonne de la matrice augmentée $(A \mid b)$ n'est **pas** une colonne pivot (aucune ligne $(0 \ \dots \ 0 \mid \beta)$ avec $\beta \ne 0$).
  * Si compatible : **solution unique** $\iff$ aucune variable libre ; **infinité de solutions** $\iff$ au moins une variable libre.
  * Relation fondamentale : $(\text{nb de pivots}) + (\text{nb de variables libres}) = m$ (nb d'inconnues).
* **Cycle d'équivalence** :
  $$Ax = b \text{ compatible} \iff b \in \operatorname{Col}(A) = \operatorname{Span}\{a_1, \dots, a_m\}$$
* **Structure de l'ensemble des solutions** : si $x_p$ est une solution particulière de $Ax = b$, alors l'ensemble complet des solutions est la translation du noyau :
  $$S = x_p + \operatorname{Nul}(A)$$

---

## Pour aller plus loin
- **Complément S11–S12** (Orthogonalité, Gram-Schmidt, QR, Moindres carrés, Théorème spectral, SVD) : [[Kit_Survie_HW7-12|Kit de Survie HW 7–12]] · [[Resume_Condense_S7-S12|Résumé Condensé S7–S12]]
- **S'entraîner au format QCM / Vrai-Faux EPFL** : [[Exos_S1-S6_Systemes_Determinants_Espaces|Exercices S1–S6]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]