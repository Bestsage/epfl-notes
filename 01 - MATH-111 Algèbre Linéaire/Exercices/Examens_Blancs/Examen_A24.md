---
title: "Examen d'algèbre — automne 2024"
course: "MATH-111"
type: "examen-blanc"
tags: [epfl/ba1, epfl/math-111, type/examen]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Index_Examens_Documents|Tous les examens]] · PDF : [[A24_common_part_questions.pdf|énoncé]], [[A24_common_part_answers.pdf|réponses officielles]]

Partie commune, 144 minutes, sans document. QCM : +3 / 0 / −1. Vrai/Faux : +1 / 0 / −1. Énoncé traduit de l'anglais, numéros d'origine.

**Au planning :** QCM le 11 janvier, Vrai/Faux et questions ouvertes le 12.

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

## Question 15
L'ensemble $\{p\in\mathbb R[x]_{\le n}\mid p(1)\,p(2)=0\}$ est un sous-espace de $\mathbb R[x]_{\le n}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Contient le polynôme nul | $0\cdot0=0$ |
> | ✅ | Stable par multiplication par un scalaire | $(cp)(1)\,(cp)(2)=c^2\,p(1)p(2)=0$ |
> | 🔑 ❌ | Stable par somme | Non : $p$ peut s'annuler en $1$ et $q$ en $2$ |
> | ❌ | La condition est linéaire | Non, c'est un **produit** : « $p(1)=0$ **ou** $p(2)=0$ » |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $p(x)=x-1$ et $q(x)=x-2$. Les deux sont dans l'ensemble. Mais $(p+q)(x)=2x-3$, donc $(p+q)(1)\,(p+q)(2)=(-1)(1)=-1\ne0$.
>
> C'est la réunion de deux sous-espaces, et une réunion n'est presque jamais un sous-espace.
>
> **À retenir :** « ou » (produit nul) casse la somme. « et » ($p(1)=p(2)=0$) donnerait bien un sous-espace.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 16
$W$ est un sous-espace de $\mathbb R^n$. Si $v_1,v_2\in\mathbb R^n$ ont la même projection orthogonale sur $W$, alors $v_1-v_2$ est orthogonal à $W$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\operatorname{proj}_W$ est linéaire | $\operatorname{proj}_W(v_1-v_2)=\operatorname{proj}_W(v_1)-\operatorname{proj}_W(v_2)=0$ |
> | 🔑 ✅ | $\operatorname{Ker}(\operatorname{proj}_W)=W^\perp$ | Donc $v_1-v_2\in W^\perp$ |
> | ❌ | $v_1=v_2$ | Pas garanti : la projection n'est pas injective en général |
>
> **Preuve**
>
> On écrit $v_1=p+z_1$ et $v_2=p+z_2$, avec la même projection $p$ et $z_1,z_2\in W^\perp$. Alors $v_1-v_2=z_1-z_2\in W^\perp$, car $W^\perp$ est un sous-espace.
>
> **À retenir :** même ombre sur $W$ $\iff$ la différence est perpendiculaire à $W$.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 17
$A$ et $B$ sont deux matrices $3\times3$. Si $\det(A)=2$, alors $\det(BA^{-1}B)=\frac12\det(B)^2$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\det A=2\ne0$ | Donc $A^{-1}$ existe |
> | 🔑 ✅ | $\det(XYZ)=\det X\det Y\det Z$ | S'applique, les matrices sont carrées |
> | 🔑 ✅ | $\det(A^{-1})=\frac1{\det A}$ | $=\frac12$ |
> | ❌ | $BA^{-1}B=A^{-1}B^2$ | Faux en général. Mais les **déterminants** sont des nombres, donc eux commutent |
>
> **Preuve**
>
> $$\det(BA^{-1}B)=\det B\cdot\frac12\cdot\det B=\tfrac12\det(B)^2.$$
> La taille 3 ne joue aucun rôle. Elle compterait pour $\det(cA)=c^3\det A$.
>
> **À retenir :** les matrices ne commutent pas, leurs déterminants oui.
>
> Théorie : [[Ch05_Determinants|Ch. 5]]

