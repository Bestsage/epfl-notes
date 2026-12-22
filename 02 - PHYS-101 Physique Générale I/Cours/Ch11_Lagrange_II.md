---
title: "Ch. XI — Lagrange II : Liaisons, d'Alembert et Équations de Lagrange"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "11"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/cours
  - theme/lagrange
  - theme/dalembert
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch10_Lagrange_I|Précédent : Ch. X Lagrange I]] · [[Ch12_Kepler_Forces_Centrales|Suivant : Ch. XII Kepler]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]]

# XI. Lagrange II : Liaisons, d'Alembert et Équations de Lagrange

> [!abstract] Objectif du chapitre
> Comprendre comment le formalisme de Lagrange permet de s'affranchir des **forces de liaison inconnues** (tension d'un fil, réaction d'un support) grâce aux **déplacements virtuels** et au **principe de d'Alembert**, pour déduire les équations du mouvement directement à partir des lois de Newton.

---

## 1. Contraintes (Liaisons) et Déplacements Virtuels

### 1.1 Notion de contrainte (liaison)
En mécanique, un système n'est pas toujours libre de se déplacer dans tout l'espace. Il est souvent soumis à des restrictions géométriques appelées **contraintes** ou **liaisons** (ex: un pendule attaché à un fil rigide, une bille sur un rail).

*   **Contrainte holonôme** : Une relation algébrique liant uniquement les coordonnées du système (et éventuellement le temps) :
    $$f(x_1, y_1, z_1, \dots, t) = 0$$
*   **Degrés de liberté ($n$)** : C'est le nombre minimum de paramètres indépendants nécessaires pour décrire complètement la configuration du système :
    $$n = (\text{Nombre de coordonnées cartésiennes}) - (\text{Nombre de contraintes indépendantes})$$
*   **Coordonnées généralisées ($q_1, \dots, q_n$)** : Ce sont les $n$ variables indépendantes choisies pour paramétrer le système. Elles intègrent automatiquement les contraintes.

> [!example] Exemple du pendule simple
> * Coordonnées cartésiennes dans le plan : $(x, y)$ $\rightarrow$ **2 coordonnées**.
> * Contrainte du fil inextensible de longueur $l$ : $x^2 + y^2 = l^2$ $\rightarrow$ **1 contrainte**.
> * Degré de liberté : $n = 2 - 1 = 1$.
> * Coordonnée généralisée choisie : l'angle $\theta$, tel que $x = l\cos\theta$ et $y = l\sin\theta$.

---

