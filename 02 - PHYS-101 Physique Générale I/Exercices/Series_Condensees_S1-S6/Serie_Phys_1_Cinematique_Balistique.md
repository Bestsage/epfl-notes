---
title: "Module 1 — Cinématique & Balistique"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-2"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_2_Oscillateurs|Module 2 →]]

# Module 1 — Cinématique & Balistique

**Au planning :** fait · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** les bases de vecteurs.

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Géométrie vectorielle 3D : projection, aire & coplanarité | Bonus |
| 2 | Repère mobile orthonormé direct & formule de Poisson | Bonus |
| 3 | Point sur une roue en roulement sans glissement (Cycloïde) | Rapide |
| 4 | Cinématique du mécanisme Bielle–Manivelle–Piston | Rapide |
| 5 | Portée maximale & Double trajectoire balistique (« Boules de neige ») | Bonus |
| 6 | Expertise d'accident : freinage couplé à la balistique des débris | Rapide |
| 7 | Nageur traversant une rivière à profil parabolique (2 méthodes) | Bonus |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Géométrie vectorielle 3D : projection, aire & coplanarité `[Série 1 Ex 1 & Ex 2]`
- [x] **Partie A** `[Série 1 Ex 1]` — Dans un repère orthonormé direct $(O, \hat{1}, \hat{2}, \hat{3})$, on donne $A = (7, 4, 1)$ et $B = (-2, 5, 3)$. Déterminer :
  1. les normes des vecteurs $\vec{OA}$, $\vec{OB}$, $\vec{AB}$ et $\vec{OA} + \vec{OB}$ ;
  2. les angles $\widehat{AOB}$ et $\widehat{OAB}$ ;
  3. la projection orthogonale de $\vec{AB}$ sur $\vec{OA}$ ;
  4. l'aire du triangle $OAB$ et les coordonnées du point $D$ défini par $\vec{OD} = \vec{OA} \wedge \vec{AB}$.
- [x] **Partie B** `[Série 1 Ex 2]` — Vérifier que les quatre points $A = (4, 5, 1)$, $B = (3, 0, 1)$, $C = (3, 9, 4)$ et $D = (1, -1, 4)$ sont coplanaires.

> [!tip]- Indice
> Attention à l'orientation des vecteurs pour l'angle au sommet $A$ : $\widehat{OAB}$ est l'angle entre $\vec{AO} = -\vec{OA}$ et $\vec{AB}$. Pour la Partie B, quatre points sont coplanaires ssi le produit mixte $\det(\vec{AB}, \vec{AC}, \vec{AD})$ est nul.

