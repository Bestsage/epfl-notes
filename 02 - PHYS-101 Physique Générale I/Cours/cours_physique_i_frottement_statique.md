---
title: "Physique I — Chapitres XIII & XIV : Frottement et Statique"
course: "Physique Générale I (Mécanique)"
prof: "Dr. Ph. Müllhaupt"
tags:
  - physique
  - mecanique
  - frottement
  - statique
  - torseurs
  - travaux-virtuels
status: "Complet"
---

# Chapitre XIII — Le Frottement

Le frottement regroupe les forces dissipatives (non conservatives) qui s'opposent au mouvement relatif d'un corps par rapport à son environnement. On distingue deux grandes familles :
1. **Le frottement visqueux** : un solide se déplace dans un fluide (liquide ou gaz).
2. **Le frottement sec** : un solide glisse (ou tend à glisser) sur un autre solide.

---

## 1. Frottement visqueux (Solide dans un fluide)

> [!info] Intuition physique
> Lorsqu'un solide se déplace dans un fluide, il doit « pousser » les molécules du fluide devant lui et subit des frottements le long de sa surface. Plus il va vite, plus la résistance est grande, et la nature de l'écoulement change :
> - **Basse vitesse** : écoulement **laminaire** (régulier, fluide qui glisse en couches parallèles).
> - **Haute vitesse** : écoulement **turbulent** (tourbillons derrière l'objet).

### Formule générale
Le fluide exerce sur le solide une force de frottement donnée par :
$$\vec{F}^{\text{fr}} = -f(\vec{v}) \, \hat{v}$$

- **Sens** : le signe « $-$ » indique que la force est toujours **opposée au vecteur vitesse** $\vec{v}$ du solide.
- $\hat{v} = \frac{\vec{v}}{\|\vec{v}\|}$ est le vecteur unitaire dans la direction et le sens de la vitesse.
- $f(\vec{v}) \ge 0$ est une fonction scalaire qui dépend du régime (basse ou haute vitesse). Si $f(\vec{v}) = 0$, il n'y a pas de frottement.

---

### A. Régime basse vitesse (Écoulement laminaire)
La force de frottement est **linéairement proportionnelle à la vitesse** :

$$\vec{F}^{\text{fr}} = -k \eta \vec{v}$$

- **$k$** : coefficient de forme (dépend uniquement de la géométrie du solide).
  - *Cas classique de la sphère de rayon $R$ (Loi de Stokes)* : $k = 6\pi R$ (en $[\text{m}]$).
- **$\eta$** : coefficient de viscosité dynamique du fluide, en $[\text{N}\cdot\text{m}^{-2}\cdot\text{s}]$ (ou $[\text{Pa}\cdot\text{s}]$).

> [!note] Ordres de grandeur de la viscosité $\eta$
> | Liquides | $\eta \; [\text{N}\cdot\text{m}^{-2}\cdot\text{s}]$ | Gaz | $\eta \; [\text{N}\cdot\text{m}^{-2}\cdot\text{s}]$ |
> | :--- | :---: | :--- | :---: |
> | Eau ($0^\circ\text{C}$) | $1.8 \times 10^{-3}$ | Air ($0^\circ\text{C}$) | $1.7 \times 10^{-5}$ |
> | Eau ($20^\circ\text{C}$) | $1.0 \times 10^{-3}$ | Air ($20^\circ\text{C}$) | $1.81 \times 10^{-5}$ |
> | Eau ($40^\circ\text{C}$) | $0.66 \times 10^{-3}$ | Air ($40^\circ\text{C}$) | $1.91 \times 10^{-5}$ |
> | Huile | $10 \times 10^{-3}$ | $\text{H}_2$ | $0.93 \times 10^{-5}$ |
> | Glycérine | $1490 \times 10^{-3}$ | $\text{CO}_2$ | $1.46 \times 10^{-5}$ |
> | Alcool | $0.37 \times 10^{-3}$ | | |
>
> *Remarque :* Quand la température augmente, la viscosité des liquides **diminue** (l'huile devient plus fluide), tandis que celle des gaz **augmente**.

---

### B. Régime haute vitesse (Écoulement turbulent)
La force de frottement est **proportionnelle au carré de la vitesse** :

$$\vec{F}^{\text{fr}} = -\frac{1}{2} C_x \, \rho_{\text{fl}} \, \|\vec{v}\|^2 \, S \, \hat{v}$$

- **$\rho_{\text{fl}}$** : masse volumique (masse spécifique) du fluide en $[\text{kg}\cdot\text{m}^{-3}]$.
- **$S$** : maître-couple, c'est-à-dire l'aire de la **section maximale** du solide coupée par un plan perpendiculaire à $\vec{v}$ (en $[\text{m}^2]$).
- **$C_x$** : coefficient de traînée (aérodynamique, **sans unité**).

| Forme | Coefficient $C_x$ |
| :--- | :---: |
| Disque (face au flux) | $\approx 1.32$ |
| Sphère | $\approx 0.45$ |
| Demi-sphère + cône (goutte d'eau) | $\approx 0.04$ |
| Aile d'avion | $\approx 0.03$ |

> [!tip] Vérification des unités (Analyse dimensionnelle)
> $$[C_x] \cdot [\rho_{\text{fl}}] \cdot [\|\vec{v}\|^2] \cdot [S] = 1 \times \frac{\text{kg}}{\text{m}^3} \times \frac{\text{m}^2}{\text{s}^2} \times \text{m}^2 = \frac{\text{kg}\cdot\text{m}}{\text{s}^2} = [\text{N}]$$

---

## 2. Frottement sec (Loi de Coulomb)

Le frottement sec intervient au contact entre **deux surfaces solides**.

### Nomenclature des forces en présence
Pour bien poser un problème de mécanique (et ne pas s'embrouiller dans les notations du cours), on classe la résultante totale $\vec{F}$ en trois catégories :

$$\vec{F} = \vec{F}^{\text{pot}} + \vec{F}^{\text{n.c.}} + \vec{T}$$

1. **$\vec{F}^{\text{pot}}$** : résultante des forces issues d'un potentiel (ex. : poids $m\vec{g}$, ressort).
2. **$\vec{F}^{\text{n.c.}}$** : résultante des forces non conservatives, que l'on décompose en :
   $$\vec{F}^{\text{n.c.}} = \vec{F}^{\text{fr}} + \vec{F}^{\text{n.c. 2}}$$
   *(la force de frottement qui nous intéresse + les autres forces non conservatives).*
3. **$\vec{T}$** : résultante des forces de liaison parfaite, que l'on décompose en :
   $$\vec{T} = \vec{N} + \vec{T}_2$$
   *(la réaction normale $\vec{N}$ à la surface de contact + les autres forces de liaison).*

On définit alors la **résultante des forces appliquées** $\vec{F}_a$ (tout sauf le frottement) :
$$\vec{F}_a = \vec{F}^{\text{pot}} + \vec{F}^{\text{n.c. 2}} + \vec{T}$$

---

### A. Frottement sec statique (Pas de glissement)
Les deux surfaces sont à l'arrêt l'une par rapport à l'autre ($\vec{v}_{\text{rel}} = \vec{0}$).

> [!important] Loi de Coulomb — Cas Statique
> Tant que le solide ne glisse pas, la force de frottement statique s'adapte exactement pour annuler les forces appliquées :
> $$\vec{F}^{\text{fr}} = -\vec{F}_a$$
>
> Mais elle ne peut pas dépasser une valeur maximale $F^{\text{fr}}_{\max}$ :
> $$\|\vec{F}^{\text{fr}}\| \le F^{\text{fr}}_{\max} = \mu_s \|\vec{N}\|$$

- **$\mu_s$** : coefficient de frottement statique (sans unité).
- **$\vec{N}$** : force de réaction normale à la surface de contact.

> [!warning] Piège classique d'examen !
> En statique, **$\|\vec{F}^{\text{fr}}\|$ N'EST PAS ÉGAL à $\mu_s \|\vec{N}\|$** en général !
> - $\mu_s \|\vec{N}\|$ est uniquement la **limite maximale** avant le décrochage (limite de glissement).
> - Si tu pousses une armoire avec $10\;\text{N}$ et que $F^{\text{fr}}_{\max} = 50\;\text{N}$, la force de frottement vaut $10\;\text{N}$ (et non $50\;\text{N}$, sinon l'armoire reculerait toute seule !).
> - Dès que $\|\vec{F}_a\| > \mu_s \|\vec{N}\|$, le solide décroche et on passe en **frottement cinétique**.

---

### B. Frottement sec cinétique (Glissement)
Les deux surfaces se déplacent l'une par rapport à l'autre ($\vec{v}_{\text{rel}} \neq \vec{0}$).

> [!important] Loi de Coulomb — Cas Cinétique
> $$\vec{F}^{\text{fr}} = -\mu_c \|\vec{N}\| \, \hat{v}$$

- **$\mu_c$** : coefficient de frottement cinétique (en pratique, presque toujours $\mu_c < \mu_s$).
- **$\hat{v}$** : vecteur unitaire dans le sens de la vitesse relative $\vec{v}$ du solide par rapport à la surface.

### Propriétés clés de la loi de Coulomb (Statique & Cinétique)
1. **Indépendance de l'aire de contact** : $\vec{F}^{\text{fr}}$ ne dépend *pas* de la taille des surfaces en contact (un bloc posé sur sa grande ou sa petite face a le même frottement).
2. **Dépendance aux matériaux** : $\mu_s$ et $\mu_c$ dépendent uniquement de la nature et de l'état des surfaces (bois/acier, caoutchouc/asphalte, etc.).
3. **Indépendance de la vitesse (cinétique)** : tant que $\vec{v}$ garde la même direction, $\|\vec{F}^{\text{fr}}\|$ est constant, peu importe la norme de la vitesse.

---

## 3. Rappels sur les liaisons (Contraintes)

Pour faire le lien avec le chapitre suivant (Statique & Travaux virtuels), voici la classification des liaisons mentionnée au programme :

- **Liaison bilatérale** : contrainte exprimée par une **égalité** (ex. : une perle enfilée sur un fil rigide, $f(\vec{r}, t) = 0$). Le corps ne peut quitter la contrainte d'aucun côté.
- **Liaison unilatérale** : contrainte exprimée par une **inégalité** (ex. : un objet posé sur une table, $z \ge 0$). L'objet peut décoller de la table, mais pas la traverser.
- **Liaison holonôme** : contrainte qui ne dépend que des positions (et éventuellement du temps), intégrable sous forme $f(\vec{r}_1, \dots, \vec{r}_N, t) = 0$.
- **Liaison non-holonôme** : contrainte portant sur les vitesses qui ne peut pas être intégrée en une relation de position (ex. : roulement sans glissement en 3D, patin à glace).
- **Liaison parfaite** : liaison **sans frottement**, dont la force de réaction $\vec{T}$ est toujours perpendiculaire aux déplacements virtuels compatibles (son travail virtuel est nul : $\vec{T} \cdot \delta\vec{r} = 0$).

---
---

# Chapitre XIV — La Statique

La statique étudie les conditions nécessaires et suffisantes pour qu'un **solide** reste à l'équilibre (aucune translation, aucune rotation).

---

## 1. Ensemble de forces : Le Torseur

> [!info] Pourquoi a-t-on besoin des torseurs ?
> Pour un **point matériel**, il suffit que la somme des forces soit nulle ($\sum \vec{F} = \vec{0}$) pour être à l'équilibre.
> Pour un **solide** (qui a une taille), deux forces opposées mais appliquées à deux endroits différents créent un **couple** et le font tourner ! Il faut donc garder l'information de *où* chaque force s'applique. C'est exactement le rôle du **torseur**.

### Définition
Un **torseur** $\mathcal{T}$ est un ensemble fini (ou infini) de vecteurs liés (ou glissants) de même nature :
$$\mathcal{T} = \{ (P_1, \vec{v}_1), \, (P_2, \vec{v}_2), \, \dots, \, (P_N, \vec{v}_N) \}$$
où $\vec{v}_\alpha$ est un vecteur appliqué au point $P_\alpha$ (ou glissant le long de sa droite d'action passant par $P_\alpha$). En statique, ces vecteurs sont des forces $\vec{F}_\alpha$.

### Éléments de réduction en un point arbitraire $A$
Plutôt que de trimballer $N$ vecteurs, le **théorème fondamental de réduction** montre qu'un torseur est entièrement caractérisé en n'importe quel point $A$ par deux vecteurs :

1. **La résultante $\vec{R}$** (ne dépend pas du point $A$) :
   $$\vec{R} = \sum_\alpha \vec{v}_\alpha$$
2. **Le moment au point $A$**, noté $\vec{M}_A$ (dépend du point $A$) :
   $$\vec{M}_A = \sum_\alpha \vec{AP}_\alpha \wedge \vec{v}_\alpha$$

---

### Règle de transfert : La formule BABAR
Si on connaît le moment $\vec{M}_A$ en un point $A$ et la résultante $\vec{R}$, on peut trouver le moment $\vec{M}_B$ en n'importe quel autre point $B$ sans tout recalculer !

> [!important] Théorème de transfert (Règle BABAR)
> $$\vec{M}_B = \vec{M}_A + \vec{BA} \wedge \vec{R}$$
> *(Moyen mnémotechnique : **$B = A + B A \wedge R$** $\rightarrow$ **BABAR** !)*

**Démonstration :**
$$\begin{aligned}
\vec{M}_B &= \sum_\alpha \vec{BP}_\alpha \wedge \vec{v}_\alpha \\
&= \sum_\alpha (\vec{BA} + \vec{AP}_\alpha) \wedge \vec{v}_\alpha \\
&= \vec{BA} \wedge \left( \sum_\alpha \vec{v}_\alpha \right) + \sum_\alpha \vec{AP}_\alpha \wedge \vec{v}_\alpha \\
&= \vec{BA} \wedge \vec{R} + \vec{M}_A = \vec{M}_A + \vec{BA} \wedge \vec{R}
\end{aligned}$$

---

### Les 3 torseurs du cours de Mécanique
La structure mathématique de torseur (champ de moments + résultante obéissant à BABAR) revient trois fois dans le cours :

| Torseur | Champ de moments (dépend du point) | Résultante (indépendante) | Formule de transfert (BABAR) |
| :--- | :--- | :--- | :--- |
| **Torseur de force** | Moment de force $\vec{M}_A$ | Résultante $\vec{R} = \sum \vec{F}_\alpha$ | $\vec{M}_B = \vec{M}_A + \vec{BA} \wedge \vec{R}$ |
| **Torseur cinématique** | Vitesse instantanée $\vec{v}_A$ | Vitesse angulaire $\vec{\omega}$ | $\vec{v}_B = \vec{v}_A + \vec{BA} \wedge \vec{\omega}$ |
| **Torseur cinétique** | Moment cinétique $\vec{L}_A$ | Quantité de mouvement $\vec{p}$ | $\vec{L}_B = \vec{L}_A + \vec{BA} \wedge \vec{p}$ |

> [!warning] Attention au domaine de validité !
> - La formule de transfert cinématique $\vec{v}_B = \vec{v}_A + \vec{BA} \wedge \vec{\omega}$ n'est valable que pour un **solide indéformable** (pas pour un fluide ou un nuage de particules).
> - De même, l'équilibre $\vec{R} = \vec{0}$ et $\vec{M}_A = \vec{0}$ garantit l'équilibre pour un **solide**, mais **pas** pour un système de points matériels libres (qui pourraient glisser le long des droites d'action des forces sans changer $\vec{R}$ ni $\vec{M}_A$).

---

## 2. Conditions d'équilibre statique

Pour qu'un solide soumis au torseur de forces $\mathcal{T} = \{(P_\alpha, \vec{F}_\alpha)\}$ soit à l'**équilibre statique**, il faut et il suffit que les éléments de réduction du torseur soient **nuls en un point $A$ arbitraire** (et donc en tout point grâce à BABAR) :

> [!important] Conditions d'équilibre d'un solide
> $$\vec{R} = \sum_\alpha \vec{F}_\alpha = \vec{0}$$
> $$\vec{M}_A = \sum_\alpha \vec{AP}_\alpha \wedge \vec{F}_\alpha = \vec{0}$$

> [!tip] Astuce de résolution : Comment choisir le point $A$ ?
> Puisque $\vec{M}_A = \vec{0}$ est valable en **n'importe quel point**, choisis toujours le point $A$ **là où passent le plus de forces inconnues** ! Comme $\vec{AA} = \vec{0}$, le moment de ces forces inconnues s'annule instantanément, ce qui simplifie énormément les équations.

---

## 3. Exemple classique : La table avec masse

> [!example] Énoncé
> Une table horizontale de masse $M$ et de longueur $L$ repose sur deux pieds $A$ et $B$ équidistants, situés chacun à une distance $r$ des extrémités.
> 1. Quelle masse maximale $m$ peut-on poser à l'extrémité droite $C$ sans que la table ne bascule ?
> 2. Quelles sont alors les forces exercées par les pieds en $A$ et $B$ ?

### Résolution étape par étape
1. **Torseur des forces extérieures** :
   $$\mathcal{T} = \{ (A, \vec{F}_A), \; (B, \vec{F}_B), \; (G, M\vec{g}), \; (C, m\vec{g}) \}$$
   - $G$ est le centre de masse de la table (au milieu, à distance $L/2$ de $C$).
   - $B$ est le pied droit (à distance $r$ de $C$).
2. **Condition limite de basculement** :
   Juste avant que la table ne bascule vers la droite autour du pied $B$, le pied gauche $A$ commence à se soulever du sol. Il n'y a donc plus de contact en $A$ :
   $$\vec{F}_A = \vec{0}$$
3. **Équilibre des moments** (en choisissant malicieusement $P = C$ pour éliminer $m\vec{g}$) :
   $$\vec{M}_C = \vec{0} = \vec{CG} \wedge M\vec{g} + \vec{CB} \wedge \vec{F}_B$$
   En projetant selon $\hat{z}$ (sortant de la feuille) :
   $$M g \frac{L}{2} \hat{z} - r F_B \hat{z} = \vec{0} \implies F_B = \frac{MgL}{2r}$$
4. **Équilibre de la résultante** :
   $$\vec{R} = \vec{0} = M\vec{g} + \vec{F}_B + m\vec{g}$$
   En norme (verticalement) :
   $$F_B = (M + m)g \implies \frac{MgL}{2r} = (M + m)g$$
5. **Résultat final** :
   $$F_A = 0, \qquad F_B = \frac{MgL}{2r}, \qquad m = M\left(\frac{L}{2r} - 1\right)$$

---

## 4. La Coupe Virtuelle

Si un solide en équilibre est soumis à un torseur $\mathcal{T}$, on peut imaginer de le couper virtuellement en deux sous-blocs $\gamma$ et $\delta$ par un plan de coupe arbitraire.

Le torseur total se décompose en :
$$\mathcal{T} = \mathcal{T}_\gamma \cup \mathcal{T}_\delta$$

À l'équilibre statique, pour tout point $A$ :
$$\vec{R}_\gamma + \vec{R}_\delta = \vec{0} \qquad \text{et} \qquad \vec{M}_A^\gamma + \vec{M}_A^\delta = \vec{0}$$

*Intérêt :* Cela permet d'étudier les **efforts internes** (tensions, cisaillements, moments fléchissants) que le bloc $\delta$ exerce sur le bloc $\gamma$ à travers la surface de coupe, puisque le torseur des forces internes exercées par $\delta$ sur $\gamma$ doit exactement compenser $\mathcal{T}_\gamma$ pour maintenir $\gamma$ en équilibre.

---

## 5. Principe des Travaux Virtuels (PTV) & d'Alembert

> [!info] Pourquoi utiliser les travaux virtuels au lieu des torseurs ?
> La méthode des torseurs oblige à faire apparaître toutes les **forces de liaison** (réactions des murs, des pivots, tensions des tiges), ce qui crée plein d'inconnues inutiles si on cherche juste une condition d'équilibre.
> Le **Principe des Travaux Virtuels** permet d'**éliminer automatiquement** toutes les forces de liaison parfaites !

### Contexte : Système de $N$ points matériels
Pour chaque point $P_i$ ($i = 1, \dots, N$), la loi de Newton s'écrit :
$$m_i \ddot{\vec{r}}_i = \vec{F}_i + \vec{T}_i$$
- $\vec{F}_i$ : forces **appliquées** (connues ou recherchées : poids, ressorts, poussées externes).
- $\vec{T}_i$ : forces de **liaison** (contraintes).

On imagine un **déplacement virtuel** infinitésimal $\delta \vec{r}_i$ (instantané, à $t$ figé) qui respecte les liaisons du système (**déplacement compatible**). Le travail virtuel total est :
$$\delta W_{\text{tot}} = \sum_{i=1}^N \left( \vec{F}_i + \vec{T}_i - m_i \ddot{\vec{r}}_i \right) \cdot \delta \vec{r}_i = 0$$

---

### Principe de d'Alembert (Liaisons bilatérales parfaites)
Si les liaisons sont **bilatérales et parfaites**, les forces de liaison ne travaillent pas lors d'un déplacement virtuel compatible :
$$\sum_{i=1}^N \vec{T}_i \cdot \delta \vec{r}_i = 0$$

On obtient alors le **Principe de d'Alembert** (valable en dynamique ET en statique) :
$$\sum_{i=1}^N \left( \vec{F}_i - m_i \ddot{\vec{r}}_i \right) \cdot \delta \vec{r}_i = 0$$

---

### Principe des Travaux Virtuels à l'équilibre (Statique)
À l'équilibre ($\dot{q}_i = 0$ et $\ddot{\vec{r}}_i = \vec{0}$), le principe se réduit au **Principe des Travaux Virtuels des forces appliquées** :

> [!important] Condition d'équilibre par les Travaux Virtuels
> Un système à liaisons bilatérales parfaites (avec vitesses initiales nulles $\dot{q}_i = 0$) est à l'équilibre **si et seulement si** le travail virtuel des **forces appliquées** est nul pour tout déplacement virtuel compatible :
> $$\delta W = \sum_{i=1}^N \vec{F}_i \cdot \delta \vec{r}_i = 0$$

#### Réciproque (lien avec Lagrange)
En coordonnées généralisées $q_1, \dots, q_n$, le travail virtuel s'écrit :
$$\delta W = \sum_{i=1}^n \left( Q_i - \frac{\partial V}{\partial q_i} \right) \delta q_i = 0$$
Comme les $\delta q_i$ sont indépendants et arbitraires, chaque parenthèse est nulle :
$$Q_r - \frac{\partial V}{\partial q_r} = 0 \quad (r = 1, \dots, n)$$
En injectant cela dans les équations de Lagrange avec $\dot{q}_i = 0$ et $T = \frac{1}{2}\sum m_{ij}(q)\dot{q}_i\dot{q}_j$, on obtient $\sum_{i=1}^n m_{ir}(q)\ddot{q}_i = 0$, ce qui implique $\ddot{q}_i = 0$ pour tout $i$ : le système reste bien à l'équilibre !

---

### Exemple d'application : Deux masses reliées par une tige (mur + sol)

> [!example] Système
> Deux masses $m$ sont reliées par une tige rigide de longueur $L$ faisant un angle $\theta$ avec l'horizontale :
> - La masse 1 glisse sans frottement le long d'un mur vertical ($x_1 = 0$).
> - La masse 2 glisse sans frottement sur le sol horizontal ($y_2 = 0$).
> - On applique une force horizontale $\vec{F}_2$ sur la masse 2 pour empêcher le système de glisser.

#### 1. Trouver $F_2$ sans calculer les forces de liaison (PTV)
Les déplacements virtuels compatibles avec la tige et les parois sont reliés par l'angle $\theta$ :
- $y_1 = L \sin\theta \implies \delta y_1 = L \cos\theta \, \delta\theta$
- $x_2 = L \cos\theta \implies \delta x_2 = -L \sin\theta \, \delta\theta$

On écrit $\delta W = 0$ uniquement pour les **forces appliquées** (poids $-mg$ en $y_1$, et force $-F_2$ en $x_2$) :
$$\delta W = -mg \, \delta y_1 - F_2 \, \delta x_2 = 0$$
$$-mg (L \cos\theta \, \delta\theta) - F_2 (-L \sin\theta \, \delta\theta) = 0 \implies F_2 = \frac{mg}{\tan\theta}$$
*En 2 lignes, on a trouvé $F_2$ sans jamais toucher aux réactions du mur, du sol ou de la tige !*

#### 2. Comment déterminer les forces de liaison $\vec{T}_1$ et $\vec{T}_2$ ?
Si on veut *quand même* connaître les forces de liaison, on **supprime virtuellement les liaisons** (les déplacements $\delta x_1, \delta y_1, \delta x_2, \delta y_2$ deviennent tous indépendants) et on traite $\vec{T}_1$ et $\vec{T}_2$ comme des forces appliquées :

$$\delta W = T_{1x} \delta x_1 + (-mg + T_{1y}) \delta y_1 + (F_2 + T_{2x}) \delta x_2 + (-mg + T_{2y}) \delta y_2 = 0$$

Comme chaque déplacement est indépendant, chaque coefficient est nul :
$$T_{1x} = 0, \qquad T_{1y} = mg, \qquad T_{2x} = -F_2 = -\frac{mg}{\tan\theta}, \qquad T_{2y} = mg$$

*(Note : dans la méthode classique des torseurs, on aurait dû décomposer a priori chaque force de liaison en une composante le long de la tige $\vec{T}_i^t$ et une composante perpendiculaire à la paroi $\vec{T}_i^p$, avec $\vec{T}_i = \vec{T}_i^t + \vec{T}_i^p$.)*

---

# Fiche Récapitulatif (Cheat Sheet)

| Concept | Formule clé | Condition / Remarque |
| :--- | :--- | :--- |
| **Frottement visqueux (basse vit.)** | $\vec{F}^{\text{fr}} = -k\eta \vec{v}$ | Laminaire. Sphère : $k = 6\pi R$ |
| **Frottement visqueux (haute vit.)** | $\vec{F}^{\text{fr}} = -\frac{1}{2} C_x \rho_{\text{fl}} \|\vec{v}\|^2 S \hat{v}$ | Turbulent. $S$ = section max $\perp \vec{v}$ |
| **Frottement sec statique** | $\vec{F}^{\text{fr}} = -\vec{F}_a$ et $\|\vec{F}^{\text{fr}}\| \le \mu_s \|\vec{N}\|$ | Pas de glissement ($\vec{v}_{\text{rel}} = \vec{0}$) |
| **Frottement sec cinétique** | $\vec{F}^{\text{fr}} = -\mu_c \|\vec{N}\| \hat{v}$ | Glissement ($\vec{v}_{\text{rel}} \neq \vec{0}$) |
| **Moment d'un torseur en $A$** | $\vec{M}_A = \sum \vec{AP}_\alpha \wedge \vec{F}_\alpha$ | Dépend du point $A$ |
| **Transfert de moment (BABAR)** | $\vec{M}_B = \vec{M}_A + \vec{BA} \wedge \vec{R}$ | Valable pour force, cinématique, cinétique |
| **Équilibre statique (Solide)** | $\vec{R} = \vec{0}$ et $\vec{M}_A = \vec{0}$ | Choisir $A$ pour éliminer les inconnues |
| **Travaux Virtuels (PTV)** | $\delta W = \sum \vec{F}_i \cdot \delta\vec{r}_i = 0$ | Liaisons bilatérales parfaites, $\delta\vec{r}_i$ compatible |