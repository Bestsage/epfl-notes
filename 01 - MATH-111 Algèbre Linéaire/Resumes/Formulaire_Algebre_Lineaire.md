---
title: "Formulaire & Arbre de Décision — MATH-111 Algèbre Linéaire (S1–S12)"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-12"
type: "formulaire"
status: "reference"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/formulaire
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Synthese_Theorie_S1-S6|Cours S1–S6]] · [[Cours_Complet_S7-S12|Cours S7–S12]] · [[Exos_S1-S6_Systemes_Determinants_Espaces|Exos S1–S6]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exos S7–S12]]

# Formulaire Express — MATH-111 Algèbre Linéaire (S1–S12)

---

## Arbre de Décision : Quel outil utiliser ?

```mermaid
flowchart TD
    Q["Question posée à l'examen"] --> Q1{"Résoudre Ax = b ?"}
    Q1 -- "Exact" --> A1["Échelonner (A | b) en RREF"]
    Q1 -- "Incompatible / Régression" --> A2["Moindres carrés : A^T A x* = A^T b ou R x* = Q^T b"]

    Q --> Q2{"Base / Dimension ?"}
    Q2 -- "Col(A)" --> B1["Colonnes pivots de A (originale !)"]
    Q2 -- "Nul(A)" --> B2["Résoudre RREF(A) x = 0 (paramétrique)"]
    Q2 -- "Row(A)" --> B3["Lignes non nulles de REF(A)"]
    Q2 -- "Polynômes / Matrices" --> B4["Traduire via coordonnées [v]_B dans R^n"]

    Q --> Q3{"Factoriser A ?"}
    Q3 -- "A carrée, n vect. propres indep." --> C1["Diagonalisation : A = P D P^-1"]
    Q3 -- "A symétrique (A = A^T)" --> C2["Théorème spectral : A = P D P^T (P ortho.)"]
    Q3 -- "Colonnes de A libres" --> C3["Gram-Schmidt -> A = Q R (R = Q^T A)"]
    Q3 -- "A rectangulaire quelconque" --> C4["SVD : A = U Sigma V^T via A^T A"]
```

---

## 1. Systèmes, Rang & Sous-espaces Fondamentaux ($A \in \mathbb{M}_{m \times n}$)

| Sous-espace | Espace ambiant | Base | Dimension | Complément orthogonal |
| :--- | :---: | :--- | :---: | :---: |
| $\operatorname{Col}(A) = \operatorname{Im}(T_A)$ | $\mathbb{R}^m$ | Colonnes pivots de **$A$ originale** | $r = \operatorname{rang}(A)$ | $\operatorname{Nul}(A^T)$ |
| $\operatorname{Nul}(A) = \operatorname{Ker}(T_A)$ | $\mathbb{R}^n$ | Vecteurs des variables libres de $\operatorname{RREF}(A)x = 0$ | $n - r$ | $\operatorname{Row}(A)$ |
| $\operatorname{Row}(A) = \operatorname{Col}(A^T)$ | $\mathbb{R}^n$ | Lignes non nulles de $\operatorname{REF}(A)$ | $r = \operatorname{rang}(A)$ | $\operatorname{Nul}(A)$ |
| $\operatorname{Nul}(A^T)$ | $\mathbb{R}^m$ | Résoudre $A^T y = 0$ | $m - r$ | $\operatorname{Col}(A)$ |

* **Théorème du Rang** :
  $$\operatorname{rang}(A) + \dim(\operatorname{Nul}(A)) = n \quad ; \quad \dim(\operatorname{Im} T) + \dim(\operatorname{Ker} T) = \dim(V)$$
* **Dimensions standards** : $\dim(\mathbb{R}^n) = n$, $\dim(\mathbb{R}[t]_{\le d}) = d + 1$, $\dim(\mathbb{M}_{m \times n}(\mathbb{R})) = mn$.
* **Théorème de la Base** : Si $\dim(V) = n$, toute famille de **exactement $n$ vecteurs** libre **ou** génératrice est une base.

---

## 2. Inversibilité (IMT) & Déterminants ($A \in \mathbb{M}_{n \times n}$)

* **Équivalences IMT** :
  $$A \text{ inversible} \iff \det(A) \neq 0 \iff \operatorname{RREF}(A) = I_n \iff \operatorname{rang}(A) = n \iff \operatorname{Nul}(A) = \{0\} \iff 0 \notin \operatorname{Spec}(A)$$