> [!success]- Correction détaillée — Exercice 1
> **Partie A :**
> 1. **Normes** : Avec $\vec{AB} = \vec{OB} - \vec{OA} = (-9, 1, 2)^T$ et $\vec{OA} + \vec{OB} = (5, 9, 4)^T$ :
>    $$\|\vec{OA}\| = \sqrt{7^2 + 4^2 + 1^2} = \mathbf{\sqrt{66}} \approx 8.12, \qquad \|\vec{OB}\| = \sqrt{(-2)^2 + 5^2 + 3^2} = \mathbf{\sqrt{38}} \approx 6.16$$
>    $$\|\vec{AB}\| = \sqrt{(-9)^2 + 1^2 + 2^2} = \mathbf{\sqrt{86}} \approx 9.27, \qquad \|\vec{OA} + \vec{OB}\| = \sqrt{5^2 + 9^2 + 4^2} = \mathbf{\sqrt{122}} \approx 11.05$$
> 2. **Angles** :
>    - $\vec{OA} \cdot \vec{OB} = -14 + 20 + 3 = 9 \implies \widehat{AOB} = \arccos\!\left(\dfrac{9}{\sqrt{66 \cdot 38}}\right) \approx \arccos(0.1796) \approx \mathbf{1.39\text{ rad}}$ ($79.7^\circ$).
>    - $\vec{AO} \cdot \vec{AB} = (-7)(-9) + (-4)(1) + (-1)(2) = 57 \implies \widehat{OAB} = \arccos\!\left(\dfrac{57}{\sqrt{66 \cdot 86}}\right) \approx \arccos(0.7566) \approx \mathbf{0.71\text{ rad}}$ ($40.8^\circ$).
> 3. **Projection orthogonale de $\vec{AB}$ sur $\vec{OA}$** : Avec le vecteur unitaire $\widehat{OA} = \dfrac{1}{\sqrt{66}}\vec{OA}$ et $\vec{AB}\cdot\vec{OA} = -57$ :
>    $$\operatorname{proj}_{\vec{OA}}(\vec{AB}) = (\vec{AB}\cdot\widehat{OA})\,\widehat{OA} = \frac{-57}{66}\begin{pmatrix} 7 \\ 4 \\ 1 \end{pmatrix} = -\frac{19}{22}\begin{pmatrix} 7 \\ 4 \\ 1 \end{pmatrix} = \mathbf{\begin{pmatrix} -133/22 \\ -38/11 \\ -19/22 \end{pmatrix}}$$
> 4. **Aire & point $D$** : Par bilinéarité et $\vec{OA}\wedge\vec{OA} = \vec{0}$, on remarque que $\vec{OA} \wedge \vec{AB} = \vec{OA} \wedge (\vec{OB} - \vec{OA}) = \vec{OA} \wedge \vec{OB}$ :
>    $$\vec{OD} = \vec{OA} \wedge \vec{OB} = \begin{pmatrix} 7 \\ 4 \\ 1 \end{pmatrix} \wedge \begin{pmatrix} -2 \\ 5 \\ 3 \end{pmatrix} = \begin{pmatrix} 12 - 5 \\ -(21 + 2) \\ 35 + 8 \end{pmatrix} = \mathbf{\begin{pmatrix} 7 \\ -23 \\ 43 \end{pmatrix}}$$
>    D'où $D = (7, -23, 43)$, et l'aire du triangle $OAB$ vaut la moitié de la norme de ce produit vectoriel :
>    $$\mathcal{A}_{OAB} = \frac{1}{2}\|\vec{OA} \wedge \vec{OB}\| = \frac{1}{2}\sqrt{7^2 + (-23)^2 + 43^2} = \mathbf{\frac{\sqrt{2427}}{2} \approx 24.63}$$
>
> **Partie B :**
> On forme les trois vecteurs issus de $A$ :
> $$\vec{AB} = \begin{pmatrix} -1 \\ -5 \\ 0 \end{pmatrix}, \qquad \vec{AC} = \begin{pmatrix} -1 \\ 4 \\ 3 \end{pmatrix}, \qquad \vec{AD} = \begin{pmatrix} -3 \\ -6 \\ 3 \end{pmatrix}$$
> Le volume signé du parallélépipède construit sur ces trois vecteurs est donné par leur déterminant (développé selon la 3ᵉ ligne) :
> $$\det(\vec{AB}, \vec{AC}, \vec{AD}) = \begin{vmatrix} -1 & -1 & -3 \\ -5 & 4 & -6 \\ 0 & 3 & 3 \end{vmatrix} = -3\begin{vmatrix} -1 & -3 \\ -5 & -6 \end{vmatrix} + 3\begin{vmatrix} -1 & -1 \\ -5 & 4 \end{vmatrix} = -3(-9) + 3(-9) = \mathbf{0}$$
> Le volume est nul (on voit d'ailleurs que $\vec{AD} = 2\vec{AB} + \vec{AC}$) : les quatre points $A, B, C, D$ sont **coplanaires**.

> [!abstract]- Théorie brute (Rappel de cours) — Calcul vectoriel 3D
> Dans un repère orthonormé **direct** $(O, \hat{e}_1, \hat{e}_2, \hat{e}_3)$, soient $\vec{a} = (a_1, a_2, a_3)^T$, $\vec{b} = (b_1, b_2, b_3)^T$ et $\vec{c} = (c_1, c_2, c_3)^T$.
> - **Vecteur entre deux points & relation de Chasles** : $\vec{AB} = \vec{OB} - \vec{OA}$, et $\vec{AC} = \vec{AB} + \vec{BC}$.
> - **Produit scalaire, norme & angle géométrique $\alpha \in [0, \pi]$** :
>   $$\vec{a} \cdot \vec{b} = a_1 b_1 + a_2 b_2 + a_3 b_3 = \|\vec{a}\|\,\|\vec{b}\|\cos\alpha, \qquad \|\vec{a}\| = \sqrt{\vec{a}\cdot\vec{a}} = \sqrt{a_1^2 + a_2^2 + a_3^2}$$
>   $$\alpha = \arccos\!\left(\frac{\vec{a}\cdot\vec{b}}{\|\vec{a}\|\,\|\vec{b}\|}\right) \quad \text{(les deux vecteurs doivent partir du même sommet !)}$$
> - **Vecteur unitaire & projection orthogonale de $\vec{u}$ sur $\vec{v} \neq \vec{0}$** :
>   $$\hat{v} = \frac{\vec{v}}{\|\vec{v}\|}, \qquad \operatorname{proj}_{\vec{v}}(\vec{u}) = (\vec{u}\cdot\hat{v})\,\hat{v} = \frac{\vec{u}\cdot\vec{v}}{\|\vec{v}\|^2}\,\vec{v}$$
> - **Produit vectoriel & aires** : vecteur orthogonal à $\vec{a}$ et $\vec{b}$ tel que $(\vec{a}, \vec{b}, \vec{a}\wedge\vec{b})$ soit direct :
>   $$\vec{a} \wedge \vec{b} = \begin{vmatrix} \hat{e}_1 & \hat{e}_2 & \hat{e}_3 \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix} = \begin{pmatrix} a_2 b_3 - a_3 b_2 \\ -(a_1 b_3 - a_3 b_1) \\ a_1 b_2 - a_2 b_1 \end{pmatrix}, \qquad \|\vec{a}\wedge\vec{b}\| = \|\vec{a}\|\,\|\vec{b}\|\,|\sin\alpha|$$
>   *Propriétés* : antisymétrique ($\vec{b}\wedge\vec{a} = -\vec{a}\wedge\vec{b}$, $\vec{a}\wedge\vec{a} = \vec{0}$), bilinéaire. $\|\vec{a}\wedge\vec{b}\|$ est l'aire du parallélogramme engendré par $(\vec{a}, \vec{b})$, donc l'**aire d'un triangle** $OAB$ vaut $\mathcal{A}_{OAB} = \frac{1}{2}\|\vec{OA}\wedge\vec{OB}\|$.
> - **Produit mixte, volume & coplanarité** :
>   $$(\vec{a} \wedge \vec{b}) \cdot \vec{c} = \det(\vec{a}, \vec{b}, \vec{c}) = \begin{vmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{vmatrix}$$
>   Sa valeur absolue donne le volume du parallélépipède construit sur $(\vec{a}, \vec{b}, \vec{c})$. Quatre points $A, B, C, D$ sont **coplanaires** $\iff \det(\vec{AB}, \vec{AC}, \vec{AD}) = 0$.

---

### Exercice 2 — Repère mobile orthonormé direct & formule de Poisson `[Série 1 Ex 4]`
- [x] Soit $(O, \hat{x}(t), \hat{y}(t), \hat{z}(t))$ un repère droit (trièdre orthonormé direct) dont l'orientation évolue de façon dérivable au cours du temps.
  1. Établir les **six conditions différentielles** que doivent vérifier $\dot{\hat{x}}$, $\dot{\hat{y}}$ et $\dot{\hat{z}}$ pour que le repère demeure orthonormé au cours du temps.
  2. Montrer que ces six conditions sont automatiquement satisfaites s'il existe un vecteur vitesse angulaire instantanée $\vec{\omega}(t)$ tel que :
     $$\dot{\hat{x}} = \vec{\omega} \wedge \hat{x}, \qquad \dot{\hat{y}} = \vec{\omega} \wedge \hat{y}, \qquad \dot{\hat{z}} = \vec{\omega} \wedge \hat{z}$$

> [!tip]- Indice
> Dérive les relations de norme ($\hat{e}_i \cdot \hat{e}_i = 1$) et d'orthogonalité ($\hat{e}_i \cdot \hat{e}_j = 0$) avec la règle de Leibniz, puis utilise les propriétés du produit mixte $(\vec{u} \wedge \vec{v})\cdot\vec{w} = \det(\vec{u}, \vec{v}, \vec{w})$.

> [!success]- Correction détaillée — Exercice 2
> 1. **Six conditions différentielles** :
>    - *Conservation de la norme unitaire* : $\hat{x}\cdot\hat{x} = 1 \implies \dfrac{d}{dt}(\hat{x}\cdot\hat{x}) = 2\,\hat{x}\cdot\dot{\hat{x}} = 0$. On obtient 3 conditions (chaque dérivée est orthogonale à son vecteur) :
>      $$\hat{x}\cdot\dot{\hat{x}} = 0, \qquad \hat{y}\cdot\dot{\hat{y}} = 0, \qquad \hat{z}\cdot\dot{\hat{z}} = 0$$
>    - *Conservation de l'orthogonalité mutuelle* : $\hat{x}\cdot\hat{y} = 0 \implies \dfrac{d}{dt}(\hat{x}\cdot\hat{y}) = \dot{\hat{x}}\cdot\hat{y} + \hat{x}\cdot\dot{\hat{y}} = 0$. On obtient 3 conditions d'antisymétrie :
>      $$\dot{\hat{x}}\cdot\hat{y} + \hat{x}\cdot\dot{\hat{y}} = 0, \qquad \dot{\hat{x}}\cdot\hat{z} + \hat{x}\cdot\dot{\hat{z}} = 0, \qquad \dot{\hat{y}}\cdot\hat{z} + \hat{y}\cdot\dot{\hat{z}} = 0$$
> 2. **Vérification avec les formules de Poisson** :
>    - Pour la norme : $\hat{x}\cdot\dot{\hat{x}} = \hat{x}\cdot(\vec{\omega}\wedge\hat{x}) = \det(\hat{x}, \vec{\omega}, \hat{x}) = 0$ (déterminant ayant deux colonnes identiques ; idem pour $\hat{y}$ et $\hat{z}$).
>    - Pour l'orthogonalité : en utilisant l'antisymétrie du déterminant par échange de deux colonnes ($\det(\vec{\omega}, \hat{y}, \hat{x}) = -\det(\vec{\omega}, \hat{x}, \hat{y})$) :
>      $$\dot{\hat{x}}\cdot\hat{y} + \hat{x}\cdot\dot{\hat{y}} = (\vec{\omega}\wedge\hat{x})\cdot\hat{y} + (\vec{\omega}\wedge\hat{y})\cdot\hat{x} = \det(\vec{\omega}, \hat{x}, \hat{y}) + \det(\vec{\omega}, \hat{y}, \hat{x}) = 0$$
>      (et de même pour les paires $(\hat{x},\hat{z})$ et $(\hat{y},\hat{z})$). Par continuité du déterminant $\det(\hat{x}, \hat{y}, \hat{z}) = +1$, le repère reste orthonormé **direct** à tout instant.

> [!abstract]- Théorie brute (Rappel de cours) — Trièdre mobile, règle de Leibniz & Formule de Poisson
> - **Trièdre orthonormé direct $(O, \hat{e}_1, \hat{e}_2, \hat{e}_3)$** : caractérisé par les 6 relations algébriques $\hat{e}_i \cdot \hat{e}_j = \delta_{ij}$ ($1$ si $i=j$, $0$ si $i \neq j$) et l'orientation directe $\det(\hat{e}_1, \hat{e}_2, \hat{e}_3) = +1$ (soit $\hat{e}_1 \wedge \hat{e}_2 = \hat{e}_3$ par permutation circulaire).
> - **Règle de Leibniz pour la dérivation des produits vectoriels / scalaires** :
>   $$\frac{d}{dt}\big(\vec{u}(t) \cdot \vec{v}(t)\big) = \dot{\vec{u}}\cdot\vec{v} + \vec{u}\cdot\dot{\vec{v}}, \qquad \frac{d}{dt}\big(\vec{u}(t) \wedge \vec{v}(t)\big) = \dot{\vec{u}}\wedge\vec{v} + \vec{u}\wedge\dot{\vec{v}}$$
>   *Conséquence fondamentale* : si $\|\vec{u}(t)\| = \text{cste}$, alors $\vec{u}\cdot\dot{\vec{u}} = 0$ ($\dot{\vec{u}}$ est toujours orthogonal à $\vec{u}$).
> - **Propriétés du produit mixte (déterminant $3 \times 3$)** :
>   - Invariance par permutation circulaire : $(\vec{a}\wedge\vec{b})\cdot\vec{c} = (\vec{b}\wedge\vec{c})\cdot\vec{a} = (\vec{c}\wedge\vec{a})\cdot\vec{b}$.
>   - Antisymétrie : échanger deux vecteurs change le signe du déterminant ; si deux vecteurs sont égaux (ou colinéaires), le produit mixte est nul.
> - **Théorème / Formules de Poisson** : pour tout repère orthonormé mobile $(\hat{e}_1(t), \hat{e}_2(t), \hat{e}_3(t))$, il existe un unique vecteur vitesse angulaire instantanée $\vec{\omega}(t)$ tel que :
>   $$\frac{d\hat{e}_i}{dt} = \vec{\omega} \wedge \hat{e}_i \qquad (i = 1, 2, 3)$$
>   Pour dériver un vecteur quelconque $\vec{u}(t) = \sum_{i=1}^3 u_i(t)\hat{e}_i(t)$ par rapport au référentiel fixe :
>   $$\left.\frac{d\vec{u}}{dt}\right|_{\text{fixe}} = \sum_{i=1}^3 \dot{u}_i\hat{e}_i + \sum_{i=1}^3 u_i\frac{d\hat{e}_i}{dt} = \left.\frac{d\vec{u}}{dt}\right|_{\text{mobile}} + \vec{\omega} \wedge \vec{u}$$

---

### Exercice 3 — Point sur une roue en roulement sans glissement (Cycloïde) `[Série 1 Ex 5]`
- [x] Une roue de rayon $R$ et d'axe $A$ roule sans glisser vers la droite sur un sol horizontal $Ox$ ($Oy$ vertical ascendant). On suit un point $P$ de sa circonférence, en prenant l'origine $O(0,0)$ au point où $P$ est en contact avec le sol à $\varphi = 0$ ($\varphi$ étant l'angle de rotation horaire de la roue).

![[phys101_sc1_roue_enonce.png|300]]

  a) Exprimer les coordonnées cartésiennes de $A(\varphi)$ puis de $P(\varphi)$.
  b) Montrer rigoureusement (via un développement limité pour $\varphi \ll 1$) que $P$ quitte le sol selon un mouvement purement **vertical**.
  c) Identifier les points caractéristiques pour $\varphi \in \{0, \frac{\pi}{2}, \pi, 2\pi\}$ et qualifier la trajectoire.

