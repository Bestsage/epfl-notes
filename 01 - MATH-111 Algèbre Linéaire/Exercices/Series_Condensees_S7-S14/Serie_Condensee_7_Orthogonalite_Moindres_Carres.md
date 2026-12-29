---
title: "Série Condensée 7 — Projections, Gram-Schmidt, QR & moindres carrés"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "11-12"
planning: "2027-01-03"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Algèbre Linéaire|MOC]] · [[Formulaire_Algebre_Lineaire|Formulaire]] · [[Serie_Condensee_6_Valeurs_Propres_Diagonalisation|← Série Condensée 6]] · [[Serie_Condensee_8_Symetriques_SVD_Systemes_Diff|Série Condensée 8 →]]

# Série Condensée 7 — Projections, Gram-Schmidt, QR & moindres carrés

**Au planning :** dim. 3 janv. (Ex 1 à 4), lun. 4 janv. (Ex 5 à 8) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch10_Orthogonalite_Moindres_Carres]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Projection sur une base orthogonale | Rapide |
| 2 | Meilleure approximation, base non orthogonale | À fond |
| 3 | Gram-Schmidt | À fond |
| 4 | QR, puis moindres carrés par QR | À fond |
| 5 | Équations normales | Rapide |
| 6 | Droite de régression | À fond |
| 7 | Preuves classiques (3 points à l'examen) | À fond |
| 8 | Vrai / Faux | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Tombe chaque année
> Droite de régression / moindres carrés, et projection / Gram-Schmidt / QR : présents dans **les quatre annales A22 à A25**. C'est la série la plus rentable.

---

## À lire avant

> [!tip] Mode d'emploi
> Lis seulement la partie du jour (25 min max) et refais chaque mini-exemple à la main. Ensuite : premier exercice avec cette page ouverte, les suivants sans.

> [!abstract]+ Partie 1 — Projection, Gram-Schmidt, QR (avant Ex 1 à 4)
> **1. Orthogonalité**
> - *L'idée.* $\langle u,v\rangle=u^Tv$ mesure à quel point deux vecteurs vont dans la même direction. S'il vaut $0$, ils sont perpendiculaires. Longueur : $\|v\|=\sqrt{\langle v,v\rangle}$.
> - *Vocabulaire.* Base **orthogonale** : vecteurs perpendiculaires deux à deux. **Orthonormée** : en plus, tous de longueur 1. $W^\perp$ : tous les vecteurs perpendiculaires à $W$.
>
> **2. Projection sur $W$**
> - *L'idée.* La projection de $y$ est son ombre sur $W$ : le point de $W$ le plus proche. Ce qui reste, $z=y-\operatorname{proj}_W(y)$, est perpendiculaire à $W$.
> - *La recette (base orthogonale).* $\operatorname{proj}_W(y)=\frac{\langle y,u_1\rangle}{\langle u_1,u_1\rangle}u_1+\frac{\langle y,u_2\rangle}{\langle u_2,u_2\rangle}u_2+\dots$
> - *Mini-exemple.* $u_1=(1,0,1)^T$, $u_2=(1,1,-1)^T$ (orthogonaux), $y=(2,3,2)^T$ :
>   $\operatorname{proj}_W(y)=\frac42u_1+\frac33u_2=(3,1,1)^T$. Reste $z=(-1,2,1)^T$, distance $\|z\|=\sqrt6$.
> - *Base non orthogonale.* La formule est fausse. On écrit $y-w\perp$ chaque vecteur de la base, et on résout le système.
> - *Le piège.* Ne pas vérifier $\langle u_1,u_2\rangle=0$ avant d'utiliser la formule.
>
> **3. Gram-Schmidt**
> - *L'idée.* Fabriquer une base orthogonale : à chaque nouveau vecteur, on enlève son ombre sur ceux qu'on a déjà.
> - *La recette.* $v_1=x_1$, $v_2=x_2-\frac{\langle x_2,v_1\rangle}{\langle v_1,v_1\rangle}v_1$, etc. On normalise à la fin.
> - *Mini-exemple.* $x_1=(1,1,0)^T$, $x_2=(2,0,1)^T$ : $v_2=x_2-\frac22v_1=(1,-1,1)^T$. Test : $\langle v_1,v_2\rangle=0$.
> - *Le piège.* Projeter sur les $x_j$ au lieu des $v_j$ déjà calculés.
>
> **4. $A=QR$**
> - *L'idée.* Gram-Schmidt rangé dans deux matrices : $Q$ contient la base orthonormée, $R$ retient les coefficients.
> - *La recette.* Gram-Schmidt sur les colonnes de $A$, normaliser pour avoir $Q$, puis $R=Q^TA$ (triangulaire supérieure).
> - *Mini-exemple.* Avec $x_1,x_2$ en colonnes : $q_1=\frac1{\sqrt2}(1,1,0)^T$, $q_2=\frac1{\sqrt3}(1,-1,1)^T$, $R=\begin{pmatrix}\sqrt2&\sqrt2\\0&\sqrt3\end{pmatrix}$.
> - *Pour l'Ex 4 b.* « Aux moindres carrés » : trouver le $\hat x$ qui rend $A\hat x$ le plus proche possible de $b$. Avec QR, il suffit de résoudre $R\hat x=Q^Tb$. Le pourquoi est dans la partie 2.

> [!abstract]- Partie 2 — Moindres carrés et régression (avant Ex 5 à 8)
> **1. Moindres carrés**
> - *L'idée.* $Ax=b$ n'a souvent pas de solution (trop d'équations). On cherche alors le $\hat x$ qui fait la plus petite erreur $\|b-A\hat x\|$. Le meilleur $A\hat x$ possible est la projection de $b$ sur $\operatorname{Col}(A)$.
> - *D'où vient la formule.* L'erreur $b-A\hat x$ est perpendiculaire à toutes les colonnes de $A$ : $A^T(b-A\hat x)=0$, donc
>   $$A^TA\hat x=A^Tb$$
> - *La recette.* Calculer $A^TA$ et $A^Tb$, résoudre le petit système. Erreur : $\|b-A\hat x\|$.
> - *À savoir.* Il y a toujours une solution. Elle est unique si et seulement si les colonnes de $A$ sont indépendantes.
>
> **2. Droite de régression $y=ax+b$**
> - *L'idée.* Chaque point donne une équation $ax_i+b=y_i$. Trop d'équations pour deux inconnues : moindres carrés.
> - *La recette.* Une ligne $\begin{pmatrix}x_i&1\end{pmatrix}$ par point, ce qui donne
>   $$\begin{pmatrix}\sum x_i^2&\sum x_i\\\sum x_i&n\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}\sum x_iy_i\\\sum y_i\end{pmatrix}$$
> - *Mini-exemple.* Points $(0,1),(1,1),(2,4)$ : $\begin{pmatrix}5&3\\3&3\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}9\\6\end{pmatrix}$, donc $a=\frac32$, $b=\frac12$.
>   Test : la droite passe par le point moyen $(1,2)$.
> - *Le piège.* L'ordre des colonnes. Le cours écrit parfois $\beta_0+\beta_1x$, avec la colonne de 1 en premier : les inconnues sont alors dans l'autre ordre.
>
> **3. Boîte à outils pour les preuves**
> - $\|x\|^2=x^Tx$ et $(AB)^T=B^TA^T$.
> - Matrice **orthogonale** : carrée, colonnes orthonormées, $Q^TQ=I$, donc $Q^{-1}=Q^T$.
> - $\|v\|=0\iff v=0$.
> - *Le piège.* Si $Q$ n'est pas carrée, $Q^TQ=I$ reste vrai mais $QQ^T\neq I$.

