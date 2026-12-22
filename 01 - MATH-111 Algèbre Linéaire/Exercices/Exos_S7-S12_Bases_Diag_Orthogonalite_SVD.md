---
title: "Exercices Corrigés — MATH-111 Semaines 7 à 12"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "7-12"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
  - theme/bases-dimension
  - theme/diagonalisation
  - theme/orthogonalite
  - theme/svd
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Cours_Complet_S7-S12|Cours S7–S12]] · [[Kit_Survie_HW7-12|Kit de survie HW 7–12]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Exos_S1-S6_Systemes_Determinants_Espaces|Exos S1–S6]]

# Exercices Corrigés — MATH-111 (Semaines 7 à 12)

> [!info] Couverture
> Cette série couvre la seconde moitié du semestre (la plus fortement pondérée aux examens) : **Coordonnées & Polynômes, Changement de base, Diagonalisation, Valeurs propres complexes, Projections, Gram-Schmidt, Factorisation $QR$, Moindres carrés, Théorème spectral et SVD**.

---

## Partie A — Vrai / Faux Piégeux (Style Examen & HW 7–12)

- [ ] **10 Vrai / Faux incontournables** *(justifier rigoureusement)*

1. Une famille de $4$ polynômes peut former une base de $\mathbb{R}[t]_{\le 4}$.
2. Si $A$ est diagonalisable, alors $A$ est inversible.
3. Si deux matrices carrées $A$ et $B$ ont le même polynôme caractéristique, alors elles sont semblables.
4. Toute matrice réelle $3 \times 3$ possède au moins une valeur propre réelle.
5. Si $A \in \mathbb{M}_{n \times n}(\mathbb{R})$ vérifie $A^2 = 0$, alors la seule valeur propre possible de $A$ est $0$.
6. Si $Q \in \mathbb{M}_{n \times n}(\mathbb{R})$ est orthogonale ($Q^T Q = I_n$), alors ses seules valeurs propres réelles possibles sont $+1$ et $-1$.
7. Pour toute matrice rectangulaire $A \in \mathbb{M}_{m \times n}(\mathbb{R})$, on a $\operatorname{Ker}(A^T A) = \operatorname{Ker}(A)$.
8. Si $Q \in \mathbb{M}_{4 \times 2}(\mathbb{R})$ a des colonnes orthonormales, alors $Q Q^T = I_4$.
9. Toute matrice symétrique réelle est orthogonalement diagonalisable.
10. Dans la SVD $A = U\Sigma V^T$, la matrice $U$ est toujours unique.

> [!success]- Correction détaillée — Vrai / Faux (S7–S12)
> 1. **FAUX.** $\dim(\mathbb{R}[t]_{\le 4}) = 4 + 1 = 5$, donc toute base contient exactement $5$ polynômes.
> 2. **FAUX.** $A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ est diagonale (donc diagonalisable) mais $\det(A) = 0$ (non inversible).
> 3. **FAUX.** $A = I_2$ et $B = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ ont toutes deux $c(\lambda) = (1-\lambda)^2$, mais $I_2$ est diagonalisable et $B$ ne l'est pas : elles ne sont pas semblables.
> 4. **VRAI.** Son polynôme caractéristique est de degré $3$ (impair) à coefficients réels, donc par le théorème des valeurs intermédiaires il admet au moins une racine réelle (les racines complexes non réelles allant par paires conjuguées).
> 5. **VRAI.** Si $A\mathbf{v} = \lambda\mathbf{v}$ avec $\mathbf{v} \neq \mathbf{0}$, alors $\mathbf{0} = A^2\mathbf{v} = \lambda^2\mathbf{v} \implies \lambda^2 = 0 \implies \lambda = 0$.
> 6. **VRAI.** $Q$ préserve la norme : si $Q\mathbf{v} = \lambda\mathbf{v}$ ($\mathbf{v} \neq \mathbf{0}$), alors $\|\mathbf{v}\| = \|Q\mathbf{v}\| = |\lambda|\|\mathbf{v}\| \implies |\lambda| = 1 \implies \lambda \in \{-1, +1\}$.
> 7. **VRAI.** $A\mathbf{x} = \mathbf{0} \implies A^T A\mathbf{x} = \mathbf{0}$. Réciproquement, $A^T A\mathbf{x} = \mathbf{0} \implies \mathbf{x}^T A^T A\mathbf{x} = \|A\mathbf{x}\|^2 = 0 \implies A\mathbf{x} = \mathbf{0}$.
> 8. **FAUX.** On a $Q^T Q = I_2$, mais $\operatorname{rang}(QQ^T) \le 2 < 4 = \operatorname{rang}(I_4)$. $QQ^T$ est la matrice de **projection orthogonale** sur $\operatorname{Col}(Q)$.
> 9. **VRAI.** C'est précisément le **Théorème Spectral** !
> 10. **FAUX.** Les signes des vecteurs singuliers peuvent être simultanément inversés ($-\mathbf{u}_i, -\mathbf{v}_i$), et les colonnes complétées $\mathbf{u}_{r+1}, \dots, \mathbf{u}_m$ (si $r < m$) ne sont pas uniques.