* **Inverse $2 \times 2$** : $\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$.
* **Règles algébriques** : $(AB)^{-1} = B^{-1}A^{-1}$, $(AB)^T = B^T A^T$, $(A^T)^{-1} = (A^{-1})^T$.
* **Propriétés du déterminant** :
  * $\det(AB) = \det(A)\det(B)$, $\det(A^T) = \det(A)$, $\det(A^{-1}) = \frac{1}{\det(A)}$, $\det(P^{-1}AP) = \det(A)$.
  * **Homogénéité** : $\det(kA) = k^n \det(A)$.
  * **Opérations de lignes** : Échange $R_i \leftrightarrow R_j$ ($\times (-1)$) ; $R_i \leftarrow \lambda R_i$ ($\times \lambda$) ; $R_i \leftarrow R_i + \alpha R_j$ ($\times 1$).

---

## 3. Coordonnées, Matrices d'Applications & Changement de Base

* **Coordonnées** dans $\mathcal{B} = \{b_1, \dots, b_n\}$ : $v = P_{\mathcal{B}}[v]_{\mathcal{B}} \iff [v]_{\mathcal{B}} = P_{\mathcal{B}}^{-1}v$.
* **Matrice de $T : V \to W$** de $\mathcal{B}$ (départ) vers $\mathcal{C}$ (arrivée) :
  $$[T]_{\mathcal{B},\mathcal{C}} = \begin{pmatrix} [T(b_1)]_{\mathcal{C}} & \cdots & [T(b_m)]_{\mathcal{C}} \end{pmatrix} \quad \text{tel que} \quad [T(x)]_{\mathcal{C}} = [T]_{\mathcal{B},\mathcal{C}}[x]_{\mathcal{B}}$$
* **Matrice de passage** $P_{\mathcal{B} \to \mathcal{C}}$ :
  $$P_{\mathcal{B} \to \mathcal{C}} = \begin{pmatrix} [b_1]_{\mathcal{C}} & \cdots & [b_n]_{\mathcal{C}} \end{pmatrix} = P_{\mathcal{C}}^{-1} P_{\mathcal{B}}, \quad [x]_{\mathcal{C}} = P_{\mathcal{B} \to \mathcal{C}}[x]_{\mathcal{B}}$$
  *Astuce calcul* : $\begin{pmatrix} P_{\mathcal{C}} & \mid & P_{\mathcal{B}} \end{pmatrix} \sim \begin{pmatrix} I_n & \mid & P_{\mathcal{B} \to \mathcal{C}} \end{pmatrix}$.