> [!tip]- Indice
> Sans glissement, la distance parcourue par le centre $A$ vaut la longueur d'arc déroulée $x_A = R\varphi$. Décompose $\vec{OP} = \vec{OA} + \vec{AP}$.

> [!success]- Correction détaillée — Exercice 3
> a) **Positions de $A$ et $P$** :
>    Lorsque la roue a tourné d'un angle horaire $\varphi$, le centre $A$ a avancé de $R\varphi$ à hauteur constante $R$, et le rayon $\vec{AP}$ a tourné d'un angle $\varphi$ depuis la verticale descendante $(0, -R)^T$ vers l'arrière :
>    $$\vec{OA}(\varphi) = \begin{pmatrix} R\varphi \\ R \end{pmatrix}, \qquad \vec{OP}(\varphi) = \vec{OA} + \vec{AP} = \begin{pmatrix} R\varphi \\ R \end{pmatrix} + \begin{pmatrix} -R\sin\varphi \\ -R\cos\varphi \end{pmatrix} = \mathbf{\begin{pmatrix} R(\varphi - \sin\varphi) \\ R(1 - \cos\varphi) \end{pmatrix}}$$
> b) **Décollage vertical près du contact ($\varphi \to 0^+$)** :
>    On dérive par rapport au paramètre $\varphi$ :
>    $$\frac{dx_P}{d\varphi} = R(1 - \cos\varphi), \qquad \frac{dy_P}{d\varphi} = R\sin\varphi$$
>    Pour $\varphi \ll 1$, $\sin\varphi \simeq \varphi$ et $\cos\varphi \simeq 1$ (ou $1 - \cos\varphi \simeq \frac{\varphi^2}{2}$), ce qui donne au premier ordre :
>    $$\frac{dx_P}{d\varphi} \simeq 0 \quad \left(\text{ordre } \varphi^2\right), \qquad \frac{dy_P}{d\varphi} \simeq R\varphi > 0 \quad \left(\text{ordre } \varphi\right)$$
>    La pente de la tangente vaut $\dfrac{dy_P}{dx_P} = \dfrac{\sin\varphi}{1 - \cos\varphi} \simeq \dfrac{2}{\varphi} \xrightarrow[\varphi \to 0^+]{} +\infty$ : le point $P$ s'arrête instantanément au contact ($\vec{v}_P(0) = \vec{0}$) et redécolle **verticalement**.
> c) **Points caractéristiques** : $\varphi = 0 \mapsto (0, 0)$ (point de rebroussement au sol) ; $\varphi = \frac{\pi}{2} \mapsto R(\frac{\pi}{2} - 1,\; 1)$ ; $\varphi = \pi \mapsto (\pi R,\; 2R)$ (sommet, vitesse horizontale doublée $2R\dot{\varphi}$) ; $\varphi = 2\pi \mapsto (2\pi R,\; 0)$ (nouveau contact au sol). La courbe décrite est une **cycloïde**.
>
> ![[phys101_sc1_roue_cycloide.png|500]]