## Question 18
$V$ et $W$ sont deux espaces vectoriels et $T,S:V\to W$ sont linéaires. Si $\operatorname{Ker}(T)=\operatorname{Ker}(S)$, alors $\operatorname{Im}(T)=\operatorname{Im}(S)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Même dimension d'image (dimension finie) | $\dim V-\dim\operatorname{Ker}$ est le même des deux côtés |
> | 🔑 ❌ | Même dimension $\Rightarrow$ même sous-espace | Faux : deux droites différentes ont la même dimension |
> | ❌ | $\operatorname{Ker}$ et $\operatorname{Im}$ vivent au même endroit | Non : $\operatorname{Ker}\subseteq V$ et $\operatorname{Im}\subseteq W$ |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $T,S:\mathbb R\to\mathbb R^2$ avec $T(x)=(x,0)$ et $S(x)=(0,x)$. Les deux noyaux valent $\{0\}$, mais $\operatorname{Im}T$ est l'axe horizontal et $\operatorname{Im}S$ l'axe vertical.
>
> **À retenir :** le noyau détermine la **dimension** de l'image, pas l'image elle-même.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 19
Si $A\in\mathbb M_{n\times n}(\mathbb R)$ vérifie $\det(A)=0$, alors $\lambda=0$ est une valeur propre de $A$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | $\lambda$ valeur propre $\iff\det(A-\lambda I)=0$ | Avec $\lambda=0$ : $\det(A-0\cdot I)=\det A=0$ ✓ |
> | ✅ | $\det A=0\iff\operatorname{Nul}A\ne\{0\}$ | Il existe $x\ne0$ avec $Ax=0=0\cdot x$ |
> | ✅ | Déterminant = produit des valeurs propres | Un produit nul a un facteur nul : même conclusion |
>
> **Preuve**
>
> $\det(A-0\cdot I)=\det A=0$, donc $0$ est racine du polynôme caractéristique. L'espace propre associé est $\operatorname{Nul}A$.
>
> Attention : la **valeur** propre peut être $0$, mais un **vecteur** propre n'est jamais nul.
>
> **À retenir :** $0$ valeur propre $\iff A$ non inversible.
>
> Théorie : [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]], [[Ch13_Inversibilite_Recap|Ch. 13]]