---

### Exercice 1 — Projection sur une base orthogonale `[HW10 Ex 4]`
- [ ] $u_1=(1,1,1)^T$, $u_2=(-1,1,0)^T$, $v=(3,0,3)^T$, $W=\operatorname{Span}\{u_1,u_2\}$.
  a) Vérifier $u_1\perp u_2$. b) Calculer $\operatorname{proj}_W(v)$. c) Écrire $v=z+\operatorname{proj}_W(v)$ avec $z\in W^\perp$.

> [!tip]- Indice
> La formule avec les fractions n'est valable que si la base est **orthogonale**. D'où la question a).

> [!success]- Correction détaillée — Exercice 1
> a) $-1+1+0=0$.
>
> b) $\operatorname{proj}_W(v)=\frac{\langle v,u_1\rangle}{\langle u_1,u_1\rangle}u_1+\frac{\langle v,u_2\rangle}{\langle u_2,u_2\rangle}u_2=\frac63u_1+\frac{-3}{2}u_2=\mathbf{\left(\tfrac72,\tfrac12,2\right)^T}$
>
> c) $z=v-\operatorname{proj}_W(v)=\mathbf{\left(-\tfrac12,-\tfrac12,1\right)^T}$. Vérif : $\langle z,u_1\rangle=\langle z,u_2\rangle=0$.