> [!abstract]- Théorie brute (Rappel de cours) — Cinématique paramétrique, Roulement & Développements limités
> - **Décomposition vectorielle d'un point d'un solide en mouvement plan** :
>   Pour suivre un point $P$ lié à un corps dont le centre (ou axe) $A$ se translate et qui tourne d'un angle $\varphi(t)$, on décompose toujours par Chasles depuis l'origine fixe $O$ :
>   $$\vec{OP}(t) = \vec{OA}(t) + \vec{AP}(t)$$
> - **Condition géométrique de Roulement Sans Glissement (RSG) d'une roue de rayon $R$ sur un axe fixe** :
>   La longueur parcourue par l'axe $A$ parallèlement au sol est égale à la longueur d'arc déroulée sur la jante :
>   $$\Delta x_A = R\,\Delta\varphi \implies \dot{x}_A = R\dot{\varphi}$$
>   Au point géométrique $C$ actuellement en contact avec le sol fixe, la vitesse instantanée du point matériel de la roue est **nulle** ($\vec{v}_C = \vec{0}$).
> - **Vecteur vitesse et tangente à une courbe paramétrée $\vec{OP}(\varphi) = (x(\varphi), y(\varphi))^T$** :
>   $$\vec{v}_P(t) = \frac{d\vec{OP}}{dt} = \frac{d\vec{OP}}{d\varphi}\,\dot{\varphi} = \dot{\varphi}\begin{pmatrix} x'(\varphi) \\ y'(\varphi) \end{pmatrix}$$
>   La direction tangente à la trajectoire est portée par $(x'(\varphi), y'(\varphi))^T$ (ou le premier terme non nul du développement limité si $x'(\varphi_0) = y'(\varphi_0) = 0$ en un point de rebroussement).
> - **Développements limités trigonométriques autour de $\varphi = 0$ ($\varphi \ll 1$, en radians !)** :
>   $$\sin\varphi = \varphi - \frac{\varphi^3}{6} + \mathcal{O}(\varphi^5), \qquad \cos\varphi = 1 - \frac{\varphi^2}{2} + \mathcal{O}(\varphi^4), \qquad 1 - \cos\varphi \simeq \frac{\varphi^2}{2}$$

---

### Exercice 4 — Cinématique du mécanisme Bielle–Manivelle–Piston `[Série 1 Ex 6]`
- [x] Une roue de centre $O(0,0)$ et de rayon $R$ entraîne une bielle rigide $AB$ de longueur $L$ ($L > R$). L'articulation $A$ est sur la circonférence de la roue à l'angle polaire $\theta(t)$ par rapport à l'axe horizontal $Ox$, et l'articulation $B$ entraîne un piston astreint à coulisser sur l'axe $Ox$ ($x_B > 0$). Soit $C$ un point de la bielle situé à la distance $d$ de $A$.
  1. Exprimer le vecteur position $\vec{OC}(\theta)$ en fonction de $\theta$, $R$, $L$ et $d$.
  2. Déterminer le vecteur vitesse $\vec{v}_C = \dot{\vec{OC}}$ en fonction de $\theta$ et $\dot{\theta}$ *(valeurs numériques de référence : $R = 1$, $L = 5.8$, $d = 0.1$)*.

