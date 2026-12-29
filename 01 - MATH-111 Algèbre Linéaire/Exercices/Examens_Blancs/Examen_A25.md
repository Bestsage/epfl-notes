---
title: "Examen d'algèbre — automne 2025"
course: "MATH-111"
type: "examen-blanc"
tags: [epfl/ba1, epfl/math-111, type/examen]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Index_Examens_Documents|Tous les examens]] · PDF : [[A25_common_part_questions.pdf|énoncé]], [[A25_common_part_answers.pdf|réponses officielles]]

Partie commune, 144 minutes, sans document. QCM : +3 / 0 / −1. Vrai/Faux : +1 / 0 / −1. Énoncé traduit de l'anglais, numéros d'origine.

**Au planning :** 16 janvier, chronométré, sans document. Mieux vaut ne pas l'ouvrir avant.

> [!warning] Ordre changé exprès
> Les Vrai/Faux sont en premier et **les QCM tout en bas**, pour pouvoir travailler les Vrai/Faux sans les voir.
> Aller à : [[#Vrai ou faux]] · [[#Questions ouvertes]] · [[#QCM]]

> [!info] Lire les corrigés
> Le PDF officiel ne donne que les cases cochées. Les justifications et les preuves sont rédigées ici par Claude.
> - ✅ la propriété est vraie ici, on peut s'en servir.
> - ❌ la propriété n'est pas garantie, ou elle est fausse.
> - 🔑 c'est **elle** qui décide de la réponse.
>
> « Vrai » veut dire **toujours** vrai : un seul contre-exemple suffit pour « Faux ».

Notations : $\mathbb R[x]_{\le n}$ = polynômes de degré $\le n$ ; $\mathbb M_{m\times n}$ = matrices à $m$ lignes et $n$ colonnes ; $\operatorname{Nul}A$ = noyau de $A$ ; $\operatorname{Col}A$ = image de $A$ ; $m_a$, $m_g$ = multiplicités algébrique et géométrique.

# Vrai ou faux

## Question 17
Si $A$ est une matrice $n\times n$ inversible, alors $\operatorname{rang}(AA^t)=n$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\det(A^t)=\det A$ | Donc $A^t$ est inversible aussi |
> | 🔑 ✅ | Un produit d'inversibles est inversible | $\det(AA^t)=(\det A)^2\ne0$ |
> | ✅ | Matrice $n\times n$ inversible $\iff$ rang $n$ | Conclusion directe |
>
> **Preuve**
>
> $\det(AA^t)=\det A\cdot\det A^t=(\det A)^2\ne0$. Donc $AA^t$ est inversible et son rang vaut $n$.
>
> **À retenir :** pour une matrice carrée, inversible $\iff\det\ne0\iff$ rang $n\iff$ noyau nul $\iff0$ n'est pas valeur propre.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]], [[Ch13_Inversibilite_Recap|Ch. 13]]

## Question 18
Si $\{p_1,p_2,p_3,p_4\}$ est une base de $\mathbb R[x]_{\le3}$ et $p_j'$ est la dérivée de $p_j$, alors $\{p_1-p_1',\ p_2-p_2',\ p_3-p_3',\ p_4-p_4'\}$ est aussi une base de $\mathbb R[x]_{\le3}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $T(p)=p-p'$ est linéaire de $\mathbb R[x]_{\le3}$ dans lui-même | La dérivation est linéaire et ne monte pas le degré |
> | 🔑 ✅ | $T$ est injective | $p=p'$ est impossible si $p\ne0$ : dériver baisse le degré |
> | ✅ | Injective + même dimension finie au départ et à l'arrivée | $T$ est un isomorphisme |
> | ✅ | Un isomorphisme envoie une base sur une base | Conclusion |
>
> **Preuve**
>
> 1. $\operatorname{Ker}T$ : si $p=p'$ et $p\ne0$, alors $\deg p'<\deg p$, contradiction. Donc $p=0$ et $T$ est injective.
> 2. $\dim\mathbb R[x]_{\le3}=4$ au départ et à l'arrivée, donc $T$ est bijective.
> 3. $T(p_1),\dots,T(p_4)$ est donc une base. $\square$
>
> **À retenir :** « nouvelle famille = image de l'ancienne par $T$ » : étudie $\operatorname{Ker}T$. Avec $p_j'$ seul, ce serait faux, car la dérivation tue les constantes.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 19
$W$ est un sous-espace de $\mathbb R^n$ avec $\dim(W)=m\ge1$. $\{v_1,\dots,v_m\}$ et $\{w_1,\dots,w_m\}$ sont deux bases orthonormées de $W$. Si $\operatorname{Span}\{v_1,\dots,v_j\}=\operatorname{Span}\{w_1,\dots,w_j\}$ pour tout $j=1,\dots,m$, alors $v_j=w_j$ pour tout $j$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Mêmes Span successifs | Chaque $w_j$ est colinéaire à $v_j$ |
> | ✅ | Vecteurs unitaires | Donc $w_j=\pm v_j$ |
> | 🔑 ❌ | Le signe est fixé | Rien ne le fixe |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $W=\mathbb R^n$ (ou n'importe quel $W$) avec $w_j=-v_j$ pour tout $j$. La famille est encore orthonormée et les Span sont les mêmes, mais $w_j\ne v_j$ puisque $v_j\ne0$.
>
> On peut quand même montrer que $w_j=\pm v_j$ : le signe est la seule liberté.
>
> **À retenir :** norme 1 + direction fixée = deux choix, $v$ et $-v$. C'est pour ça que QR devient unique seulement si on impose $r_{ii}>0$ (avec des colonnes indépendantes).
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 20
$A$ est une matrice $m\times n$ avec $m<n$. Si la forme échelonnée réduite de $A$ a exactement $r$ pivots, alors l'ensemble des solutions de $Ax=0$ est un sous-espace de $\mathbb R^n$ de dimension $r$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | L'ensemble des solutions est un sous-espace de $\mathbb R^n$ | Oui |
> | ✅ | $r$ pivots | $\operatorname{rang}A=r$ : c'est la dimension de $\operatorname{Col}A$ |
> | 🔑 ❌ | $\dim\operatorname{Nul}A=r$ | Non : c'est $n-r$, le nombre de variables **libres** |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}1&0&0\end{pmatrix}$, $m=1$, $n=3$, $r=1$. Les solutions sont $x_1=0$, un plan de dimension $2=3-1$, pas $1$.
>
> (Pour certaines tailles ça tombe juste par hasard, quand $n=2r$. Mais il faut que ce soit toujours vrai.)
>
> **À retenir :** pivots $\to$ image ; variables libres $\to$ noyau. Même piège que A23, question 24.
>
> Théorie : [[Ch01_Systemes_Lineaires|Ch. 1]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 21
$T:\mathbb R^n\to\mathbb R^n$ et $S:\mathbb R^n\to\mathbb R^n$ sont linéaires. Si $S\circ T$ est injective, alors $T$ est injective.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $S\circ T$ applique d'abord $T$ | $(S\circ T)(x)=S(T(x))$ |
> | 🔑 ✅ | $\operatorname{Ker}T\subseteq\operatorname{Ker}(S\circ T)$ | Si $T(x)=0$, alors $S(T(x))=S(0)=0$ |
> | ✅ | $\operatorname{Ker}(S\circ T)=\{0\}$ | Donné, donc $\operatorname{Ker}T=\{0\}$ |
> | ✅ | Même dimension $n$ partout | Inutile pour $T$. Cela donne en plus que $S$ est injective ici |
>
> **Preuve**
>
> Soit $x$ avec $T(x)=0$. Alors $(S\circ T)(x)=S(0)=0$. Comme $S\circ T$ est injective, $x=0$. Donc $T$ est injective.
>
> **À retenir :** si la **première** application écrase un vecteur, la seconde ne peut pas le récupérer. $S\circ T$ injective $\Rightarrow T$ injective ; $S\circ T$ surjective $\Rightarrow S$ surjective.
>
> Théorie : [[Ch03_Applications_Lineaires|Ch. 3]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 22
$v_1,v_2,v_3$ sont trois vecteurs de $\mathbb R^2$. Si $T:\mathbb R^2\to\mathbb R^5$ est linéaire et injective, alors $T(v_1),T(v_2),T(v_3)$ sont linéairement dépendants.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | 3 vecteurs dans $\mathbb R^2$ | Toujours liés, car $3>2$ |
> | ✅ | $T$ linéaire | Une relation entre les $v_i$ devient la même relation entre les $T(v_i)$ |
> | ❌ | $T$ injective | Donné, mais **inutile** : c'est un leurre |
> | ❌ | L'arrivée $\mathbb R^5$ est grande | Ça n'aide pas : l'image est de dimension $\le2$ |
>
> **Preuve**
>
> Il existe $(c_1,c_2,c_3)\ne(0,0,0)$ avec $c_1v_1+c_2v_2+c_3v_3=0$. On applique $T$ :
> $$c_1T(v_1)+c_2T(v_2)+c_3T(v_3)=T(0)=0.$$
> Les mêmes coefficients non tous nuls donnent une relation, donc les images sont liées.
>
> **À retenir :** liés au départ $\Rightarrow$ liés à l'arrivée, pour **toute** application linéaire. L'injectivité sert dans l'autre sens : libres $\Rightarrow$ libres.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 23
$A$ est une matrice $5\times5$. Si $p(t)=(t-1)^2(t-2)^3$ est le polynôme caractéristique de $A$, alors l'espace propre associé à la valeur propre $t=2$ est de dimension 3.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $m_a(2)=3$ | Se lit sur l'exposant |
> | 🔑 ❌ | $m_g(2)=m_a(2)$ | Pas garanti : on sait seulement $1\le m_g(2)\le3$ |
> | ❌ | $A$ diagonalisable ou symétrique | Pas donné. Avec l'une des deux, l'énoncé serait vrai |
>
> **Pourquoi ça casse**
>
> Contre-exemple :
> $$A=\begin{pmatrix}1&0&0&0&0\\0&1&0&0&0\\0&0&2&1&0\\0&0&0&2&1\\0&0&0&0&2\end{pmatrix}.$$
> Elle est triangulaire, donc son polynôme est bien $(t-1)^2(t-2)^3$. Mais $A-2I$ est de rang $4$, donc l'espace propre de $2$ est de dimension $5-4=1$.
>
> **À retenir :** l'exposant donne un **maximum** pour la dimension de l'espace propre, pas sa valeur. Un exposant 1 est le seul cas où on peut conclure sans calcul.
>
> Théorie : [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]]

## Question 24
Si $A\in\mathbb M_{n\times n}(\mathbb R)$ vérifie $A^2=0$, alors $I_n+A$ est inversible.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | $(I+A)(I-A)=I-A+A-A^2=I-A^2$ | $=I$ car $A^2=0$. L'inverse est donc $I-A$ |
> | ✅ | $I$ commute avec $A$ | C'est ce qui permet l'identité remarquable |
> | ✅ | Matrice carrée : un inverse d'un côté suffit | $(I+A)^{-1}=I-A$ |
> | ❌ | $A=0$ | Pas garanti : $\begin{pmatrix}0&1\\0&0\end{pmatrix}^2=0$ |
>
> **Preuve**
>
> $(I_n+A)(I_n-A)=I_n-A^2=I_n$. Donc $I_n+A$ est inversible, d'inverse $I_n-A$.
>
> Par les valeurs propres : si $Av=\lambda v$ avec $v\ne0$, alors $0=A^2v=\lambda^2v$, donc $\lambda=0$. Ainsi $-1$ n'est pas valeur propre de $A$, et $\det(A+I)\ne0$.
>
> **À retenir :** « $A^2=\dots$ » dans l'énoncé : cherche une identité remarquable qui fait apparaître $I$.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]], [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]]

## Question 25
$v_1,\dots,v_m,w_1,\dots,w_n$ sont des vecteurs de $\mathbb R^{m+n}$ tels que $\{v_1,\dots,v_m\}$ et $\{w_1,\dots,w_n\}$ sont linéairement indépendants. Si $v_j$ est orthogonal à $w_k$ pour tous $1\le j\le m$ et $1\le k\le n$, alors $\{v_1,\dots,v_m,w_1,\dots,w_n\}$ est linéairement indépendant.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Chaque famille est libre séparément | Donné |
> | 🔑 ✅ | $V=\operatorname{Span}\{v_j\}$ et $W=\operatorname{Span}\{w_k\}$ sont orthogonaux | Donc $V\cap W=\{0\}$ : un vecteur orthogonal à lui-même est nul |
> | ❌ | Les $v_j$ sont orthogonaux **entre eux** | Pas garanti, et inutile |
>
> **Preuve**
>
> Supposons $\underbrace{\sum a_jv_j}_{x}+\underbrace{\sum b_kw_k}_{y}=0$. Alors $x=-y$, avec $x\in V$, $y\in W$ et $x\perp y$.
>
> Donc $\lVert x\rVert^2=\langle x,x\rangle=-\langle x,y\rangle=0$, et $x=0$, puis $y=0$. Les $v_j$ sont libres, donc tous les $a_j=0$. Les $w_k$ sont libres, donc tous les $b_k=0$. $\square$
>
> Sans l'orthogonalité, c'est faux : $v_1=w_1=e_1$ dans $\mathbb R^2$.
>
> **À retenir :** deux familles libres se réunissent en une famille libre si leurs Span ne se coupent qu'en $0$. L'orthogonalité le garantit.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]], [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 26
Si $A$ est une matrice $m\times n$ telle que $Ax=b$ a une solution unique pour au moins un $b\in\mathbb R^m$, alors $\operatorname{Col}(A)=\mathbb R^m$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Solution unique pour **un** $b$ | Donne $\operatorname{Nul}A=\{0\}$ : $A$ est injective |
> | ✅ | $A$ injective | Unicité pour **tous** les $b$ qui ont une solution |
> | 🔑 ❌ | $A$ surjective ($\operatorname{Col}A=\mathbb R^m$) | Pas garanti : c'est l'existence pour tous les $b$ |
> | ❌ | $m=n$ | Pas donné. Avec $m=n$, injective $\iff$ surjective et l'énoncé serait vrai |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}1\\0\end{pmatrix}$, $m=2$, $n=1$. Pour $b=(1,0)^t$, la seule solution est $x=1$. Mais $\operatorname{Col}A=\operatorname{Span}\{e_1\}\ne\mathbb R^2$ : pour $b=(0,1)^t$, il n'y a pas de solution.
>
> **À retenir :** unicité $\to$ noyau $\to$ injective. Existence pour tout $b$ $\to$ image $\to$ surjective. Les deux se rejoignent seulement si $A$ est carrée.
>
> Théorie : [[Ch02_Vecteurs_Ax_b|Ch. 2]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

# Questions ouvertes

## Question 27 (3 points)
$V$ et $W$ sont deux sous-espaces de $\mathbb R^n$.

**(a)** Montrer que $V\cap W=\{x\in\mathbb R^n\mid x\in V\text{ et }x\in W\}$ est un sous-espace de $\mathbb R^n$.
**(b)** Montrer que si $\dim(V)=3$ et $\dim(W)=7$, alors $\dim(V\cap W)\le3$.

> [!success]- Corrigé rédigé
> **(a)** On vérifie les trois propriétés.
> 1. **Zéro.** $0\in V$ et $0\in W$, car ce sont des sous-espaces. Donc $0\in V\cap W$.
> 2. **Somme.** Soient $x,y\in V\cap W$. $x+y\in V$ car $V$ est un sous-espace, et $x+y\in W$ de même. Donc $x+y\in V\cap W$.
> 3. **Scalaire.** Soient $x\in V\cap W$ et $c\in\mathbb R$. $cx\in V$ et $cx\in W$. Donc $cx\in V\cap W$.
>
> **(b)** $V\cap W$ est contenu dans $V$, et c'est un sous-espace d'après (a). Une base de $V\cap W$ est une famille libre de $V$. Or, dans un espace de dimension 3, une famille libre a au plus 3 vecteurs. Donc $\dim(V\cap W)\le\dim V=3$. $\square$
>
> **Remarque :** $\dim W=7$ ne sert pas, sauf pour savoir que $n\ge7$.

## Question 28 (3 points)
$A$ et $B$ sont deux matrices $n\times n$ telles que $\operatorname{Nul}(A)\cap\operatorname{Nul}(B)\ne\{0\}$. Montrer que $\det(A+B)=0$.

> [!success]- Corrigé rédigé
> 1. **Traduire l'hypothèse.** Il existe $x\ne0$ avec $x\in\operatorname{Nul}(A)$ et $x\in\operatorname{Nul}(B)$, donc $Ax=0$ et $Bx=0$.
> 2. **Calcul.** $(A+B)x=Ax+Bx=0+0=0$.
> 3. **Conséquence.** $\operatorname{Nul}(A+B)$ contient le vecteur non nul $x$, donc $A+B$ n'est pas inversible.
> 4. **Conclusion.** $A+B$ est carrée et non inversible, donc $\det(A+B)=0$. $\square$
>
> **Piège :** ne pas écrire $\det(A+B)=\det A+\det B$. C'est faux en général, même si ici les trois déterminants sont nuls.

# QCM

## Question 1
Soit $a\in\mathbb R$. Les matrices $\begin{pmatrix}1&a\\a+2&1\end{pmatrix}$, $\begin{pmatrix}a&1\\a+2&1\end{pmatrix}$ et $\begin{pmatrix}1&1\\a+2&a\end{pmatrix}$ sont linéairement dépendantes si et seulement si :
- [ ] $a\in\{-2,1\}$
- [ ] $a\in\{-2,-1,1\}$
- [ ] $a\in\{-2,-1\}$
- [ ] $a\in\{-1,1\}$

> [!success]- Corrigé
> **$a\in\{-2,1\}$**
>
> $xM_1+yM_2+zM_3=0$ donne $(a+2)(x+y+z)=0$, $x+ay+z=0$, $ax+y+z=0$, $x+y+az=0$. Si $a=-2$ : $(1,1,1)$ est solution, donc liées. Si $a\ne-2$ : $x+y+z=0$, et en soustrayant, $(a-1)x=(a-1)y=(a-1)z=0$, donc liées seulement si $a=1$.

## Question 2
$V$ est l'espace des matrices symétriques $2\times2$ et $T:\mathbb R[x]_{\le2}\to V$, $T(p)=\begin{pmatrix}p(1)&p(0)\\p(0)&p(-1)\end{pmatrix}$. Bases ordonnées : $\mathcal B=\{1,\ 1+x,\ 1+x+x^2\}$ et $\mathcal C=\left\{\begin{pmatrix}1&0\\0&0\end{pmatrix},\begin{pmatrix}0&1\\1&0\end{pmatrix},\begin{pmatrix}1&1\\1&1\end{pmatrix}\right\}$. La matrice $A=[T]_{\mathcal B,\mathcal C}$ vérifie :
- [ ] $a_{12}=-1$
- [ ] $a_{12}=1$
- [ ] $a_{12}=0$
- [ ] $a_{12}=2$

> [!success]- Corrigé
> **$a_{12}=2$**
>
> $T(1+x)=\begin{pmatrix}2&1\\1&0\end{pmatrix}=2C_1+1C_2+0C_3$. La 1ʳᵉ coordonnée est $2$. (Dans le PDF, l'espace $V$ est appelé $W$ une ligne plus loin et la variable passe de $x$ à $t$ : coquilles sans effet.)

## Question 3
Le système $\begin{cases}x_1+x_2+x_3+x_4=10\\2x_1-x_2+x_3=3\\x_1+2x_2-x_3+x_4=6\\3x_1+x_2+2x_3-x_4=7\end{cases}$ a une solution unique qui vérifie :
- [ ] $x_4=4$
- [ ] $x_4=2$
- [ ] $x_4=3$
- [ ] $x_4=1$

> [!success]- Corrigé
> **$x_4=4$**
>
> $L_1-L_3$ : $-x_2+2x_3=4$. $L_1+L_4$ : $4x_1+2x_2+3x_3=17$, moins $2L_2$ : $4x_2+x_3=11$. Donc $x_2=2$, $x_3=3$, $x_1=1$, $x_4=4$.

## Question 4
$A=\begin{pmatrix}1&2\\3&5\\2&3\end{pmatrix}$, $b=\begin{pmatrix}2\\0\\1\end{pmatrix}$. La solution au sens des moindres carrés $x^*=(x_1^*,x_2^*)^t$ de $Ax=b$ vérifie :
- [ ] $x_1^*=-2$
- [ ] $x_1^*=2$
- [ ] $x_1^*=3$
- [ ] $x_1^*=-3$

> [!success]- Corrigé
> **$x_1^*=-3$**
>
> $\begin{pmatrix}14&23\\23&38\end{pmatrix}x=\begin{pmatrix}4\\7\end{pmatrix}$, de déterminant $3$. Cramer : $x_1^*=\frac{4\cdot38-23\cdot7}3=\frac{-9}3=-3$ (et $x_2^*=2$).

## Question 5
$A=\begin{pmatrix}0&2&1&0\\\sqrt3+1&0&2&\pi\\0&2&1&\sqrt2\\1&0&2&0\end{pmatrix}$. Alors :
- [ ] $\det(A)=4\sqrt3$
- [ ] $\det(A)=-2\sqrt6$
- [ ] $\det(A)=-4\sqrt6$
- [ ] $\det(A)=4\sqrt6$

> [!success]- Corrigé
> **$\det(A)=4\sqrt6$**
>
> $L_3-L_1=(0,0,0,\sqrt2)$. On développe selon cette ligne, position $(3,4)$, signe $-$ : $\det A=-\sqrt2\det\begin{pmatrix}0&2&1\\\sqrt3+1&0&2\\1&0&2\end{pmatrix}=-\sqrt2\cdot(-2)\bigl(2(\sqrt3+1)-2\bigr)=4\sqrt6$.

## Question 6
$A=\begin{pmatrix}2&0&5\\1&2&6\\0&0&3\end{pmatrix}$. Alors :
- [ ] toutes les valeurs propres de $A$ ont la même multiplicité algébrique
- [ ] $\lambda=3$ est une valeur propre de multiplicité géométrique 1
- [ ] $\lambda=2$ est une valeur propre de multiplicité géométrique 2
- [ ] $\lambda=2$ est une valeur propre de multiplicité algébrique 1

> [!success]- Corrigé
> **$\lambda=3$ est une valeur propre de multiplicité géométrique 1**
>
> $\det(A-\lambda I)=(2-\lambda)^2(3-\lambda)$. $m_a(3)=1$ donc $m_g(3)=1$ ✓. $A-2I$ est de rang 2, donc $m_g(2)=1$.

## Question 7
$p_1(x)=1+4x^2$, $p_2(x)=-x+3x^2$, $p_3(x)=1+2x-5x^2$ et $q(x)=9+7x$. Le vecteur des coordonnées de $q$ dans la base ordonnée $\mathcal B=\{p_1,p_2,p_3\}$ de $\mathbb R[x]_{\le2}$ est :
- [ ] $(4,3,5)^t$
- [ ] $(5,4,3)^t$
- [ ] $(4,5,3)^t$
- [ ] $(5,3,4)^t$

> [!success]- Corrigé
> **$(4,3,5)^t$**
>
> Constante : $c_1+c_3=9$. $x$ : $-c_2+2c_3=7$. $x^2$ : $4c_1+3c_2-5c_3=0$. Tester $(4,3,5)$ : $9$ ✓, $-3+10=7$ ✓, $16+9-25=0$ ✓.

## Question 8
$A=\begin{pmatrix}1&-3&-1\\5&-15&-6\\-2&5&2\end{pmatrix}$. Parmi les neuf coefficients de $A^{-1}$, le nombre $0$ apparaît exactement :
- [ ] une fois
- [ ] deux fois
- [ ] quatre fois
- [ ] trois fois

> [!success]- Corrigé
> **trois fois**
>
> $A^{-1}=\begin{pmatrix}0&-1&-3\\-2&0&-1\\5&-1&0\end{pmatrix}$. Il suffit de compter les cofacteurs nuls : ce sont ceux de la diagonale.

## Question 9
$u=(1,1,1,1,1,1)^t$, $v=(1,2,1,2,1,2)^t$ et $W=\{x\in\mathbb R^6\mid\langle x,u\rangle=0\}$. Si $w$ est la projection orthogonale de $v$ sur $W$, la cinquième composante de $w$ est :
- [ ] $w_5=\frac32$
- [ ] $w_5=0$
- [ ] $w_5=\frac12$
- [ ] $w_5=-\frac12$

> [!success]- Corrigé
> **$w_5=-\frac12$**
>
> $W=\operatorname{Span}\{u\}^\perp$, donc $w=v-\frac{\langle v,u\rangle}{\langle u,u\rangle}u=v-\frac96u$. $w_5=1-\frac32=-\frac12$.

## Question 10
Soit $\alpha\in\mathbb R$ et $A=\begin{pmatrix}1&0&2\\3&1&4\\5&2&6\\7&3&\alpha\end{pmatrix}$. L'application $T:\mathbb R^3\to\mathbb R^4$, $T(x)=Ax$, est injective si et seulement si :
- [ ] $\alpha\ne0$
- [ ] $\alpha\ne6$
- [ ] $\alpha\ne4$
- [ ] $\alpha\ne8$

> [!success]- Corrigé
> **$\alpha\ne8$**
>
> Les trois premières lignes imposent la seule relation possible : $a_3=2a_1-2a_2$. Elle tient à la 4ᵉ ligne si $\alpha=14-6=8$. Donc injective ssi $\alpha\ne8$.

## Question 11
Soit $a\in\mathbb R$. Le système $\begin{cases}x+y+z=0\\3x+2y+az=0\\2x+3y-z=0\end{cases}$ a une infinité de solutions si et seulement si :
- [ ] $a=6$
- [ ] $a=3$
- [ ] $a=0$
- [ ] $a=2$

> [!success]- Corrigé
> **$a=6$**
>
> $L_3-2L_1$ : $y=3z$, donc $x=-4z$. Dans $L_2$ : $(-12+6+a)z=0$. Infinité de solutions ssi $a=6$.

## Question 12
$T:\mathbb R^3\to\mathbb R^3$ est linéaire, $\dim(\operatorname{Ker}T)=1$ et $T(v)=v$ pour tout $v\in\{(x,y,z)\in\mathbb R^3\mid x+2y+z=0\}$. Soit $w=\begin{pmatrix}1\\-1\\1\end{pmatrix}$. Alors :
- [ ] $w\notin\operatorname{Im}(T)$ et $w\in\operatorname{Ker}(T)$
- [ ] $w\in\operatorname{Im}(T)$ et $w\in\operatorname{Ker}(T)$
- [ ] $w\in\operatorname{Im}(T)$ et $w\notin\operatorname{Ker}(T)$
- [ ] $w\notin\operatorname{Im}(T)$ et $w\notin\operatorname{Ker}(T)$

> [!success]- Corrigé
> **$w\in\operatorname{Im}(T)$ et $w\notin\operatorname{Ker}(T)$**
>
> $1-2+1=0$, donc $w$ est dans le plan et $T(w)=w$. Il est dans l'image, et $T(w)=w\ne0$ : pas dans le noyau.

## Question 13
$A=\begin{pmatrix}2&0&-1\\0&0&1\\2&2&1\\0&0&1\end{pmatrix}$ a une factorisation QR telle que :
- [ ] $r_{13}=0$
- [ ] $r_{22}=0$
- [ ] $r_{23}=1$
- [ ] $r_{12}=\frac12$

> [!success]- Corrigé
> **$r_{13}=0$**
>
> $q_1=\frac1{\sqrt2}(1,0,1,0)^t$, donc $r_{13}=\langle q_1,a_3\rangle=\frac{-1+1}{\sqrt2}=0$. Les autres : $r_{12}=r_{22}=r_{23}=\sqrt2$.

## Question 14
La droite de régression (moindres carrés) pour les points $(0,1)$, $(2,2)$, $(3,3)$, $(4,6)$ est :
- [ ] $y=\frac37+\frac87x$
- [ ] $y=\frac15+\frac65x$
- [ ] $y=\frac38+\frac98x$
- [ ] $y=\frac16+\frac76x$

> [!success]- Corrigé
> **$y=\frac37+\frac87x$**
>
> $\sum x=9$, $\sum y=12$, $\sum x^2=29$, $\sum xy=37$. Système : $4a+9b=12$ et $9a+29b=37$, de déterminant $35$. $a=\frac{15}{35}=\frac37$ et $b=\frac{40}{35}=\frac87$.

## Question 15
Soit $a\in\mathbb R$ et $A=\begin{pmatrix}1&a^2\\1&1\end{pmatrix}$. Alors :
- [ ] $A$ est diagonalisable si et seulement si $a\notin\{-1,1\}$
- [ ] $A$ est diagonalisable si et seulement si $a\ne0$
- [ ] $A$ est toujours diagonalisable
- [ ] $A$ est diagonalisable si et seulement si $a\notin\{-1,0,1\}$

> [!success]- Corrigé
> **$A$ est diagonalisable si et seulement si $a\ne0$**
>
> $(1-\lambda)^2=a^2$, donc $\lambda=1\pm a$. Si $a\ne0$ : deux valeurs propres distinctes, diagonalisable. Si $a=0$ : $\lambda=1$ double, et $A-I$ est de rang 1, donc $m_g=1$ : pas diagonalisable.

## Question 16
Les valeurs propres de $A=\begin{pmatrix}1&-3&2\\0&3&0\\2&-3&1\end{pmatrix}$ sont :
- [ ] $1$ et $3$
- [ ] $-1$ et $3$
- [ ] $-3$ et $1$
- [ ] $-3$ et $-1$

> [!success]- Corrigé
> **$-1$ et $3$**
>
> On développe selon la ligne 2 : $(3-\lambda)\bigl((1-\lambda)^2-4\bigr)=0$. Donc $\lambda=3$, ou $1-\lambda=\pm2$, soit $\lambda=-1$ ou $3$.
