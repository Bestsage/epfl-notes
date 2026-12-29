---
title: "Examen d'algèbre — automne 2022"
course: "MATH-111"
type: "examen-blanc"
tags: [epfl/ba1, epfl/math-111, type/examen]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Index_Examens_Documents|Tous les examens]] · PDF : [[A22_common_part_questions.pdf|énoncé]], [[A22_common_part_answers.pdf|réponses officielles]]

Partie commune, 144 minutes, sans document. QCM : +3 / 0 / −1. Vrai/Faux : +1 / 0 / −1. Énoncé traduit de l'anglais, numéros d'origine.

**Au planning :** Vrai/Faux le 28 décembre, QCM le 7 janvier.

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
$V$ est un sous-espace de $\mathbb R^4$ et $w_1,w_2\in\mathbb R^4$. Si $w_1$ et $w_2$ sont linéairement indépendants, alors $\operatorname{proj}_V(w_1)$ et $\operatorname{proj}_V(w_2)$ le sont aussi.
- [ ] Vrai
- [x] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\operatorname{proj}_V$ est linéaire | Oui, toujours |
> | ✅ | $w_1,w_2$ indépendants | Donné par l'énoncé |
> | 🔑 ❌ | $\operatorname{proj}_V$ est injective | Non dès que $V\ne\mathbb R^4$ : $\operatorname{Ker}(\operatorname{proj}_V)=V^\perp\ne\{0\}$ |
> | ❌ | $V$ assez grand | Rien n'est dit : si $\dim V\le1$, deux vecteurs de $V$ sont forcément liés |
>
> **Pourquoi ça casse**
>
> Une application linéaire garde l'indépendance de **toutes** les familles seulement si elle est **injective**. La projection écrase tout $V^\perp$ sur $0$.
>
> Contre-exemple : $V=\operatorname{Span}\{e_1\}$, $w_1=e_1$, $w_2=e_2$. Ils sont indépendants, mais $\operatorname{proj}_V(w_1)=e_1$ et $\operatorname{proj}_V(w_2)=0$. Une famille qui contient $0$ est liée.
>
> **À retenir :** projeter fait perdre de l'information. L'énoncé serait vrai pour $V=\mathbb R^4$, car alors $\operatorname{proj}_V$ est l'identité.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 16
$\{v_1,\dots,v_k\}$ est une famille orthogonale de $\mathbb R^n$. Si $v_0\in\mathbb R^n$ est tel que $\{v_0,v_1,\dots,v_k\}$ est orthogonale, alors $v_0\in\operatorname{Span}\{v_1,\dots,v_k\}^\perp$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Famille orthogonale : produits scalaires nuls deux à deux | Donc $\langle v_0,v_i\rangle=0$ pour $i=1,\dots,k$ |
> | ✅ | Le produit scalaire est linéaire | On peut sortir les sommes et les coefficients |
> | 🔑 ✅ | Être orthogonal aux générateurs suffit pour être orthogonal à tout le Span | C'est exactement le passage demandé |
> | ❌ | Les $v_i$ sont non nuls ou unitaires | Pas garanti, mais **inutile** ici |
>
> **Preuve**
>
> Soit $w\in\operatorname{Span}\{v_1,\dots,v_k\}$ : $w=c_1v_1+\dots+c_kv_k$. Alors
> $$\langle v_0,w\rangle=c_1\langle v_0,v_1\rangle+\dots+c_k\langle v_0,v_k\rangle=0.$$
> C'est vrai pour tout $w$ du Span, donc $v_0\in\operatorname{Span}\{v_1,\dots,v_k\}^\perp$.
>
> **À retenir :** pour montrer $v\in W^\perp$, on teste seulement une famille génératrice de $W$.
>
> Théorie : [[Ch10_Orthogonalite_Moindres_Carres|Ch. 10]]

