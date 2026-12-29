---
title: "Examen d'algèbre — automne 2023"
course: "MATH-111"
type: "examen-blanc"
tags: [epfl/ba1, epfl/math-111, type/examen]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Index_Examens_Documents|Tous les examens]] · PDF : [[A23_common_part_questions.pdf|énoncé]], [[A23_common_part_answers.pdf|réponses officielles]]

Partie commune, 144 minutes, sans document. QCM : +3 / 0 / −1. Vrai/Faux : +1 / 0 / −1. Énoncé traduit de l'anglais, numéros d'origine.

**Au planning :** Vrai/Faux le 4 janvier, QCM le 8, questions ouvertes le 9.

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

## Question 16
$W$ est un sous-espace de $\mathbb R^n$ et $u,v\in\mathbb R^n$. Si $u\in W$, alors le produit scalaire de $u$ et $v$ est égal au produit scalaire de $u$ et de la projection orthogonale de $v$ sur $W$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Décomposition orthogonale : $v=\operatorname{proj}_W(v)+z$ avec $z\in W^\perp$ | Toujours possible, et unique |
> | 🔑 ✅ | $u\in W$ et $z\in W^\perp$ | Donc $\langle u,z\rangle=0$ : c'est ici que sert l'hypothèse |
> | ✅ | Le produit scalaire est linéaire | On peut développer la somme |
> | ❌ | $v\in W$ | Pas garanti, et inutile |
>
> **Preuve**
>
> $$\langle u,v\rangle=\langle u,\operatorname{proj}_W(v)\rangle+\underbrace{\langle u,z\rangle}_{0}=\langle u,\operatorname{proj}_W(v)\rangle.$$
> Sans l'hypothèse $u\in W$ ce serait faux : $W=\operatorname{Span}\{e_1\}$, $u=v=e_2$ donne $1$ à gauche et $0$ à droite.
>
> **À retenir :** vu depuis $W$, un vecteur et sa projection donnent les mêmes produits scalaires.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 17
$T:\mathbb R[x]_{\le6}\to\mathbb M_{3\times2}(\mathbb R)$ est linéaire. Alors il existe $p,q\in\mathbb R[x]_{\le6}$ avec $p\ne q$ et $T(p)=T(q)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\dim\mathbb R[x]_{\le6}=7$ | Attention au $+1$ : $1,x,\dots,x^6$ |
> | ✅ | $\dim\mathbb M_{3\times2}=6$ | $3\times2$ |
> | 🔑 ✅ | Dimension de départ $>$ dimension d'arrivée | $7>6$, donc $T$ ne peut pas être injective |
> | ✅ | « Il existe $p\ne q$ avec $T(p)=T(q)$ » | C'est exactement la définition de « non injective » |
>
> **Preuve**
>
> Théorème du rang : $\dim\operatorname{Ker}T=7-\operatorname{rang}T\ge7-6=1$. Il existe donc $p\ne0$ avec $T(p)=0$. On prend $q=0$ : $p\ne q$ et $T(p)=0=T(q)$.
>
> **À retenir :** grand vers petit : jamais injective. Petit vers grand : jamais surjective.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 18
$\{b_1,\dots,b_m\}$ est une base de $\mathbb R^m$. Si $A\in\mathbb M_{m\times n}(\mathbb R)$ est telle que $Ax=b_k$ a au moins une solution pour tout $k=1,\dots,m$, alors $\operatorname{Col}(A)=\mathbb R^m$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $Ax=b$ a une solution $\iff b\in\operatorname{Col}A$ | Donc tous les $b_k$ sont dans $\operatorname{Col}A$ |
> | ✅ | $\operatorname{Col}A$ est un sous-espace | Il contient donc toutes les combinaisons des $b_k$ |
> | 🔑 ✅ | $\{b_k\}$ engendre $\mathbb R^m$ | Donc $\operatorname{Col}A$ contient tout $\mathbb R^m$ |
> | ❌ | Unicité des solutions | Pas donnée, et inutile |
>
> **Preuve**
>
> $b_k\in\operatorname{Col}A$ pour tout $k$, donc $\mathbb R^m=\operatorname{Span}\{b_1,\dots,b_m\}\subseteq\operatorname{Col}A\subseteq\mathbb R^m$. D'où l'égalité.
>
> En clair : si $Ax_k=b_k$ et $b=\sum c_kb_k$, alors $x=\sum c_kx_k$ résout $Ax=b$.
>
> **À retenir :** pour tester la surjectivité, il suffit d'atteindre une base de l'arrivée.
>
> Théorie : [[Ch02_Vecteurs_Ax_b|Ch. 2]], [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 19
Si $u_1,\dots,u_k$ sont $k$ vecteurs orthonormés de $\mathbb R^n$, alors le complément orthogonal de $\operatorname{Span}\{u_1,\dots,u_k\}$ est un sous-espace de $\mathbb R^n$ de dimension $n-k$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $W^\perp$ est toujours un sous-espace | Oui, pour tout $W$ |
> | ✅ | Orthonormés $\Rightarrow$ indépendants | Donc $\dim W=k$ exactement |
> | 🔑 ✅ | $\dim W+\dim W^\perp=n$ | Donc $\dim W^\perp=n-k$ |
>
> **Preuve**
>
> Indépendance : si $\sum c_iu_i=0$, le produit scalaire avec $u_j$ donne $c_j=0$. Donc $\dim W=k$, et $\dim W^\perp=n-k$.
>
> Avec $k$ vecteurs quelconques, ce serait faux : s'ils étaient liés, on aurait $\dim W<k$.
>
> **À retenir :** orthogonaux **et non nuls** $\Rightarrow$ indépendants. « Orthonormés » garantit qu'ils sont non nuls.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 20
Si $A,B\in\mathbb M_{n\times n}(\mathbb R)$ sont inversibles et $A+B$ n'est pas la matrice nulle, alors $A+B$ est aussi inversible.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $A$ et $B$ inversibles | Donné |
> | ✅ | $A+B\ne0$ | Donné : ça élimine juste le contre-exemple $I+(-I)$ |
> | 🔑 ❌ | Matrice non nulle $\Rightarrow$ inversible | Faux dès $n\ge2$ : il faut un déterminant non nul |
> | 🔑 ❌ | Somme d'inversibles inversible | Faux en général |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}1&0\\0&1\end{pmatrix}$, $B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$. Les deux sont inversibles (déterminants $1$ et $-1$), mais $A+B=\begin{pmatrix}2&0\\0&0\end{pmatrix}$ est non nulle et de déterminant $0$.
>
> **À retenir :** entre « nulle » et « inversible », il y a toutes les matrices de rang intermédiaire.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]]

