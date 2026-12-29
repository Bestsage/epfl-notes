---
title: "Série Condensée 6 — Valeurs propres & diagonalisation"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "9-10"
planning: "2026-12-31"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Serie_Condensee_5_Bases_Changement_Rang|← Série Condensée 5]] · [[Serie_Condensee_7_Orthogonalite_Moindres_Carres|Série Condensée 7 →]]

# Série Condensée 6 — Valeurs propres & diagonalisation

**Au planning :** jeu. 31 déc. (Ex 1 à 3), sam. 2 janv. (Ex 4 à 7) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch09_Valeurs_Propres_Diagonalisation]], déterminants ([[Serie_Condensee_4_Determinants_Espaces_Vectoriels|SC4]])

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Tester une valeur propre ou un vecteur propre | Rapide |
| 2 | Diagonalisable ou pas ? | À fond |
| 3 | Espaces propres d'une matrice de rang 1 | Rapide |
| 4 | Puissance de matrice | À fond |
| 5 | Valeurs propres d'une application sur des matrices | À fond |
| 6 | Vrai / Faux | À fond |
| 7 | QCM | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

## À lire avant

> [!tip] Mode d'emploi
> Lis seulement la partie du jour (25 min max) et refais chaque mini-exemple à la main. Ensuite : premier exercice avec cette page ouverte, les suivants sans.

> [!abstract]+ Partie 1 — Valeurs propres, diagonalisable ou pas (avant Ex 1 à 3)
> **1. Valeur propre, vecteur propre**
> - *L'idée.* En général $A$ change la direction d'un vecteur. Un vecteur propre garde la sienne : $Av=\lambda v$ avec $v\neq0$, et $\lambda$ dit de combien il est étiré.
> - *La recette.* Résoudre $\det(A-\lambda I)=0$ pour trouver les $\lambda$. Puis, pour chaque $\lambda$, $E_\lambda=\operatorname{Nul}(A-\lambda I)$.
> - *Mini-exemple.* $A=\begin{pmatrix}4&1\\2&3\end{pmatrix}$ : $(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-5)(\lambda-2)$.
>   $\lambda=5$ : $A-5I=\begin{pmatrix}-1&1\\2&-2\end{pmatrix}$, $E_5=\operatorname{Span}\{(1,1)^T\}$.
>   $\lambda=2$ : $A-2I=\begin{pmatrix}2&1\\2&1\end{pmatrix}$, $E_2=\operatorname{Span}\{(1,-2)^T\}$.
> - *Contrôle.* Somme des $\lambda$ = trace ($5+2=7$), produit = déterminant ($10$).
> - *Raccourci.* « $v$ est-il propre ? » : calculer $Av$. « $\lambda$ est-elle valeur propre ? » : regarder si $A-\lambda I$ a un noyau non nul. Pas besoin du polynôme.
> - *Le piège.* $\lambda=0$ est permis, $v=0$ jamais. Et échelonner $A$ change ses valeurs propres.
>
> **2. Diagonalisable ou pas**
> - *L'idée.* $A$ est diagonalisable s'il y a assez de vecteurs propres indépendants pour former une base.
> - *Le vocabulaire.* Multiplicité algébrique : combien de fois $\lambda$ est racine. Multiplicité géométrique : $\dim E_\lambda$. Toujours $1\le$ géom. $\le$ alg.
> - *La recette, dans l'ordre.* Symétrique ? oui, diagonalisable. $n$ valeurs propres réelles distinctes ? oui. Sinon, comparer géom. et alg. pour chaque $\lambda$ **répétée** : il faut l'égalité partout, et toutes les racines réelles.
> - *Mini-exemple.* $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ : $\lambda=2$ double, mais $A-2I=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ a un noyau de dimension 1. $1<2$ : **pas** diagonalisable.
> - *Le piège.* Une valeur propre répétée n'interdit rien : $2I$ est diagonale.