> [!abstract]- Théorie brute (Rappel de cours) — Projection orthogonale
> $\hat v=\operatorname{proj}_W(v)$ est l'unique vecteur de $W$ tel que $v-\hat v\perp W$, et le point de $W$ le plus proche de $v$. Distance : $\|v-\hat v\|$. Si $U$ a des colonnes **orthonormées** qui engendrent $W$ : $\operatorname{proj}_W(v)=UU^Tv$.

---

### Exercice 2 — Meilleure approximation, base non orthogonale `[HW11 Ex 1]`
- [ ] $v=(2,1,1)^T$, $w_1=(0,2,2)^T$, $w_2=(1,1,2)^T$.
  a) Trouver la meilleure approximation de $v$ de la forme $\alpha w_1+\beta w_2$. b) Distance de $v$ à $\operatorname{Span}\{w_1,w_2\}$.

> [!tip]- Indice
> $\langle w_1,w_2\rangle=6\neq0$ : la formule de l'exercice 1 donnerait faux. Écris $v-w\perp w_1$ et $v-w\perp w_2$.

> [!success]- Correction détaillée — Exercice 2
> a) $\begin{cases}8\alpha+6\beta=4\\6\alpha+6\beta=5\end{cases}\Rightarrow\alpha=-\frac12,\ \beta=\frac43$, donc $w=\mathbf{\left(\tfrac43,\tfrac13,\tfrac53\right)^T}$. Ce sont exactement les équations normales $A^TAx=A^Tv$.
>
> b) $v-w=\left(\frac23,\frac23,-\frac23\right)^T$, distance $\mathbf{\frac{2}{\sqrt3}}$.

---

### Exercice 3 — Gram-Schmidt `[HW11 Ex 2]`
- [ ] Orthogonaliser puis normaliser $w_1=(1,3,2,1)^T$, $w_2=(0,1,1,0)^T$, $w_3=(0,1,0,0)^T$.

> [!tip]- Indice
> À chaque étape tu peux multiplier le vecteur obtenu par un nombre pour enlever les fractions : l'orthogonalité ne change pas.

> [!success]- Correction détaillée — Exercice 3
> $v_1=w_1$, $\|v_1\|^2=15$.
>
> $v_2=w_2-\frac{5}{15}v_1=\left(-\frac13,0,\frac13,-\frac13\right)^T$, on garde $v_2=(-1,0,1,-1)^T$, $\|v_2\|^2=3$.
>
> $v_3=w_3-\frac{3}{15}v_1-\frac{0}{3}v_2=\left(-\frac15,\frac25,-\frac25,-\frac15\right)^T$, on garde $v_3=(-1,2,-2,-1)^T$, $\|v_3\|^2=10$.
>
> Base orthonormée : $\frac{1}{\sqrt{15}}(1,3,2,1)^T,\ \frac1{\sqrt3}(-1,0,1,-1)^T,\ \frac1{\sqrt{10}}(-1,2,-2,-1)^T$.
>
> Vérif : $v_1\cdot v_2=-1+2-1=0$, $v_1\cdot v_3=-1+6-4-1=0$, $v_2\cdot v_3=1-2+1=0$.

