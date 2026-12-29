---
title: "Série Condensée 8 — Matrices symétriques, SVD & systèmes différentiels"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "13-14"
planning: "2027-01-05"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Serie_Condensee_7_Orthogonalite_Moindres_Carres|← Série Condensée 7]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exos S7–S12 →]]

# Série Condensée 8 — Matrices symétriques, SVD & systèmes différentiels

**Au planning :** mar. 5 janv. (Ex 1 à 5), mer. 6 janv. (Ex 6 à 9) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch11_Matrices_Symetriques_SVD]], [[Ch12_Systemes_Differentiels]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Diagonalisation orthogonale 2×2 et décomposition spectrale | À fond |
| 2 | Valeur propre répétée : Gram-Schmidt obligatoire | À fond |
| 3 | SVD d'une matrice 2×2 | À fond |
| 4 | SVD d'une matrice 3×2 : compléter U | À fond |
| 5 | Vrai / Faux symétriques et SVD | À fond |
| 6 | Problème à valeur initiale x' = Ax | À fond |
| 7 | Système 3×3 avec valeur propre répétée | À fond |
| 8 | Équation d'ordre 2 | À fond |
| 9 | Nature de l'origine et V/F | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!info] Pourquoi cette série existe
> SVD et systèmes différentiels n'apparaissent pas dans les parties communes A22 à A25, mais ils sont au programme 2026 et la prof a insisté dessus. Les annales ne t'y préparent donc pas : c'est ici que ça se joue.

---

## À lire avant

> [!tip] Mode d'emploi
> Lis seulement la partie du jour (25 min max) et refais chaque mini-exemple à la main. Ensuite : premier exercice avec cette page ouverte, les suivants sans.

> [!abstract]+ Partie 1 — Matrices symétriques et SVD (avant Ex 1 à 5)
> **1. Diagonalisation orthogonale**
> - *L'idée.* Une matrice symétrique ($A=A^T$) est le cas idéal : toujours diagonalisable, valeurs propres réelles, et on peut choisir des vecteurs propres orthonormés. Alors $P^{-1}=P^T$ et $A=PDP^T$.
> - *La recette.* Valeurs propres, base de chaque $E_\lambda$, Gram-Schmidt **dans** chaque $E_\lambda$ de dimension $\ge2$, normaliser, ranger dans $P$.
> - *Mini-exemple.* $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$ : $\lambda=4$ avec $(1,1)^T$, $\lambda=2$ avec $(1,-1)^T$. $P=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $D=\begin{pmatrix}4&0\\0&2\end{pmatrix}$.
> - *Décomposition spectrale.* La même chose écrite en somme de projections : $A=\lambda_1u_1u_1^T+\lambda_2u_2u_2^T$. Ici $4\cdot\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}+2\cdot\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=A$.
> - *Le piège.* Oublier de normaliser : sans longueur 1, $P^{-1}\neq P^T$.
>
> **2. SVD : $A=U\Sigma V^T$**
> - *L'idée.* Une diagonalisation qui marche pour **toute** matrice, même rectangulaire. On prend une base orthonormée au départ ($v_i$) et une autre à l'arrivée ($u_i$), choisies pour que $Av_i=\sigma_iu_i$.
> - *La recette.*
>   1. Diagonaliser $A^TA$ (symétrique) : $\lambda_i$ en ordre **décroissant**, $v_i$ normés, d'où $V$.
>   2. $\sigma_i=\sqrt{\lambda_i}$, d'où $\Sigma$, de la même taille que $A$.
>   3. $u_i=\frac1{\sigma_i}Av_i$ pour $\sigma_i\neq0$.
>   4. S'il manque des colonnes à $U$, compléter en base orthonormée.
> - *Mini-exemple.* $A=\begin{pmatrix}3&0\\4&5\end{pmatrix}$, $A^TA=\begin{pmatrix}25&20\\20&25\end{pmatrix}$ : $\lambda=45$ et $5$.
>   $\sigma_1=3\sqrt5$, $v_1=\frac1{\sqrt2}(1,1)^T$, $u_1=\frac1{\sqrt{10}}(1,3)^T$.
>   $\sigma_2=\sqrt5$, $v_2=\frac1{\sqrt2}(1,-1)^T$, $u_2=\frac1{\sqrt{10}}(3,-1)^T$.
>   Test : $\sigma_1\sigma_2=15=|\det A|$.
> - *Le piège.* Écrire $V$ au lieu de $V^T$, et confondre valeurs singulières (ici $3\sqrt5,\sqrt5$) et valeurs propres (ici $3,5$).