> [!abstract]- Partie 2 — Diagonaliser et s'en servir (avant Ex 4 à 7)
> **1. $A=PDP^{-1}$ et les puissances**
> - *L'idée.* Dans la base des vecteurs propres, $A$ ne fait que multiplier chaque axe par un nombre. Une puissance devient donc facile : $A^n=PD^nP^{-1}$.
> - *La recette.* $P$ : vecteurs propres en colonnes. $D$ : les $\lambda$ sur la diagonale, **dans le même ordre**.
> - *Mini-exemple* (la matrice de la partie 1). $P=\begin{pmatrix}1&1\\1&-2\end{pmatrix}$, $D=\begin{pmatrix}5&0\\0&2\end{pmatrix}$, $P^{-1}=\frac13\begin{pmatrix}2&1\\1&-1\end{pmatrix}$ :
>   $$A^n=\frac13\begin{pmatrix}2\cdot5^n+2^n&5^n-2^n\\2\cdot5^n-2\cdot2^n&5^n+2\cdot2^n\end{pmatrix}$$
>   Test $n=1$ : $\frac13\begin{pmatrix}12&3\\6&9\end{pmatrix}=A$.
> - *Le piège.* Oublier $P^{-1}$, ou les parenthèses autour d'un $\lambda$ négatif : $(-1)^n$.
>
> **2. Valeurs propres d'une application $T:V\to V$**
> - *L'idée.* Même définition, $T(v)=\lambda v$, mais $v$ peut être un polynôme ou une matrice.
> - *La recette.* Choisir une base simple, écrire $[T]$, trouver ses valeurs et vecteurs propres, retraduire dans $V$.
> - *Mini-exemple.* $T(a+bt)=b+at$ : $[T]=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\lambda=\pm1$. Vecteurs propres : $1+t$ pour $1$, et $1-t$ pour $-1$, car $T(1-t)=-1+t$.
> - *Astuce puissances.* Décomposer $v$ en vecteurs propres : $T^k(c_1v_1+c_2v_2)=c_1\lambda_1^kv_1+c_2\lambda_2^kv_2$.
>
> **3. Pour les Vrai/Faux**
> - $A$ et $B$ **semblables** : $A=PBP^{-1}$. Même polynôme caractéristique, donc mêmes valeurs propres, trace et déterminant.
> - Inversible et diagonalisable sont deux questions sans rapport.

---

### Exercice 1 — Tester une valeur propre ou un vecteur propre `[HW9 Ex 5]`
- [ ]   a) $\lambda=4$ est-elle valeur propre de $A=\begin{pmatrix}3&0&-1\\2&3&1\\-3&4&5\end{pmatrix}$ ? Si oui, donner un vecteur propre.
  b) $(4,-3,1)^T$ est-il vecteur propre de $B=\begin{pmatrix}3&7&9\\-4&-5&1\\2&4&4\end{pmatrix}$ ?
  c) Base de l'espace propre $E_3$ de $M=\begin{pmatrix}4&2&3\\-1&1&-3\\2&4&9\end{pmatrix}$.

> [!tip]- Indice
> Ne calcule **pas** le polynôme caractéristique : a) et c) sont des noyaux, b) est un produit.

> [!success]- Correction détaillée — Exercice 1
> a) $(A-4I)x=0$ : $x_1=-x_3$, puis $2x_1-x_2+x_3=0\Rightarrow x_2=-x_3$ ; la 3ᵉ ligne est vérifiée. Oui, avec $\mathbf{(1,1,-1)^T}$.
>
> b) $Bv=(12-21+9,\,-16+15+1,\,8-12+4)^T=(0,0,0)^T=0\cdot v$. **Oui**, pour $\lambda=0$ (donc $B$ n'est pas inversible).
>
> c) $M-3I=\begin{pmatrix}1&2&3\\-1&-2&-3\\2&4&6\end{pmatrix}$, rang 1. $E_3=\operatorname{Span}\{(-2,1,0)^T,(-3,0,1)^T\}$, dimension **2**.

> [!abstract]- Théorie brute (Rappel de cours) — Valeurs et vecteurs propres
> $Av=\lambda v$ avec $v\neq0$. $\lambda$ valeur propre $\iff\det(A-\lambda I)=0\iff\operatorname{Nul}(A-\lambda I)\neq\{0\}$. $E_\lambda=\operatorname{Nul}(A-\lambda I)$. $\det A=\prod\lambda_i$, $\operatorname{tr}A=\sum\lambda_i$ (avec multiplicités).

---

### Exercice 2 — Diagonalisable ou pas ? `[HW9 Ex 1 et 2]`
- [ ]   a) $A=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$, $B=\begin{pmatrix}3&1\\2&2\end{pmatrix}$, $C=\begin{pmatrix}4&0&-2\\2&5&4\\0&0&5\end{pmatrix}$, $D=\begin{pmatrix}-2&4&-2\\4&-2&-2\\-2&-2&4\end{pmatrix}$ : lesquelles sont diagonalisables ?
  b) Existe-t-il $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ diagonalisable avec $b\neq0$ et une seule valeur propre de multiplicité 2 ?