> [!abstract]- Théorie brute (Rappel de cours) — Gram-Schmidt
> $$v_1=w_1,\qquad v_k=w_k-\sum_{j<k}\frac{\langle w_k,v_j\rangle}{\langle v_j,v_j\rangle}v_j$$
> et $\operatorname{Span}\{v_1..v_k\}=\operatorname{Span}\{w_1..w_k\}$ à chaque étape. On normalise à la fin.

---

### Exercice 4 — QR, puis moindres carrés par QR `[HW11 Ex 3 et 4]`
- [ ] $A=\begin{pmatrix}2&3\\2&4\\1&1\end{pmatrix}$.
  a) Factoriser $A=QR$. b) En déduire la solution aux moindres carrés de $Ax=(0,0,1)^T$.

> [!tip]- Indice
> $R=Q^TA$, et les équations normales deviennent $Rx=Q^Tb$.

> [!success]- Correction détaillée — Exercice 4
> a) $q_1=\frac13(2,2,1)^T$. $\langle a_2,q_1\rangle=\frac{6+8+1}3=5$, $a_2-5q_1=\left(-\frac13,\frac23,-\frac23\right)^T$, déjà de norme 1.
> $$Q=\frac13\begin{pmatrix}2&-1\\2&2\\1&-2\end{pmatrix},\qquad R=\begin{pmatrix}3&5\\0&1\end{pmatrix}$$
> b) $Q^Tb=\left(\frac13,-\frac23\right)^T$ : $x_2=-\frac23$, puis $3x_1=\frac13+\frac{10}3$, $x_1=\frac{11}9$. $\hat x=\mathbf{\left(\tfrac{11}9,-\tfrac23\right)^T}$.

> [!abstract]- Théorie brute (Rappel de cours) — Factorisation QR
> $A$ ($m\times n$) à colonnes indépendantes : $A=QR$, $Q$ ($m\times n$) à colonnes orthonormées, $R=Q^TA$ triangulaire supérieure, diagonale $>0$. $Q^TQ=I_n$, mais $QQ^T\neq I_m$ si $m>n$.

---

### Exercice 5 — Équations normales `[HW11 Ex 4]`
- [ ] Résoudre aux moindres carrés $\begin{pmatrix}1&3\\1&-1\\1&1\end{pmatrix}x=\begin{pmatrix}5\\1\\0\end{pmatrix}$ et donner l'erreur $\|b-A\hat x\|$.

> [!tip]- Indice
> $A^TA\hat x=A^Tb$.

> [!success]- Correction détaillée — Exercice 5
> $A^TA=\begin{pmatrix}3&3\\3&11\end{pmatrix}$, $A^Tb=\begin{pmatrix}6\\14\end{pmatrix}$. Différence : $8x_2=8$, donc $\hat x=\mathbf{(1,1)^T}$.
> $A\hat x=(4,0,2)^T$, $b-A\hat x=(1,1,-2)^T$, erreur $\mathbf{\sqrt6}$. Vérif : ce résidu est orthogonal aux deux colonnes de $A$.

---

### Exercice 6 — Droite de régression `[HW11 Ex 5]`
- [ ] Points $(2,1),(5,2),(6,3),(8,3)$. Trouver la droite $y=ax+b$ au sens des moindres carrés.

> [!tip]- Indice
> Une ligne par point : $\begin{pmatrix}x_i&1\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=y_i$.

> [!success]- Correction détaillée — Exercice 6
> $\sum x_i=21$, $\sum x_i^2=129$, $\sum y_i=9$, $\sum x_iy_i=54$, $n=4$ :
> $$\begin{pmatrix}129&21\\21&4\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}54\\9\end{pmatrix}\Rightarrow a=\frac{4\cdot54-21\cdot9}{4\cdot129-21^2}=\frac{27}{75}=\frac9{25},\quad b=\frac{9-21a}{4}=\frac9{25}$$
> $$\mathbf{y=\tfrac9{25}(x+1)}$$
> Contrôle : la droite passe par le point moyen $\left(\frac{21}4,\frac94\right)$ : $\frac9{25}\cdot\frac{25}4=\frac94$.

