---
title: "Série Condensée 5 — Bases, coordonnées, changement de base & rang"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "7-8"
planning: "2026-12-29"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Serie_Condensee_4_Determinants_Espaces_Vectoriels|← Série Condensée 4]] · [[Serie_Condensee_6_Valeurs_Propres_Diagonalisation|Série Condensée 6 →]]

# Série Condensée 5 — Bases, coordonnées, changement de base & rang

**Au planning :** mar. 29 déc. (Ex 1 à 4), mer. 30 déc. (Ex 5 à 8) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch06_Espaces_Vectoriels_Bases]], [[Ch07_Noyau_Image_Rang]], [[Ch08_Matrices_Changement_Base]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Bases de Nul(A) et Col(A) | Rapide |
| 2 | Coordonnées dans une base de ℝ³ | Rapide |
| 3 | Base de polynômes | À fond |
| 4 | Changement de base dans les deux sens | À fond |
| 5 | Matrice d'une application dans trois paires de bases | À fond |
| 6 | Noyau et image sur des polynômes | À fond |
| 7 | Raisonner sur le rang sans calcul | À fond |
| 8 | QCM : indépendance avec paramètres | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!warning] La convention qui coûte des points
> $P_{\mathcal B\to\mathcal C}$ prend des coordonnées dans $\mathcal B$ et rend des coordonnées dans $\mathcal C$ : ses **colonnes sont les anciens vecteurs $b_i$ écrits dans la nouvelle base** $\mathcal C$. Même logique pour $[T]_{\mathcal B,\mathcal C}$ : colonnes $[T(b_i)]_{\mathcal C}$ (départ $\mathcal B$, arrivée $\mathcal C$).

---

### Exercice 1 — Bases de Nul(A) et Col(A) `[HW7 Ex 1, HW8 Ex 1]`
- [ ] Soit $A=\begin{pmatrix}1&2&3&1\\1&2&3&0\\1&2&3&1\end{pmatrix}$ et $B=\begin{pmatrix}1&0&2&3\\1&1&1&0\\0&0&0&3\end{pmatrix}$.
  a) Donner une base de $\operatorname{Nul}(A)$ et une base de $\operatorname{Col}(A)$.
  b) Donner $\operatorname{rang}(B)$, $\dim\operatorname{Nul}(B)$, $\operatorname{rang}(B^T)$ et $\dim\operatorname{Nul}(B^T)$.

> [!tip]- Indice
> Échelonne. Les colonnes pivots se lisent sur la forme échelonnée, mais la base de $\operatorname{Col}$ se prend dans la matrice **de départ**.

> [!success]- Correction détaillée — Exercice 1
> a) $A\sim\begin{pmatrix}1&2&3&0\\0&0&0&1\\0&0&0&0\end{pmatrix}$ : pivots en colonnes 1 et 4, $x_2,x_3$ libres.
> $$\operatorname{Nul}(A)=\operatorname{Span}\left\{\begin{pmatrix}-2\\1\\0\\0\end{pmatrix},\begin{pmatrix}-3\\0\\1\\0\end{pmatrix}\right\}\qquad\operatorname{Col}(A)=\operatorname{Span}\left\{\begin{pmatrix}1\\1\\1\end{pmatrix},\begin{pmatrix}1\\0\\1\end{pmatrix}\right\}$$
> Contrôle : $2+2=4$ colonnes.
>
> b) Trois pivots (colonnes 1, 2 et 4) : $\operatorname{rang}(B)=3$, $\dim\operatorname{Nul}(B)=4-3=\mathbf 1$. Le rang est le même pour $B^T$ : $\operatorname{rang}(B^T)=3$, $\dim\operatorname{Nul}(B^T)=3-3=\mathbf 0$.

> [!abstract]- Théorie brute (Rappel de cours) — Rang et noyau
> - $\operatorname{rang}(A)+\dim\operatorname{Nul}(A)=$ **nombre de colonnes**.
> - $\operatorname{rang}(A)=\operatorname{rang}(A^T)$ = nombre de pivots.
> - $Ax=b$ compatible $\iff\operatorname{rang}(A\,|\,b)=\operatorname{rang}(A)$.

---

### Exercice 2 — Coordonnées dans une base de ℝ³ `[HW7 Ex 8]`
- [ ] Soit $\mathcal B=\left(\begin{pmatrix}1\\-4\\3\end{pmatrix},\begin{pmatrix}5\\2\\-2\end{pmatrix},\begin{pmatrix}4\\-7\\0\end{pmatrix}\right)$.
  a) Trouver $x$ sachant que $[x]_{\mathcal B}=(3,0,-1)^T$.
  b) Trouver $[y]_{\mathcal B}$ pour $y=(10,-9,1)^T$.