> [!abstract]- Partie 2 — Systèmes différentiels (avant Ex 6 à 9)
> **1. $x'=Ax$**
> - *L'idée.* Pour une seule équation, $x'=ax$ donne $x=ce^{at}$. Pour un système, les vecteurs propres séparent le problème : le long de $v_i$, la solution est simplement $e^{\lambda_it}v_i$.
> - *La recette.* Valeurs et vecteurs propres, puis $x(t)=c_1e^{\lambda_1t}v_1+c_2e^{\lambda_2t}v_2$. Les $c_i$ se trouvent en posant $t=0$ : $c_1v_1+c_2v_2=x(0)$.
> - *Mini-exemple.* $A=\begin{pmatrix}1&2\\3&2\end{pmatrix}$, $x(0)=(3,2)^T$. $\lambda=4$ avec $(2,3)^T$, $\lambda=-1$ avec $(1,-1)^T$. On trouve $c_1=c_2=1$ :
>   $$x(t)=e^{4t}\begin{pmatrix}2\\3\end{pmatrix}+e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}$$
> - *Le piège.* Diagonaliser puis oublier la condition initiale, ou se tromper d'ordre entre $\lambda_i$ et $v_i$.
>
> **2. Que fait la solution près de l'origine ?**
> - Tous les $\lambda<0$ : tout revient vers $0$, **attracteur**. Tous $>0$ : tout s'éloigne, **répulseur** (ou source). Signes opposés : **col** (ou point selle).
> - *Dans l'exemple.* $4$ et $-1$ : col.
>
> **3. Équation d'ordre 2**
> - *L'idée.* On pose $x=(y,y')^T$ et $y''+py'+qy=0$ devient un système avec $A=\begin{pmatrix}0&1\\-q&-p\end{pmatrix}$.
> - *La recette rapide.* Résoudre $\lambda^2+p\lambda+q=0$. Racines réelles distinctes : $y=c_1e^{\lambda_1t}+c_2e^{\lambda_2t}$, puis utiliser $y(0)$ et $y'(0)$.
> - *Mini-exemple.* $y''-3y'+2y=0$, $y(0)=1$, $y'(0)=3$ : $\lambda=1,2$, puis $c_1+c_2=1$ et $c_1+2c_2=3$, donc $y=-e^t+2e^{2t}$.
> - *Le piège.* Une racine double : la matrice n'est pas diagonalisable et la recette ne donne qu'une solution (voir Ex 8 c).

---

### Exercice 1 — Diagonalisation orthogonale 2×2 et décomposition spectrale `[HW12 Ex 2 et 4]`
- [ ]   a) Diagonaliser orthogonalement $A=\begin{pmatrix}6&-2\\-2&9\end{pmatrix}$.
  b) $B=\begin{pmatrix}7&2\\2&4\end{pmatrix}$ : écrire $B=\lambda_1u_1u_1^T+\lambda_2u_2u_2^T$, puis calculer $Bx$ pour $x=(1,1)^T$ avec les projections de $x$.

> [!tip]- Indice
> En dimension 2, dès que tu as $(a,b)^T$, l'autre vecteur propre est $(-b,a)^T$.

> [!success]- Correction détaillée — Exercice 1
> a) $\lambda^2-15\lambda+50$ : $\lambda=5$ avec $(2,1)^T$, $\lambda=10$ avec $(1,-2)^T$.
> $$P=\frac1{\sqrt5}\begin{pmatrix}2&1\\1&-2\end{pmatrix},\quad D=\begin{pmatrix}5&0\\0&10\end{pmatrix},\quad A=PDP^T$$
> b) $\lambda^2-11\lambda+24$ : $\lambda_1=8$, $u_1=\frac1{\sqrt5}(2,1)^T$ ; $\lambda_2=3$, $u_2=\frac1{\sqrt5}(1,-2)^T$.
> $$B=8\cdot\frac15\begin{pmatrix}4&2\\2&1\end{pmatrix}+3\cdot\frac15\begin{pmatrix}1&-2\\-2&4\end{pmatrix}$$
> Projections de $x$ : $\left(\frac65,\frac35\right)^T$ et $\left(-\frac15,\frac25\right)^T$. $Bx=8\left(\frac65,\frac35\right)^T+3\left(-\frac15,\frac25\right)^T=\mathbf{(9,6)^T}$, comme le calcul direct.