## Question 17
Si $A\in\mathbb M_{m\times n}(\mathbb R)$, alors $\dim(\operatorname{Col}A)+\dim(\operatorname{Col}A^t)+\dim(\operatorname{Nul}A)+\dim(\operatorname{Nul}A^t)=m+n$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Théorème du rang pour $A$ | $\dim\operatorname{Col}A+\dim\operatorname{Nul}A=n$ ($n$ colonnes) |
> | 🔑 ✅ | Théorème du rang pour $A^t$ | $\dim\operatorname{Col}A^t+\dim\operatorname{Nul}A^t=m$ ($A^t$ a $m$ colonnes) |
> | ✅ | $\operatorname{rang}A=\operatorname{rang}A^t$ | Vrai, mais pas nécessaire ici |
> | ❌ | $A$ carrée ou inversible | Pas garanti, et inutile |
>
> **Preuve**
>
> On regroupe les termes deux par deux :
> $$\underbrace{\dim\operatorname{Col}A+\dim\operatorname{Nul}A}_{n}+\underbrace{\dim\operatorname{Col}A^t+\dim\operatorname{Nul}A^t}_{m}=m+n.$$
>
> **À retenir :** le théorème du rang donne toujours le nombre de **colonnes** de la matrice à qui on l'applique.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 18
$A$ et $P$ sont deux matrices $n\times n$. Si $P^tAP$ est symétrique, alors $A$ est symétrique.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $(XYZ)^t=Z^tY^tX^t$ | $(P^tAP)^t=P^tA^tP$ |
> | ✅ | $P^tAP$ symétrique | Donc $P^tA^tP=P^tAP$, soit $P^t(A^t-A)P=0$ |
> | 🔑 ❌ | $P$ est inversible | Pas donné : on ne peut pas simplifier par $P$ et $P^t$ |
> | ✅ | Le sens inverse : $A$ symétrique $\Rightarrow P^tAP$ symétrique | Vrai, mais ce n'est pas la question |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $P=0$ et $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. Alors $P^tAP=0$ est symétrique, mais $A$ ne l'est pas.
>
> Si $P$ était inversible, on multiplierait par $(P^t)^{-1}$ à gauche et $P^{-1}$ à droite, et on aurait $A^t=A$ : l'énoncé deviendrait vrai.
>
> **À retenir :** « simplifier » par une matrice demande qu'elle soit **inversible**. Le réflexe pour le contre-exemple : essayer la matrice nulle.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]], [[Ch11_Matrices_Symetriques_SVD|Ch. 11]]

## Question 19
Soit $W=\{A\in\mathbb M_{2\times2}(\mathbb R)\mid A=A^t\}$. Alors $W$ est un sous-espace de dimension 3 de $\mathbb M_{2\times2}(\mathbb R)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $0\in W$ | $0^t=0$ |
> | ✅ | Stable par somme | $(A+B)^t=A^t+B^t=A+B$ |
> | ✅ | Stable par multiplication par un scalaire | $(cA)^t=cA^t=cA$ |
> | 🔑 ✅ | Nombre de paramètres libres | 3 : $a$, $b$, $d$. La condition $a_{12}=a_{21}$ en enlève un sur 4 |
>
> **Preuve**
>
> Une matrice de $W$ s'écrit
> $$\begin{pmatrix}a&b\\b&d\end{pmatrix}=a\begin{pmatrix}1&0\\0&0\end{pmatrix}+b\begin{pmatrix}0&1\\1&0\end{pmatrix}+d\begin{pmatrix}0&0\\0&1\end{pmatrix}.$$
> Ces trois matrices engendrent $W$. Elles sont indépendantes, car la somme est nulle seulement si $a=b=d=0$. C'est une base, donc $\dim W=3$.
>
> **À retenir :** dimension = nombre de paramètres libres. Pour les symétriques $n\times n$ : $\frac{n(n+1)}2$.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 20
Soit $A\in\mathbb M_{n\times n}(\mathbb R)$ et $R$ sa forme échelonnée réduite. Alors $\det(A)=\det(R)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Ajouter un multiple d'une ligne à une autre | Ne change pas le déterminant |
> | 🔑 ❌ | Échanger deux lignes | Multiplie le déterminant par $-1$ |
> | 🔑 ❌ | Multiplier une ligne par $c\ne0$ | Multiplie le déterminant par $c$ |
> | ✅ | $\det A=0\iff\det R=0$ | Vrai : c'est tout ce qui est conservé |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=2I_n$. Sa forme échelonnée réduite est $R=I_n$, donc $\det R=1$ alors que $\det A=2^n$.
>
> Plus généralement, si $A$ est inversible, $R=I_n$ et $\det R=1$, peu importe la valeur de $\det A$.
>
> **À retenir :** $R$ dit si le déterminant est nul, jamais sa valeur.
>
> Théorie : [[Ch05_Determinants|Ch. 5]]