---

## Partie B — Exercices Ouverts Complets

### Exercice 1 — Matrice d'une application sur les polynômes & Diagonalisabilité `[Niveau 2 : Série / Examen]`
- [ ] Soit $T : \mathbb{R}[t]_{\le 2} \to \mathbb{R}[t]_{\le 2}$ définie par $T(p)(t) = t\,p'(t) + p(1)$.
1. Vérifier rapidement que $T$ est linéaire et déterminer la matrice $[T]_{\mathcal{B}}$ dans la base canonique $\mathcal{B} = \{1, t, t^2\}$.
2. Trouver les valeurs propres de $T$ et leurs espaces propres (exprimés comme polynômes de $\mathbb{R}[t]_{\le 2}$ !).
3. $T$ est-elle diagonalisable ?

> [!tip]- Indice
> Calcule $T(1)$, $T(t)$ et $T(t^2)$ et place leurs coordonnées dans $\mathcal{B}$ en colonnes. La matrice obtenue est triangulaire supérieure !

> [!success]- Correction détaillée — Exercice 1
> 1. **Matrice $[T]_{\mathcal{B}}$** :
>    - $T(1) = t \cdot 0 + 1 = 1 \implies [T(1)]_{\mathcal{B}} = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}$
>    - $T(t) = t \cdot 1 + 1 = 1 + t \implies [T(t)]_{\mathcal{B}} = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$
>    - $T(t^2) = t \cdot 2t + 1 = 1 + 2t^2 \implies [T(t^2)]_{\mathcal{B}} = \begin{pmatrix} 1 \\ 0 \\ 2 \end{pmatrix}$
>    D'où :
>    $$[T]_{\mathcal{B}} = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}$$
> 2. **Valeurs propres et espaces propres** :
>    $[T]_{\mathcal{B}}$ est triangulaire supérieure $\implies$ valeurs propres $\lambda_1 = 1$ ($m_{\text{alg}} = 2$) et $\lambda_2 = 2$ ($m_{\text{alg}} = 1$).
>    - Pour $\lambda_1 = 1$ : $[T]_{\mathcal{B}} - I_3 = \begin{pmatrix} 0 & 1 & 1 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} \implies c_3 = 0,\; c_2 = 0,\; c_1$ libre.
>      Base de $E_1$ : $\{ 1 \}$ (polynômes constants), donc $\dim(E_1) = 1$.
>    - Pour $\lambda_2 = 2$ : $[T]_{\mathcal{B}} - 2I_3 = \begin{pmatrix} -1 & 1 & 1 \\ 0 & -1 & 0 \\ 0 & 0 & 0 \end{pmatrix} \implies c_2 = 0,\; c_1 = c_3$.
>      Base de $E_2$ : $\{ 1 + t^2 \}$, donc $\dim(E_2) = 1$.
> 3. **Diagonalisabilité** : Comme $\dim(E_1) = 1 < 2 = m_{\text{alg}}(1)$ (somme des dimensions $= 2 < 3$), $T$ n'est **pas diagonalisable**.