> [!abstract]- Théorie brute (Rappel de cours) — Théorème spectral
> $A=A^T$ (réelle) $\iff A=PDP^T$ avec $P$ orthogonale. Valeurs propres réelles, espaces propres **de valeurs propres différentes** orthogonaux entre eux. À l'intérieur d'un même espace propre, il faut faire Gram-Schmidt soi-même.

---

### Exercice 2 — Valeur propre répétée : Gram-Schmidt obligatoire `[HW12 Ex 3]`
- [ ] $A=\begin{pmatrix}1&2&2\\2&1&2\\2&2&1\end{pmatrix}$, valeurs propres $5$ et $-1$.
  a) Bases de $E_5$ et $E_{-1}$, multiplicités. b) $P$ orthogonale et $D$ avec $A=PDP^T$. c) $A^{-1}$ sous la forme $P\tilde DP^T$.

> [!tip]- Indice
> $E_{-1}$ est le plan $x_1+x_2+x_3=0$. La base qu'on lit n'est pas orthogonale.

> [!success]- Correction détaillée — Exercice 2
> a) $E_5=\operatorname{Span}\{(1,1,1)^T\}$ (alg. 1), $E_{-1}=\operatorname{Span}\{(-1,1,0)^T,(-1,0,1)^T\}$ (alg. 2). Trace : $5-1-1=3$, correct.
>
> b) Gram-Schmidt dans $E_{-1}$ : $(-1,0,1)^T-\frac12(-1,1,0)^T=\left(-\frac12,-\frac12,1\right)^T\sim(-1,-1,2)^T$.
> $$P=\begin{pmatrix}\frac1{\sqrt3}&-\frac1{\sqrt2}&-\frac1{\sqrt6}\\\frac1{\sqrt3}&\frac1{\sqrt2}&-\frac1{\sqrt6}\\\frac1{\sqrt3}&0&\frac2{\sqrt6}\end{pmatrix},\quad D=\operatorname{diag}(5,-1,-1)$$
> c) $0$ n'est pas valeur propre, donc $A$ est inversible et $A^{-1}=P\operatorname{diag}\left(\frac15,-1,-1\right)P^T$.

---

### Exercice 3 — SVD d'une matrice 2×2 `[HW12 Ex 8]`
- [ ] $A=\begin{pmatrix}2&-1\\2&2\end{pmatrix}$. Calculer une SVD, puis la plus grande valeur de $\|Ax\|$ pour $\|x\|=1$.

> [!tip]- Indice
> Ordre fixe : $A^TA\to\lambda_i$ décroissants $\to\sigma_i=\sqrt{\lambda_i}\to v_i\to u_i=\frac1{\sigma_i}Av_i$.

> [!success]- Correction détaillée — Exercice 3
> $A^TA=\begin{pmatrix}8&2\\2&5\end{pmatrix}$ : $\lambda=9,4$, donc $\sigma_1=3$, $\sigma_2=2$. $v_1=\frac1{\sqrt5}(2,1)^T$, $v_2=\frac1{\sqrt5}(-1,2)^T$.
>
> $u_1=\frac13Av_1=\frac1{\sqrt5}(1,2)^T$, $u_2=\frac12Av_2=\frac1{\sqrt5}(-2,1)^T$.
> $$A=\underbrace{\frac1{\sqrt5}\begin{pmatrix}1&-2\\2&1\end{pmatrix}}_U\underbrace{\begin{pmatrix}3&0\\0&2\end{pmatrix}}_\Sigma\underbrace{\frac1{\sqrt5}\begin{pmatrix}2&1\\-1&2\end{pmatrix}}_{V^T}$$
> Maximum de $\|Ax\|$ : $\sigma_1=\mathbf3$ (atteint en $v_1$). Contrôle : $\sigma_1\sigma_2=6=|\det A|$.

> [!abstract]- Théorie brute (Rappel de cours) — SVD
> $A$ ($m\times n$) $=U\Sigma V^T$ : $U$ ($m\times m$) et $V$ ($n\times n$) orthogonales, $\Sigma$ ($m\times n$). $\sigma_i=\sqrt{\lambda_i(A^TA)}\ge0$. Nombre de $\sigma_i\neq0$ = rang. $\|Av_i\|=\sigma_i$. $U$ et $V$ ne sont pas uniques.

---

### Exercice 4 — SVD d'une matrice 3×2 : compléter U `[HW12 Ex 9]`
- [ ] $A=\begin{pmatrix}1&1\\0&1\\-1&1\end{pmatrix}$. a) Tailles de $U,\Sigma,V$. b) SVD complète. c) $u_3$ est-il unique ?