## Question 20
Si $A\in\mathbb M_{m\times n}(\mathbb R)$ vérifie $\operatorname{Col}(A)=\mathbb R^m$, alors pour tout $b\in\mathbb R^m$ le système $Ax=b$ a une solution unique.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\operatorname{Col}A=\mathbb R^m$ | **Existence** d'une solution pour tout $b$ |
> | 🔑 ❌ | $\operatorname{Nul}A=\{0\}$ | **Unicité** : pas garantie, il peut y avoir des variables libres |
> | ❌ | $n=m$ | Pas donné. Avec $n=m$, l'énoncé serait vrai |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}1&0\end{pmatrix}$, $m=1$, $n=2$. $\operatorname{Col}A=\mathbb R$, mais $Ax=b$ a toutes les solutions $(b,t)^t$ avec $t\in\mathbb R$.
>
> **À retenir :** surjective = au moins une solution. Injective = au plus une. À comparer avec A22, question 23, où les colonnes formaient une base.
>
> Théorie : [[Ch02_Vecteurs_Ax_b|Ch. 2]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 21
$V$ est un espace vectoriel et $T:V\to\mathbb R$ est linéaire. Si $T(v_1)=2$, $T(v_2)=3$ et $T(v_3)=1$, alors $v_1-v_2+v_3\in\operatorname{Ker}(T)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | $T$ est linéaire | $T(v_1-v_2+v_3)=T(v_1)-T(v_2)+T(v_3)$ |
> | ✅ | $v\in\operatorname{Ker}T\iff T(v)=0$ | $2-3+1=0$ ✓ |
> | ❌ | $v_1-v_2+v_3=0$ | Pas garanti, et ce n'est pas demandé |
>
> **Preuve**
>
> $T(v_1-v_2+v_3)=2-3+1=0$, donc le vecteur est dans le noyau.
>
> **À retenir :** pour tester l'appartenance au noyau, on calcule $T(v)$, rien d'autre.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 22
$u_1,\dots,u_k\in\mathbb R^n$ sont orthonormés, avec $0<k<n$. Si $W=\operatorname{Span}\{u_1,\dots,u_k\}$ et si $v\ne0$ est un vecteur de $W^\perp$, alors $\operatorname{Span}\{v,u_1,\dots,u_k\}$ est un sous-espace de $\mathbb R^n$ de dimension $k+1$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Un Span est toujours un sous-espace | Oui |
> | ✅ | $v\perp u_i$ pour tout $i$ | Car $v\in W^\perp$ : la famille $\{v,u_1,\dots,u_k\}$ est orthogonale |
> | 🔑 ✅ | Orthogonaux **et non nuls** $\Rightarrow$ indépendants | $v\ne0$ est donné, et $\lVert u_i\rVert=1$ |
> | ✅ | $k<n$ | Garantit que $W^\perp\ne\{0\}$, donc qu'un tel $v$ existe |
>
> **Preuve**
>
> Les $k+1$ vecteurs sont orthogonaux deux à deux et non nuls, donc indépendants. Ils forment une base de leur Span, qui est de dimension $k+1$.
>
> Sans $v\ne0$, ce serait faux : avec $v=0$, la dimension resterait $k$.
>
> **À retenir :** repère le « $\ne0$ » dans l'énoncé : c'est souvent lui qui fait marcher l'argument.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 23
$v_1,v_2,v_3$ sont trois vecteurs d'un espace vectoriel $V$. Si $\{v_1,v_2,v_3\}$ est libre, alors $\{v_1-v_2,\ v_1-v_3,\ v_2-v_3\}$ est libre aussi.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $v_1,v_2,v_3$ libres | Donné |
> | 🔑 ❌ | Les trois différences sont libres | Non : $(v_1-v_2)+(v_2-v_3)=v_1-v_3$, **toujours** |
> | ✅ | Test du déterminant des coefficients | $\det\begin{pmatrix}1&1&0\\-1&0&1\\0&-1&-1\end{pmatrix}=0$ |
>
> **Pourquoi ça casse**
>
> Relation non triviale :
> $$1\cdot(v_1-v_2)-1\cdot(v_1-v_3)+1\cdot(v_2-v_3)=0.$$
> La famille est donc liée, quels que soient les $v_i$. L'énoncé est faux dans tous les cas, pas seulement pour un contre-exemple.
>
> **À retenir :** nouvelles combinaisons d'une famille libre : écrire les coefficients en colonnes et regarder le déterminant. Libre $\iff\det\ne0$.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 24
Le nombre de lignes non nulles de la forme échelonnée réduite d'une matrice est égal au rang de la matrice.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | Chaque ligne non nulle contient exactement un pivot | Lignes non nulles = pivots |
> | ✅ | Rang = nombre de pivots | Oui |
> | ✅ | Les opérations sur les lignes ne changent pas le rang | Donc le rang de $R$ est celui de $A$ |
> | ❌ | Les opérations sur les lignes gardent $\operatorname{Col}A$ | Faux : la **dimension** est gardée, pas l'espace |
>
> **Preuve**
>
> Lignes non nulles = pivots = $\dim\operatorname{Col}A=\operatorname{rang}A$.
>
> Pour une base de $\operatorname{Col}A$, on prend les colonnes pivots de $A$, pas celles de $R$.
>
> **À retenir :** rang = pivots = lignes non nulles = colonnes $-$ variables libres.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 25
$A$ est une matrice $m\times n$ et $B$ une matrice $n\times m$. Si $AB$ est inversible, alors $A$ et $B$ sont aussi inversibles.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $AB$ est carrée $m\times m$ | Oui, donc « inversible » a un sens pour $AB$ |
> | 🔑 ❌ | $A$ et $B$ sont carrées | Pas garanti : $m\ne n$ est permis, et une matrice non carrée n'est jamais inversible |
> | ✅ | $AB$ inversible $\Rightarrow$ $A$ surjective et $B$ injective | Vrai, et c'est tout ce qu'on peut dire. Cela impose $m\le n$ |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}1&0\end{pmatrix}$ et $B=\begin{pmatrix}1\\0\end{pmatrix}$. $AB=(1)$ est inversible, mais ni $A$ ni $B$ n'est carrée.
>
> Si $m=n$, l'énoncé devient vrai : $\det A\cdot\det B=\det(AB)\ne0$.
>
> **À retenir :** regarde les **tailles** avant tout. $\det(AB)=\det A\det B$ demande des matrices carrées.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]], [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 26
$A$ et $B$ sont deux matrices $n\times n$. Si $A$ et $B$ sont symétriques, alors $A+B$ est diagonalisable.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Une somme de symétriques est symétrique | $(A+B)^t=A^t+B^t=A+B$ |
> | 🔑 ✅ | Théorème spectral | $A+B$ symétrique réelle, donc diagonalisable |
> | ❌ | Une somme de diagonalisables est diagonalisable | Faux en général : ce n'est **pas** la raison |
> | ❌ | $AB$ symétrique | Faux en général : $(AB)^t=BA$ |
>
> **Preuve**
>
> $A+B$ est symétrique réelle, donc diagonalisable dans une base orthonormée.
>
> Pour voir que « diagonalisable » seul ne suffirait pas : $\begin{pmatrix}1&1\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Les deux premières sont diagonalisables, la somme non.
>
> **À retenir :** la symétrie passe aux sommes, la diagonalisabilité non.
>
> Théorie : [[Ch11_Matrices_Symetriques_SVD|Ch. 11]]

## Question 27
$A$ est une matrice $3\times3$. Si $c_A(\lambda)=-\lambda(1-\lambda)(2-\lambda)$ est le polynôme caractéristique de $A$, alors $\operatorname{rang}(A)=2$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Valeurs propres $0$, $1$, $2$ | Trois distinctes, chacune de multiplicité algébrique 1 |
> | 🔑 ✅ | $1\le m_g\le m_a$ | Pour $\lambda=0$ : $m_g=1$, donc $\dim\operatorname{Nul}A=1$ |
> | ✅ | Théorème du rang | $\operatorname{rang}A=3-1=2$ |
> | ✅ | $A$ diagonalisable | Oui, car 3 valeurs propres distinctes : le rang est le nombre de valeurs propres non nulles |
>
> **Preuve**
>
> $\operatorname{Nul}A$ est l'espace propre de $\lambda=0$. Comme $m_a(0)=1$, on a $\dim\operatorname{Nul}A=1$, donc $\operatorname{rang}A=2$.
>
> **À retenir :** si $0$ était racine **double**, on ne pourrait pas conclure : le rang vaudrait 1 ou 2.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]], [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]]