---

### Exercice 2 — Changement de base dans $\mathbb{R}^2$ `[Niveau 1 : Fondamental]`
- [ ] Soient deux bases de $\mathbb{R}^2$ : $\mathcal{B} = \left\{ \begin{pmatrix} 1 \\ 1 \end{pmatrix}, \begin{pmatrix} 1 \\ -1 \end{pmatrix} \right\}$ et $\mathcal{C} = \left\{ \begin{pmatrix} 1 \\ 2 \end{pmatrix}, \begin{pmatrix} 0 \\ 1 \end{pmatrix} \right\}$.
1. Calculer la matrice de changement de base $P_{\mathcal{B} \to \mathcal{C}}$.
2. Sachant que $[\mathbf{x}]_{\mathcal{B}} = \begin{pmatrix} 2 \\ -1 \end{pmatrix}$, trouver $[\mathbf{x}]_{\mathcal{C}}$ et vérifier en calculant $\mathbf{x}$.

> [!tip]- Indice
> Réduis $(P_{\mathcal{C}} \mid P_{\mathcal{B}}) \sim (I_2 \mid P_{\mathcal{B} \to \mathcal{C}})$, ou utilise $P_{\mathcal{B} \to \mathcal{C}} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}}$.

> [!success]- Correction détaillée — Exercice 2
> 1. $P_{\mathcal{C}} = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} \implies P_{\mathcal{C}}^{-1} = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix}$.
>    $$P_{\mathcal{B} \to \mathcal{C}} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}} = \begin{pmatrix} 1 & 0 \\ -2 & 1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ -1 & -3 \end{pmatrix}$$
> 2. $[\mathbf{x}]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}}[\mathbf{x}]_{\mathcal{B}} = \begin{pmatrix} 1 & 1 \\ -1 & -3 \end{pmatrix} \begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
>    *Vérification* : via $\mathcal{B}$, $\mathbf{x} = 2\begin{pmatrix} 1 \\ 1 \end{pmatrix} - \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ 3 \end{pmatrix}$. Via $\mathcal{C}$, $1\begin{pmatrix} 1 \\ 2 \end{pmatrix} + 1\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ 3 \end{pmatrix}$. Exact !

---

### Exercice 3 — Diagonalisation et Calcul de $A^k$ `[Niveau 1 : Fondamental]`
- [ ] Soit $A = \begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix}$.
1. Diagonaliser $A$ sous la forme $A = P D P^{-1}$.
2. En déduire l'expression explicite de $A^k$ pour tout entier $k \ge 1$.

> [!tip]- Indice
> Utilise le raccourci $2 \times 2$ : $c_A(\lambda) = \lambda^2 - \operatorname{tr}(A)\lambda + \det(A)$.

> [!success]- Correction détaillée — Exercice 3
> 1. **Valeurs propres** : $\operatorname{tr}(A) = 5$, $\det(A) = 4 - (-2) = 6$.
>    $$c_A(\lambda) = \lambda^2 - 5\lambda + 6 = (\lambda - 3)(\lambda - 2) = 0 \implies \lambda_1 = 3,\; \lambda_2 = 2$$
>    - Pour $\lambda_1 = 3$ : $A - 3I = \begin{pmatrix} 1 & -2 \\ 1 & -2 \end{pmatrix} \implies \mathbf{v}_1 = \begin{pmatrix} 2 \\ 1 \end{pmatrix}$.
>    - Pour $\lambda_2 = 2$ : $A - 2I = \begin{pmatrix} 2 & -2 \\ 1 & -1 \end{pmatrix} \implies \mathbf{v}_2 = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
>    D'où $P = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, $D = \begin{pmatrix} 3 & 0 \\ 0 & 2 \end{pmatrix}$, et $P^{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$ (car $\det P = 1$).
> 2. **Puissance $A^k$** :
>    $$A^k = P D^k P^{-1} = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} \begin{pmatrix} 3^k & 0 \\ 0 & 2^k \end{pmatrix} \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix} = \begin{pmatrix} 2\cdot 3^k - 2^k & -2\cdot 3^k + 2^{k+1} \\ 3^k - 2^k & -3^k + 2^{k+1} \end{pmatrix}$$
>    *(Test rapide pour $k = 1$ : $\begin{pmatrix} 6-2 & -6+4 \\ 3-2 & -3+4 \end{pmatrix} = \begin{pmatrix} 4 & -2 \\ 1 & 1 \end{pmatrix} = A$ !)*