> [!abstract]- Théorie brute (Rappel de cours) — Moindres carrés
> $\hat x$ minimise $\|Ax-b\|\iff A^TA\hat x=A^Tb$ (toujours compatible). Solution unique $\iff$ colonnes de $A$ indépendantes. $A\hat x=\operatorname{proj}_{\operatorname{Col}(A)}(b)$. Droite : matrice $\begin{pmatrix}x_i&1\end{pmatrix}$ ; parabole : $\begin{pmatrix}x_i^2&x_i&1\end{pmatrix}$.

---

### Exercice 7 — Preuves classiques (3 points à l'examen) `[HW10 Ex 7 et 8]`
- [ ]   a) Montrer $\operatorname{Ker}(A)=\operatorname{Ker}(A^TA)$, puis que $A^TA$ est inversible $\iff$ les colonnes de $A$ sont indépendantes.
  b) $U,V$ orthogonales $n\times n$ : montrer que $UV$ l'est.
  c) $\|u\|=1$ : montrer que $Q=I_n-2uu^T$ est orthogonale.
  d) $Q$ orthogonale, $\lambda$ valeur propre réelle : montrer $\lambda=\pm1$.

> [!tip]- Indice
> a) L'astuce est de multiplier à gauche par $x^T$. d) Prends la norme.

> [!success]- Correction détaillée — Exercice 7
> a) $\subseteq$ : $Ax=0\Rightarrow A^TAx=0$. $\supseteq$ : $A^TAx=0\Rightarrow x^TA^TAx=\|Ax\|^2=0\Rightarrow Ax=0$. Ensuite $A^TA$ est carrée, donc inversible $\iff\operatorname{Ker}(A^TA)=\{0\}\iff\operatorname{Ker}(A)=\{0\}\iff$ colonnes indépendantes. $\square$
>
> b) $(UV)^T(UV)=V^TU^TUV=V^TV=I$. $\square$
>
> c) $Q^T=Q$, donc $Q^TQ=(I-2uu^T)^2=I-4uu^T+4u(u^Tu)u^T=I$ car $u^Tu=1$. $\square$
>
> d) $Qx=\lambda x$, $x\neq0$. $\|Qx\|^2=x^TQ^TQx=\|x\|^2$ et $\|Qx\|^2=\lambda^2\|x\|^2$, donc $\lambda^2=1$. $\square$

---

### Exercice 8 — Vrai / Faux `[HW10 Ex 10, HW11 Ex 6 à 9]`
- [ ]   1. $\|cv\|=c\|v\|$.
  2. Un ensemble orthogonal de vecteurs **non nuls** est indépendant.
  3. $v\in W\cap W^\perp\Rightarrow v=0$.
  4. $\operatorname{proj}_W(y)$ dépend de la base choisie pour $W$.
  5. $U$ ($m\times n$) à colonnes orthonormées $\Rightarrow U^TUx=x$ pour tout $x\in\mathbb R^n$.
  6. $u\perp v\iff\|u+v\|^2=\|u\|^2+2\|u\|\|v\|+\|v\|^2$.
  7. $x\notin W\Rightarrow x-\operatorname{proj}_W(x)\neq0$.
  8. Si $z\perp w_1$ et $z\perp w_2$, alors $z\in\operatorname{Span}\{w_1,w_2\}^\perp$.
  9. $A=QR\Rightarrow Q^TA=R$.
  10. Une base formée de vecteurs deux à deux orthogonaux est une base orthonormée.

> [!tip]- Indice
> Pour 1 : et si $c<0$ ?

> [!success]- Correction détaillée — Exercice 8
> 1. **F** : $|c|\,\|v\|$. 2. **V**. 3. **V** : $\langle v,v\rangle=0$. 4. **F** : la projection est unique. 5. **V** : $U^TU=I_n$. 6. **F** : Pythagore, sans le terme du milieu. 7. **V** : sinon $x=\operatorname{proj}_W(x)\in W$. 8. **V** : linéarité. 9. **V** : $Q^TQ=I$. 10. **F** : il manque la norme 1.