## Question 28
Si $A,B\in\mathbb M_{n\times n}(\mathbb R)$ vérifient $(A+B)^t=A+B$, alors $A$ et $B$ sont symétriques.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $(A+B)^t=A^t+B^t$ | Toujours |
> | ✅ | $A+B$ symétrique | Donné |
> | 🔑 ❌ | $A^t=A$ et $B^t=B$ séparément | Pas garanti : les défauts de $A$ et $B$ peuvent se compenser |
> | ✅ | Le sens inverse : $A,B$ symétriques $\Rightarrow A+B$ symétrique | Vrai, mais ce n'est pas la question |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ et $B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$. $A+B=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ est symétrique, mais ni $A$ ni $B$ ne l'est.
>
> Encore plus général : $B=A^t$ donne toujours $A+A^t$ symétrique.
>
> **À retenir :** une propriété de la somme ne redescend pas sur chaque terme. Vérifie toujours le **sens** de l'implication.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]], [[Ch11_Matrices_Symetriques_SVD|Ch. 11]]

# Questions ouvertes

## Question 29 (3 points)
$A$ est une matrice $n\times n$ et $u,v,w\in\mathbb R^n$ sont tels que $Au,Av,Aw$ sont linéairement indépendants. Prouver que $u,v,w$ sont aussi linéairement indépendants.

> [!success]- Corrigé rédigé
> 1. **Point de départ.** Soient $a,b,c\in\mathbb R$ avec $au+bv+cw=0$. Il faut montrer $a=b=c=0$.
> 2. **On applique $A$.** $A(au+bv+cw)=A0=0$.
> 3. **Linéarité.** $a\,Au+b\,Av+c\,Aw=0$.
> 4. **Hypothèse.** $Au,Av,Aw$ sont indépendants, donc $a=b=c=0$.
> 5. **Conclusion.** $u,v,w$ sont linéairement indépendants. $\square$
>
> **Pièges :** ne pas utiliser $A^{-1}$, car rien ne dit que $A$ est inversible. Et ne pas partir de $a\,Au+b\,Av+c\,Aw=0$ : ce serait démontrer l'hypothèse.