## Question 21
$A,B\in\mathbb M_{n\times n}(\mathbb R)$. Si $A$ et $B$ ont le même polynôme caractéristique, alors elles ont les mêmes valeurs propres et, pour chaque valeur propre $\lambda$, $\dim\operatorname{Nul}(A-\lambda I_n)=\dim\operatorname{Nul}(B-\lambda I_n)$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Mêmes valeurs propres | Oui : ce sont les racines du même polynôme |
> | ✅ | Mêmes multiplicités **algébriques** | Oui, elles se lisent dans le polynôme |
> | 🔑 ❌ | Mêmes multiplicités **géométriques** | Non : le polynôme donne seulement $1\le m_g\le m_a$ |
> | ❌ | $A$ et $B$ semblables | Pas garanti. Si elles l'étaient, tout serait égal |
>
> **Pourquoi ça casse**
>
> La première moitié de l'énoncé est vraie, la seconde est fausse, donc l'ensemble est faux.
>
> Contre-exemple : $A=\begin{pmatrix}1&0\\0&1\end{pmatrix}$ et $B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Les deux ont $(\lambda-1)^2$ comme polynôme caractéristique, mais
> - $A-I=0$, donc $\dim\operatorname{Nul}(A-I)=2$ ;
> - $B-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ est de rang 1, donc $\dim\operatorname{Nul}(B-I)=1$.
>
> **À retenir :** le polynôme caractéristique ne voit que la multiplicité algébrique. $I$ contre $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ est LE contre-exemple à connaître.
>
> Théorie : [[Ch09_Valeurs_Propres_Diagonalisation|Ch. 9]]

## Question 22
$V$ et $W$ sont de dimension finie, $T:V\to W$ est linéaire et $d$ est la dimension de l'image de $T$. Alors $d\le\dim W$ et $d\le\dim V$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | $\operatorname{Im}T$ est un sous-espace de $W$ | Donc $d\le\dim W$ |
> | 🔑 ✅ | Théorème du rang : $\dim V=\dim\operatorname{Ker}T+d$ | Donc $d=\dim V-\dim\operatorname{Ker}T\le\dim V$ |
> | ❌ | $T$ injective ou surjective | Pas garanti, et inutile |
>
> **Preuve**
>
> Les deux inégalités viennent des deux premières lignes, avec $\dim\operatorname{Ker}T\ge0$.
>
> Cas d'égalité : $d=\dim W$ veut dire $T$ surjective, et $d=\dim V$ veut dire $T$ injective.
>
> **À retenir :** $\operatorname{rang}T\le\min(\dim V,\dim W)$ : une application linéaire ne crée jamais de dimension.
>
> Théorie : [[Ch07_Noyau_Image_Rang|Ch. 7]]

## Question 23
Si $A\in\mathbb M_{m\times n}(\mathbb R)$ est une matrice dont les colonnes forment une base de $\mathbb R^m$, alors pour tout $b\in\mathbb R^m$ le système $Ax=b$ a une solution unique.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | 🔑 ✅ | Colonnes génératrices de $\mathbb R^m$ | **Existence** : tout $b$ est une combinaison des colonnes |
> | 🔑 ✅ | Colonnes indépendantes | **Unicité** : $\operatorname{Nul}A=\{0\}$ |
> | ✅ | Une base de $\mathbb R^m$ a $m$ vecteurs | Donc $n=m$ : $A$ est carrée et inversible |
>
> **Preuve**
>
> $Ax=x_1a_1+\dots+x_na_n$. Résoudre $Ax=b$, c'est chercher les coordonnées de $b$ dans la base des colonnes. Elles existent et sont uniques, par définition d'une base. On a même $x=A^{-1}b$.
>
> **À retenir :** générateur = existence, libre = unicité, base = les deux.
>
> Théorie : [[Ch02_Vecteurs_Ax_b|Ch. 2]], [[Ch13_Inversibilite_Recap|Ch. 13]]