> [!tip]- Indice
> a) est une simple combinaison linéaire. b) est un système.

> [!success]- Correction détaillée — Exercice 2
> a) $x=3b_1-b_3=(3-4,\,-12+7,\,9)^T=\mathbf{(-1,-5,9)^T}$.
>
> b) On résout $\alpha b_1+\beta b_2+\gamma b_3=y$ : $\alpha+5\beta+4\gamma=10$, $-4\alpha+2\beta-7\gamma=-9$, $3\alpha-2\beta=1$. Solution $[y]_{\mathcal B}=\mathbf{(1,1,1)^T}$ (vérif : la somme des trois vecteurs vaut bien $y$).

---

### Exercice 3 — Base de polynômes `[HW7 Ex 7]`
- [ ] Soit $\mathcal B=(1-3t^2,\;2+t-5t^2,\;1+2t)$ dans $\mathbb R[t]_{\le2}$ et $\mathcal E=(1,t,t^2)$.
  a) Montrer que $\mathcal B$ est une base.
  b) Donner $P_{\mathcal B\to\mathcal E}$.
  c) Écrire $t^2$ comme combinaison des éléments de $\mathcal B$.

> [!tip]- Indice
> Passe tout de suite en coordonnées : un polynôme de degré $\le2$ est un vecteur de $\mathbb R^3$.

> [!success]- Correction détaillée — Exercice 3
> a) et b) Les coordonnées dans $\mathcal E$ donnent directement les colonnes :
> $$P_{\mathcal B\to\mathcal E}=\begin{pmatrix}1&2&1\\0&1&2\\-3&-5&0\end{pmatrix},\qquad\det=1\cdot(0+10)-2\cdot(0+6)+1\cdot(0+3)=1\neq0$$
> Donc 3 vecteurs indépendants dans un espace de dimension 3 : c'est une base.
>
> c) On résout $P_{\mathcal B\to\mathcal E}\,c=(0,0,1)^T$ : $c=(3,-2,1)^T$.
> $$t^2=3(1-3t^2)-2(2+t-5t^2)+(1+2t)$$
> Vérif : constante $3-4+1=0$, $t$ : $-2+2=0$, $t^2$ : $-9+10=1$.

> [!abstract]- Théorie brute (Rappel de cours) — Isomorphisme de coordonnées
> Si $\dim V=n$ et $\mathcal B$ est une base, $v\mapsto[v]_{\mathcal B}$ est une bijection linéaire $V\to\mathbb R^n$. Indépendance, span et base se testent donc sur les vecteurs de coordonnées. $\dim\mathbb R[t]_{\le n}=n+1$, $\dim M_{m\times n}=mn$.

---

### Exercice 4 — Changement de base dans les deux sens `[HW8 Ex 4 et 9]`
- [ ]   a) Soit $b_1=\begin{pmatrix}3\\2\end{pmatrix},b_2=\begin{pmatrix}1\\1\end{pmatrix}$ et $c_1=\begin{pmatrix}4\\3\end{pmatrix},c_2=\begin{pmatrix}4\\0\end{pmatrix}$. Calculer $P_{\mathcal C\to\mathcal B}$ et $P_{\mathcal B\to\mathcal C}$.
  b) Si $[v]_{\mathcal B}=(3,0)^T$, donner $[v]_{\mathcal C}$. Si $[w]_{\mathcal C}=(9,1)^T$, donner $[w]_{\mathcal B}$.
  c) Dans un espace $V$ quelconque, $b_1=6c_1-2c_2$ et $b_2=9c_1-4c_2$. Donner $P_{\mathcal B\to\mathcal C}$, puis $[x]_{\mathcal C}$ pour $x=-3b_1+2b_2$.

> [!tip]- Indice
> Méthode express : $(\,\mathcal C\,|\,\mathcal B\,)\sim(\,I\,|\,P_{\mathcal B\to\mathcal C}\,)$. La base d'arrivée est à gauche.