## Question 30 (3 points)
$A$ est une matrice $n\times n$ telle que $A^3=I_n$.

**(a)** Trouver $\operatorname{Nul}(A)$.
**(b)** Soit $\lambda\in\mathbb R$ une valeur propre de $A$. Calculer $\lambda$.

> [!success]- Corrigé rédigé
> **(a) $\operatorname{Nul}(A)=\{0\}$.** Si $Ax=0$, alors $x=I_nx=A^3x=A^2(Ax)=A^20=0$. Donc le noyau ne contient que $0$. (Autre argument : $A\cdot A^2=I_n$, donc $A$ est inversible.)
>
> **(b) $\lambda=1$.** Soit $v\ne0$ avec $Av=\lambda v$.
> 1. En appliquant $A$ trois fois : $A^3v=\lambda^3v$.
> 2. Or $A^3v=I_nv=v$. Donc $(\lambda^3-1)v=0$.
> 3. Comme $v\ne0$ : $\lambda^3=1$.
> 4. $\lambda$ est **réel**, donc $\lambda=1$. $\square$
>
> **Piège :** cela ne prouve pas que $A=I_n$. Une rotation de $120°$ vérifie $A^3=I_2$ sans aucune valeur propre réelle.

## Question 31 (4 points)
$A=\begin{pmatrix}2025&1&1&1\\1&2025&1&1\\1&1&2025&1\\1&1&1&2025\end{pmatrix}$ et $v=\begin{pmatrix}1\\1\\1\\1\end{pmatrix}$.

**(a)** Montrer que $v$ est un vecteur propre de $A$ et trouver la valeur propre correspondante.
**(b)** Trouver une base de l'espace propre de la valeur propre $\lambda=2024$.
**(c)** Trouver une matrice diagonale $D$ semblable à $A$.

> [!success]- Corrigé rédigé
> **(a)** Chaque ligne de $A$ a pour somme $2025+3=2028$. Donc $Av=2028\,v$ avec $v\ne0$ : $v$ est vecteur propre, de valeur propre **$2028$**.
>
> **(b)** $A-2024I$ est la matrice remplie de $1$. Le système se réduit à une équation : $x_1+x_2+x_3+x_4=0$, avec 3 variables libres. Une base est
> $$\left\{\begin{pmatrix}-1\\1\\0\\0\end{pmatrix},\begin{pmatrix}-1\\0\\1\\0\end{pmatrix},\begin{pmatrix}-1\\0\\0\\1\end{pmatrix}\right\}.$$
>
> **(c)** $\dim E_{2024}=3$ et $\dim E_{2028}\ge1$. La somme des dimensions ne dépasse pas $4$, donc $\dim E_{2028}=1$ et la somme vaut $4$ : $A$ est diagonalisable (elle est aussi symétrique).
> $$D=\begin{pmatrix}2028&0&0&0\\0&2024&0&0\\0&0&2024&0\\0&0&0&2024\end{pmatrix}.$$
>
> **Contrôle :** trace de $A$ $=4\cdot2025=8100=2028+3\cdot2024$ ✓

# QCM

## Question 1
La droite de régression (moindres carrés) pour les points $(0,2)$, $(1,1)$, $(2,1)$, $(5,0)$ est :
- [ ] $y=\frac{11}5+\frac35x$
- [ ] $y=2-\frac38x$
- [ ] $y=\frac92-\frac52x$
- [ ] $y=\frac{12}7-\frac5{14}x$

> [!success]- Corrigé
> **$y=\frac{12}7-\frac5{14}x$**
>
> $\sum x=8$, $\sum y=4$, $\sum x^2=30$, $\sum xy=3$. Système : $4a+8b=4$ et $8a+30b=3$. Donc $14b=-5$ : $b=-\frac5{14}$ et $a=1-2b=\frac{12}7$.