> [!tip]- Indice
> $A^TA$ est diagonale, mais attention à l'ordre des valeurs. $u_3$ : vecteur unitaire orthogonal à $u_1$ et $u_2$.

> [!success]- Correction détaillée — Exercice 4
> a) $U$ : $3\times3$, $\Sigma$ : $3\times2$, $V$ : $2\times2$.
>
> b) $A^TA=\begin{pmatrix}2&0\\0&3\end{pmatrix}$, donc $\sigma_1=\sqrt3$ avec $v_1=(0,1)^T$ et $\sigma_2=\sqrt2$ avec $v_2=(1,0)^T$. $u_1=\frac1{\sqrt3}(1,1,1)^T$, $u_2=\frac1{\sqrt2}(1,0,-1)^T$, $u_3=\frac1{\sqrt6}(1,-2,1)^T$.
> $$A=\begin{pmatrix}\frac1{\sqrt3}&\frac1{\sqrt2}&\frac1{\sqrt6}\\\frac1{\sqrt3}&0&-\frac2{\sqrt6}\\\frac1{\sqrt3}&-\frac1{\sqrt2}&\frac1{\sqrt6}\end{pmatrix}\begin{pmatrix}\sqrt3&0\\0&\sqrt2\\0&0\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}$$
> c) Non : $\pm u_3$ conviennent.

---

### Exercice 5 — Vrai / Faux symétriques et SVD `[HW12 Ex 10 et 11]`
- [ ]   1. Toute matrice symétrique est diagonalisable. 2. Toute matrice diagonalisable est symétrique.
  3. $A$ orthogonalement diagonalisable $\Rightarrow A$ symétrique.
  4. Une matrice symétrique $n\times n$ a $n$ valeurs propres distinctes.
  5. $A$ symétrique : deux vecteurs propres quelconques sont orthogonaux.
  6. Colonnes de $P$ orthogonales et non nulles $\Rightarrow P^{-1}=P^T$.
  7. $U$ ($n\times m$) à colonnes orthonormées $\Rightarrow UU^T=I_n$.
  8. Les valeurs propres de $A^TA$ sont $\ge0$. 9. La SVD est unique.
  10. Les valeurs singulières de $\begin{pmatrix}0&2\\-3&0\end{pmatrix}$ sont $2$ et $-3$.

> [!tip]- Indice
> Prof fan de $I_2$ et de $2I_2$ comme contre-exemples.

> [!success]- Correction détaillée — Exercice 5
> 1. **V** (spectral). 2. **F** : $\begin{pmatrix}1&1\\0&2\end{pmatrix}$. 3. **V** : $(PDP^T)^T=PDP^T$. 4. **F** : $I_n$. 5. **F** : $(1,0)$ et $(1,1)$ pour $I_2$. 6. **F** : $2I_2$ ; il faut **orthonormées**. 7. **F** dès que $n>m$. 8. **V** : $\lambda=\|Av\|^2$ pour $v$ unitaire. 9. **F** : changer $(v_1,u_1)$ en $(-v_1,-u_1)$. 10. **F** : **3 et 2**, toujours positives et décroissantes.

---

### Exercice 6 — Problème à valeur initiale x' = Ax `[HW13 Ex 3]`
- [ ] $A=\begin{pmatrix}-2&-5\\1&4\end{pmatrix}$. a) Solution générale. b) Solution avec $x(0)=(4,0)^T$. c) Origine : attracteur, répulseur ou col ?

> [!tip]- Indice
> Solution générale $=\sum c_ie^{\lambda_it}v_i$ ; les $c_i$ viennent de $Pc=x(0)$.

> [!success]- Correction détaillée — Exercice 6
> a) $\lambda^2-2\lambda-3$ : $\lambda=3$, $v=(-1,1)^T$ ; $\lambda=-1$, $v=(-5,1)^T$.
> $$x(t)=c_1e^{3t}\begin{pmatrix}-1\\1\end{pmatrix}+c_2e^{-t}\begin{pmatrix}-5\\1\end{pmatrix}$$
> b) $c_1+c_2=0$ et $-c_1-5c_2=4$ : $c_2=-1$, $c_1=1$.
> $$\mathbf{x(t)=\begin{pmatrix}-e^{3t}+5e^{-t}\\e^{3t}-e^{-t}\end{pmatrix}}$$
> Vérif : $x(0)=(4,0)^T$ et $x'(0)=(-8,4)^T=A\,x(0)$.
>
> c) Signes opposés : **point-selle (col)**.