---

### Exercice 4 — Valeurs propres complexes & Rotation-Homothétie (S10) `[Niveau 2 : Série / Examen]`
- [ ] Soit $A = \begin{pmatrix} 1 & -2 \\ 1 & 3 \end{pmatrix}$.
1. Trouver les valeurs propres complexes et un vecteur propre $\mathbf{v}$ associé à $\lambda = a - bi$ ($b > 0$).
2. Écrire $A = P C P^{-1}$ avec $C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ et $P \in \mathbb{M}_{2 \times 2}(\mathbb{R})$ inversible.
3. Donner le facteur d'homothétie $r$ et l'angle de rotation $\varphi$ associés à $C$.

> [!tip]- Indice
> Pose $P = \begin{pmatrix} \operatorname{Re}(\mathbf{v}) & \operatorname{Im}(\mathbf{v}) \end{pmatrix}$ pour le vecteur propre de $\lambda = a - bi$ (attention au signe de $b$ !).

> [!success]- Correction détaillée — Exercice 4
> 1. $\operatorname{tr}(A) = 4$, $\det(A) = 5 \implies \lambda^2 - 4\lambda + 5 = 0 \implies \Delta = 16 - 20 = -4 \implies \lambda = 2 \pm i$.
>    Prenons $\lambda = 2 - i$ (donc $a = 2, b = 1$) :
>    $$A - (2 - i)I_2 = \begin{pmatrix} -1 + i & -2 \\ 1 & 1 + i \end{pmatrix}$$
>    La ligne 2 donne $x_1 + (1 + i)x_2 = 0$. En choisissant $x_2 = -1$, on a $x_1 = 1 + i$, donc :
>    $$\mathbf{v} = \begin{pmatrix} 1 + i \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ -1 \end{pmatrix} + i \begin{pmatrix} 1 \\ 0 \end{pmatrix}$$
> 2. On pose $P = \begin{pmatrix} \operatorname{Re}(\mathbf{v}) & \operatorname{Im}(\mathbf{v}) \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix}$ ($\det P = 1$, $P^{-1} = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$) et $C = \begin{pmatrix} 2 & -1 \\ 1 & 2 \end{pmatrix}$.
>    *Vérification* : $P C P^{-1} = \begin{pmatrix} 3 & 1 \\ -2 & 1 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 1 & -2 \\ 1 & 3 \end{pmatrix} = A$. Exact !
> 3. Facteur d'homothétie : $r = \sqrt{a^2 + b^2} = \sqrt{5}$. Angle de rotation : $\varphi = \arctan\left(\frac{b}{a}\right) = \arctan\left(\frac{1}{2}\right) \approx 26.6^\circ$.

---