### 1.2 Déplacement virtuel ($\delta \vec{r}$)
Un **déplacement virtuel** (noté avec un $\delta$ au lieu d'un $d$) est un déplacement infinitésimal imaginaire des coordonnées du système, **compatible avec les contraintes** à un instant $t$ figé.

*   Il ne s'agit pas du déplacement réel pendant un intervalle $dt$, mais d'une variation géométrique autorisée par la liaison.
*   Si la contrainte ne dépend pas du temps (ex: $x^2 + y^2 = l^2$), on différentie la contrainte avec l'opérateur $\delta$ :
    $$2x\,\delta x + 2y\,\delta y = 0 \implies x\,\delta x + y\,\delta y = 0$$

En passant aux **coordonnées généralisées**, le déplacement virtuel s'exprime très simplement. Pour le pendule simple :
$$\begin{cases} \delta x = \frac{\partial x}{\partial \theta}\delta\theta = -l\sin\theta\,\delta\theta \\ \delta y = \frac{\partial y}{\partial \theta}\delta\theta = l\cos\theta\,\delta\theta \end{cases}$$
*(On vérifie bien que $x\,\delta x + y\,\delta y = (l\cos\theta)(-l\sin\theta\,\delta\theta) + (l\sin\theta)(l\cos\theta\,\delta\theta) = 0$).*

---

## 2. Liaisons Parfaites et Principe de d'Alembert

### 2.1 Force de liaison parfaite
Lorsqu'un système est contraint, le support ou le fil exerce une **force de liaison** (ou force de réaction $\vec{T}$ ou $\vec{N}$) pour maintenir la contrainte. Ces forces sont souvent inconnues *a priori*.

> [!info] Définition : Liaison parfaite
> Une liaison est dite **parfaite** (sans frottement) si le **travail virtuel** de la force de liaison est nul pour tout déplacement virtuel compatible avec les contraintes :
> $$\delta W_{\text{liaison}} = \vec{T} \cdot \delta \vec{r} = 0$$

*   **Pendule simple** : La tension $\vec{T}$ est dirigée le long du fil (radiale), tandis que $\delta \vec{r}$ est tangent au cercle. Ils sont perpendiculaires $\implies T_x \delta x + T_y \delta y = 0$.
*   **Plan incliné / Glissière** : Sans frottement, la réaction normale $\vec{N}$ est perpendiculaire à la surface, donc perpendiculaire à $\delta \vec{r}$ $\implies \vec{N} \cdot \delta \vec{r} = 0$.

---

### 2.2 Le Principe de d'Alembert
Partons de la deuxième loi de Newton pour un point matériel :
$$\vec{F}_{\text{tot}} = m\vec{a} \iff m\vec{a} - \vec{F}_{\text{tot}} = \vec{0}$$
On sépare les forces en **forces données** ($\vec{F}$, comme la gravité ou un ressort) et **forces de liaison** ($\vec{T}$) :
$$m\vec{a} - \vec{F} - \vec{T} = \vec{0}$$

En projetant cette équation sur un déplacement virtuel $\delta\vec{r}$ (produit scalaire) :
$$(m\vec{a} - \vec{F} - \vec{T}) \cdot \delta\vec{r} = 0$$

Puisque la liaison est parfaite ($\vec{T} \cdot \delta\vec{r} = 0$), le terme de contrainte disparaît ! On obtient le **Principe de d'Alembert** :
$$(m\vec{a} - \vec{F}) \cdot \delta\vec{r} = 0 \iff \underbrace{m\vec{a} \cdot \delta\vec{r}}_{\text{Travail virtuel inertiel}} = \underbrace{\vec{F} \cdot \delta\vec{r}}_{\text{Travail virtuel des forces données}}$$

---

## 3. Déduction des Équations de Lagrange

L'objectif est de transformer le principe de d'Alembert écrit en coordonnées cartésiennes $(x, y, z)$ en une équation utilisant uniquement les coordonnées généralisées $q_i$ et les énergies $T$ et $V$.

### 3.1 Transformation du terme inertiel (Règle de Leibniz inverse)
Prenons une coordonnée cartésienne $x$ fonction d'une coordonnée généralisée $q$ (par exemple $\theta$). On a :
$$\delta x = \frac{\partial x}{\partial q}\delta q \quad \text{et} \quad \dot{x} = \frac{\partial x}{\partial q}\dot{q}$$

On remarque deux identités mathématiques importantes (faciles à vérifier en dérivant) :
1. $\frac{\partial \dot{x}}{\partial \dot{q}} = \frac{\partial x}{\partial q}$
2. $\frac{d}{dt}\left(\frac{\partial x}{\partial q}\right) = \frac{\partial \dot{x}}{\partial q}$

Évaluons le travail virtuel inertiel $m\ddot{x}\delta x$ en utilisant la règle de Leibniz à l'envers :
$$m\ddot{x}\delta x = m\ddot{x}\frac{\partial x}{\partial q}\delta q = \left[ \frac{d}{dt}\left(m\dot{x}\frac{\partial x}{\partial q}\right) - m\dot{x}\frac{d}{dt}\left(\frac{\partial x}{\partial q}\right) \right]\delta q$$

En injectant les deux identités ci-dessus :
$$m\ddot{x}\delta x = \left[ \frac{d}{dt}\left(m\dot{x}\frac{\partial \dot{x}}{\partial \dot{q}}\right) - m\dot{x}\frac{\partial \dot{x}}{\partial q} \right]\delta q$$

Or, comme l'énergie cinétique est $T = \frac{1}{2}m(\dot{x}^2 + \dot{y}^2 + \dot{z}^2)$, on reconnaît les dérivées partielles de $T$ :
$$\frac{\partial T}{\partial \dot{q}} = m\dot{x}\frac{\partial \dot{x}}{\partial \dot{q}} + \dots \quad \text{et} \quad \frac{\partial T}{\partial q} = m\dot{x}\frac{\partial \dot{x}}{\partial q} + \dots$$

En sommant sur toutes les coordonnées cartésiennes, le travail virtuel des forces inertielles devient :
$$\sum m\vec{a}\cdot\delta\vec{r} = \left[ \frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}}\right) - \frac{\partial T}{\partial q} \right]\delta q$$