![[phys101_sc1_bielle_piston.png|540]]

> [!tip]- Indice
> Écris d'abord $\vec{OC} = \left(1 - \frac{d}{L}\right)\vec{OA} + \frac{d}{L}\vec{OB}$, puis détermine l'abscisse $x_B(\theta)$ du piston à l'aide de la contrainte géométrique $\|\vec{OB} - \vec{OA}\|^2 = L^2$.

> [!success]- Correction détaillée — Exercice 4
> 1. **Position de $C$ en fonction de $\theta$** :
>    Dans le repère $(O, \hat{x}, \hat{y})$, $\vec{OA} = \begin{pmatrix} R\cos\theta \\ R\sin\theta \end{pmatrix}$ et $\vec{OB} = \begin{pmatrix} x_B \\ 0 \end{pmatrix}$. Comme $\vec{AC} = \dfrac{d}{L}\vec{AB} = \dfrac{d}{L}(\vec{OB} - \vec{OA})$, on a :
>    $$\vec{OC} = \vec{OA} + \vec{AC} = \left(1 - \frac{d}{L}\right)\begin{pmatrix} R\cos\theta \\ R\sin\theta \end{pmatrix} + \frac{d}{L}\begin{pmatrix} x_B \\ 0 \end{pmatrix}$$
>    La rigidité de la bielle impose $\|\vec{AB}\|^2 = L^2$, soit :
>    $$(x_B - R\cos\theta)^2 + (-R\sin\theta)^2 = L^2 \iff x_B^2 - 2R\cos\theta\,x_B + R^2 - L^2 = 0$$
>    En retenant la racine correspondant au piston situé à droite de la roue ($x_B > 0$) :
>    $$x_B(\theta) = R\cos\theta + \sqrt{L^2 - R^2\sin^2\theta}$$
>    D'où la position exacte de $C$ :
>    $$\vec{OC}(\theta) = \mathbf{\begin{pmatrix} R\cos\theta + \dfrac{d}{L}\sqrt{L^2 - R^2\sin^2\theta} \\[8pt] \left(1 - \dfrac{d}{L}\right)R\sin\theta \end{pmatrix}}$$
>    *(Numériquement pour $R=1, L=5.8, d=0.1$ : $x_C(\theta) = \cos\theta + \frac{1}{58}\sqrt{33.64 - \sin^2\theta}$ et $y_C(\theta) = \frac{57}{58}\sin\theta$.)*
>
> 2. **Vitesse du point $C$** :
>    En dérivant par rapport au temps avec $\dot{x}_B = \left(-R\sin\theta - \dfrac{R^2\sin\theta\cos\theta}{\sqrt{L^2 - R^2\sin^2\theta}}\right)\dot{\theta}$ :
>    $$\vec{v}_C(t) = \dot{\vec{OC}} = \dot{\theta}\mathbf{\begin{pmatrix} -R\sin\theta - \dfrac{d}{L}\,\dfrac{R^2\sin\theta\cos\theta}{\sqrt{L^2 - R^2\sin^2\theta}} \\[10pt] \left(1 - \dfrac{d}{L}\right)R\cos\theta \end{pmatrix}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Cinématique des mécanismes à contraintes géométriques
> - **Méthode générale pour un mécanisme articulé (bielle, manivelle, coulisseau)** :
>   1. Fixer un repère cartésien $(O, \hat{x}, \hat{y})$ lié au bâti immobile ($d\hat{x}/dt = d\hat{y}/dt = \vec{0}$).
>   2. Exprimer les positions des articulations en fonction du (ou des) paramètre(s) de liberté $\theta(t)$ et des coordonnées inconnues (ex. $\vec{OA} = (R\cos\theta, R\sin\theta)^T$, $\vec{OB} = (x_B, 0)^T$).
>   3. Traduire chaque barre rigide de longueur $L$ par la **contrainte de distance euclidienne** :
>      $$\|\vec{AB}\|^2 = (\vec{OB} - \vec{OA})\cdot(\vec{OB} - \vec{OA}) = L^2$$
>      qui fournit une équation du 2nd degré $a x_B^2 + b x_B + c = 0 \implies x_B = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ (choisir le signe physiquement conforme à la géométrie du montage).
>   4. **Interpolation barycentrique d'un point $C$ aligné sur un segment rigide $[AB]$** (à distance $d$ de $A$, avec $\|\vec{AB}\| = L$) :
>      $$\vec{AC} = \frac{d}{L}\vec{AB} \implies \vec{OC} = \vec{OA} + \frac{d}{L}(\vec{OB} - \vec{OA}) = \left(1 - \frac{d}{L}\right)\vec{OA} + \frac{d}{L}\vec{OB}$$
> - **Dérivation temporelle par la règle de la chaîne (fonctions composées de $\theta(t)$)** :
>   $$\frac{d}{dt}f\big(\theta(t)\big) = f'(\theta)\,\dot{\theta}, \qquad \frac{d}{dt}(\cos\theta) = -\dot{\theta}\sin\theta, \qquad \frac{d}{dt}(\sin\theta) = \dot{\theta}\cos\theta, \qquad \frac{d}{dt}\sqrt{\gamma(t)} = \frac{\dot{\gamma}(t)}{2\sqrt{\gamma(t)}}$$

---

### Exercice 5 — Portée maximale & Double trajectoire balistique (« Boules de neige ») `[Série 2 Ex 1 & Ex 2]`
- [x] Deux étudiants distants de $D = 25\text{ m}$ sur un terrain horizontal se lancent des boules de neige depuis le sol avec la même vitesse initiale $v_0 = 20\text{ m/s}$ (on néglige la résistance de l'air, $g = 9.81\text{ m/s}^2$). Pour surprendre son ami, le premier étudiant lance une première boule en cloche (angle $\theta_2$) pour faire diversion, puis attend un intervalle $\Delta t$ avant d'en lancer une seconde en tir tendu (angle $\theta_1 < \theta_2$) afin que les **deux boules percutent la cible simultanément**.
  a) Établir les équations horaires $(x(t), y(t))$, l'expression de la portée $x(\theta)$, et en déduire l'angle $\theta^*$ maximisant la portée ainsi que la distance maximale atteignable $x_{\max}$.
  b) Déterminer analytiquement puis numériquement les deux angles de tir $\theta_1$ et $\theta_2$ permettant d'atteindre la distance $D$.
  c) Calculer le temps d'attente $\Delta t$ entre les deux lancers.