### Exercice 5 — Gram-Schmidt, Factorisation $QR$ & Projection Orthogonale (S11–S12) `[Niveau 2 : Série / Examen]`
- [ ] Soit $A = \begin{pmatrix} 1 & -1 & 4 \\ 1 & 4 & -2 \\ 1 & 4 & 2 \\ 1 & -1 & 0 \end{pmatrix}$.
1. Appliquer le procédé de Gram-Schmidt aux colonnes de $A$ pour obtenir une base orthonormale $\{\mathbf{u}_1, \mathbf{u}_2, \mathbf{u}_3\}$ de $W = \operatorname{Col}(A)$.
2. En déduire la factorisation $A = QR$.
3. Calculer la projection orthogonale de $\mathbf{y} = \begin{pmatrix} 2 \\ 0 \\ 0 \\ 0 \end{pmatrix}$ sur $W$ et la distance $\operatorname{dist}(\mathbf{y}, W)$.

> [!tip]- Indice
> Les normes obtenues à chaque étape de Gram-Schmidt sont toutes des **entiers** ! Si tu obtiens une racine compliquée, revérifie ton produit scalaire.

> [!success]- Correction détaillée — Exercice 5
> 1. **Gram-Schmidt** sur $\mathbf{x}_1 = (1,1,1,1)^T$, $\mathbf{x}_2 = (-1,4,4,-1)^T$, $\mathbf{x}_3 = (4,-2,2,0)^T$ :
>    - $\mathbf{v}_1 = \mathbf{x}_1 = (1, 1, 1, 1)^T$, $\|\mathbf{v}_1\| = \sqrt{4} = 2 \implies \mathbf{u}_1 = \dfrac{1}{2}(1, 1, 1, 1)^T$.
>    - $\langle \mathbf{x}_2, \mathbf{v}_1 \rangle = -1 + 4 + 4 - 1 = 6$, donc :
>      $$\mathbf{v}_2 = \mathbf{x}_2 - \frac{6}{4}\mathbf{v}_1 = \begin{pmatrix} -1 \\ 4 \\ 4 \\ -1 \end{pmatrix} - \begin{pmatrix} 3/2 \\ 3/2 \\ 3/2 \\ 3/2 \end{pmatrix} = \frac{5}{2}\begin{pmatrix} -1 \\ 1 \\ 1 \\ -1 \end{pmatrix}$$
>      $\|\mathbf{v}_2\| = \frac{5}{2} \cdot 2 = 5 \implies \mathbf{u}_2 = \dfrac{1}{2}(-1, 1, 1, -1)^T$.
>    - $\langle \mathbf{x}_3, \mathbf{u}_1 \rangle = \frac{1}{2}(4 - 2 + 2 + 0) = 2$ et $\langle \mathbf{x}_3, \mathbf{u}_2 \rangle = \frac{1}{2}(-4 - 2 + 2 + 0) = -2$, donc :
>      $$\mathbf{v}_3 = \mathbf{x}_3 - 2\mathbf{u}_1 - (-2)\mathbf{u}_2 = \begin{pmatrix} 4 \\ -2 \\ 2 \\ 0 \end{pmatrix} - \begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix} + \begin{pmatrix} -1 \\ 1 \\ 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 \\ -2 \\ 2 \\ -2 \end{pmatrix}$$
>      $\|\mathbf{v}_3\| = \sqrt{16} = 4 \implies \mathbf{u}_3 = \dfrac{1}{2}(1, -1, 1, -1)^T$.
> 2. **Factorisation $A = QR$** :
>    $$Q = \frac{1}{2}\begin{pmatrix} 1 & -1 & 1 \\ 1 & 1 & -1 \\ 1 & 1 & 1 \\ 1 & -1 & -1 \end{pmatrix}, \qquad R = Q^T A = \begin{pmatrix} 2 & 3 & 2 \\ 0 & 5 & -2 \\ 0 & 0 & 4 \end{pmatrix}$$
>    *(On vérifie que $R$ est bien triangulaire supérieure à diagonale strictement positive !)*
> 3. **Projection et distance** :
>    $$Q^T \mathbf{y} = \begin{pmatrix} 1 \\ -1 \\ 1 \end{pmatrix} \implies \operatorname{proj}_W(\mathbf{y}) = Q(Q^T \mathbf{y}) = \frac{1}{2}\begin{pmatrix} 1+1+1 \\ 1-1-1 \\ 1-1+1 \\ 1+1-1 \end{pmatrix} = \begin{pmatrix} 3/2 \\ -1/2 \\ 1/2 \\ 1/2 \end{pmatrix}$$
>    Vecteur erreur : $\mathbf{z} = \mathbf{y} - \operatorname{proj}_W(\mathbf{y}) = \begin{pmatrix} 1/2 \\ 1/2 \\ -1/2 \\ -1/2 \end{pmatrix} \implies \operatorname{dist}(\mathbf{y}, W) = \|\mathbf{z}\| = \sqrt{\frac{4}{4}} = \mathbf{1}$.