## Question 2
$T:\mathbb M_{2\times2}(\mathbb R)\to\mathbb R[x]_{\le2}$, $T\begin{pmatrix}b_{11}&b_{12}\\b_{21}&b_{22}\end{pmatrix}=b_{12}-(b_{11}+b_{22})x+b_{21}x^2$. Bases ordonnées : $\mathcal B=\left\{\begin{pmatrix}1&0\\0&1\end{pmatrix},\begin{pmatrix}4&3\\2&1\end{pmatrix},\begin{pmatrix}0&1\\5&0\end{pmatrix},\begin{pmatrix}1&2\\3&6\end{pmatrix}\right\}$ et $\mathcal C=\{1,\ 1+x^2,\ x+x^2\}$. La matrice $A=[T]_{\mathcal B,\mathcal C}$, telle que $[T(B)]_{\mathcal C}=A[B]_{\mathcal B}$, vérifie :
- [ ] $a_{12}=-6$
- [ ] $a_{12}=3$
- [ ] $a_{12}=2$
- [ ] $a_{12}=-4$

> [!success]- Corrigé
> **$a_{12}=-4$**
>
> $a_{12}$ : 1ʳᵉ coordonnée de l'image du 2ᵉ vecteur. $T\begin{pmatrix}4&3\\2&1\end{pmatrix}=3-5x+2x^2=\alpha+\beta(1+x^2)+\gamma(x+x^2)$. Donc $\gamma=-5$, $\beta=7$, $\alpha=3-7=-4$.

## Question 3
$\mathcal B=\{b_1,b_2,b_3\}$ et $\mathcal C=\{c_1,c_2,c_3\}$ sont deux bases ordonnées de $\mathbb R^3$, avec $c_1=b_1-b_2$, $c_2=b_1-b_3$, $c_3=b_1+b_2+b_3$. $P$ est la matrice de changement de base de $\mathcal B$ vers $\mathcal C$ : $[v]_{\mathcal C}=P[v]_{\mathcal B}$. Alors :
- [ ] $p_{23}=1$
- [ ] $p_{23}=2$
- [ ] $p_{23}=-\frac23$
- [ ] $p_{23}=0$

> [!success]- Corrigé
> **$p_{23}=-\frac23$**
>
> $p_{23}$ : coefficient sur $c_2$ de $b_3=\alpha c_1+\beta c_2+\gamma c_3$. On lit $\alpha+\beta+\gamma=0$, $-\alpha+\gamma=0$, $-\beta+\gamma=1$. Donc $\alpha=\gamma=\frac13$ et $\beta=-\frac23$.

## Question 4
$A=\begin{pmatrix}\pi&1&3&1\\2\pi&1&4&1\\0&0&1&2\\0&0&1&3\end{pmatrix}$. Si $B=A^{-1}$, alors :
- [ ] $b_{24}=3$
- [ ] $b_{21}=7$
- [ ] $b_{23}=5$
- [ ] $b_{22}=1$

> [!success]- Corrigé
> **$b_{24}=3$**
>
> Par blocs : $\det A=(\pi-2\pi)(3-2)=-\pi$. $b_{24}=\frac{C_{42}}{\det A}$ avec $C_{42}=\det\begin{pmatrix}\pi&3&1\\2\pi&4&1\\0&1&2\end{pmatrix}=-3\pi$. Donc $b_{24}=3$.

## Question 5
Soit $a\in\mathbb R$. Le système $\begin{cases}ax_1+x_3=1\\ax_2+x_4=0\\x_1+ax_3=1\\x_2+ax_4=1\\x_1+x_3=a\end{cases}$ a exactement une solution si et seulement si :
- [ ] $a\in\{-2,1\}$
- [ ] $a=-2$
- [ ] $a\in\{-1,1\}$
- [ ] $a\in\{-1,1,-2\}$

> [!success]- Corrigé
> **$a=-2$**
>
> Les inconnues se séparent. $L_1+L_3$ : $(a+1)(x_1+x_3)=2$, et $x_1+x_3=a$, donc $a^2+a-2=0$ : $a=1$ ou $a=-2$. Si $a=1$, les équations 2 et 4 donnent $x_2+x_4=0$ et $=1$ : impossible. Il reste $a=-2$, où les deux sous-systèmes ont une solution unique.

## Question 6
$A$ est une matrice $2\times2$ telle que $v_1=\begin{pmatrix}2\\3\end{pmatrix}$ et $v_2=\begin{pmatrix}1\\2\end{pmatrix}$ sont des vecteurs propres pour $\lambda_1=1$ et $\lambda_2=2$. Alors $A^{-1}$ est :
- [ ] $\begin{pmatrix}5/2&-1\\3&-1\end{pmatrix}$
- [ ] $\begin{pmatrix}-2&-2\\-18&-11\end{pmatrix}$
- [ ] $\begin{pmatrix}-2&2\\6&5\end{pmatrix}$
- [ ] $\begin{pmatrix}5/2&1\\-3&-1\end{pmatrix}$