![[phys101_sc1_balistique_portee.png|300]]

> [!tip]- Indice
> Élimine le temps de vol $t_i = \frac{D}{v_0\cos\theta}$ dans $y(t_i) = 0$ et utilise l'identité $2\sin\theta\cos\theta = \sin(2\theta)$ ainsi que $\sin(\pi - 2\theta) = \sin(2\theta)$.

> [!success]- Correction détaillée — Exercice 5
> a) **Équations horaires & portée maximale** :
>    Dans le référentiel terrestre galiléen $(O, \hat{e}_x, \hat{e}_y)$ avec $m\vec{a} = -mg\hat{e}_y$, $(x(0), y(0)) = (0,0)$ et $\dot{\vec{r}}(0) = (v_0\cos\theta, v_0\sin\theta)^T$ :
>    $$\begin{cases} \ddot{x} = 0 \\ \ddot{y} = -g \end{cases} \implies \begin{cases} x(t) = (v_0\cos\theta)\,t \\ y(t) = -\frac{1}{2}gt^2 + (v_0\sin\theta)\,t \end{cases}$$
>    L'impact au sol ($y(t_i) = 0$, $t_i > 0$) a lieu à $t_i = \dfrac{2v_0\sin\theta}{g}$, ce qui donne la portée :
>    $$x(\theta) = \frac{2v_0^2}{g}\sin\theta\cos\theta = \frac{v_0^2}{g}\sin(2\theta)$$
>    On a $\dfrac{dx}{d\theta} = \dfrac{2v_0^2}{g}\cos(2\theta) = 0 \implies \mathbf{\theta^* = \dfrac{\pi}{4}}$ ($45^\circ$), pour une portée maximale $x_{\max} = \dfrac{v_0^2}{g} \approx 40.77\text{ m}$ ($> D = 25\text{ m}$, cible atteignable).
>
> b) **Deux angles de tir pour $x(\theta) = D$** :
>    $$\sin(2\theta) = \frac{gD}{v_0^2} \implies \begin{cases} \theta_1 = \dfrac{1}{2}\arcsin\!\left(\dfrac{gD}{v_0^2}\right) \\[8pt] \theta_2 = \dfrac{\pi}{2} - \theta_1 = \dfrac{\pi}{2} - \dfrac{1}{2}\arcsin\!\left(\dfrac{gD}{v_0^2}\right) \end{cases}$$
>    *Application numérique* : $\dfrac{gD}{v_0^2} = \dfrac{9.81 \times 25}{400} = 0.6131 \implies \mathbf{\theta_1 \approx 18.9^\circ}$ et $\mathbf{\theta_2 \approx 71.1^\circ}$.
>
> c) **Délai d'attente $\Delta t$** :
>    Les temps de vol respectifs valent $t_{1,2} = \dfrac{D}{v_0\cos\theta_{1,2}}$, soit $t_1 \approx 1.32\text{ s}$ et $t_2 \approx 3.86\text{ s}$. Il faut donc attendre :
>    $$\Delta t = t_2 - t_1 = \frac{D}{v_0}\left(\frac{1}{\cos\theta_2} - \frac{1}{\cos\theta_1}\right) \approx 3.86 - 1.32 = \mathbf{2.54\text{ s}}$$
>
> ![[phys101_sc1_boules_neige.png|420]]

> [!abstract]- Théorie brute (Rappel de cours) — Méthode en 7 étapes & Balistique dans le vide
> - **Canevas universel en 7 étapes (Dr. Müllhaupt)** : (1) Référentiel galiléen & repère + schéma $\to$ (2) Coordonnées & contraintes $\to$ (3) Bilan des forces $\to$ (4) 2ᵉ loi de Newton $\sum\vec{F}_{\text{ext}} = m\vec{a}$ $\to$ (5) Projection & équations du mouvement (EDM) $\to$ (6) Intégration avec les conditions initiales $\to$ (7) Exploitation des équations horaires.
> - **Balistique sans frottement dans un champ de pesanteur uniforme $\vec{g} = -g\hat{e}_y$** :
>   Avec $(x(0), y(0)) = (x_0, y_0)$ et $\vec{v}(0) = (v_0\cos\theta, v_0\sin\theta)^T$ :
>   $$\begin{cases} \ddot{x} = 0 \\ \ddot{y} = -g \end{cases} \implies \begin{cases} \dot{x}(t) = v_0\cos\theta \\ \dot{y}(t) = -gt + v_0\sin\theta \end{cases} \implies \begin{cases} x(t) = (v_0\cos\theta)\,t + x_0 \\ y(t) = -\frac{1}{2}gt^2 + (v_0\sin\theta)\,t + y_0 \end{cases}$$
> - **Équation cartésienne de la parabole de tir** (en éliminant $t = \dfrac{x - x_0}{v_0\cos\theta}$ et utilisant $\dfrac{1}{\cos^2\theta} = 1 + \tan^2\theta$) :
>   $$y(x) = y_0 + (x - x_0)\tan\theta - \frac{g(x - x_0)^2}{2v_0^2\cos^2\theta} = y_0 + (x - x_0)\tan\theta - \frac{g(x - x_0)^2}{2v_0^2}\big(1 + \tan^2\theta\big)$$
>   C'est une équation du **2nd degré en $\tan\theta$** : toute cible située à l'intérieur de la parabole de sûreté est atteignable par **deux trajectoires** (tir tendu $\theta_1$ et tir en cloche $\theta_2$).
> - **Cas d'un sol horizontal ($y_f = y_0 = 0$) & identités trigonométriques utiles** :
>   $$2\sin\theta\cos\theta = \sin(2\theta) \implies D(\theta) = \frac{v_0^2}{g}\sin(2\theta) \le D_{\max} = \frac{v_0^2}{g} \quad \left(\text{atteint pour }\theta^* = \frac{\pi}{4}\right)$$
>   Comme $\sin(\pi - 2\theta) = \sin(2\theta)$, les deux angles solutions sur sol plat sont complémentaires : $\theta_2 = \dfrac{\pi}{2} - \theta_1$.

---