* **Changement de base d'un endomorphisme** ($P = P_{\mathcal{B}' \to \mathcal{B}}$) :
  $$[T]_{\mathcal{B}'} = P^{-1}[T]_{\mathcal{B}}P$$

---

## 4. Valeurs Propres, Diagonalisation & Complexes

* **Équation caractéristique** : $c_A(\lambda) = \det(A - \lambda I_n) = 0$.
  * En $2 \times 2$ : $c_A(\lambda) = \lambda^2 - \operatorname{tr}(A)\lambda + \det(A)$ ($\lambda_1 + \lambda_2 = \operatorname{tr}(A)$, $\lambda_1\lambda_2 = \det(A)$).
  * Triangulaire / diagonale : valeurs propres = diagonale.
* **Multiplicités** : $1 \le \dim(E_\lambda) \le m_{\text{alg}}(\lambda)$.
* **Diagonalisable sur $\mathbb{R}$** $\iff c_A(\lambda)$ scindé sur $\mathbb{R}$ **et** $\dim(E_\lambda) = m_{\text{alg}}(\lambda)$ pour tout $\lambda$ $\iff A = PDP^{-1}$.
* **Puissances** : $A = PDP^{-1} \implies A^k = PD^k P^{-1}$.
* **Complexe $2 \times 2$** : si $\lambda = a - bi$ ($b \neq 0$) avec vecteur propre $v = \operatorname{Re}(v) + i\operatorname{Im}(v)$, alors :
  $$A = P C P^{-1}, \quad P = \begin{pmatrix} \operatorname{Re}(v) & \operatorname{Im}(v) \end{pmatrix}, \quad C = \begin{pmatrix} a & -b \\ b & a \end{pmatrix}, \quad r = \sqrt{a^2 + b^2}$$

---

## 5. Orthogonalité, Gram-Schmidt, $QR$, Moindres Carrés, Spectral & SVD

* **Projection orthogonale** sur $W$ de base **orthogonale** $\{u_1, \dots, u_p\}$ :
  $$\operatorname{proj}_W(y) = \sum_{i=1}^p \frac{\langle y, u_i \rangle}{\langle u_i, u_i \rangle} u_i \quad \xrightarrow{\text{si orthonormée } Q} \quad \operatorname{proj}_W(y) = QQ^T y$$
  $$\operatorname{dist}(y, W) = \|y - \operatorname{proj}_W(y)\|$$
* **Gram-Schmidt** (base $\{x_1, \dots, x_p\} \to$ base orthogonale $\{v_1, \dots, v_p\}$) :
  $$v_1 = x_1, \qquad v_k = x_k - \sum_{i=1}^{k-1} \frac{\langle x_k, v_i \rangle}{\langle v_i, v_i \rangle} v_i, \qquad u_k = \frac{v_k}{\|v_k\|}$$
* **Factorisation $QR$** (colonnes de $A$ indépendantes) : $A = QR$ avec $Q = (u_1 \dots u_n)$ et $R = Q^T A$ (triangulaire supérieure, diag. $> 0$).
* **Moindres carrés** ($\min_x \|Ax - b\|$) :
  $$A^T A \hat{x} = A^T b \qquad \text{(ou } R\hat{x} = Q^T b \text{ via } QR\text{)}$$
* **Théorème spectral** ($A = A^T$) : $A = PDP^T$ ($P$ orthogonale, $P^{-1} = P^T$) et $A = \sum_{i=1}^n \lambda_i u_i u_i^T$.
* **SVD** ($A \in \mathbb{M}_{m \times n}$) : $A = U \Sigma V^T$
  1. Diagonaliser orthogonalement $A^T A$ $\implies \lambda_1 \ge \dots \ge \lambda_n \ge 0$ et $V = (v_1 \dots v_n)$.
  2. $\sigma_i = \sqrt{\lambda_i}$ ($r = \operatorname{rang}(A)$ valeurs non nulles) dans $\Sigma$ ($m \times n$).
  3. $u_i = \frac{1}{\sigma_i} A v_i$ pour $i = 1, \dots, r$.
  4. Compléter $\{u_1, \dots, u_r\}$ en base orthonormée de $\mathbb{R}^m$ $\implies U = (u_1 \dots u_m)$.

---

## Top 10 des Pièges d'Examen (Vrai / Faux)

> [!warning] À relire la veille de l'examen !
> 1. $\det(kA) = k^n \det(A)$, **jamais** $k\det(A)$ !
> 2. $\det(A + B) \neq \det(A) + \det(B)$ en général.
> 3. **Inversible $\not\iff$ Diagonalisable** : $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ est diagonalisable non inversible ; $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ est inversible non diagonalisable.
> 4. Les opérations élémentaires sur les lignes **changent** les valeurs propres et $\operatorname{Col}(A)$ (prendre les colonnes pivots de **$A$ originale** !).
> 5. Même polynôme caractéristique $\not\implies$ matrices semblables (ex. $I_2$ et $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$).
> 6. Si $B = P^{-1}AP$ et $Av = \lambda v$, le vecteur propre de $B$ est $P^{-1}v$ (pas $v$).
> 7. $\dim(\mathbb{R}[t]_{\le n}) = n + 1$ (ne pas oublier le degré $0$ !).
> 8. La formule $\operatorname{proj}_W(y) = \sum \frac{\langle y, u_i \rangle}{\langle u_i, u_i \rangle}u_i$ n'est valide **que si la base $\{u_i\}$ est orthogonale** !
> 9. $Q^T Q = I_n$ pour $Q$ rectangulaire ($m \times n$, $m > n$), mais $QQ^T \neq I_m$ ($QQ^T$ est la matrice de projection sur $\operatorname{Col}(Q)$).
> 10. Dans la SVD, $A^T A$ est toujours symétrique à valeurs propres $\ge 0$, et $\operatorname{Ker}(A^T A) = \operatorname{Ker}(A)$.