---

### Exercice 6 — Moindres carrés : Droite de régression (S12) `[Niveau 1 : Fondamental]`
- [ ] Trouver la droite de régression $y = \beta_0 + \beta_1 t$ au sens des moindres carrés pour les $4$ points expérimentaux :
$$(-1, 0), \quad (0, 1), \quad (1, 3), \quad (2, 4)$$
Calculer ensuite l'erreur quadratique minimale $\|\mathbf{b} - A\mathbf{x}^*\|$.

> [!tip]- Indice
> Pose $A = \begin{pmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{pmatrix}$ et $\mathbf{b} = \begin{pmatrix} 0 \\ 1 \\ 3 \\ 4 \end{pmatrix}$, puis résous les équations normales $A^T A \mathbf{x}^* = A^T \mathbf{b}$.

> [!success]- Correction détaillée — Exercice 6
> On calcule :
> $$A^T A = \begin{pmatrix} 4 & 2 \\ 2 & 6 \end{pmatrix}, \qquad A^T \mathbf{b} = \begin{pmatrix} 0+1+3+4 \\ 0+0+3+8 \end{pmatrix} = \begin{pmatrix} 8 \\ 11 \end{pmatrix}$$
> Comme $\det(A^T A) = 24 - 4 = 20 \neq 0$, la solution est unique :
> $$\mathbf{x}^* = \begin{pmatrix} \beta_0 \\ \beta_1 \end{pmatrix} = \frac{1}{20}\begin{pmatrix} 6 & -2 \\ -2 & 4 \end{pmatrix} \begin{pmatrix} 8 \\ 11 \end{pmatrix} = \frac{1}{20}\begin{pmatrix} 26 \\ 28 \end{pmatrix} = \begin{pmatrix} 13/10 \\ 7/5 \end{pmatrix} = \begin{pmatrix} 1.3 \\ 1.4 \end{pmatrix}$$
> La droite optimale est **$y = 1.3 + 1.4\,t$**.
>
> **Erreur minimale** : le vecteur résidu vaut $\mathbf{b} - A\mathbf{x}^* = \begin{pmatrix} 0 - (-0.1) \\ 1 - 1.3 \\ 3 - 2.7 \\ 4 - 4.1 \end{pmatrix} = \begin{pmatrix} 0.1 \\ -0.3 \\ 0.3 \\ -0.1 \end{pmatrix}$, d'où :
> $$\|\mathbf{b} - A\mathbf{x}^*\| = \sqrt{0.01 + 0.09 + 0.09 + 0.01} = \sqrt{0.2} = \frac{1}{\sqrt{5}} \approx \mathbf{0.447}$$
>
> ![[math111_moindres_carres.png]]

---

### Exercice 7 — Diagonalisation Orthogonale & Décomposition Spectrale (HW 12) `[Niveau 2 : Série / Examen]`
- [ ] Soit la matrice symétrique :
$$S = \begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$$
1. Sans calculer un polynôme cubique compliqué, repérer immédiatement une valeur propre évidente (observer la somme de chaque ligne), puis trouver toutes les valeurs propres.
2. Trouver une matrice orthogonale $P$ et une matrice diagonale $D$ telles que $S = P D P^T$.
3. Écrire la décomposition spectrale de $S$ comme somme de matrices de rang 1.

> [!tip]- Indice
> Si la somme de chaque ligne vaut $0$, alors le vecteur $(1, 1, 1)^T$ est vecteur propre pour $\lambda = 0$ ! Ensuite $\operatorname{tr}(S) = 6$ et $S - 3I_3$ a toutes ses lignes identiques...

> [!success]- Correction détaillée — Exercice 7
> 1. **Valeurs propres** :
>    - La somme de chaque ligne est $2 - 1 - 1 = 0$, donc $\mathbf{w}_3 = (1, 1, 1)^T$ vérifie $S\mathbf{w}_3 = \mathbf{0} \implies \lambda_3 = 0$.
>    - Pour $\lambda = 3$, $S - 3I_3 = \begin{pmatrix} -1 & -1 & -1 \\ -1 & -1 & -1 \\ -1 & -1 & -1 \end{pmatrix}$ est de rang $1$, donc $\dim(E_3) = 3 - 1 = 2$ : $\lambda_1 = \lambda_2 = 3$ (multiplicité $2$).
>    *(Vérification : $\lambda_1 + \lambda_2 + \lambda_3 = 3 + 3 + 0 = 6 = \operatorname{tr}(S)$.)*
> 2. **Base orthonormée de vecteurs propres** :
>    - $E_0 = \operatorname{Span}\{(1,1,1)^T\} \implies \mathbf{u}_3 = \dfrac{1}{\sqrt{3}}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$.
>    - $E_3 = \{(x,y,z)^T \mid x + y + z = 0\}$. Choisissons $\mathbf{v}_1 = (1, -1, 0)^T \in E_3$, puis un second vecteur de $E_3$ orthogonal à $\mathbf{v}_1$ : $\mathbf{v}_2 = (1, 1, -2)^T$ *(check : $1 + 1 - 2 = 0$ et $\langle \mathbf{v}_1, \mathbf{v}_2 \rangle = 1 - 1 + 0 = 0$)*.
>    - On normalise : $\mathbf{u}_1 = \dfrac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}$, $\mathbf{u}_2 = \dfrac{1}{\sqrt{6}}\begin{pmatrix} 1 \\ 1 \\ -2 \end{pmatrix}$.
>    *(Automatique par symétrie : $\mathbf{u}_1, \mathbf{u}_2 \perp \mathbf{u}_3$ !)*
>    $$P = \begin{pmatrix} \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} & \frac{1}{\sqrt{3}} \\[4pt] -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} & \frac{1}{\sqrt{3}} \\[4pt] 0 & -\frac{2}{\sqrt{6}} & \frac{1}{\sqrt{3}} \end{pmatrix}, \qquad D = \begin{pmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 0 \end{pmatrix}$$
> 3. **Décomposition spectrale** ($\lambda_3 = 0$ disparaît) :
>    $$S = 3\,\mathbf{u}_1\mathbf{u}_1^T + 3\,\mathbf{u}_2\mathbf{u}_2^T = \frac{3}{2}\begin{pmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 0 \end{pmatrix} + \frac{1}{2}\begin{pmatrix} 1 & 1 & -2 \\ 1 & 1 & -2 \\ -2 & -2 & 4 \end{pmatrix}$$

---

### Exercice 8 — Décomposition en Valeurs Singulières (SVD) Complète `[Niveau 3 : Défi EPFL]`
- [ ] Calculer une décomposition en valeurs singulières $A = U \Sigma V^T$ de la matrice rectangulaire :
$$A = \begin{pmatrix} 3 & 2 & 2 \\ 2 & 3 & -2 \end{pmatrix}$$

> [!tip]- Indice
> Remarque que $A$ est $2 \times 3$ : $A^T A$ est $3 \times 3$, mais $A A^T$ est seulement $2 \times 2$ ! Tu peux trouver les valeurs propres non nulles très vite grâce à $A A^T$ (elles sont identiques aux valeurs propres non nulles de $A^T A$), puis trouver les vecteurs propres de $A^T A$ !

> [!success]- Correction détaillée — Exercice 8
> **Étape 1 : Valeurs propres de $A^T A$**
> Calculons $A^T A = \begin{pmatrix} 13 & 12 & 2 \\ 12 & 13 & -2 \\ 2 & -2 & 8 \end{pmatrix}$.
> *Astuce rapide* : $A A^T = \begin{pmatrix} 17 & 8 \\ 8 & 17 \end{pmatrix}$ a pour valeurs propres $17 + 8 = 25$ et $17 - 8 = 9$.
> Donc les valeurs propres de $A^T A$ (de rang $\le 2$) sont :
> $$\lambda_1 = 25, \qquad \lambda_2 = 9, \qquad \lambda_3 = 0$$
>
> **Étape 2 : Valeurs singulières et matrice $\Sigma$ ($2 \times 3$)**
> $\sigma_1 = \sqrt{25} = 5$, $\sigma_2 = \sqrt{9} = 3$ (rang $r = 2$) :
> $$\Sigma = \begin{pmatrix} 5 & 0 & 0 \\ 0 & 3 & 0 \end{pmatrix}$$
>
> **Étape 3 : Matrice $V$ ($3 \times 3$, vecteurs propres orthonormés de $A^T A$)**
> - $\lambda_1 = 25$ : $(A^T A - 25 I_3) = \begin{pmatrix} -12 & 12 & 2 \\ 12 & -12 & -2 \\ 2 & -2 & -17 \end{pmatrix} \implies x_3 = 0,\; x_1 = x_2 \implies \mathbf{v}_1 = \dfrac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}$.
> - $\lambda_2 = 9$ : $(A^T A - 9 I_3) = \begin{pmatrix} 4 & 12 & 2 \\ 12 & 4 & -2 \\ 2 & -2 & -1 \end{pmatrix} \implies x_3 = 2(x_1 - x_2)$ et $8x_1 + 8x_2 = 0 \implies \mathbf{w}_2 = (1, -1, 4)^T$ (norme $\sqrt{18} = 3\sqrt{2}$) $\implies \mathbf{v}_2 = \dfrac{1}{3\sqrt{2}}\begin{pmatrix} 1 \\ -1 \\ 4 \end{pmatrix}$.
> - $\lambda_3 = 0$ : $\mathbf{v}_3 \in \operatorname{Nul}(A)$, orthogonal à $\mathbf{v}_1$ et $\mathbf{v}_2$ : $\mathbf{w}_3 = (2, -2, -1)^T$ (norme $\sqrt{9} = 3$) $\implies \mathbf{v}_3 = \dfrac{1}{3}\begin{pmatrix} 2 \\ -2 \\ -1 \end{pmatrix}$.
>
> **Étape 4 : Matrice $U$ ($2 \times 2$)**
> - $\mathbf{u}_1 = \dfrac{1}{\sigma_1} A\mathbf{v}_1 = \dfrac{1}{5\sqrt{2}}\begin{pmatrix} 5 \\ 5 \end{pmatrix} = \dfrac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
> - $\mathbf{u}_2 = \dfrac{1}{\sigma_2} A\mathbf{v}_2 = \dfrac{1}{3 \cdot 3\sqrt{2}}\begin{pmatrix} 9 \\ -9 \end{pmatrix} = \dfrac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$.
> Comme $r = m = 2$, $U$ est déjà complète !
>
> **Résultat final :**
> $$A = \underbrace{\frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}}_{U} \underbrace{\begin{pmatrix} 5 & 0 & 0 \\ 0 & 3 & 0 \end{pmatrix}}_{\Sigma} \underbrace{\begin{pmatrix} \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} & 0 \\[4pt] \frac{1}{3\sqrt{2}} & -\frac{1}{3\sqrt{2}} & \frac{4}{3\sqrt{2}} \\[4pt] \frac{2}{3} & -\frac{2}{3} & -\frac{1}{3} \end{pmatrix}}_{V^T}$$