> [!tip]- Indice
> Cherche la raison la plus courte : déjà diagonale ? symétrique ? valeurs propres distinctes ? Sinon seulement, multiplicité géométrique.

> [!success]- Correction détaillée — Exercice 2
> a) **Toutes.**
> - $A$ est déjà diagonale.
> - $B$ : $\lambda^2-5\lambda+4$, valeurs propres $1$ et $4$ distinctes.
> - $C$ : en développant sur la 3ᵉ ligne, $(5-\lambda)(4-\lambda)(5-\lambda)$. Pour $\lambda=5$ (alg. 2) : $C-5I=\begin{pmatrix}-1&0&-2\\2&0&4\\0&0&0\end{pmatrix}$ de rang 1, donc géom. 2.
> - $D$ est symétrique (théorème spectral).
>
> b) **Non.** Si $A=PDP^{-1}$ avec $D=\lambda I$, alors $A=\lambda PP^{-1}=\lambda I$, donc $b=0$. Contradiction.

> [!abstract]- Théorie brute (Rappel de cours) — Critère de diagonalisation
> $A$ ($n\times n$) diagonalisable $\iff$ il existe une base de vecteurs propres $\iff$ le polynôme caractéristique est scindé et mult. géom. $=$ mult. alg. pour chaque $\lambda$. Toujours $1\le$ géom. $\le$ alg.
> Suffisant mais **pas nécessaire** : $n$ valeurs propres distinctes. Diagonalisable et inversible n'ont **aucun lien**.

---

### Exercice 3 — Espaces propres d'une matrice de rang 1 `[HW9 Ex 4]`
- [ ] $A=\begin{pmatrix}1&2&3\\1&2&3\\1&2&3\end{pmatrix}$. Montrer que les valeurs propres sont $0$ et $6$, donner les espaces propres. $A$ est-elle diagonalisable ?

> [!tip]- Indice
> Le rang donne $\dim E_0$, la trace donne l'autre valeur propre.

> [!success]- Correction détaillée — Exercice 3
> Rang 1 : $\dim E_0=2$, $E_0=\operatorname{Span}\{(-2,1,0)^T,(-3,0,1)^T\}$. La trace vaut $6$, donc la troisième valeur propre est $6$ : $A(1,1,1)^T=(6,6,6)^T$, $E_6=\operatorname{Span}\{(1,1,1)^T\}$. $2+1=3$ : **diagonalisable** (mais pas inversible).

---

### Exercice 4 — Puissance de matrice `[HW9 Ex 7]`
- [ ] $A=\begin{pmatrix}1&4\\2&3\end{pmatrix}$. Diagonaliser $A$, puis calculer $A^{n}$ et $A^{1000}$.

> [!tip]- Indice
> $A^n=PD^nP^{-1}$. Vérifie ta formule avec $n=1$ avant de la recopier.

> [!success]- Correction détaillée — Exercice 4
> $\lambda^2-4\lambda-5=(\lambda-5)(\lambda+1)$. $E_5=\operatorname{Span}\{(1,1)^T\}$, $E_{-1}=\operatorname{Span}\{(2,-1)^T\}$.
> $$P=\begin{pmatrix}1&2\\1&-1\end{pmatrix},\quad D=\begin{pmatrix}5&0\\0&-1\end{pmatrix},\quad P^{-1}=\frac13\begin{pmatrix}1&2\\1&-1\end{pmatrix}$$
> $$A^n=\frac13\begin{pmatrix}5^n+2(-1)^n&2\cdot5^n-2(-1)^n\\5^n-(-1)^n&2\cdot5^n+(-1)^n\end{pmatrix}\qquad A^{1000}=\frac13\begin{pmatrix}5^{1000}+2&2\cdot5^{1000}-2\\5^{1000}-1&2\cdot5^{1000}+1\end{pmatrix}$$
> Contrôle $n=1$ : $\frac13(5-2)=1$, $\frac13(10+2)=4$, $\frac13(6)=2$, $\frac13(10-1)=3$.

---

### Exercice 5 — Valeurs propres d'une application sur des matrices `[HW9 Ex 6]`
- [ ] Sur $S_2(\mathbb R)$ (matrices symétriques $2\times2$), $T\begin{pmatrix}a&b\\b&d\end{pmatrix}=\begin{pmatrix}2a-d&-b\\-b&-a+2d\end{pmatrix}$.
  a) Valeurs propres de $T$. b) Un vecteur propre $M_i$ pour chacune, et montrer qu'ils forment une base. c) Matrice de $T$ dans cette base. d) $T^{10}(A)$ pour $A=\begin{pmatrix}1&2\\2&3\end{pmatrix}$.