## Question 24
$V$ est de dimension $n$ et $\mathcal F=\{v_1,\dots,v_n\}$ est une famille de vecteurs de $V$. Si tout sous-ensemble de $\mathcal F$ à $n-1$ éléments est libre, alors $\mathcal F$ est une base de $V$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $n$ vecteurs dans un espace de dimension $n$ | Il suffirait donc que la famille soit libre |
> | ✅ | Toute sous-famille à $n-1$ éléments est libre | Donné |
> | 🔑 ❌ | $\mathcal F$ entière est libre | Pas garanti : le dernier vecteur peut être combinaison de **tous** les autres |
> | ✅ | Le sens inverse : famille libre $\Rightarrow$ sous-familles libres | Vrai, mais ce n'est pas la question |
>
> **Pourquoi ça casse**
>
> Contre-exemple dans $\mathbb R^3$ : $\mathcal F=\{e_1,\ e_2,\ e_1+e_2\}$. Deux quelconques de ces vecteurs ne sont pas colinéaires, donc chaque paire est libre. Mais $e_1+e_2-(e_1+e_2)=0$ : les trois sont liés et restent dans le plan $z=0$.
>
> **À retenir :** « indépendants deux à deux » ne veut pas dire « indépendants ensemble ». Pense à trois vecteurs dans un plan.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 25
Si $A,B\in\mathbb M_{n\times n}(\mathbb R)$ sont inversibles, alors $(A+B)^2$ est inversible.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Faux.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $\det(XY)=\det X\det Y$ | $\det((A+B)^2)=\det(A+B)^2$ |
> | ✅ | Un produit de matrices inversibles est inversible | Donc $AB$, $A^2$, $A^{-1}$ le sont |
> | 🔑 ❌ | Une **somme** de matrices inversibles est inversible | Faux en général |
> | ❌ | $\det(A+B)=\det A+\det B$ | Faux en général, ne jamais l'écrire |
>
> **Pourquoi ça casse**
>
> Contre-exemple : $A=I_n$ et $B=-I_n$. Les deux sont inversibles, mais $A+B=0$, donc $(A+B)^2=0$ n'est pas inversible.
>
> Le carré ne change rien : $(A+B)^2$ est inversible exactement quand $A+B$ l'est.
>
> **À retenir :** inversible passe bien aux produits, jamais aux sommes. Contre-exemple réflexe : $I$ et $-I$.
>
> Théorie : [[Ch04_Calcul_Matriciel_Inverse|Ch. 4]], [[Ch05_Determinants|Ch. 5]]

## Question 26
L'ensemble $\{p\in\mathbb R[x]_{\le n}\mid p(-t)=-p(t)\text{ pour tout }t\in\mathbb R\}$ est un sous-espace de $\mathbb R[x]_{\le n}$.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | Contient le polynôme nul | $0=-0$ |
> | ✅ | Stable par somme | $(p+q)(-t)=-p(t)-q(t)=-(p+q)(t)$ |
> | ✅ | Stable par multiplication par un scalaire | $(cp)(-t)=c\cdot(-p(t))=-(cp)(t)$ |
> | 🔑 ✅ | La condition est linéaire et homogène | Oui : $p(-t)+p(t)=0$, avec $0$ à droite et aucun produit de $p$ |
>
> **Preuve**
>
> Les trois premières lignes du tableau sont la preuve complète. Ce sont les polynômes **impairs** : $\operatorname{Span}\{x,x^3,x^5,\dots\}$, en s'arrêtant au degré $n$.
>
> Autre preuve : c'est le noyau de l'application linéaire $p(t)\mapsto p(t)+p(-t)$, et un noyau est toujours un sous-espace.
>
> **À retenir :** une condition linéaire « $=0$ » donne un sous-espace. Un « $=1$ » ou un produit $p\cdot q$ doit rendre méfiant.
>
> Théorie : [[Ch06_Espaces_Vectoriels_Bases|Ch. 6]]

## Question 27
Si $v$ et $w$ sont deux vecteurs de $\mathbb R^3$, alors la matrice $A=vv^t-ww^t$ est diagonalisable.
- [ ] Vrai
- [ ] Faux