## Question 21
$A\in\mathbb M_{4\times4}(\mathbb R)$ est de rang 3. Si $u,v,w$ sont linéairement indépendants dans $\mathbb R^4$, alors $Au,Av,Aw$ sont linéairement indépendants dans $\mathbb R^4$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\dim\operatorname{Nul}A=4-3=1$ | Il y a une droite entière envoyée sur $0$ |
> | 🔑 ❌ | $A$ est injective | Non, car $\operatorname{Nul}A\ne\{0\}$ |
> | ❌ | $\operatorname{Span}\{u,v,w\}\cap\operatorname{Nul}A=\{0\}$ | Pas garanti. Si c'était le cas, la conclusion serait vraie |
> | ❌ | « Rang 3 donc 3 vecteurs indépendants restent indépendants » | Piège : le rang dit qu'il **existe** 3 tels vecteurs, pas que tous conviennent |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\operatorname{diag}(1,1,1,0)$, de rang 3, avec $u=e_1$, $v=e_2$, $w=e_4$. Ils sont indépendants, mais $Aw=0$, donc $Au,Av,Aw$ sont liés.
>
> **À retenir :** seule une application **injective** garde l'indépendance de toutes les familles. La réciproque, elle, est toujours vraie (A24, question 29).
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 22
$A\in\mathbb M_{3\times3}(\mathbb R)$ est diagonalisable, de valeurs propres $2$, $3$ et $-5$. Alors $\det(A^3)=-27000$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | 3 valeurs propres distinctes en taille 3 | Chacune a la multiplicité 1 |
> | 🔑 ✅ | $\det A$ = produit des valeurs propres | $2\cdot3\cdot(-5)=-30$ |
> | 🔑 ✅ | $\det(A^3)=(\det A)^3$ | $(-30)^3=-27000$ |
> | ✅ | $A$ diagonalisable | Vrai, mais inutile ici |
>
> **Preuve**
>
> $\det(A^3)=(\det A)^3=(-30)^3=-27000$.
>
> Autre façon : les valeurs propres de $A^3$ sont $8$, $27$, $-125$, et $8\cdot27\cdot(-125)=-27000$. ✓
>
> **À retenir :** déterminant = produit des valeurs propres **avec multiplicité**, trace = leur somme.
>
> Théorie : [[Ch05_Determinants|Ch. 5]], [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]]