> [!tip]- Indice
> Prends la base $S_1=\begin{pmatrix}1&0\\0&0\end{pmatrix}$, $S_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $S_3=\begin{pmatrix}0&0\\0&1\end{pmatrix}$ et écris une matrice $3\times3$.

> [!success]- Correction détaillée — Exercice 5
> a) $[T]=\begin{pmatrix}2&0&-1\\0&-1&0\\-1&0&2\end{pmatrix}$, polynôme $-(\lambda+1)(\lambda-1)(\lambda-3)$ : $\lambda=\mathbf{1,\,3,\,-1}$.
>
> b) $M_1=\begin{pmatrix}1&0\\0&1\end{pmatrix}$ ($\lambda=1$), $M_2=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ ($\lambda=3$), $M_3=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ ($\lambda=-1$). Valeurs propres distinctes, donc indépendants ; 3 vecteurs en dimension 3 : base.
>
> c) $\operatorname{diag}(1,3,-1)$.
>
> d) $A=2M_1-M_2+2M_3$, donc $T^{10}(A)=2M_1-3^{10}M_2+2M_3$ avec $3^{10}=59049$ :
> $$T^{10}(A)=\begin{pmatrix}-59047&2\\2&59051\end{pmatrix}$$

---

### Exercice 6 — Vrai / Faux `[HW9 Ex 8 à 11]`
- [ ] Dire vrai ou faux et justifier en une ligne.
  1. $A$ non inversible $\iff0$ est valeur propre.
  2. $A$ inversible $\iff A$ diagonalisable.
  3. Deux vecteurs propres indépendants ont des valeurs propres différentes.
  4. $A$ diagonalisable $\iff A$ a $n$ valeurs propres distinctes.
  5. $A$ diagonalisable $\iff A$ a $n$ vecteurs propres.
  6. $\lambda$ valeur propre de $A\iff\lambda$ valeur propre de $P^{-1}AP$.
  7. On trouve les valeurs propres en échelonnant $A$.
  8. $A\sim B$ et $B\sim C$ (semblables) $\Rightarrow A\sim C$.
  9. Si $0$ est valeur propre, $\operatorname{rang}(A)<n$.

> [!tip]- Indice
> Contre-exemples à dégainer : $I_n$, $0$, $\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $\begin{pmatrix}1&0\\0&0\end{pmatrix}$.

> [!success]- Correction détaillée — Exercice 6
> 1. **V** : $\det(A-0I)=0$.
> 2. **F** : $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ inversible non diag. ; $0$ diag. non inversible.
> 3. **F** : $e_1,e_2$ pour $I_2$.
> 4. **F** : $I_n$.
> 5. **F** : il en faut $n$ **indépendants** (dès qu'il y en a un, ses multiples en donnent une infinité).
> 6. **V** : même polynôme caractéristique.
> 7. **F** : les opérations sur les lignes changent les valeurs propres.
> 8. **V** : $A=PBP^{-1}$, $B=QCQ^{-1}\Rightarrow A=(PQ)C(PQ)^{-1}$.
> 9. **V** : le noyau est non nul.

---

### Exercice 7 — QCM `[HW9 Ex 12]`
- [ ]   a) $A$ inversible, $\lambda$ valeur propre de $A$. Laquelle est toujours vraie : $\lambda^{-1}$ v.p. de $-A$ ; $\lambda$ v.p. de $-A$ ; $\lambda^{-1}$ v.p. de $A^{-1}$ ; $\lambda$ v.p. de $A^{-1}$ ?
  b) Valeurs propres de $\begin{pmatrix}1&5\\5&1\end{pmatrix}$ ?
  c) $A$ est $2\times2$ non inversible. Laquelle est toujours vraie : $0$ est v.p. ; $A=0$ ; $A$ n'a pas de v.p. réelle ; tout vecteur est propre ?

> [!tip]- Indice
> b) Somme des lignes et trace suffisent.

> [!success]- Correction détaillée — Exercice 7
> a) $Av=\lambda v\Rightarrow A^{-1}v=\lambda^{-1}v$ : **$\lambda^{-1}$ est v.p. de $A^{-1}$**.
> b) $(1,1)$ donne $6$ ; trace $2$ donc l'autre vaut $-4$ : **$6$ et $-4$**.
> c) **$0$ est valeur propre.**