> [!success]- Corrigé
> **$\begin{pmatrix}5/2&-1\\3&-1\end{pmatrix}$**
>
> $A^{-1}$ a les mêmes vecteurs propres, avec les valeurs propres $1$ et $\frac12$. Test rapide : il faut $A^{-1}v_1=v_1$. Première proposition : $(5-3,\ 6-3)^t=(2,3)^t$ ✓. Les autres échouent.

## Question 7
$v=\begin{pmatrix}2\\-3\\1\end{pmatrix}$ et $T:\mathbb R^3\to\mathbb R^3$, $T\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}x-y-5z\\-2x+y+7z\\x-2z\end{pmatrix}$. Alors :
- [ ] $v$ n'est ni dans $\operatorname{Ker}(T)$ ni dans $\operatorname{Im}(T)$
- [ ] $v$ est dans $\operatorname{Ker}(T)$ mais pas dans $\operatorname{Im}(T)$
- [ ] $v$ est dans $\operatorname{Im}(T)$ et dans $\operatorname{Ker}(T)$
- [ ] $v$ est dans $\operatorname{Im}(T)$ mais pas dans $\operatorname{Ker}(T)$

> [!success]- Corrigé
> **$v$ est dans $\operatorname{Im}(T)$ et dans $\operatorname{Ker}(T)$**
>
> $T(v)=(2+3-5,\ -4-3+7,\ 2-2)^t=0$ : dans le noyau. Et $v=a_1-a_2=(1,-2,1)^t-(-1,1,0)^t$, combinaison des colonnes : dans l'image.

## Question 8
$w_1=(0,1,0,1,0)^t$, $w_2=(1,-1,0,-1,1)^t$, $w_3=(-2,0,4,2,-4)^t$ dans $\mathbb R^5$ et $W=\operatorname{Span}\{w_1,w_2,w_3\}$. Gram-Schmidt appliqué à $\{w_1,w_2,w_3\}$ donne une base orthogonale $\{v_1,v_2,v_3\}$ de $W$ telle que :
- [ ] $v_3=(-2,0,4,2,-4)^t$
- [ ] $v_3=(-1,0,2,0,-1)^t$
- [ ] $v_3=(1,-1,4,1,-1)^t$
- [ ] $v_3=(1,2,0,-2,-1)^t$

> [!success]- Corrigé
> **$v_3=(1,-1,4,1,-1)^t$**
>
> $v_2=w_2-\frac{-2}2v_1=(1,0,0,0,1)^t$. $\langle w_3,v_1\rangle=2$ et $\langle w_3,v_2\rangle=-6$, donc $v_3=w_3-v_1+3v_2=(1,-1,4,1,-1)^t$.

## Question 9
Les valeurs propres de $A=\begin{pmatrix}2&-1&0&0\\3&-2&0&0\\-2&1&2&0\\1&-1&1&-1\end{pmatrix}$ sont :
- [ ] $-2$, $-1$ et $2$
- [ ] $-1$ et $2$
- [ ] $-1$, $1$ et $2$
- [ ] $-2$, $-1$ et $1$

> [!success]- Corrigé
> **$-1$, $1$ et $2$**
>
> Triangulaire par blocs. $\begin{pmatrix}2&-1\\3&-2\end{pmatrix}$ : $\lambda^2-1=0$, donc $\pm1$. $\begin{pmatrix}2&0\\1&-1\end{pmatrix}$ : $2$ et $-1$.

## Question 10
$W$ est l'espace des matrices symétriques $2\times2$. La deuxième coordonnée de $\begin{pmatrix}-3&2\\2&1\end{pmatrix}$ dans la base ordonnée $\left\{\begin{pmatrix}-1&1\\1&1\end{pmatrix},\begin{pmatrix}0&2\\2&0\end{pmatrix},\begin{pmatrix}2&1\\1&2\end{pmatrix}\right\}$ de $W$ est :
- [ ] $-\frac34$
- [ ] $\frac14$
- [ ] $-2$
- [ ] $1$