---

### 3.2 Transformation des forces données (Cas conservatif)
Si les forces données $\vec{F}$ dérivent d'une **énergie potentielle** $V(q)$ (gravité, ressorts), le travail virtuel s'écrit :
$$\vec{F} \cdot \delta\vec{r} = -\vec{\nabla}V \cdot \delta\vec{r} = -\delta V = -\frac{\partial V}{\partial q}\delta q$$

---

### 3.3 L'Équation d'Euler-Lagrange
En égalisant les deux membres du principe de d'Alembert :
$$\left[ \frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}}\right) - \frac{\partial T}{\partial q} \right]\delta q = -\frac{\partial V}{\partial q}\delta q$$

Puisque la coordonnée généralisée $q$ est libre (la contrainte est déjà intégrée), la variation $\delta q$ est **arbitraire** ($\forall \delta q$). On peut donc simplifier par $\delta q$ :
$$\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{q}}\right) - \frac{\partial T}{\partial q} + \frac{\partial V}{\partial q} = 0$$

On définit alors le **Lagrangien** du système par :
$$L(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n) := T - V$$

Comme $V$ ne dépend pas des vitesses généralisées $\dot{q}_i$ (soit $\frac{\partial V}{\partial \dot{q}_i} = 0$), on obtient finalement les **équations de Lagrange** pour tout système conservatif à $n$ degrés de liberté :

> [!important] Équations de Lagrange (cas conservatif)
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0 \qquad \forall i \in \{1, \dots, n\}$$

---

## 4. Applications Classiques

### 4.1 Exemple 1 : Le pendule simple (par d'Alembert)
Reprenons le pendule de masse $m$ et de longueur $l$, avec $x$ dirigé vers le bas (dans le sens de $\vec{g}$) et $y$ horizontal :
* $x = l\cos\theta \implies \dot{x} = -l\sin\theta\,\dot{\theta} \implies \ddot{x} = -l\sin\theta\,\ddot{\theta} - l\cos\theta\,\dot{\theta}^2$
* $y = l\sin\theta \implies \dot{y} = l\cos\theta\,\dot{\theta} \implies \ddot{y} = l\cos\theta\,\ddot{\theta} - l\sin\theta\,\dot{\theta}^2$

1. **Travail virtuel inertiel** :
   $$m\ddot{x}\delta x + m\ddot{y}\delta y = m(-l\sin\theta\,\ddot{\theta} - l\cos\theta\,\dot{\theta}^2)(-l\sin\theta\,\delta\theta) + m(l\cos\theta\,\ddot{\theta} - l\sin\theta\,\dot{\theta}^2)(l\cos\theta\,\delta\theta)$$
   En développant et utilisant $\sin^2\theta + \cos^2\theta = 1$, les termes en $\dot{\theta}^2$ s'annulent et il reste :
   $$m\ddot{x}\delta x + m\ddot{y}\delta y = ml^2\ddot{\theta}\,\delta\theta$$

2. **Travail virtuel des forces données** (seule la gravité $\vec{F}_g = mg\hat{x}$ travaille, $\vec{T}$ ne travaille pas) :
   $$\vec{F}_g \cdot \delta\vec{r} = mg\,\delta x = -mgl\sin\theta\,\delta\theta$$