> [!success]- Corrigé détaillé
> **Vrai.**
>
> **Les propriétés**
>
> | | Propriété | Ici |
> | :-: | :--- | :--- |
> | ✅ | $vv^t$ est une matrice $3\times3$ | Colonne fois ligne. À ne pas confondre avec $v^tv$, un nombre |
> | ✅ | $(vv^t)^t=(v^t)^tv^t=vv^t$ | $vv^t$ est symétrique, et $ww^t$ aussi |
> | ✅ | Une différence de matrices symétriques est symétrique | Donc $A^t=A$ |
> | 🔑 ✅ | Théorème spectral : symétrique réelle $\Rightarrow$ diagonalisable | S'applique directement |
> | ❌ | Valeurs propres distinctes | Pas garanti, et inutile grâce au théorème spectral |
>
> **Preuve**
>
> $A^t=(vv^t)^t-(ww^t)^t=vv^t-ww^t=A$. La matrice est symétrique réelle, donc diagonalisable, et même dans une base **orthonormée**. Aucun calcul de valeurs propres n'est nécessaire.
>
> **À retenir :** devant « diagonalisable ? », premier réflexe : est-ce que $A^t=A$ ?
>
> Théorie : [[Ch11_Matrices_Symetriques_SVD|Ch. 11]]

# Questions ouvertes

## Question 28 (3 points)
$A\in\mathbb M_{m\times n}(\mathbb R)$ est une matrice dont la forme échelonnée réduite a exactement $k$ lignes nulles. Déterminer le rang de $A$ et la dimension de $\operatorname{Nul}(A)$ en fonction de $m$, $n$ et $k$.

> [!success]- Corrigé rédigé
> **$\operatorname{rang}A=m-k$ et $\dim\operatorname{Nul}A=n-m+k$.**
>
> 1. La forme échelonnée réduite $R$ a $m$ lignes, dont $k$ nulles. Il reste $m-k$ lignes non nulles.
> 2. Chaque ligne non nulle de $R$ contient exactement un pivot. Il y a donc $m-k$ pivots.
> 3. Le rang est le nombre de pivots : $\operatorname{rang}A=m-k$.
> 4. $A$ a $n$ colonnes. Par le théorème du rang, $\dim\operatorname{Nul}A=n-\operatorname{rang}A=n-(m-k)=n-m+k$.
>
> **Contrôle :** $A=0$ donne $k=m$, donc rang $0$ et noyau de dimension $n$. ✓

## Question 29 (3 points)
$A\in\mathbb M_{n\times n}(\mathbb R)$ est symétrique. Soit $v\in\mathbb R^n$ un vecteur propre de $A$ et $W=\operatorname{Span}\{v\}$. Montrer que si $y\in W^\perp$, alors $Ay\in W^\perp$.

> [!success]- Corrigé rédigé
> 1. **Ce qu'il faut montrer.** $W$ est engendré par $v$, donc $Ay\in W^\perp$ équivaut à $\langle Ay,v\rangle=0$.
> 2. **Hypothèses.** $A^t=A$ ; $Av=\lambda v$ pour un $\lambda\in\mathbb R$ ; $\langle y,v\rangle=0$ car $y\in W^\perp$.
> 3. **Calcul.**
> $$\langle Ay,v\rangle=(Ay)^tv=y^tA^tv=y^tAv=y^t(\lambda v)=\lambda\langle y,v\rangle=0.$$
> 4. **Conclusion.** $Ay$ est orthogonal à $v$, donc à tout $W$ : $Ay\in W^\perp$. $\square$
>
> **Où sert chaque hypothèse :** la symétrie pour remplacer $A^t$ par $A$, le vecteur propre pour remplacer $Av$ par $\lambda v$, et $y\in W^\perp$ pour finir à $0$.

# QCM

## Question 1
$A=\begin{pmatrix}3&-5\\5&3\\1&0\end{pmatrix}$, $b=\begin{pmatrix}2\\1\\1\end{pmatrix}$. La solution au sens des moindres carrés $x^*=(x_1^*,x_2^*)^t$ de $Ax=b$ vérifie :
- [ ] $x_1^*=\frac6{17}$
- [ ] $x_1^*=\frac{12}{35}$
- [ ] $x_1^*=-\frac6{17}$
- [ ] $x_1^*=-\frac{12}{35}$

