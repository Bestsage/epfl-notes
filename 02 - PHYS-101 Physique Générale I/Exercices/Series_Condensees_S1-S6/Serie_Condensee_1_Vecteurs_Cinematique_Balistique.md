---
title: "Série Condensée 1 — Vecteurs, Cinématique & Balistique"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-2"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
  - theme/vecteurs
  - theme/cinematique
  - theme/balistique
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|Guide S1–S8]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Condensee_2_Ressorts_Oscillateurs_Deux_Corps|Série Condensée 2 →]]

# Série Condensée 1 — Vecteurs, Cinématique & Balistique

> [!info] Couverture & Sélection (Série 1 + Série 2)
> - **Inclus (7 exercices)** : `Série 1` Ex 1+2 (fusionnés), 4, 5, 6 · `Série 2` Ex 1+2 (fusionnés), 3, 4.
> - **Skippés (redondants ou purement arithmétiques)** : `Série 1` Ex 3 (simple vérification numérique de l'identité du double produit vectoriel $\vec{a}\wedge(\vec{b}\wedge\vec{c}) = (\vec{a}\cdot\vec{c})\vec{b} - (\vec{a}\cdot\vec{b})\vec{c}$ sur un triplet particulier), `Série 2` Ex 1 isolé (ses équations horaires et la portée maximale $x_{\max} = v_0^2/g$ en $\alpha^* = \pi/4$ sont directement intégrées à l'Exercice 5).

---

### Exercice 1 — Géométrie vectorielle 3D : projection, aire & coplanarité `[Série 1 Ex 1 & Ex 2]`
- [ ] **Partie A** `[Série 1 Ex 1]` — Dans un repère orthonormé direct $(O, \hat{1}, \hat{2}, \hat{3})$, on donne $A = (7, 4, 1)$ et $B = (-2, 5, 3)$. Déterminer :
  1. les normes des vecteurs $\vec{OA}$, $\vec{OB}$, $\vec{AB}$ et $\vec{OA} + \vec{OB}$ ;
  2. les angles $\widehat{AOB}$ et $\widehat{OAB}$ ;
  3. la projection orthogonale de $\vec{AB}$ sur $\vec{OA}$ ;
  4. l'aire du triangle $OAB$ et les coordonnées du point $D$ défini par $\vec{OD} = \vec{OA} \wedge \vec{AB}$.
- [ ] **Partie B** `[Série 1 Ex 2]` — Vérifier que les quatre points $A = (4, 5, 1)$, $B = (3, 0, 1)$, $C = (3, 9, 4)$ et $D = (1, -1, 4)$ sont coplanaires.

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
> Le volume signé du parallélépipède construit sur ces trois vecteurs est donné par leur déterminant (développé selon la 3ᵉ colonne) :
> $$\det(\vec{AB}, \vec{AC}, \vec{AD}) = \begin{vmatrix} -1 & -1 & -3 \\ -5 & 4 & -6 \\ 0 & 3 & 3 \end{vmatrix} = -3\begin{vmatrix} -1 & -3 \\ -5 & -6 \end{vmatrix} + 3\begin{vmatrix} -1 & -1 \\ -5 & 4 \end{vmatrix} = -3(-9) + 3(-9) = \mathbf{0}$$
> Le volume est nul (on voit d'ailleurs que $\vec{AD} = 2\vec{AB} + \vec{AC}$) : les quatre points $A, B, C, D$ sont **coplanaires**.

---

### Exercice 2 — Repère mobile orthonormé direct & formule de Poisson `[Série 1 Ex 4]`
- [ ] Soit $(O, \hat{x}(t), \hat{y}(t), \hat{z}(t))$ un repère droit (trièdre orthonormé direct) dont l'orientation évolue de façon dérivable au cours du temps.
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

---

### Exercice 3 — Point sur une roue en roulement sans glissement (Cycloïde) `[Série 1 Ex 5]`
- [ ] Une roue de rayon $R$ et d'axe $A$ roule sans glisser vers la droite sur un sol horizontal $Ox$ ($Oy$ vertical ascendant). On suit un point $P$ de sa circonférence, en prenant l'origine $O(0,0)$ au point où $P$ est en contact avec le sol à $\varphi = 0$ ($\varphi$ étant l'angle de rotation horaire de la roue).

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

---

### Exercice 4 — Cinématique du mécanisme Bielle–Manivelle–Piston `[Série 1 Ex 6]`
- [ ] Une roue de centre $O(0,0)$ et de rayon $R$ entraîne une bielle rigide $AB$ de longueur $L$ ($L > R$). L'articulation $A$ est sur la circonférence de la roue à l'angle polaire $\theta(t)$ par rapport à l'axe horizontal $Ox$, et l'articulation $B$ entraîne un piston astreint à coulisser sur l'axe $Ox$ ($x_B > 0$). Soit $C$ un point de la bielle situé à la distance $d$ de $A$.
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

---

### Exercice 5 — Portée maximale & Double trajectoire balistique (« Boules de neige ») `[Série 2 Ex 1 & Ex 2]`
- [ ] Deux étudiants distants de $D = 25\text{ m}$ sur un terrain horizontal se lancent des boules de neige depuis le sol avec la même vitesse initiale $v_0 = 20\text{ m/s}$ (on néglige la résistance de l'air, $g = 9.81\text{ m/s}^2$). Pour surprendre son ami, le premier étudiant lance une première boule en cloche (angle $\theta_2$) pour faire diversion, puis attend un intervalle $\Delta t$ avant d'en lancer une seconde en tir tendu (angle $\theta_1 < \theta_2$) afin que les **deux boules percutent la cible simultanément**.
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

---

### Exercice 6 — Expertise d'accident : freinage couplé à la balistique des débris `[Série 2 Ex 3]`
- [ ] Un accident survient dans une rue de Lausanne limitée à $50\text{ km/h}$ : une voiture renverse un piéton sur chaussée sèche. L'enquêteur relève :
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

---

### Exercice 7 — Nageur traversant une rivière à profil parabolique (2 méthodes) `[Série 2 Ex 4]`
- [ ] Une rivière de largeur $2l$ ($y \in [-l, +l]$) s'écoule selon l'axe $Ox$ avec le profil de vitesse laminaire parabolique :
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