> [!success]- Correction détaillée — Exercice 4
> a) $c_1=b_1+b_2$ et $c_2=4b_1-8b_2$, donc
> $$P_{\mathcal C\to\mathcal B}=\begin{pmatrix}1&4\\1&-8\end{pmatrix},\qquad P_{\mathcal B\to\mathcal C}=P_{\mathcal C\to\mathcal B}^{-1}=\frac1{-12}\begin{pmatrix}-8&-4\\-1&1\end{pmatrix}=\begin{pmatrix}2/3&1/3\\1/12&-1/12\end{pmatrix}$$
> b) $[v]_{\mathcal C}=3\,(2/3,1/12)^T=\mathbf{(2,1/4)^T}$ ; $[w]_{\mathcal B}=9(1,1)^T+(4,-8)^T=\mathbf{(13,1)^T}$.
>
> c) $P_{\mathcal B\to\mathcal C}=\begin{pmatrix}6&9\\-2&-4\end{pmatrix}$ (on lit les colonnes), et $[x]_{\mathcal C}=P\begin{pmatrix}-3\\2\end{pmatrix}=\mathbf{(0,-2)^T}$.

> [!abstract]- Théorie brute (Rappel de cours) — Changement de base
> $$[v]_{\mathcal C}=P_{\mathcal B\to\mathcal C}[v]_{\mathcal B},\quad P_{\mathcal B\to\mathcal C}=\big([b_1]_{\mathcal C}\cdots[b_n]_{\mathcal C}\big),\quad P_{\mathcal C\to\mathcal B}=P_{\mathcal B\to\mathcal C}^{-1},\quad P_{\mathcal B\to\mathcal D}=P_{\mathcal C\to\mathcal D}P_{\mathcal B\to\mathcal C}$$

---

### Exercice 5 — Matrice d'une application dans trois paires de bases `[HW8 Ex 3]`
- [ ] $T(x_1,x_2,x_3)=(3x_1+x_3,\;2x_2+x_3,\;x_1+x_2)$, $\mathcal E$ la base canonique et $\mathcal B=\left(\begin{pmatrix}1\\1\\0\end{pmatrix},\begin{pmatrix}1\\0\\1\end{pmatrix},\begin{pmatrix}0\\0\\1\end{pmatrix}\right)$.
  Calculer a) $[T]_{\mathcal E,\mathcal B}$, b) $[T]_{\mathcal B,\mathcal E}$, c) $[T]_{\mathcal B,\mathcal B}$.

> [!tip]- Indice
> Pour $\mathcal B$ : $(x,y,z)=\alpha b_1+\beta b_2+\gamma b_3$ donne $\alpha=y$, $\beta=x-y$, $\gamma=z-x+y$. Avec cette formule tout devient de la lecture.

> [!success]- Correction détaillée — Exercice 5
> a) $T(e_1)=(3,0,1)$, $T(e_2)=(0,2,1)$, $T(e_3)=(1,1,0)$, qu'on convertit dans $\mathcal B$ :
> $$[T]_{\mathcal E,\mathcal B}=\begin{pmatrix}0&2&1\\3&-2&0\\-2&3&0\end{pmatrix}$$
> b) $T(b_1)=(3,2,2)$, $T(b_2)=(4,1,1)$, $T(b_3)=(1,1,0)$ :
> $$[T]_{\mathcal B,\mathcal E}=\begin{pmatrix}3&4&1\\2&1&1\\2&1&0\end{pmatrix}$$
> c) Les mêmes images, converties dans $\mathcal B$ :
> $$[T]_{\mathcal B,\mathcal B}=\begin{pmatrix}2&1&1\\1&3&0\\1&-2&0\end{pmatrix}$$
> Contrôle rapide : trace $=5$ et $\det=-5$, comme la matrice standard de $T$ (ce sont des matrices semblables).

> [!abstract]- Théorie brute (Rappel de cours) — Matrice d'une application linéaire
> $[T]_{\mathcal B,\mathcal C}=\big([T(b_1)]_{\mathcal C}\cdots[T(b_n)]_{\mathcal C}\big)$ et $[T(v)]_{\mathcal C}=[T]_{\mathcal B,\mathcal C}[v]_{\mathcal B}$.
> Même espace : $[T]_{\mathcal B,\mathcal B}=P_{\mathcal B\to\mathcal E}^{-1}[T]_{\mathcal E,\mathcal E}P_{\mathcal B\to\mathcal E}$ : même déterminant, même trace, mêmes valeurs propres.

---

### Exercice 6 — Noyau et image sur des polynômes `[HW8 Ex 6]`
- [ ] $T:\mathbb R[t]_{\le3}\to\mathbb R[t]_{\le2}$, $T(a+bt+ct^2+dt^3)=(a+b+c+d)+(a+b)t+(c+d)t^2$.
  a) Dimension et base de $\operatorname{Im}T$. b) Coordonnées de $7+5t+2t^2$ dans cette base.
  c) Dimension et base de $\operatorname{Ker}T$. d) Coordonnées de $2-2t-5t^2+5t^3$ dans cette base.