> [!success]- Corrigé
> **$x_1^*=\frac{12}{35}$**
>
> Équations normales $A^tAx=A^tb$ : $\begin{pmatrix}35&0\\0&34\end{pmatrix}x=\begin{pmatrix}12\\-7\end{pmatrix}$. Donc $x_1^*=\frac{12}{35}$.

## Question 2
$R$ est la forme échelonnée réduite de $\begin{pmatrix}0&0&1&2\\0&1&2&3\\1&2&3&0\end{pmatrix}$. Alors :
- [ ] $r_{14}=-4$
- [ ] $r_{14}=-3$
- [ ] $r_{14}=-6$
- [ ] $r_{14}=0$

> [!success]- Corrigé
> **$r_{14}=-4$**
>
> Lire la matrice comme un système augmenté : $x_3=2$, $x_2=3-2\cdot2=-1$, $x_1=0-2(-1)-3\cdot2=-4$. La dernière colonne de $R$ est $(-4,-1,2)^t$.

## Question 3
La droite de régression (moindres carrés) pour les points $(-2,-1)$, $(0,1)$, $(2,-2)$, $(4,1)$ est :
- [ ] $y=\frac25+\frac3{20}x$
- [ ] $y=-\frac25-\frac3{20}x$
- [ ] $y=\frac25-\frac3{20}x$
- [ ] $y=-\frac25+\frac3{20}x$

> [!success]- Corrigé
> **$y=-\frac25+\frac3{20}x$**
>
> Avec $y=a+bx$ : $\sum x=4$, $\sum y=-1$, $\sum x^2=24$, $\sum xy=2$. Système : $4a+4b=-1$ et $4a+24b=2$. Donc $b=\frac3{20}$ et $a=-\frac25$.

## Question 4
Le système $\begin{cases}x-2y+3z=1\\2x+y-4z=a\\x-z=2\end{cases}$ a des solutions si et seulement si :
- [ ] $a=-\frac29$
- [ ] $a=\frac29$
- [ ] $a=-\frac92$
- [ ] $a=\frac92$

> [!success]- Corrigé
> **$a=\frac92$**
>
> $L_2-2L_1$ : $5y-10z=a-2$. $L_3-L_1$ : $2y-4z=1$, soit $y-2z=\frac12$. Il faut $a-2=5\cdot\frac12$, donc $a=\frac92$.

## Question 5
$\mathcal B=\left\{\begin{pmatrix}1\\-1\\1\end{pmatrix},\begin{pmatrix}1\\1\\-1\end{pmatrix},\begin{pmatrix}1\\1\\1\end{pmatrix}\right\}$ et $\mathcal C=\left\{\begin{pmatrix}-1\\-2\\0\end{pmatrix},\begin{pmatrix}0\\1\\-1\end{pmatrix},\begin{pmatrix}1\\2\\2\end{pmatrix}\right\}$ sont deux bases ordonnées de $\mathbb R^3$. $P$ est la matrice de changement de base de $\mathcal B$ vers $\mathcal C$ : $[x]_{\mathcal C}=P[x]_{\mathcal B}$. La troisième colonne de $P$ est :
- [ ] $(1,2,2)^t$
- [ ] $(1,1,1)^t$
- [ ] $(-1,-1,0)^t$
- [ ] $(-\frac12,-\frac12,2)^t$

> [!success]- Corrigé
> **$(-1,-1,0)^t$**
>
> La 3ᵉ colonne est $[b_3]_{\mathcal C}$. On cherche $(1,1,1)^t=\alpha c_1+\beta c_2+\gamma c_3$ et on trouve $\alpha=-1$, $\beta=-1$, $\gamma=0$. Contrôle : $-c_1-c_2=(1,1,1)^t$. ✓

## Question 6
Soit $t\in\mathbb R$. Les vecteurs $v_1=\begin{pmatrix}1\\-2\\3\end{pmatrix}$, $v_2=\begin{pmatrix}-3\\5\\-2\end{pmatrix}$, $v_3=\begin{pmatrix}t\\-9\\8\end{pmatrix}$ sont linéairement dépendants si et seulement si :
- [ ] $t\ne5$
- [ ] $t=5$
- [ ] $t\ne-5$
- [ ] $t=-5$

