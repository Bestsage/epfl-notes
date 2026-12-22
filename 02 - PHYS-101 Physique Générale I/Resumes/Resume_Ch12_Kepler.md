---
title: "Résumé Ch. XII — Kepler, Forces Centrales et Dynamique Terrestre"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "12"
type: "resume"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/resume
  - theme/kepler
  - theme/force-centrale
  - theme/coriolis
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch12_Kepler_Forces_Centrales|Cours complet & démos]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]]

# XII. Kepler : Forces Centrales, Orbites et Dynamique Terrestre

---

## 1. Géométrie des Coniques

### Explication
Avant d'étudier le mouvement des planètes, il faut connaître la forme géométrique des trajectoires qu'elles peuvent suivre : ce sont les **coniques**. Imagine un point fixe appelé le **foyer** ($O$) et une droite fixe appelée la **directrice** ($\Delta$). Une conique est simplement l'ensemble des points dont le rapport entre la distance au foyer et la distance à la directrice reste toujours constant. Ce rapport s'appelle l'**excentricité** ($e$) et c'est lui qui dicte entièrement la forme de la courbe : si $e = 0$, on a un cercle parfait ; si $e$ est entre $0$ et $1$, la courbe se referme en une ellipse (comme l'orbite de la Terre) ; si $e = 1$, elle s'ouvre tout juste en une parabole ; et au-delà de $1$, on obtient une hyperbole (la trajectoire d'une comète qui passe une seule fois près du Soleil avant de repartir à l'infini).

> [!note] Notes à prendre : Les Coniques
> * **Définition foyer–directrice :** $e = \frac{\|\vec{PO}\|}{\|\vec{PQ}\|} = \frac{\rho}{d - \rho \cos\varphi}$
> * **Équation polaire (origine au foyer $O$) :**
>   $$\frac{p}{\rho} = 1 + e \cos\varphi \quad \Longleftrightarrow \quad \rho(\varphi) = \frac{p}{1 + e\cos\varphi}$$
>   où $p = e d$ est le **paramètre** (définit la taille) et $e$ est l'**excentricité** (définit la forme).
> * **Classification selon $e$ :**
>   * $e = 0$ : Cercle (de rayon $\rho = p$)
>   * $0 < e < 1$ : Ellipse (trajectoire fermée, bornée)
>   * $e = 1$ : Parabole (trajectoire ouverte, limite)
>   * $e > 1$ : Hyperbole (trajectoire ouverte à deux branches)
> * **Paramètres de l'ellipse** (demi-grand axe $a$, demi-petit axe $b$, distance focale $c$) :
>   $$a^2 = b^2 + c^2 \quad ; \quad e = \frac{c}{a} \quad ; \quad p = \frac{b^2}{a} = a(1 - e^2)$$
>   * **Aire de l'ellipse :** $S = \pi a b$

![[phys101_kepler_coniques_coriolis.png]]

---

## 2. Mouvement Central et Loi des Aires (2ème loi de Kepler)

### Explication
Un mouvement est dit **central** lorsque la force (et donc l'accélération) qui agit sur le corps pointe en permanence vers un même point fixe $O$ (par exemple, la gravité du Soleil qui attire toujours la planète vers lui). Cette propriété géométrique toute simple a deux conséquences physiques majeures. Premièrement, comme la force est alignée avec le rayon vecteur $\vec{r}$, elle ne crée aucun moment de force : le **moment cinétique** $\vec{L}_O$ est donc strictement conservé. Puisque $\vec{L}_O$ est perpendiculaire à la fois à la position et à la vitesse et qu'il reste constant en direction, le mouvement est obligatoirement **plan**. Deuxièmement, la norme de ce moment cinétique est directement liée à la surface balayée par le rayon vecteur : c'est la **loi des aires**. Concrètement, plus une planète se rapproche du Soleil, plus elle doit accélérer pour balayer la même surface pendant le même intervalle de temps.

> [!note] Notes à prendre : Mouvement Central & Loi des Aires
> * **Condition de mouvement central :** $\vec{a}$ colinéaire à $\vec{r} \iff \vec{r} \wedge \vec{a} = \vec{0}$.
> * **Conservation du moment cinétique :**
>   $$\vec{L}_O = \vec{r} \wedge m\vec{v} = \text{constante} \implies \text{Mouvement plan}$$
> * **Constante des aires (en coordonnées polaires) :**
>   $$C = \rho^2 \dot{\varphi} = \text{constante}$$
> * **Vitesse aréolaire (aire balayée par unité de temps) :**
>   $$\dot{A}_O = \frac{1}{2} \|\vec{r} \wedge \vec{v}\| = \frac{|C|}{2} = \text{constante}$$
> * **2ème loi de Kepler :** Le rayon vecteur balaye des aires égales pendant des intervalles de temps égaux. Pour une orbite périodique de période $T$ et d'aire $S$ :
>   $$|C| = \frac{2S}{T}$$

---

## 3. Force en $1/\rho^2$, Formule de Binet, Énergie et 3ème loi de Kepler

### Explication
C'est ici que la magie de la mécanique céleste opère. Grâce à une astuce mathématique appelée la **formule de Binet**, on peut éliminer le temps de l'équation du mouvement pour relier directement l'accélération radiale à la forme géométrique de la trajectoire $\rho(\varphi)$. On démontre alors une équivalence fondamentale : une trajectoire est une conique dont $O$ est le foyer **si et seulement si** l'accélération est centrale et décroît comme l'inverse du carré de la distance ($\propto 1/\rho^2$), ce qui est exactement le cas de la gravitation universelle et de la force électrostatique !

De plus, ce système conserve son **énergie mécanique** $E$. Le signe de cette énergie suffit à lui seul à prédire le destin du corps : si l'énergie totale est négative, le corps est "piégé" dans le puits de potentiel (état lié) et tourne en boucle sur une **ellipse**. Si l'énergie est nulle ou positive, le corps a assez de vitesse pour s'échapper à l'infini sur une **parabole** ou une **hyperbole**. Enfin, pour les ellipses, en combinant la loi des aires et les paramètres géométriques, on obtient la **3ème loi de Kepler**, qui relie de manière universelle la durée d'une révolution (la période $T$) à la taille de l'orbite (le demi-grand axe $a$).

> [!note] Notes à prendre : Accélération en $\rho^{-2}$, Énergie et Période
> * **Accélération en $\rho^{-2}$ :**
>   $$\vec{a} = -\chi \frac{\vec{r}}{\|\vec{r}\|^3} \quad \left(a_\rho = -\frac{\chi}{\rho^2}\right)$$
>   * Gravitation : $\chi = GM$
>   * Électrostatique : $\chi = -\frac{qQ}{4\pi \epsilon_0 m}$
> * **Formule de Binet :**
>   $$a_\rho = -\frac{C^2}{\rho^2} \left[ \frac{d^2}{d\varphi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho} \right]$$
> * **Lien entre dynamique et géométrie (1ère loi de Kepler) :**
>   $$|\chi| = \frac{C^2}{p} = \frac{C^2 a}{b^2} \quad \text{et} \quad p = \frac{C^2}{|\chi|}$$
> * **Conservation de l'énergie (spécifique $K$ et totale $E = mK$) :**
>   $$K = \frac{1}{2} v^2 - \frac{\chi}{\rho} = \text{constante} \quad ; \quad E = \frac{1}{2} m v^2 - \frac{m\chi}{\rho}$$
>   * $K < 0 \implies$ **Ellipse** (état lié)
>   * $K = 0 \implies$ **Parabole** (vitesse de libération)
>   * $K > 0 \implies$ **Hyperbole** (état libre)
> * **3ème loi de Kepler (période d'une ellipse) :**
>   $$T = 2\pi \sqrt{\frac{a^3}{\chi}} \quad \Longleftrightarrow \quad \frac{T^2}{a^3} = \frac{4\pi^2}{GM}$$

---

## 4. Le Problème à Deux Corps

### Explication
Jusqu'ici, nous avons supposé que le centre d'attraction (comme le Soleil) était parfaitement immobile. En réalité, d'après la 3ème loi de Newton (action-réaction), la planète attire aussi le Soleil ! Heureusement, un changement de variables très élégant permet de ramener ce problème complexe à deux problèmes simples et indépendants. On sépare le mouvement en deux : d'une part, le mouvement du **centre de masse** $G$ du système (qui avance simplement en ligne droite à vitesse constante s'il n'y a pas de force extérieure) ; d'autre part, le mouvement **relatif** d'un corps par rapport à l'autre. On découvre que ce mouvement relatif est exactement identique à celui d'une particule fictive unique, soumise à la force centrale, mais dont la masse est remplacée par la **masse réduite** $\mu$.

> [!note] Notes à prendre : Problème à Deux Corps
> * **Masses caractéristiques :**
>   * Masse totale : $M = m_1 + m_2$
>   * Masse réduite : $\mu = \frac{m_1 m_2}{m_1 + m_2}$
> * **Changement de variables :**
>   * Position du centre de masse : $\vec{r}_G = \frac{m_1 \vec{r}_1 + m_2 \vec{r}_2}{m_1 + m_2}$
>   * Vecteur relatif : $\vec{r} = \vec{r}_2 - \vec{r}_1$
> * **Équations du mouvement découplées (système isolé) :**
>   $$M \ddot{\vec{r}}_G = \vec{0} \quad \text{(translation uniforme)}$$
>   $$\mu \ddot{\vec{r}} = \vec{F}_{1 \to 2} \quad \text{(problème à force centrale équivalent)}$$
> * **Décomposition des constantes du mouvement :**
>   * Énergie cinétique : $T = \frac{1}{2} M \vec{v}_G^2 + \frac{1}{2} \mu \vec{v}^2 \implies E = E_G + E_r$
>   * Moment cinétique : $\vec{L}_O = \vec{r}_G \wedge M\vec{v}_G + \vec{r} \wedge \mu\vec{v}$

---

## 5. Dynamique Terrestre et Force de Coriolis

### Explication
Lorsque l'on étudie un mouvement à la surface de la Terre (comme la chute d'un objet ou le déplacement d'une masse d'air), notre laboratoire n'est pas un référentiel galiléen car la Terre tourne sur elle-même à vitesse angulaire constante $\vec{\omega}$. Pour pouvoir continuer à utiliser la loi de Newton dans notre repère terrestre, il faut ajouter deux forces d'inertie. La première est la force **centrifuge** ($-m\vec{\omega} \wedge (\vec{\omega} \wedge \vec{OP})$) : comme elle ne dépend que de la position, on l'absorbe directement dans la définition de la gravité locale $\vec{g}$ (c'est pour cela que le fil à plomb ne pointe pas exactement vers le centre de la Terre). La seconde est la célèbre **force de Coriolis** ($-2m\vec{\omega} \wedge \vec{v}_r$), qui n'apparaît que lorsque l'objet est en mouvement. C'est elle qui dévie les projectiles vers la droite dans l'hémisphère Nord, qui dévie légèrement vers l'Est un objet en chute libre, et qui fait tourner les cyclones.

> [!note] Notes à prendre : Dynamique Terrestre
> * **Loi de Newton dans le référentiel terrestre ($\dot{\vec{\omega}} = \vec{0}$) :**
>   $$m \vec{a}_r(P) = m \vec{g} + \vec{F} - 2m \vec{\omega} \wedge \vec{v}_r(P)$$
>   *(où $\vec{g}$ inclut déjà la correction centrifuge $-\vec{\omega} \wedge (\vec{\omega} \wedge \vec{OP})$).*
> * **Accélération de Coriolis :** $\vec{a}_c = 2 \vec{\omega} \wedge \vec{v}_r(P)$
> * **Repère local lié à la Terre** $(A, x, y, z)$ à la latitude $\varphi$ :
>   * $x$ : vers le **Sud**
>   * $y$ : vers l'**Est**
>   * $z$ : vers le **Cosmos** (verticale ascendante)
> * **Vecteurs dans ce repère :**
>   $$\vec{\omega} = \begin{pmatrix} -\omega \cos\varphi \\ 0 \\ \omega \sin\varphi \end{pmatrix} \quad ; \quad \vec{v}_r = \begin{pmatrix} \dot{x} \\ \dot{y} \\ \dot{z} \end{pmatrix} \quad ; \quad \vec{g} = \begin{pmatrix} 0 \\ 0 \\ -g \end{pmatrix}$$
> * **Équations du mouvement en chute libre ($\vec{F} = \vec{0}$) :**
>   $$\begin{cases} \ddot{x} = 2\dot{y}\omega \sin\varphi \\ \ddot{y} = -2\dot{z}\omega \cos\varphi - 2\dot{x}\omega \sin\varphi \\ \ddot{z} = 2\dot{y}\omega \cos\varphi - g \end{cases}$$
> * **Pendule de Foucault** (mouvement quasi-horizontal $\dot{z} \approx 0$) : déviation latérale $s = \omega \sin\varphi \, v_0 t^2$ et rotation angulaire du plan d'oscillation :
>   $$\Delta\phi = \omega t \sin\varphi \quad (\text{avec } \omega \approx 7.29 \times 10^{-5}\text{ rad/s})$$

---

## Pour aller plus loin
- **Démonstrations complètes** : [[Ch12_Kepler_Forces_Centrales|Ch. XII — Kepler (Cours complet)]]
- **Entraînement** : [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices corrigés — Lagrange, Kepler & Coriolis]]