### Exercice 6 — Expertise d'accident : freinage couplé à la balistique des débris `[Série 2 Ex 3]`
- [x] Un accident survient dans une rue de Lausanne limitée à $50\text{ km/h}$ : une voiture renverse un piéton sur chaussée sèche. L'enquêteur relève :
  - des traces de freinage rectilignes de longueur totale $L = 60\text{ m}$, débutant $d = 15\text{ m}$ **avant** l'axe central d'un passage piéton de largeur $4\text{ m}$ ;
  - des débris de phares projetés jusqu'à une distance maximale $d = 15\text{ m}$ **après** l'axe du passage piéton ;
  - les phares sont situés à une hauteur $h = 1\text{ m}$ du sol (rupture instantanée sans explosion lors de l'impact, vol libre ensuite) ;
  - la décélération maximale de la voiture est constante et vaut $a = 5.2\text{ m/s}^2$.
  Déterminer la **vitesse initiale** $v_0$ du véhicule au début du freinage, la **position exacte** $x_c$ du piéton lors du choc par rapport au passage piéton, et établir les responsabilités.

> [!tip]- Indice
> Place l'origine $x = 0$ sur l'axe du passage piéton (le passage couvre donc $[-2\text{ m}, +2\text{ m}]$). Calcule d'abord $v_0$ et la durée totale de freinage $t_f$, puis relie l'instant du choc $t_c$ à la portée horizontale $v(t_c)\Delta t$ des débris en chute libre depuis la hauteur $h$.

> [!success]- Correction détaillée — Exercice 6
> ![[phys101_sc1_accident_route.png|540]]
>
> 1. **Analyse des traces de freinage (vitesse initiale du véhicule)** :
>    Avec l'origine $O$ au centre du passage piéton, la voiture commence à freiner à $t = 0$ en $x(0) = -d$ avec la vitesse $v_0$, et s'arrête à $t = t_f$ en $x(t_f) = L - d$ avec $\dot{x}(t_f) = 0$ :
>    $$\ddot{x} = -a \implies \dot{x}(t) = v_0 - at, \qquad x(t) = -\frac{1}{2}at^2 + v_0 t - d$$
>    À l'arrêt ($t = t_f$) : $v_0 = at_f$ et $L = -\frac{1}{2}at_f^2 + (at_f)t_f = \frac{1}{2}at_f^2$, d'où :
>    $$v_0 = \sqrt{2La} = \sqrt{2 \times 60 \times 5.2} = \sqrt{624} \approx \mathbf{25.0\text{ m/s} = 90\text{ km/h}}, \qquad t_f = \sqrt{\frac{2L}{a}} \approx 4.80\text{ s}$$
>    $\implies$ **L'automobiliste est en grand excès de vitesse** ($90\text{ km/h}$ au lieu de $50\text{ km/h}$).
>
> 2. **Balistique des débris de phare (instant et lieu de l'impact)** :
>
> ![[phys101_sc1_accident_debris.png|480]]
>
>    Soit $t_c \in [0, t_f]$ l'instant du choc : le véhicule est en $x_c = -\frac{1}{2}at_c^2 + v_0 t_c - d$ à la vitesse $v_c = v_0 - at_c$. Les débris les plus rapides partent horizontalement de $(x_c, h)$ avec la vitesse initiale $(v_c, 0)$. Pour $t' = t - t_c \ge 0$ :
>    $$z(t') = h - \frac{1}{2}g t'^2 = 0 \implies \Delta t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2}{9.81}} \approx 0.4515\text{ s}$$
>    Durant ce vol $\Delta t$, les débris atteignent l'abscisse maximale $x_{\text{débris}} = +d$, soit :
>    $$d = x_c + v_c\Delta t = \left(-\frac{1}{2}at_c^2 + v_0 t_c - d\right) + (v_0 - at_c)\Delta t$$
>    On obtient l'équation du second degré en $t_c$ :
>    $$t_c^2 - 2\left(\frac{v_0}{a} - \Delta t\right)t_c + \frac{2}{a}\big(2d - v_0\Delta t\big) = 0$$
>    Les racines valent $t_c = \left(\frac{v_0}{a} - \Delta t\right) \pm \sqrt{\left(\frac{v_0}{a} - \Delta t\right)^2 - \frac{2}{a}(2d - v_0\Delta t)}$. Or $\frac{v_0}{a} = t_f$, et numériquement $\sqrt{(\dots)} \approx 3.42\text{ s} > \Delta t \approx 0.45\text{ s}$ : la racine avec le signe $+$ donnerait $t_c > t_f$ (choc après l'arrêt complet de la voiture, impossible par **causalité** !). On retient donc la racine avec le signe $-$ :
>    $$t_c = (4.804 - 0.4515) - 3.423 \approx \mathbf{0.93\text{ s}} \implies x_c = -\frac{1}{2}(5.2)(0.93)^2 + 24.98(0.93) - 15 \approx \mathbf{+6.0\text{ m}}$$
>    **Conclusion sur les responsabilités** : Le passage piéton s'étend de $-2\text{ m}$ à $+2\text{ m}$. À $x_c \approx +6.0\text{ m}$, **le piéton traversait $4\text{ m}$ en dehors du passage piéton**, tandis que **le conducteur roulait à $90\text{ km/h}$** au lieu de $50\text{ km/h}$ (les torts sont partagés).

> [!abstract]- Théorie brute (Rappel de cours) — Mouvements par morceaux, MRUA & Raccordement cinématique
> - **Mouvement Rectiligne Uniformément Accéléré / Décéléré (MRUA, $\ddot{x} = a_0 = \text{cste}$)** :
>   $$\dot{x}(t) = a_0(t - t_0) + v_0, \qquad x(t) = \frac{1}{2}a_0(t - t_0)^2 + v_0(t - t_0) + x_0$$
>   *Relation indépendante du temps (Torricelli)* : en éliminant $(t - t_0) = \dfrac{v - v_0}{a_0}$, on obtient directement :
>   $$v^2 - v_0^2 = 2 a_0 (x - x_0)$$
>   (En particulier, pour un freinage jusqu'à l'arrêt $v = 0$ avec $a_0 = -a < 0$ sur une distance $L$ : $v_0 = \sqrt{2aL}$ et durée $t_f = \frac{v_0}{a} = \sqrt{\frac{2L}{a}}$.)
> - **Raccordement de deux phases cinématiques à un instant inconnu $t_c$** :
>   Lorsqu'un fragment se détache sans explosion d'un corps en mouvement à l'instant $t = t_c$, la **continuité de la position et de la vitesse** fournit les conditions initiales de la 2ᵉ phase (en posant le temps local $t' = t - t_c \ge 0$) :
>   $$\vec{r}_2(t'=0) = \vec{r}_1(t_c), \qquad \vec{v}_2(t'=0) = \vec{v}_1(t_c)$$
> - **Sélection physique des racines (Principe de causalité)** :
>   Une équation algébrique issue de paraboles prolongées mathématiquement au-delà de leur domaine de validité (ex. après l'arrêt du véhicule $t > t_f$, où la formule $x(t) = -\frac{1}{2}at^2 + v_0 t - d$ ferait « reculer » la voiture !) produit souvent une racine parasite : il faut toujours vérifier que l'instant trouvé appartient à l'intervalle physique de validité $0 \le t_c \le t_f$.

---

### Exercice 7 — Nageur traversant une rivière à profil parabolique (2 méthodes) `[Série 2 Ex 4]`
- [x] Une rivière de largeur $2l$ ($y \in [-l, +l]$) s'écoule selon l'axe $Ox$ avec le profil de vitesse laminaire parabolique :
  $$v(y) = v_0\left(1 - \frac{y^2}{l^2}\right)$$
  où $v_0$ est la vitesse maximale de l'eau au milieu ($y = 0$). Un nageur part de la rive $y(0) = -l$ en $x(0) = 0$ et nage à vitesse constante $u$ (par rapport à la berge) perpendiculairement au courant ($\dot{y} = u$). Déterminer la distance totale $D$ dont le nageur aura dérivé selon $Ox$ en atteignant la rive opposée $y = +l$ :
  a) par intégration horaire $x(t)$ ;
  b) directement en éliminant le temps via la différentielle $dx = \frac{v(y)}{u}\,dy$.