> [!success]- Corrigé
> **$t=5$**
>
> $v_1$ et $v_2$ ne sont pas colinéaires, donc il faut $v_3=\alpha v_1+\beta v_2$. Les deux dernières lignes donnent $\alpha=2$, $\beta=-1$. La première donne $t=2+3=5$.

## Question 7
$T:\mathbb R[x]_{\le2}\to\mathbb M_{2\times2}(\mathbb R)$, $T(p)=\begin{pmatrix}p(0)&p(1)\\p(-1)&p(0)\end{pmatrix}$. Bases ordonnées : $\mathcal B=\{1,\ x+x^2,\ x-x^2\}$ et $\mathcal C=\left\{\begin{pmatrix}1&1\\1&1\end{pmatrix},\begin{pmatrix}1&0\\0&-1\end{pmatrix},\begin{pmatrix}0&1\\1&0\end{pmatrix},\begin{pmatrix}0&1\\-1&0\end{pmatrix}\right\}$. La matrice $A=[T]_{\mathcal B,\mathcal C}$, telle que $[T(p)]_{\mathcal C}=A[p]_{\mathcal B}$, est :
- [ ] $\begin{pmatrix}1&0&0\\0&0&0\\0&0&1\\0&1&0\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&0\\1&0&0\\1&2&-2\\1&0&0\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&0\\1&-1&1\\1&1&1\\1&0&0\end{pmatrix}$
- [ ] $\begin{pmatrix}1&0&0\\0&0&0\\0&1&-1\\0&1&1\end{pmatrix}$

> [!success]- Corrigé
> **$\begin{pmatrix}1&0&0\\0&0&0\\0&1&-1\\0&1&1\end{pmatrix}$**
>
> Une colonne par vecteur de $\mathcal B$ :
> - $T(1)=\begin{pmatrix}1&1\\1&1\end{pmatrix}=C_1$ ;
> - $T(x+x^2)=\begin{pmatrix}0&2\\0&0\end{pmatrix}=C_3+C_4$ ;
> - $T(x-x^2)=\begin{pmatrix}0&0\\-2&0\end{pmatrix}=-C_3+C_4$.

## Question 8
$A=\begin{pmatrix}a&b&c\\d&e&f\\g&h&k\end{pmatrix}$ et $B=\begin{pmatrix}a&3b&c\\d+2a&3e+6b&f+2c\\g&3h&k\end{pmatrix}$. Si $\det(A)=1$, alors :
- [ ] $\det(B)=1$
- [ ] $\det(B)=2$
- [ ] $\det(B)=3$
- [ ] $\det(B)=6$

> [!success]- Corrigé
> **$\det(B)=3$**
>
> $L_2+2L_1$ ne change pas le déterminant. Multiplier la 2ᵉ colonne par 3 le multiplie par 3.

## Question 9
L'inverse de $A=\begin{pmatrix}1&0&1\\6&4&5\\5&3&4\end{pmatrix}$ est :
- [ ] $\begin{pmatrix}-1&-3&4\\-1&1&-1\\2&3&-4\end{pmatrix}$
- [ ] $\begin{pmatrix}-1&-3&1\\-1&1&0\\2&3&-1\end{pmatrix}$
- [ ] $\begin{pmatrix}-1&3&-4\\-1&-1&1\\2&-3&4\end{pmatrix}$
- [ ] $\begin{pmatrix}-1&3&-1\\-1&-1&0\\2&-3&1\end{pmatrix}$

> [!success]- Corrigé
> **$\begin{pmatrix}-1&-3&4\\-1&1&-1\\2&3&-4\end{pmatrix}$**
>
> Pas besoin d'inverser : on teste la 2ᵉ ligne de $AA^{-1}=I$. 2ᵉ ligne de $A$ fois 2ᵉ colonne doit donner $1$ : $-18+4+15=1$ ✓ pour les propositions 1 et 2, $18-4-15=-1$ ✗ pour les 3 et 4. Fois la 3ᵉ colonne, on doit avoir $0$ : $24-4-20=0$ ✓ pour la 1, $6+0-5=1$ ✗ pour la 2.