## Question 23
$V$ et $W$ sont deux espaces vectoriels et $T:V\to W$ est linéaire. Si $\dim(\operatorname{Ker}T)=\dim(V)$, alors $\operatorname{Im}(T)=\{0_W\}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Théorème du rang | $\dim\operatorname{Im}T=\dim V-\dim\operatorname{Ker}T=0$ |
> | 🔑 ✅ | Le seul espace de dimension 0 est $\{0\}$ | Donc $\operatorname{Im}T=\{0_W\}$ |
> | ✅ | Sous-espace de même dimension (finie) = espace entier | Donc $\operatorname{Ker}T=V$ : $T$ est l'application nulle |
>
> **Preuve**
>
> $\dim\operatorname{Im}T=0$, donc $\operatorname{Im}T=\{0_W\}$. On suppose $V$ de dimension finie, comme dans tout le cours.
>
> **À retenir :** noyau maximal = application nulle. Noyau nul = application injective.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 24
$A\in\mathbb M_{m\times n}(\mathbb R)$ avec $m<n$. Si la forme échelonnée réduite de $A$ a exactement $k$ lignes nulles, alors l'ensemble des solutions de $Ax=0$ est un sous-espace de $\mathbb R^n$ de dimension $n-k$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | L'ensemble des solutions de $Ax=0$ est un sous-espace de $\mathbb R^n$ | Oui, toujours |
> | ✅ | Rang = nombre de lignes **non nulles** | $\operatorname{rang}A=m-k$ |
> | 🔑 ❌ | $\dim\operatorname{Nul}A=n-k$ | Non : $n-\operatorname{rang}A=n-(m-k)=n-m+k$ |
>
> **Pourquoi ça casse**
>
> L'énoncé confond lignes nulles et pivots.
>
> Contre-exemple : $A=\begin{pmatrix}1&0\end{pmatrix}$, donc $m=1$, $n=2$, $k=0$. L'énoncé annonce une dimension $2$. En réalité $\operatorname{Nul}A=\operatorname{Span}\{e_2\}$, de dimension $1=2-1+0$.
>
> **À retenir :** $\dim\operatorname{Nul}A$ = nombre de variables libres = colonnes $-$ **pivots**. Même formule que A22, question 28.
>
> Théorie : [[Ch01_Systemes_Lineaires|Ch. 1]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 25
$A\in\mathbb M_{n\times n}(\mathbb R)$ et $T:\mathbb R^n\to\mathbb R^n$, $T(x)=Ax$. Si $A^5=0$, alors $T$ est surjective.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\det(A^5)=(\det A)^5$ | $(\det A)^5=0$, donc $\det A=0$ |
> | 🔑 ❌ | $A$ inversible | Impossible, car $\det A=0$ |
> | ✅ | Matrice carrée : surjective $\iff$ injective $\iff$ inversible | Donc $T$ n'est **jamais** surjective ici |
>
> **Pourquoi ça casse**
>
> $\det A=0$, donc $A$ n'est pas inversible. Comme $A$ est carrée, $T$ n'est pas surjective. L'énoncé est même toujours faux.
>
> Exemple le plus simple : $A=0$. Alors $A^5=0$ et $\operatorname{Im}T=\{0\}$.
>
> **À retenir :** une matrice nilpotente ($A^k=0$) n'est jamais inversible, et sa seule valeur propre est $0$.
>
> Théorie : [[Ch05_Determinants|Ch. 5]], [[Ch13_Inversibilite_Recap|Ch. 13]]

## Question 26
Si $A\in\mathbb M_{n\times n}(\mathbb R)$ est symétrique, alors $\det(A-A^t)=\det(A)-\det(A^t)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | $A=A^t$ | $A-A^t=0$, donc le côté gauche vaut $\det(0)=0$ |
> | ✅ | $\det(A^t)=\det(A)$ | Vrai pour **toute** matrice carrée : le côté droit vaut $0$ |
> | ❌ | $\det(X-Y)=\det X-\det Y$ | Faux en général : ce n'est **pas** la raison |
>
> **Preuve**
>
> Gauche : $\det(A-A^t)=\det(0)=0$. Droite : $\det A-\det A^t=0$. Les deux côtés sont égaux.
>
> La réponse est juste, mais pas parce que le déterminant serait linéaire. Sans la symétrie, ça casse : $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ donne $\det(A-A^t)=\det\begin{pmatrix}0&1\\-1&0\end{pmatrix}=1$, alors que la droite vaut $0$.
>
> **À retenir :** une formule qui a l'air fausse peut être vraie dans un cas particulier. Calcule chaque côté avant de répondre.
>
> Théorie : [[Ch05_Determinants|Ch. 5]]

## Question 27
$q$ est un polynôme quelconque de degré 3. Alors l'ensemble $\{p\in\mathbb R[x]_{\le3}\mid q(0)-p(0)=0\}$ est un sous-espace de $\mathbb R[x]_{\le3}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ❌ | Contient le polynôme nul | Il faut $q(0)-0=0$, donc $q(0)=0$ : pas garanti |
> | ❌ | Stable par somme | $(p_1+p_2)(0)=2q(0)\ne q(0)$ si $q(0)\ne0$ |
> | ❌ | Stable par multiplication par un scalaire | $(cp)(0)=c\,q(0)\ne q(0)$ si $c\ne1$ et $q(0)\ne0$ |
>
> **Pourquoi ça casse**
>
> La condition est $p(0)=q(0)$, avec $q$ **fixé**. C'est une équation avec une constante à droite.
>
> Contre-exemple : $q(x)=x^3+1$, donc $q(0)=1$. L'ensemble est $\{p\mid p(0)=1\}$ et il ne contient pas le polynôme nul.
>
> Si $q(0)=0$ (par exemple $q=x^3$), c'est bien un sous-espace. Mais l'énoncé dit « quelconque », donc il doit marcher pour tous les $q$.
>
> **À retenir :** premier test, 5 secondes : est-ce que le vecteur nul est dedans ?
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 28
$W$ est le sous-espace de $\mathbb R[x]_{\le5}$ engendré par $p_1,p_2,p_3,p_4$. Si $\dim(W)=4$, alors il existe $p_5,p_6\in\mathbb R[x]_{\le5}$ tels que $\mathcal B=\{p_1,\dots,p_6\}$ soit une base de $\mathbb R[x]_{\le5}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | 4 générateurs d'un espace de dimension 4 | Ils sont forcément indépendants |
> | ✅ | $\dim\mathbb R[x]_{\le5}=6$ | $1,x,\dots,x^5$. Il manque donc $6-4=2$ vecteurs |
> | 🔑 ✅ | Théorème de la base incomplète | Toute famille libre se complète en une base |
>
> **Preuve**
>
> $p_1,\dots,p_4$ engendrent $W$ de dimension 4, donc ils sont libres. On choisit $p_5\notin W$, ce qui est possible car $4<6$. La famille de 5 reste libre. On choisit ensuite $p_6$ hors de $\operatorname{Span}\{p_1,\dots,p_5\}$. On a 6 vecteurs libres en dimension 6 : une base.
>
> **À retenir :** libre $\to$ on complète ; générateur $\to$ on enlève. Et le nombre annoncé (ici 2) doit coller avec la dimension.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

# Questions ouvertes

## Question 29 (3 points)
$v_1,\dots,v_n\in\mathbb R^n$ sont linéairement indépendants.

$A\in\mathbb M_{n\times n}(\mathbb R)$ est diagonalisable et $v_1,\dots,v_n$ sont des vecteurs propres de $A$ pour les valeurs propres $\alpha_1,\dots,\alpha_n$ respectivement. $B\in\mathbb M_{n\times n}(\mathbb R)$ est diagonalisable et $v_1,\dots,v_n$ sont des vecteurs propres de $B$ pour les valeurs propres $\beta_1,\dots,\beta_n$ respectivement.

Prouver que $A-B$ est diagonalisable et que $\det(A-B)=(\alpha_1-\beta_1)\cdots(\alpha_n-\beta_n)$.

> [!success]- Corrigé rédigé
> 1. **Vecteurs propres de $A-B$.** Pour tout $i$ :
> $$(A-B)v_i=Av_i-Bv_i=\alpha_iv_i-\beta_iv_i=(\alpha_i-\beta_i)v_i.$$
> Comme $v_i\ne0$ (famille libre), $v_i$ est un vecteur propre de $A-B$ pour la valeur propre $\alpha_i-\beta_i$.
> 2. **Diagonalisable.** $v_1,\dots,v_n$ sont $n$ vecteurs indépendants de $\mathbb R^n$ : c'est une base formée de vecteurs propres de $A-B$. Donc $A-B$ est diagonalisable : $A-B=PDP^{-1}$ avec $P=(v_1\ \cdots\ v_n)$ et $D=\operatorname{diag}(\alpha_1-\beta_1,\dots,\alpha_n-\beta_n)$.
> 3. **Déterminant.**
> $$\det(A-B)=\det P\cdot\det D\cdot\frac1{\det P}=\det D=(\alpha_1-\beta_1)\cdots(\alpha_n-\beta_n).\ \square$$
>
> **Piège :** ça marche seulement parce que $A$ et $B$ ont les **mêmes** vecteurs propres.

## Question 30 (3 points)
$A\in\mathbb M_{3\times3}(\mathbb R)$ est symétrique, de valeurs propres $\lambda_1=2$, $\lambda_2=-2$, $\lambda_3=4$. Soit $c\in\mathbb R$ et
$$v_1=\begin{pmatrix}1\\0\\1\end{pmatrix},\quad v_2=\begin{pmatrix}-1\\0\\1\end{pmatrix},\quad v_3=\begin{pmatrix}c\\2\\0\end{pmatrix}$$
des vecteurs propres de $A$ pour $\lambda_1$, $\lambda_2$ et $\lambda_3$ respectivement. Déterminer $c$ et la matrice $A$.

> [!success]- Corrigé rédigé
> 1. **Trouver $c$.** $A$ est symétrique, donc des vecteurs propres de valeurs propres distinctes sont orthogonaux. $\langle v_1,v_3\rangle=c=0$. Donc **$c=0$** (et $\langle v_2,v_3\rangle=-c=0$ ✓).
> 2. **Base orthonormée.** $q_1=\frac1{\sqrt2}(1,0,1)^t$, $q_2=\frac1{\sqrt2}(-1,0,1)^t$, $q_3=(0,1,0)^t$.
> 3. **Décomposition spectrale.** $A=2q_1q_1^t-2q_2q_2^t+4q_3q_3^t$ :
> $$A=\begin{pmatrix}1&0&1\\0&0&0\\1&0&1\end{pmatrix}-\begin{pmatrix}1&0&-1\\0&0&0\\-1&0&1\end{pmatrix}+\begin{pmatrix}0&0&0\\0&4&0\\0&0&0\end{pmatrix}=\begin{pmatrix}0&0&2\\0&4&0\\2&0&0\end{pmatrix}.$$
>
> **Contrôle :** $Av_1=(2,0,2)^t=2v_1$ ✓, $Av_2=(2,0,-2)^t=-2v_2$ ✓, trace $=4=2-2+4$ ✓.

# QCM

## Question 1
$A=\begin{pmatrix}1&1\\0&1\\0&1\\1&1\end{pmatrix}$ a une décomposition QR telle que :
- [ ] $r_{12}=0$
- [ ] $r_{12}=\frac12\sqrt2$
- [ ] $r_{12}=\sqrt2$
- [ ] $r_{12}=1$

> [!success]- Corrigé
> **$r_{12}=\sqrt2$**
>
> $q_1=\frac1{\sqrt2}(1,0,0,1)^t$ et $r_{12}=\langle q_1,a_2\rangle=\frac2{\sqrt2}=\sqrt2$.

## Question 2
$\mathcal B=\left\{\begin{pmatrix}0\\1\\1\end{pmatrix},\begin{pmatrix}-1\\0\\1\end{pmatrix},\begin{pmatrix}-1\\1\\1\end{pmatrix}\right\}$ et $\mathcal C=\left\{\begin{pmatrix}1\\1\\0\end{pmatrix},\begin{pmatrix}1\\-1\\-1\end{pmatrix},\begin{pmatrix}1\\-2\\-2\end{pmatrix}\right\}$ sont deux bases ordonnées de $\mathbb R^3$. $P$ est la matrice de changement de base de $\mathcal B$ vers $\mathcal C$ : $[x]_{\mathcal C}=P[x]_{\mathcal B}$. La deuxième ligne de $P$ est :
- [ ] $(1\ \ 0\ \ 1)$
- [ ] $(-1\ \ 0\ \ 0)$
- [ ] $(1\ \ 1\ \ -1)$
- [ ] $(0\ \ -1\ \ 1)$

> [!success]- Corrigé
> **$(1\ \ 1\ \ -1)$**
>
> Il faut le coefficient sur $c_2$ de chaque $b_j$ :
> - $b_1=c_2-c_3$ : coefficient $1$ ;
> - $b_2=-c_1+c_2-c_3$ : coefficient $1$ ;
> - $b_3=-c_2$ : coefficient $-1$.

## Question 3
$A=\begin{pmatrix}0&0&0&3&0\\2&\sqrt3&\pi&3&\sqrt2\\0&0&0&3&2\\0&0&\pi&3&\sqrt2\\\sqrt3&1&\pi&3&\sqrt2\end{pmatrix}$. Alors :
- [ ] $\det(A)=12\pi$
- [ ] $\det(A)=-6\pi$
- [ ] $\det(A)=0$
- [ ] $\det(A)=\sqrt6\,\pi$

> [!success]- Corrigé
> **$\det(A)=-6\pi$**
>
> 1. Ligne 1 : seul le $3$ en position $(1,4)$, signe $-$. $\det A=-3\det\begin{pmatrix}2&\sqrt3&\pi&\sqrt2\\0&0&0&2\\0&0&\pi&\sqrt2\\\sqrt3&1&\pi&\sqrt2\end{pmatrix}$.
> 2. Ligne 2 : seul le $2$ en position $(2,4)$, signe $+$. Il reste $-3\cdot2\cdot\det\begin{pmatrix}2&\sqrt3&\pi\\0&0&\pi\\\sqrt3&1&\pi\end{pmatrix}$.
> 3. Ligne 2 : $\pi$ en position $(2,3)$, signe $-$ : $-\pi(2\cdot1-\sqrt3\sqrt3)=\pi$.
>
> Donc $\det A=-6\pi$.

## Question 4
La droite de régression (moindres carrés) pour les points $(-3,-7)$, $(-2,-3)$, $(0,3)$, $(3,7)$ est :
- [ ] $y=\frac87+\frac{16}7x$
- [ ] $y=-\frac87+\frac{16}7x$
- [ ] $y=\frac{16}7+\frac87x$
- [ ] $y=-\frac{16}7+\frac87x$

> [!success]- Corrigé
> **$y=\frac87+\frac{16}7x$**
>
> $\sum x=-2$, $\sum y=0$, $\sum x^2=22$, $\sum xy=48$. Système : $4a-2b=0$ et $-2a+22b=48$. Donc $b=2a$, puis $42a=48$ : $a=\frac87$, $b=\frac{16}7$.

## Question 5
$\mathcal B=\{2-x,\ x+x^2,\ -1+x^3,\ -1-x+2x^2\}$ est une base ordonnée de $\mathbb R[x]_{\le3}$. La quatrième coordonnée de $p(x)=x+2x^2+3x^3$ dans la base $\mathcal B$ est :
- [ ] $3$
- [ ] $-\frac17$
- [ ] $-7$
- [ ] $\frac17$

> [!success]- Corrigé
> **$-\frac17$**
>
> On identifie degré par degré. $x^3$ : $c_3=3$. $x^2$ : $c_2=2-2c_4$. $x$ : $-c_1+c_2-c_4=1$, donc $c_1=1-3c_4$. Constante : $2c_1-c_3-c_4=0$, donc $2-6c_4-3-c_4=0$ et $c_4=-\frac17$.

## Question 6
Les valeurs propres de $A=\begin{pmatrix}1&1&-1\\3&-1&3\\-1&1&1\end{pmatrix}$ sont :
- [ ] $-3$ et $2$
- [ ] $-2$ et $3$
- [ ] $-1$ et $2$
- [ ] $-1$ et $1$

> [!success]- Corrigé
> **$-3$ et $2$**
>
> $A-2I=\begin{pmatrix}-1&1&-1\\3&-3&3\\-1&1&-1\end{pmatrix}$ est de rang 1, donc $2$ est valeur propre avec $m_g=2$. La trace vaut $1=2+2+\lambda_3$, donc $\lambda_3=-3$.

## Question 7
$w_1=(2,1,3,-1,1)^t$, $w_2=(-2,3,1,1,-1)^t$, $w_3=(0,4,0,4,0)^t$, $y=(1,1,1,1,1)^t$. Si $b=(b_1,\dots,b_5)^t$ est la projection orthogonale de $y$ sur $W=\operatorname{Span}\{w_1,w_2,w_3\}$, alors :
- [ ] $b_3=\frac54$
- [ ] $b_3=20$
- [ ] $b_3=\frac78$
- [ ] $b_3=14$

> [!success]- Corrigé
> **$b_3=\frac78$**
>
> $w_1\perp w_2$ et $w_1\perp w_3$, mais $\langle w_2,w_3\rangle=16$ : il faut d'abord orthogonaliser. $v_3=w_3-\frac{16}{16}w_2=(2,1,-1,3,1)^t$.
>
> Les trois normes au carré valent $16$, et $\langle y,w_1\rangle=6$, $\langle y,w_2\rangle=2$, $\langle y,v_3\rangle=6$. Donc $b_3=\frac{6\cdot3+2\cdot1+6\cdot(-1)}{16}=\frac{14}{16}=\frac78$.

## Question 8
$A=\begin{pmatrix}1&1\\1&-1\\1&0\end{pmatrix}$, $b=\begin{pmatrix}1\\1\\-2\end{pmatrix}$. Si $x^*$ est une solution de $Ax=b$ au sens des moindres carrés, alors l'erreur de l'approximation de $b$ par $Ax^*$ est :
- [ ] $\lVert b-Ax^*\rVert=\sqrt2$
- [ ] $\lVert b-Ax^*\rVert=6$
- [ ] $\lVert b-Ax^*\rVert=0$
- [ ] $\lVert b-Ax^*\rVert=\sqrt6$

> [!success]- Corrigé
> **$\lVert b-Ax^*\rVert=\sqrt6$**
>
> $A^tb=(0,0)^t$ : $b$ est orthogonal à $\operatorname{Col}A$. Sa projection est $0$, donc $x^*=0$ et l'erreur vaut $\lVert b\rVert=\sqrt{1+1+4}=\sqrt6$.

## Question 9
Le système $\begin{cases}x_1+2x_2+5x_3-4x_4=0\\x_2+2x_3+x_4=7\\x_2+3x_3-5x_4=-4\\2x_1+3x_2+4x_3-3x_4=1\end{cases}$ a une solution unique qui vérifie :
- [ ] $x_1=3$
- [ ] $x_1=2$
- [ ] $x_1=-2$
- [ ] $x_1=-3$

> [!success]- Corrigé
> **$x_1=-3$**
>
> $L_3-L_2$ : $x_3-6x_4=-11$. $L_4-2L_1+L_2$ : $-4x_3+6x_4=8$. En additionnant : $x_3=1$, puis $x_4=2$, $x_2=3$ et $x_1=-3$.

## Question 10
$A=\begin{pmatrix}1&2&4&0\\0&1&5&-1\\1&-1&2&2\\3&1&0&1\end{pmatrix}$. Si $B=A^{-1}$, alors :
- [ ] $b_{33}=\frac4{39}$
- [ ] $b_{41}=\frac13$
- [ ] $b_{43}=\frac23$
- [ ] $b_{33}=-\frac1{13}$

> [!success]- Corrigé
> **$b_{33}=\frac4{39}$**
>
> $b_{ij}=\frac{C_{ji}}{\det A}$. Ici $\det A=-39$ et $C_{33}=\det\begin{pmatrix}1&2&0\\0&1&-1\\3&1&1\end{pmatrix}=2-6=-4$. Donc $b_{33}=\frac{-4}{-39}=\frac4{39}$.

## Question 11
$W$ est l'espace des matrices symétriques $2\times2$ et $T:\mathbb R[x]_{\le2}\to W$, $T(a+bx+cx^2)=\begin{pmatrix}a&b-c\\b-c&a+b+c\end{pmatrix}$. Bases ordonnées : $\mathcal B=\{1,\ 1-x,\ x+x^2\}$ et $\mathcal C=\left\{\begin{pmatrix}1&0\\0&0\end{pmatrix},\begin{pmatrix}0&1\\1&0\end{pmatrix},\begin{pmatrix}0&0\\0&1\end{pmatrix}\right\}$. La matrice $A=[T]_{\mathcal B,\mathcal C}$ est :
- [ ] $\begin{pmatrix}1&1&0\\0&-1&0\\1&0&2\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&0\\0&1&-1\\1&1&1\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&1\\0&0&-1\\1&2&0\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&1\\1&-1&0\\0&0&2\end{pmatrix}$

> [!success]- Corrigé
> **$\begin{pmatrix}1&1&0\\0&-1&0\\1&0&2\end{pmatrix}$**
>
> $T(1)=\begin{pmatrix}1&0\\0&1\end{pmatrix}\to(1,0,1)^t$ ; $T(1-x)=\begin{pmatrix}1&-1\\-1&0\end{pmatrix}\to(1,-1,0)^t$ ; $T(x+x^2)=\begin{pmatrix}0&0\\0&2\end{pmatrix}\to(0,0,2)^t$. Ce sont les colonnes.

## Question 12
La matrice $A=\begin{pmatrix}1&2&3\\0&1&2\\0&0&1\end{pmatrix}$ :
- [ ] est inversible mais pas diagonalisable
- [ ] est inversible et diagonalisable
- [ ] n'est ni inversible ni diagonalisable
- [ ] est diagonalisable mais pas inversible

> [!success]- Corrigé
> **est inversible mais pas diagonalisable**
>
> $\det A=1\ne0$ : inversible. Seule valeur propre : $1$, avec $m_a=3$. Mais $A-I$ est de rang 2, donc $m_g=1<3$ : pas diagonalisable. (Si elle l'était, on aurait $A=PIP^{-1}=I$.)

## Question 13
$A=\begin{pmatrix}2&0&3&0\\1&2&1&0\\0&0&3&0\\0&0&0&4\end{pmatrix}$. Alors :
- [ ] toutes les valeurs propres de $A$ ont la même multiplicité géométrique
- [ ] $\lambda=4$ est une valeur propre de multiplicité algébrique 2
- [ ] toutes les valeurs propres de $A$ ont la même multiplicité algébrique
- [ ] $\lambda=2$ est une valeur propre de multiplicité géométrique 2

> [!success]- Corrigé
> **toutes les valeurs propres de $A$ ont la même multiplicité géométrique**
>
> $\det(A-\lambda I)=(2-\lambda)^2(3-\lambda)(4-\lambda)$. $m_g(3)=m_g(4)=1$ d'office. $A-2I$ est de rang 3, donc $m_g(2)=1$. Toutes valent 1.

## Question 14
$T:\mathbb R^2\to\mathbb R^4$, $T\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}x-y\\x-y\\-5x+6y\\x+y\end{pmatrix}$. Alors :
- [ ] $T$ est injective mais pas surjective
- [ ] $T$ est injective et surjective
- [ ] $T$ n'est ni injective ni surjective
- [ ] $T$ est surjective mais pas injective

> [!success]- Corrigé
> **$T$ est injective mais pas surjective**
>
> Noyau : $x=y$ et $x+y=0$, donc $x=y=0$ : injective. $\dim\operatorname{Im}T=2<4$ : pas surjective.

## Question 15
L'algorithme de Gram-Schmidt appliqué aux colonnes de $A=\begin{pmatrix}1&1&2\\0&-1&0\\0&1&2\\1&1&-2\end{pmatrix}$ donne la base orthogonale de $\operatorname{Col}(A)$ :
- [ ] $(1,0,0,1)^t,\ (0,-1,1,0)^t,\ (2,1,1,-2)^t$
- [ ] $(1,0,0,1)^t,\ (0,-1,1,0)^t,\ (-1,1,1,1)^t$
- [ ] $(1,0,0,1)^t,\ (0,-1,1,0)^t,\ (2,3,3,-2)^t$
- [ ] $(1,0,0,1)^t,\ (0,-1,1,0)^t,\ (-1,2,2,1)^t$

> [!success]- Corrigé
> **$(1,0,0,1)^t,\ (0,-1,1,0)^t,\ (2,1,1,-2)^t$**
>
> $v_2=a_2-\frac22v_1=(0,-1,1,0)^t$. $\langle a_3,v_1\rangle=0$ et $\langle a_3,v_2\rangle=2$, donc $v_3=a_3-\frac22v_2=(2,1,1,-2)^t$.