> [!success]- Corrigé
> **$\frac14$**
>
> $-\alpha+2\gamma=-3$ et $\alpha+2\gamma=1$ : $\gamma=-\frac12$, $\alpha=2$. Puis $\alpha+2\beta+\gamma=2$ : $\beta=\frac14$.

## Question 11
Le système $\begin{cases}x_1+2x_2-x_3+x_4=3\\x_2-2x_3+2x_4=2\\4x_1+3x_2+4x_3-3x_4=1\\5x_1+3x_2+3x_3-x_4=0\end{cases}$ a une solution unique qui vérifie :
- [ ] $x_4=1$
- [ ] $x_4=\frac12$
- [ ] $x_4=-2$
- [ ] $x_4=-\frac52$

> [!success]- Corrigé
> **$x_4=-2$**
>
> $L_3-4L_1+5L_2$ : $-2x_3+3x_4=-1$. $L_4-5L_1+7L_2$ : $-6x_3+8x_4=-1$. Trois fois la première moins la seconde : $x_4=-2$.

## Question 12
Soit $\alpha\in\mathbb R$ et $B=\begin{pmatrix}1&1&\alpha&0\\1&1&0&\alpha\\\alpha&0&1&1\\0&\alpha&1&1\end{pmatrix}$. Alors :
- [ ] $\det(B)=\alpha^2(\alpha-1)^2$
- [ ] $\det(B)=\alpha(\alpha+2)(\alpha-1)^2$
- [ ] $\det(B)=\alpha^2(\alpha^2-4)$
- [ ] $\det(B)=\alpha(\alpha+1)(\alpha^2-4)$

> [!success]- Corrigé
> **$\det(B)=\alpha^2(\alpha^2-4)$**
>
> $B=\begin{pmatrix}J&\alpha I\\\alpha I&J\end{pmatrix}$ avec $J=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. Ajouter le bloc de lignes du bas à celui du haut, puis soustraire le bloc de colonnes de gauche à celui de droite, donne
> $$\det B=\det(J+\alpha I)\det(J-\alpha I)=\alpha(\alpha+2)\cdot\alpha(\alpha-2).$$

## Question 13
$A=\begin{pmatrix}1&2\\1&-3\\-2&1\end{pmatrix}$, $b=\begin{pmatrix}3\\-2\\8\end{pmatrix}$. La solution au sens des moindres carrés $x^*=(x_1^*,x_2^*)^t$ de $Ax=b$ vérifie :
- [ ] $x_1^*=-2$
- [ ] $x_1^*=2$
- [ ] $x_1^*=-1$
- [ ] $x_1^*=1$

> [!success]- Corrigé
> **$x_1^*=-2$**
>
> $\begin{pmatrix}6&-3\\-3&14\end{pmatrix}x=\begin{pmatrix}-15\\20\end{pmatrix}$. La 1ʳᵉ ligne donne $x_2=2x_1+5$, puis $25x_1=-50$ : $x_1^*=-2$ (et $x_2^*=1$).

## Question 14
$W=\{x\in\mathbb R^4\mid x_1-x_2+x_3-x_4=0\}$, de base $\mathcal B=\left\{\begin{pmatrix}1\\1\\0\\0\end{pmatrix},\begin{pmatrix}0\\0\\1\\1\end{pmatrix},\begin{pmatrix}0\\1\\1\\0\end{pmatrix}\right\}$. La projection orthogonale de $v=(1,2,3,4)^t$ sur $W$ est :
- [ ] $(\frac32,4,6,\frac72)^t$
- [ ] $(\frac12,2,3,-\frac12)^t$
- [ ] $(\frac12,-\frac12,\frac12,-\frac12)^t$
- [ ] $(\frac32,\frac32,\frac72,\frac72)^t$

> [!success]- Corrigé
> **$(\frac32,\frac32,\frac72,\frac72)^t$**
>
> Plus rapide par le normal $n=(1,-1,1,-1)^t$ : $\operatorname{proj}_W(v)=v-\frac{\langle v,n\rangle}{\langle n,n\rangle}n=v+\frac12n$. **Raccourci :** seule la 4ᵉ proposition est à la fois dans $W$ et telle que $v-p$ soit colinéaire à $n$.