> [!tip]- Indice
> Calcule $T$ sur $1,t,t^2,t^3$ : il y a des doublons.

> [!success]- Correction détaillée — Exercice 6
> a) $T(1)=T(t)=1+t$ et $T(t^2)=T(t^3)=1+t^2$. Base de l'image : $(1+t,\,1+t^2)$, dimension **2**.
>
> b) $7+5t+2t^2=5(1+t)+2(1+t^2)$ : coordonnées $\mathbf{(5,2)}$.
>
> c) Théorème du rang : $\dim\operatorname{Ker}T=4-2=\mathbf 2$. Conditions $a=-b$, $c=-d$ : base $(1-t,\;t^2-t^3)$.
>
> d) $2-2t-5t^2+5t^3=2(1-t)-5(t^2-t^3)$ : coordonnées $\mathbf{(2,-5)}$.

---

### Exercice 7 — Raisonner sur le rang sans calcul `[HW8 Ex 2 et 7]`
- [ ]   a) $A$ est $5\times6$ et $\dim\operatorname{Nul}(A)=3$ : rang ?
  b) $A$ est $7\times3$ : rang maximal, dimension minimale du noyau ? Et si $A$ est $3\times7$ ?
  c) $T:\mathbb R^3\to\mathbb R^3$ avec $T\circ T\circ T=\mathrm{Id}$ : $\dim\operatorname{Ker}T$ ?
  d) **Preuve.** $A$ est $m\times n$. Montrer : $Ax=b$ a une solution pour tout $b\in\mathbb R^m$ $\iff$ $A^Ty=0$ n'a que la solution $y=0$.

> [!tip]- Indice
> d) Traduis chaque côté en une phrase sur le rang.

> [!success]- Correction détaillée — Exercice 7
> a) $6-3=\mathbf3$. b) $7\times3$ : rang $\le3$, noyau $\ge0$ ; $3\times7$ : rang $\le3$, noyau $\ge\mathbf4$.
>
> c) Si $T(v)=0$ alors $v=T(T(T(v)))=0$ : $\dim\operatorname{Ker}T=\mathbf0$.
>
> d) $Ax=b$ compatible pour tout $b$ $\iff\operatorname{Col}(A)=\mathbb R^m\iff\operatorname{rang}(A)=m$. Or $\operatorname{rang}(A^T)=\operatorname{rang}(A)$ et $A^T$ a $m$ colonnes, donc $\dim\operatorname{Nul}(A^T)=m-\operatorname{rang}(A)$. Ainsi $\operatorname{rang}(A)=m\iff\operatorname{Nul}(A^T)=\{0\}$. $\square$

---

### Exercice 8 — QCM : indépendance avec paramètres `[HW7 Ex 11]`
- [ ]   a) $p=t^2+t+1$, $q=t^2+2t+a$, $r=t^3+b$, $s=t+c$. Pour quelles valeurs $\{p,q,r,s\}$ est-elle une base de $\mathbb R[t]_{\le3}$ ?
  b) $A_1=\begin{pmatrix}1&0\\2&0\end{pmatrix}$, $A_2=\begin{pmatrix}0&0\\a&0\end{pmatrix}$, $A_3=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $A_4=\begin{pmatrix}0&3\\1&b\end{pmatrix}$. Quand sont-elles indépendantes ?

> [!tip]- Indice
> a) Seul $r$ contient $t^3$ : on peut l'oublier. Que vaut $q-p$ ?

> [!success]- Correction détaillée — Exercice 8
> a) $r$ est indépendant des autres. $q-p=t+(a-1)$, à comparer à $s=t+c$ : dépendants si et seulement si $c=a-1$. Donc **base $\iff a-c-1\neq0$** ($b$ quelconque). Jamais une base de $\mathbb R[t]_{\le4}$, qui est de dimension 5.
>
> b) $\alpha A_1+\beta A_2+\gamma A_3+\delta A_4=0$ : position $(1,1)$ : $\alpha+\gamma=0$ ; $(1,2)$ : $\gamma+3\delta=0$ ; $(2,2)$ : $\gamma+b\delta=0$ ; $(2,1)$ : $2\alpha+a\beta+\delta=0$. Les deux du milieu donnent $(b-3)\delta=0$. Indépendantes $\iff$ **$a\neq0$ et $b\neq3$**.