> [!abstract]- Théorie brute (Rappel de cours) — Systèmes différentiels
> $x'=Ax$, $A$ diagonalisable : $x(t)=\sum c_ie^{\lambda_it}v_i$, $c=P^{-1}x_0$. Solution unique pour $x(0)$ donné.
> Tous $\lambda<0$ : attracteur. Tous $\lambda>0$ : répulseur. Signes opposés : col. (Rien à voir avec $|\lambda|<1$, qui concerne $A^k$.)

---

### Exercice 7 — Système 3×3 avec valeur propre répétée `[HW13 Ex 4]`
- [ ] $A=\begin{pmatrix}1&0&0\\0&2&1\\0&1&2\end{pmatrix}$, $x(0)=(1,3,1)^T$. Diagonalisable ? Résoudre $x'=Ax$.

> [!tip]- Indice
> $A$ est symétrique et par blocs.

> [!success]- Correction détaillée — Exercice 7
> Bloc $2\times2$ : $3$ avec $(1,1)$ et $1$ avec $(1,-1)$. Donc $\lambda=1$ (alg. 2, géom. 2) : $(1,0,0)^T,(0,1,-1)^T$ ; $\lambda=3$ : $(0,1,1)^T$. Symétrique donc diagonalisable.
>
> $c_1=1$, $c_2+c_3=3$, $-c_2+c_3=1$ : $c_2=1$, $c_3=2$.
> $$\mathbf{x(t)=\begin{pmatrix}e^t\\e^t+2e^{3t}\\-e^t+2e^{3t}\end{pmatrix}}$$

---

### Exercice 8 — Équation d'ordre 2 `[HW13 Ex 6 et 7]`
- [ ]   a) Résoudre $y''-y'-6y=0$, $y(0)=0$, $y'(0)=5$.
  b) Écrire a) sous la forme $x'=Ax$ avec $x=(y,y')^T$ et vérifier que $(1,\lambda)^T$ est vecteur propre.
  c) $y''-4y'+4y=0$ : la matrice est-elle diagonalisable ? Donner deux solutions indépendantes.

> [!tip]- Indice
> $y''=-by'-cy$ donne $A=\begin{pmatrix}0&1\\-c&-b\end{pmatrix}$.

> [!success]- Correction détaillée — Exercice 8
> a) $\lambda^2-\lambda-6=(\lambda-3)(\lambda+2)$. $y=c_1e^{3t}+c_2e^{-2t}$, $c_1+c_2=0$, $3c_1-2c_2=5$ : $\mathbf{y=e^{3t}-e^{-2t}}$.
>
> b) $A=\begin{pmatrix}0&1\\6&1\end{pmatrix}$, $A\begin{pmatrix}1\\\lambda\end{pmatrix}=\begin{pmatrix}\lambda\\6+\lambda\end{pmatrix}=\lambda\begin{pmatrix}1\\\lambda\end{pmatrix}$ car $\lambda^2=\lambda+6$.
>
> c) $A=\begin{pmatrix}0&1\\-4&4\end{pmatrix}$, $(\lambda-2)^2$, $\dim E_2=1$ : **pas diagonalisable**. Solutions $e^{2t}$ et $te^{2t}$ : pour $y=te^{2t}$, $y'=(1+2t)e^{2t}$, $y''=(4+4t)e^{2t}$, et $4+4t-4-8t+4t=0$.

---

### Exercice 9 — Nature de l'origine et V/F `[HW13 Ex 5 et 10]`
- [ ]   a) Attracteur, répulseur ou col ? $\begin{pmatrix}-1&2\\0&-3\end{pmatrix}$, $\begin{pmatrix}3&-2\\-1&2\end{pmatrix}$, $\begin{pmatrix}1&4\\2&-1\end{pmatrix}$, $\begin{pmatrix}-4&1\\2&-3\end{pmatrix}$.
  b) V/F : une somme de solutions de $x'=Ax$ est une solution.
  c) V/F : $x'=Ax$, $x(0)=x_0$ a toujours exactement une solution.
  d) V/F : toute matrice $2\times2$ réelle est diagonalisable sur $\mathbb R$.

> [!tip]- Indice
> En $2\times2$ : $\det<0$ veut dire signes opposés. Sinon, regarde la trace.

> [!success]- Correction détaillée — Exercice 9
> a) $-1,-3$ : **attracteur** ; $1,4$ : **répulseur** ; $\pm3$ : **col** ; $-2,-5$ : **attracteur**.
> b) **V**, superposition. c) **V**, existence et unicité. d) **F** : $\begin{pmatrix}0&1\\0&0\end{pmatrix}$, ou $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ (aucune v.p. réelle).