3. **Bilan (d'Alembert)** :
   $$ml^2\ddot{\theta}\,\delta\theta = -mgl\sin\theta\,\delta\theta \quad \forall \delta\theta \implies \ddot{\theta} + \frac{g}{l}\sin\theta = 0$$

---

### 4.2 Exemple 2 : Glissière hémisphérique (Méthode directe de Lagrange)
Un point matériel de masse $m$ glisse sans frottement à l'intérieur d'une coupe hémisphérique fixe de rayon $R$.

1. **Degrés de liberté et coordonnées** :
   * En 3D, le point a 3 coordonnées cartésiennes $(x,y,z)$ et 1 contrainte ($x^2+y^2+z^2=R^2$).
   * Il y a donc $3 - 1 = 2$ degrés de liberté.
   * On utilise les coordonnées sphériques avec $r = R$ constant : les coordonnées généralisées sont les angles $(\theta, \varphi)$ (où $\theta$ est l'angle par rapport à la verticale descendante et $\varphi$ l'angle azimutal).

2. **Énergie cinétique ($T$)** :
   En coordonnées sphériques à rayon fixe $R$, la vitesse est $\vec{v} = R\dot{\theta}\hat{e}_\theta + R\sin\theta\,\dot{\varphi}\hat{e}_\varphi$.
   $$T = \frac{1}{2}m v^2 = \frac{1}{2}m R^2 \left(\dot{\theta}^2 + \sin^2\theta\,\dot{\varphi}^2\right)$$

3. **Énergie potentielle ($V$)** :
   En prenant l'origine du potentiel au centre de la sphère ($z = -R\cos\theta$) :
   $$V = mgz = -mgR\cos\theta$$

4. **Lagrangien ($L = T - V$)** :
   $$L(\theta, \varphi, \dot{\theta}, \dot{\varphi}) = \frac{1}{2}m R^2 \left(\dot{\theta}^2 + \sin^2\theta\,\dot{\varphi}^2\right) + mgR\cos\theta$$

5. **Équations du mouvement** :
   * **Pour $\theta$** :
     $$\frac{\partial L}{\partial \dot{\theta}} = mR^2\dot{\theta} \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right) = mR^2\ddot{\theta}$$
     $$\frac{\partial L}{\partial \theta} = mR^2\sin\theta\cos\theta\,\dot{\varphi}^2 - mgR\sin\theta$$
     D'où l'équation différentielle :
     $$\ddot{\theta} - \sin\theta\cos\theta\,\dot{\varphi}^2 + \frac{g}{R}\sin\theta = 0$$

   * **Pour $\varphi$** (coordonnée cyclique car $\varphi$ n'apparaît pas dans $L$) :
     $$\frac{\partial L}{\partial \varphi} = 0 \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\varphi}}\right) = 0 \implies \frac{\partial L}{\partial \dot{\varphi}} = mR^2\sin^2\theta\,\dot{\varphi} = \text{Cte}$$
     *(Cette constante correspond à la conservation de la composante verticale du moment cinétique $L_z$).*

---

## 5. Résumé Méthodologique (Marche à suivre)

Pour résoudre un problème de mécanique avec le formalisme de Lagrange :

1. **Contraintes & Degrés de liberté** : Compter les coordonnées et soustraire les liaisons holonômes indépendantes pour trouver $n$.
2. **Coordonnées généralisées** : Choisir $n$ variables indépendantes $(q_1, \dots, q_n)$ qui respectent automatiquement les contraintes.
3. **Énergie cinétique ($T$)** : Exprimer $T$ pour tous les points matériels et corps solides en fonction des $q_i$ et $\dot{q}_i$.
4. **Énergie potentielle ($V$)** : Identifier les forces conservatives (gravité, ressorts) et écrire $V(q_1, \dots, q_n)$. *(Les forces de liaison parfaites sont ignorées).*
5. **Lagrangien** : Former $L = T - V$.
6. **Équations de Lagrange** : Calculer $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$ pour chaque coordonnée $q_i$. *(Astuce : repérer les coordonnées cycliques où $\frac{\partial L}{\partial q_i} = 0$ pour obtenir immédiatement une constante du mouvement).*

---

## Pour aller plus loin
- **Chapitre précédent** : [[Ch10_Lagrange_I|Ch. X — Lagrange I (Énergie cinétique du solide & Méthode en 9 étapes)]]
- **Chapitre suivant** : [[Ch12_Kepler_Forces_Centrales|Ch. XII — Kepler, Forces Centrales & Dynamique Terrestre]]
- **Entraînement** : [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices corrigés — Lagrange, Kepler & Coriolis]]