## Question 10
L'algorithme de Gram-Schmidt appliqué aux colonnes de $A=\begin{pmatrix}1&2&3\\1&0&3\\0&0&0\\0&2&-3\end{pmatrix}$ donne la base orthogonale de $\operatorname{Col}(A)$ :
- [ ] $(1,1,0,0)^t,\ (1,-1,0,2)^t,\ (1,-1,0,-1)^t$
- [ ] $(1,1,0,0)^t,\ (1,-1,0,2)^t,\ (-1,1,0,-5)^t$
- [ ] $(1,1,0,0)^t,\ (1,-1,0,2)^t,\ (2,4,0,-4)^t$
- [ ] $(1,1,0,0)^t,\ (1,-1,0,2)^t,\ (-1,1,1,1)^t$

> [!success]- Corrigé
> **$(1,1,0,0)^t,\ (1,-1,0,2)^t,\ (1,-1,0,-1)^t$**
>
> $v_1=a_1$. $v_2=a_2-\frac22v_1=(1,-1,0,2)^t$. $v_3=a_3-\frac62v_1-\frac{-6}6v_2=a_3-3v_1+v_2=(1,-1,0,-1)^t$.
>
> **Raccourci :** les propositions 2 et 3 ne sont pas orthogonales à $v_2$, et la 4ᵉ a une 3ᵉ composante non nulle, donc elle sort de $\operatorname{Col}(A)$.

## Question 11
La projection orthogonale de $(1,1,1,3)^t$ sur le sous-espace engendré par les deux premières colonnes de la matrice $A$ de la question 10 est :
- [ ] $(2,0,0,2)^t$
- [ ] $(3,1,0,2)^t$
- [ ] $(8,-4,0,12)^t$
- [ ] $(18,2,0,16)^t$

> [!success]- Corrigé
> **$(2,0,0,2)^t$**
>
> Avec la base **orthogonale** $v_1,v_2$ : $\frac22v_1+\frac66v_2=(1,1,0,0)^t+(1,-1,0,2)^t=(2,0,0,2)^t$.

## Question 12
La matrice $A$ de la question 10 a une décomposition QR telle que :
- [ ] $r_{23}=\frac3{\sqrt6}$
- [ ] $r_{23}=-\frac{\sqrt6}3$
- [ ] $r_{23}=-2$
- [ ] $r_{23}=-\sqrt6$

> [!success]- Corrigé
> **$r_{23}=-\sqrt6$**
>
> $r_{23}=\langle q_2,a_3\rangle=\frac{\langle v_2,a_3\rangle}{\lVert v_2\rVert}=\frac{-6}{\sqrt6}=-\sqrt6$.

## Question 13
$A=\begin{pmatrix}3&0&1\\5&4&2\\0&0&3\end{pmatrix}$. Alors :
- [ ] $\lambda=4$ est une valeur propre de multiplicité géométrique 2
- [ ] $\lambda=3$ est une valeur propre de multiplicité algébrique 1
- [ ] $\lambda=3$ est une valeur propre de multiplicité géométrique 2
- [ ] $\lambda=4$ est une valeur propre de multiplicité géométrique 1

> [!success]- Corrigé
> **$\lambda=4$ est une valeur propre de multiplicité géométrique 1**
>
> $\det(A-\lambda I)=(3-\lambda)^2(4-\lambda)$. Comme $m_a(4)=1$, on a $m_g(4)=1$. Pour $\lambda=3$ : $A-3I$ est de rang 2, donc $m_g(3)=1$.

## Question 14
$T:\mathbb R^3\to\mathbb R^4$, $T(x)=Ax$ avec $A=\begin{pmatrix}1&0&2\\1&1&5\\2&1&7\\0&2&6\end{pmatrix}$. Alors :
- [ ] $T$ est injective mais pas surjective
- [ ] $T$ n'est ni injective ni surjective
- [ ] $T$ est injective et surjective
- [ ] $T$ est surjective mais pas injective

> [!success]- Corrigé
> **$T$ n'est ni injective ni surjective**
>
> Surjective est impossible, car $3<4$. La 3ᵉ colonne vaut $2a_1+3a_2$, donc les colonnes sont liées : pas injective.