> [!tip]- Indice
> La vitesse totale du nageur par rapport à la berge est la superposition $\vec{v}_{\text{nageur}}(t) = v(y(t))\,\hat{x} + u\,\hat{y}$.

> [!success]- Correction détaillée — Exercice 7
> a) **Méthode 1 — Intégration temporelle** :
>    - Selon $\hat{y}$ : $\dot{y} = u$ avec $y(0) = -l \implies y(t) = ut - l$. L'autre rive $y(t_f) = +l$ est atteinte à l'instant $t_f = \dfrac{2l}{u}$.
>    - Selon $\hat{x}$ : on substitue $y(t) = ut - l$ dans $\dot{x}(t) = v_0\left(1 - \dfrac{y(t)^2}{l^2}\right)$ :
>      $$\dot{x}(t) = v_0\left(1 - \frac{(ut - l)^2}{l^2}\right) = \frac{2v_0 u}{l}\,t - \frac{v_0 u^2}{l^2}\,t^2$$
>    En intégrant de $0$ à $t_f = \dfrac{2l}{u}$ avec $x(0) = 0$ :
>    $$x(t) = \frac{v_0 u}{l}\,t^2 - \frac{v_0 u^2}{3l^2}\,t^3 \implies D = x(t_f) = \frac{v_0 u}{l}\left(\frac{4l^2}{u^2}\right) - \frac{v_0 u^2}{3l^2}\left(\frac{8l^3}{u^3}\right) = \left(4 - \frac{8}{3}\right)\frac{v_0 l}{u} = \mathbf{\frac{4}{3}\frac{v_0 l}{u}}$$
>
> b) **Méthode 2 — Élimination directe de $dt$ (Leibniz)** :
>    Comme $dy = u\,dt \iff dt = \dfrac{dy}{u}$, l'équation $dx = v(y)\,dt$ donne directement la trajectoire $x(y)$ :
>    $$D = \int_0^D dx = \int_{-l}^{+l} \frac{v_0}{u}\left(1 - \frac{y^2}{l^2}\right)dy = \frac{v_0}{u}\left[y - \frac{y^3}{3l^2}\right]_{-l}^{+l} = \frac{v_0}{u}\left(2l - \frac{2l}{3}\right) = \mathbf{\frac{4}{3}\frac{v_0 l}{u}}$$
>    *(Remarque physique : la vitesse moyenne d'un profil parabolique sur $[-l, l]$ vaut $\bar{v} = \frac{2}{3}v_0$, d'où $D = \bar{v}\,t_f = \frac{2}{3}v_0 \cdot \frac{2l}{u} = \frac{4}{3}\frac{v_0 l}{u}$.)*

> [!abstract]- Théorie brute (Rappel de cours) — Composition des vitesses en translation & Intégration cinématique
> - **Superposition des vitesses (entraînement par un fluide en écoulement)** :
>   Si un fluide s'écoule à la vitesse $\vec{v}_{\text{fluide}}(x,y)$ par rapport à la berge fixe et qu'un mobile se déplace à la vitesse $\vec{v}_{\text{propre}}$ par rapport au fluide local, sa vitesse absolue par rapport à la berge est la somme vectorielle :
>   $$\vec{v}_{\text{abs}} = \frac{d\vec{r}}{dt} = \vec{v}_{\text{fluide}}(x,y) + \vec{v}_{\text{propre}}$$
> - **Deux méthodes d'intégration d'un système cinématique découplé $\dot{y} = g(y)$, $\dot{x} = f(y)$** :
>   1. *Méthode horaire (paramètre temps $t$)* : intégrer d'abord $\dfrac{dy}{dt} = g(y)$ pour obtenir $y(t)$ et l'instant final $t_f$, puis substituer $y(t)$ dans $\dfrac{dx}{dt} = f(y(t))$ et intégrer par rapport au temps :
>      $$x(t_f) - x(0) = \int_0^{t_f} f\big(y(t)\big)\,dt$$
>   2. *Méthode géométrique par élimination différentielle de $dt$ (notation de Leibniz)* : exprimer $dt = \dfrac{dy}{g(y)}$ et l'injecter directement dans $dx = f(y)\,dt$ pour obtenir l'équation différentielle de la trajectoire $x(y)$ sans passer par le temps :
>      $$\frac{dx}{dy} = \frac{\dot{x}}{\dot{y}} = \frac{f(y)}{g(y)} \implies x(y_f) - x(y_0) = \int_{y_0}^{y_f} \frac{f(y)}{g(y)}\,dy$$
