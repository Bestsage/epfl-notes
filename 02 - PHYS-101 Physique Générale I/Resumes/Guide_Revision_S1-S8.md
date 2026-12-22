---
title: "Physique Générale I — Guide de Survie & Condensé (Semaines 1 à 8)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-8"
type: "resume"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/resume
  - theme/cinematique
  - theme/oscillateurs
  - theme/corps-solide
  - theme/angles-euler
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch10_Lagrange_I|Suite : Ch. X Lagrange I]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_S1-S8_Mecanique_Solide_Euler|Exercices S1–S8]]

# Guide de Survie & Condensé : Physique Générale I (Semaines 1 à 8)

> [!info] Objectif de cette note
> Ce document est conçu pour ta **deuxième passe de révision**. Pour chaque semaine, tu trouveras :
> 1. **La Théorie pure** : Les définitions, théorèmes et formules exactes du cours.
> 2. **Comment ça s'applique (Pratique)** : La traduction concrète des formules dans les exercices des séries, les astuces de résolution et les pièges classiques d'examen.

---

## Le Fil Rouge : La Méthode Universelle (Les 7 Étapes)

Dans tout le cours du Dr. Müllhaupt, dès qu'un problème de dynamique se présente, tu dois suivre **strictement** ce canevas :

1. **Référentiel et repère** : Définir le référentiel (souvent le laboratoire, supposé galiléen) et poser un repère orthonormé direct, fixe ou mobile (ex: $(O, \hat{x}, \hat{y}, \hat{z})$ ou $(O, \vec{e}_r, \vec{e}_\theta, \vec{e}_z)$). *Faire un grand dessin !*
2. **Coordonnées et liaisons** : Identifier les degrés de liberté et écrire mathématiquement les contraintes géométriques (ex: fil tendu $x^2 + y^2 = l^2$, roulement sans glissement $\vec{v}_A = \vec{0}$).
3. **Bilan des forces (Modèle de force)** : Lister les forces extérieures (Poids $m\vec{g}$, Ressort $\vec{F}_r$, Frottement $\vec{F}_f$) et les forces de liaison ($\vec{T}$, $\vec{N}$).
4. **Lois de la dynamique** : Écrire $\sum \vec{F}_{\text{ext}} = m\vec{a}$ (et/ou $\frac{d\vec{L}_O}{dt} = \vec{M}_O$).
5. **Équations du mouvement (EDM)** : Projeter les lois vectorielles dans le repère choisi et injecter la cinématique ($\vec{a}$ en fonction des coordonnées).
6. **Résolution / Constantes du mouvement** : Intégrer les équations différentielles ou utiliser les intégrales premières (Énergie, Moment cinétique) avec les conditions initiales.
7. **Réponse aux questions** : Exploiter les équations horaires (trouver un temps maximal, une portée, un angle de décollement, etc.).

---

## Semaine 1 : Outils Vectoriels & Cinématique de Base

### 1. La Théorie

* **Produit scalaire** (donne un scalaire, mesure la projection) :
  $$\vec{a} \cdot \vec{b} = \|\vec{a}\| \|\vec{b}\| \cos\alpha = a_1 b_1 + a_2 b_2 + a_3 b_3$$
* **Produit vectoriel** (donne un vecteur $\perp$ au plan formé par $\vec{a}$ et $\vec{b}$) :
  $$\vec{a} \wedge \vec{b} = \begin{vmatrix} \hat{x} & \hat{y} & \hat{z} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix}, \quad \|\vec{a} \wedge \vec{b}\| = \|\vec{a}\| \|\vec{b}\| |\sin\alpha|$$
* **Produit mixte** (donne le volume orienté du parallélépipède) :
  $$(\vec{a} \wedge \vec{b}) \cdot \vec{c} = \det(\vec{a}, \vec{b}, \vec{c}) = \begin{vmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{vmatrix}$$
* **Double produit vectoriel (Produit triple)** :
  $$\vec{a} \wedge (\vec{b} \wedge \vec{c}) = (\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c}$$
* **Cinématique & Règle de Leibniz** :
  Si un vecteur s'écrit dans une base $\vec{OP}(t) = \sum_{i=1}^3 x_i(t) \hat{e}_i(t)$, sa dérivée temporelle est :
  $$\vec{v}_P = \frac{d\vec{OP}}{dt} = \sum_{i=1}^3 \dot{x}_i \hat{e}_i + \sum_{i=1}^3 x_i \frac{d\hat{e}_i}{dt}$$
  *(Si le repère est fixe, $\frac{d\hat{e}_i}{dt} = \vec{0}$).*

### 2. Comment ça s'applique (Pratique)

> [!tip] Applications directes (Série 1)
> * **Trouver un angle $\theta$ entre deux vecteurs** : Utilise toujours le produit scalaire $\cos\theta = \frac{\vec{OA} \cdot \vec{OB}}{\|\vec{OA}\| \|\vec{OB}\|}$.
> * **Projection orthogonale de $\vec{AB}$ sur $\vec{OA}$** : C'est le vecteur $\vec{P} = \left(\vec{AB} \cdot \frac{\vec{OA}}{\|\vec{OA}\|}\right) \frac{\vec{OA}}{\|\vec{OA}\|} = \frac{\vec{AB} \cdot \vec{OA}}{\|\vec{OA}\|^2} \vec{OA}$.
> * **Calculer l'aire d'un triangle $OAB$** : La norme du produit vectoriel donne l'aire du parallélogramme. Donc $\text{Aire}(OAB) = \frac{1}{2} \|\vec{OA} \wedge \vec{OB}\|$.
> * **Vérifier que 4 points $A, B, C, D$ sont coplanaires** : Construis 3 vecteurs partant du même point ($\vec{AB}, \vec{AC}, \vec{AD}$) et montre que leur produit mixte (déterminant) vaut $0$ : $\det(\vec{AB}, \vec{AC}, \vec{AD}) = 0$.

---

## Semaine 2 : Lois de Newton, Balistique & Problème à 2 Corps

### 1. La Théorie

* **Les 3 lois de Newton** :
  1. *Inertie* : Sans force extérieure, $\vec{v} = \text{cste}$.
  2. *Dynamique* : $\vec{F} = m\vec{a} = m\frac{d^2\vec{OP}}{dt^2}$ (dans un référentiel galiléen, à masse constante).
  3. *Action-Réaction* : $\vec{F}_{1 \to 2} = -\vec{F}_{2 \to 1}$ (et les forces sont colinéaires à $\vec{P_1P_2}$).
* **Balistique sans frottement** ($\vec{F} = m\vec{g} = -mg\hat{z}$) :
  $$\ddot{x} = 0, \quad \ddot{y} = 0, \quad \ddot{z} = -g \implies \begin{cases} x(t) = v_{0x}t + x_0 \\ z(t) = -\frac{1}{2}gt^2 + v_{0z}t + z_0 \end{cases}$$
* **Balistique avec frottement visqueux** ($\vec{F}_f = -b\vec{v}$, posons $\beta = \frac{b}{m}$) :
  $$\begin{cases} \ddot{x} = -\beta \dot{x} \\ \ddot{z} = -g - \beta \dot{z} \end{cases} \implies \begin{cases} x(t) = x_0 + \frac{v_{0x}}{\beta}\left(1 - e^{-\beta t}\right) \\ \dot{z}(t) = -\frac{g}{\beta} + \left(v_{0z} + \frac{g}{\beta}\right)e^{-\beta t} \end{cases}$$
* **Centre de masse ($G$) et théorème du CM** :
  $$\vec{OG} = \frac{\sum m_\alpha \vec{OP}_\alpha}{M}, \quad M = \sum m_\alpha \implies M\vec{a}_G = \sum \vec{F}_{\text{ext}}$$
  *(Toutes les forces internes s'annulent par action-réaction !)*
* **Problème à deux corps ($m_1, m_2$)** :
  En posant $\vec{r} = \vec{P_1P_2}$ (position relative) et la **masse réduite** $\mu = \frac{m_1 m_2}{m_1 + m_2}$ :
  $$\mu \ddot{\vec{r}} = \vec{F}_{1 \to 2} + \frac{\mu}{m_2}\vec{F}_{\text{ext}, 2} - \frac{\mu}{m_1}\vec{F}_{\text{ext}, 1}$$
  *(Si la force externe est la gravité $\vec{F}_{\text{ext}, i} = m_i \vec{g}$, les deux derniers termes s'annulent et $\mu \ddot{\vec{r}} = \vec{F}_{1 \to 2}$ !)*

### 2. Comment ça s'applique (Pratique)

> [!tip] Stratégies de résolution (Série 2)
> * **Équation de la trajectoire $z(x)$ (sans frottement)** : Isole $t = \frac{x - x_0}{v_{0x}}$ dans l'équation en $x$ et injecte-le dans $z(t)$. Tu obtiens une parabole :
>   $$z(x) = -\frac{g}{2v_0^2 \cos^2\alpha}x^2 + x\tan\alpha + z_0$$
> * **Astuce trigonométrique pour les angles de tir (Ex. Boules de neige)** : Si tu cherches l'angle $\alpha$ pour atteindre une cible en $(D, y_f)$, utilise l'identité $\frac{1}{\cos^2\alpha} = 1 + \tan^2\alpha$. Tu obtiens une équation du 2nd degré en $u = \tan\alpha$, ce qui explique pourquoi il y a **deux angles de tir possibles** (tir tendu et tir en cloche).
> * **Vitesse limite avec frottement** : Sans même résoudre l'EDO, quand $t \to \infty$, l'accélération $\ddot{z} \to 0$. Donc $0 = -g - \frac{b}{m}v_{\lim} \implies v_{\lim} = -\frac{mg}{b}$.

---

## Semaine 3 : Oscillateur Harmonique I (Ressorts & Pendules)

### 1. La Théorie

* **Loi de Hooke (Ressort de raideur $k$ et longueur à vide $l_0$)** :
  * **En 1D** : $\vec{F} = -k(x - l_0)\hat{x}$.
  * **En 2D/3D (Formule vectorielle générale de Müllhaupt)** : Pour un ressort attaché entre $P_1$ et $P_2$, la force exercée par $1$ sur $2$ est :
    $$\vec{F}_{1 \to 2} = -k\left(\vec{P_1P_2} - l_0 \widehat{P_1P_2}\right) = -k\left(1 - \frac{l_0}{\|\vec{P_1P_2}\|}\right)\vec{P_1P_2}$$
* **Équation de l'oscillateur harmonique** :
  $$\ddot{u} + \omega_0^2 u = 0 \quad \text{avec} \quad \omega_0 = \sqrt{\frac{k}{m}} \text{ [rad/s]}, \quad f = \frac{\omega_0}{2\pi} \text{ [Hz]}, \quad T = \frac{2\pi}{\omega_0} \text{ [s]}$$
  * **Solution générale** : $u(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t) = u(0)\cos(\omega_0 t) + \frac{\dot{u}(0)}{\omega_0}\sin(\omega_0 t)$.
* **Les 3 méthodes de modélisation du Pendule Simple (masse $m$, fil de longueur $l$)** :
  1. **Repère fixe cartésien $(O, \hat{x}, \hat{y})$** : On pose $m\ddot{x} = mg + T_x$ et $m\ddot{y} = T_y$ avec la liaison géométrique $x^2 + y^2 = l^2$ et l'alignement de la tension $T_x y = T_y x$. On paramètre par $x = l\cos\theta, y = l\sin\theta$, on dérive deux fois et on combine : $(1)\sin\theta - (2)\cos\theta$ élimine $T$.
  2. **Repère mobile polaire $(O, \vec{e}_r, \vec{e}_\theta)$** : $\vec{OP} = l\vec{e}_r \implies \vec{a} = -l\dot{\theta}^2\vec{e}_r + l\ddot{\theta}\vec{e}_\theta$. En projetant $m\vec{g} + \vec{T} = m\vec{a}$ :
     * Selon $\vec{e}_\theta$ : $ml\ddot{\theta} = -mg\sin\theta \implies \ddot{\theta} + \frac{g}{l}\sin\theta = 0$ (Équation du mouvement).
     * Selon $\vec{e}_r$ : $T + mg\cos\theta = -ml\dot{\theta}^2 \implies T = -m(g\cos\theta + l\dot{\theta}^2)$ (Tension du fil).
  3. **Méthode des moments ($\frac{d\vec{L}_O}{dt} = \vec{M}_O$)** :
     * $\vec{L}_O = \vec{OP} \wedge m\vec{v} = ml^2\dot{\theta}\hat{z}$.
     * $\vec{M}_O = \vec{OP} \wedge (m\vec{g} + \vec{T}) = \vec{OP} \wedge m\vec{g} + \vec{0} = -mgl\sin\theta\hat{z}$.
     * Donne directement $ml^2\ddot{\theta} = -mgl\sin\theta$ sans jamais voir apparaître $\vec{T}$ !
  * **Approximation des petits angles ($\theta \ll 1$)** : $\sin\theta \approx \theta$ et $\cos\theta \approx 1 \implies \ddot{\theta} + \frac{g}{l}\theta = 0$ ($\omega_0 = \sqrt{g/l}$).

### 2. Comment ça s'applique (Pratique)

> [!warning] Pièges et Astuces (Série 3)
> * **Décalage par rapport au point d'équilibre** : Si ton équation du mouvement contient une constante (ex: $\ddot{x} + \frac{k}{m}x = g + \frac{k}{m}l_0$), **ne l'intègre pas directement** !
>   1. Trouve la position d'équilibre $\bar{x}$ en posant $\ddot{x} = 0$ (ici $\bar{x} = l_0 + \frac{mg}{k}$).
>   2. Pose le changement de variable $u(t) = x(t) - \bar{x}$ (écart à l'équilibre).
>   3. Comme $\ddot{u} = \ddot{x}$, l'équation devient simplement $\ddot{u} + \omega_0^2 u = 0$. Résous pour $u(t)$, puis écris $x(t) = \bar{x} + u(t)$.
> * **Systèmes avec poulies / palans** : Écris la longueur totale de la corde $L_{\text{corde}} = \text{constante}$ en fonction des positions des masses (ex: $2x_P + x_A = L$). En dérivant deux fois ($2\ddot{x}_P + \ddot{x}_A = 0$), tu relies les accélérations ! N'oublie pas qu'une poulie sans masse soumise à deux brins vers le haut et un vers le bas donne $2T = T_{\text{ressort}}$, ce qui multiplie la raideur apparente par $4$ dans l'EDO ($\ddot{x} + \frac{4k}{m}x = \dots$).
> * **Deux masses reliées par un ressort en vol libre** : Découple toujours le problème !
>   1. **Centre de masse** : $\ddot{\vec{OG}} = \vec{g}$ (trajectoire parabolique classique).
>   2. **Mouvement relatif** : La distance $r = \|\vec{P_1P_2}\|$ oscille avec la **masse réduite** $\mu = \frac{m_1 m_2}{m_1 + m_2}$, donc à la pulsation $\omega = \sqrt{\frac{k}{\mu}}$.

---

## Semaine 4 : Travail, Énergie, Puissance & Stabilité

### 1. La Théorie

* **Travail et Puissance** :
  $$\delta W = \vec{F} \cdot d\vec{r}, \quad W_{A \to B} = \int_A^B \vec{F} \cdot d\vec{r} = \int_{t_A}^{t_B} \vec{F} \cdot \vec{v} \, dt, \quad P(t) = \frac{\delta W}{dt} = \vec{F} \cdot \vec{v}$$
* **Liaison parfaite** : Une force de liaison $\vec{N}$ ou $\vec{T}$ est *parfaite* si elle est toujours perpendiculaire au déplacement ($\vec{N} \perp \vec{v}$). **Elle ne travaille pas** ($W_{\text{liaison}} = 0$).
* **Théorème de l'Énergie Cinétique** :
  $$E_c \equiv T = \frac{1}{2}m\vec{v}^2 \implies \Delta T = T_B - T_A = W_{A \to B}^{\text{toutes les forces}}$$
* **Forces conservatives et Énergie Potentielle ($V$ ou $E_p$)** :
  Une force est conservative si son travail ne dépend pas du chemin suivi. Elle dérive alors d'un potentiel scalaire $V(x,y,z)$ :
  $$\vec{F} = -\vec{\nabla} V = -\begin{pmatrix} \frac{\partial V}{\partial x} \\ \frac{\partial V}{\partial y} \\ \frac{\partial V}{\partial z} \end{pmatrix} \iff \vec{\nabla} \wedge \vec{F} = \vec{0} \quad \left(\text{i.e. } \frac{\partial F_i}{\partial x_j} = \frac{\partial F_j}{\partial x_i}\right)$$
  * **Potentiel gravifique** (si $\hat{z}$ pointe vers le haut) : $V_g(z) = mgz + \text{cste}$.
  * **Potentiel élastique (ressort)** : $V_{\text{el}}(l) = \frac{1}{2}k(l - l_0)^2 + \text{cste}$.
* **Conservation de l'Énergie Mécanique** :
  S'il n'y a que des forces conservatives et des liaisons parfaites :
  $$E = T + V = \text{constante} \iff \frac{d}{dt}(T + V) = 0$$
* **Équilibre et Stabilité (Système à 1 degré de liberté $q$, ex: $x$ ou $\theta$)** :
  * **Condition d'équilibre** en $q = q_0$ : $F(q_0) = 0 \iff \left.\frac{dV}{dq}\right|_{q_0} = 0$ (extremum du potentiel).
  * **Stabilité** :
    * Si $\left.\frac{d^2V}{dq^2}\right|_{q_0} > 0$ : Minimum local de $V$ $\implies$ **Équilibre STABLE**.
    * Si $\left.\frac{d^2V}{dq^2}\right|_{q_0} < 0$ : Maximum local de $V$ $\implies$ **Équilibre INSTABLE**.

### 2. Comment ça s'applique (Pratique)

> [!tip] Comment exploiter l'Énergie à fond (Série 4)
> * **Quand utiliser $E = T + V = \text{cste}$ plutôt que Newton ?** Dès que l'énoncé **ne parle pas du temps $t$** et te demande une vitesse en fonction d'une position ou d'un angle (ex: balançoire, looping, toboggan).
> * **Obtenir l'équation différentielle du mouvement avec l'énergie** :
>   Au lieu de projeter Newton, écris $E(\theta, \dot{\theta}) = \frac{1}{2}ml^2\dot{\theta}^2 + V(\theta)$. Dérive par rapport au temps par la règle de la chaîne :
>   $$\frac{dE}{dt} = ml^2\dot{\theta}\ddot{\theta} + \frac{dV}{d\theta}\dot{\theta} = \dot{\theta}\left(ml^2\ddot{\theta} + \frac{dV}{d\theta}\right) = 0 \implies \ddot{\theta} + \frac{1}{ml^2}\frac{dV}{d\theta} = 0$$
> * **Calculer la pulsation $\omega$ des petites oscillations autour d'un équilibre stable $q_0$** :
>   Pas besoin de tout redériver ! Fais un développement de Taylor de $V(q)$ à l'ordre 2 autour de $q_0$ :
>   $$V(q) \approx V(q_0) + \underbrace{V'(q_0)}_{=0}(q - q_0) + \frac{1}{2}V''(q_0)(q - q_0)^2$$
>   Par identification avec un ressort $\frac{1}{2}k_{\text{eff}}u^2$ (ou en injectant dans l'EDO ci-dessus) :
>   * Si la coordonnée est une longueur $x$ ($T = \frac{1}{2}m\dot{x}^2$) : $\omega = \sqrt{\frac{V''(x_0)}{m}}$.
>   * Si la coordonnée est un angle $\theta$ ($T = \frac{1}{2}ml^2\dot{\theta}^2$ ou $\frac{1}{2}I\dot{\theta}^2$) : $\omega = \sqrt{\frac{V''(\theta_0)}{ml^2}}$.

![[phys101_potentiel_stabilite_anneau.png]]

---

## Semaine 5 : Oscillateur Harmonique II (Amorti, Forcé & Résonance)

### 1. La Théorie

* **1. Oscillateur Amorti Libre** (frottement visqueux $\vec{F}_f = -b\vec{v}$) :
  $$\ddot{x} + \frac{b}{m}\dot{x} + \frac{k}{m}x = 0 \iff \ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = 0 \quad \text{avec} \quad \gamma = \frac{b}{2m}, \quad \omega_0 = \sqrt{\frac{k}{m}}$$
  * **Régime sous-critique (faible amortissement, $\gamma < \omega_0$)** :
    $$x_h(t) = e^{-\gamma t}\left(A\cos(\Omega t) + B\sin(\Omega t)\right) \quad \text{avec} \quad \Omega = \sqrt{\omega_0^2 - \gamma^2}$$
  * **Temps de relaxation** : $\tau = \frac{1}{2\gamma} = \frac{m}{b}$ (caractérise la décroissance de l'énergie $E(t) \propto e^{-2\gamma t} = e^{-t/\tau}$).
  * **Facteur de qualité** : $Q = \Omega \tau = \sqrt{\frac{k}{m} - \frac{b^2}{4m^2}}\frac{m}{b} \approx \frac{\omega_0}{2\gamma}$ (nombre sans dimension mesurant la finesse de la résonance et le nombre d'oscillations avant amortissement).
* **2. Oscillateur Amorti et Forcé** :
  $$\ddot{x} + \frac{b}{m}\dot{x} + \frac{k}{m}x = F_0\sin(\omega t) + F_1\cos(\omega t)$$
  La solution complète est $x(t) = x_h(t) + x_p(t)$, où $x_h(t)$ est le régime **transitoire** (qui meurt en $e^{-\gamma t}$) et $x_p(t)$ est le régime **stationnaire (permanent)** qui oscille à la même pulsation $\omega$ que l'excitation :
  $$x_p(t) = \alpha_0\sin(\omega t) + \alpha_1\cos(\omega t)$$
* **Méthode matricielle de Müllhaupt pour trouver $\alpha_0$ et $\alpha_1$** :
  En injectant $x_p(t)$ dans l'EDO et en identifiant les termes devant $\sin(\omega t)$ et $\cos(\omega t)$, on obtient le système matriciel :
  $$\begin{pmatrix} \frac{k}{m} - \omega^2 & -\frac{b}{m}\omega \\ \frac{b}{m}\omega & \frac{k}{m} - \omega^2 \end{pmatrix} \begin{pmatrix} \alpha_0 \\ \alpha_1 \end{pmatrix} = \begin{pmatrix} F_0 \\ F_1 \end{pmatrix}$$
  *(Attention à l'ordre : ligne 1 = coeff de $\sin(\omega t)$, ligne 2 = coeff de $\cos(\omega t)$ avec $\alpha_0$ pour $\sin$ et $\alpha_1$ pour $\cos$ !)*
  En inversant la matrice $2 \times 2$, l'amplitude stationnaire vaut :
  $$\hat{\alpha}(\omega) = \sqrt{\alpha_0^2 + \alpha_1^2} = \frac{\sqrt{F_0^2 + F_1^2}}{\sqrt{\left(\frac{k}{m} - \omega^2\right)^2 + \left(\frac{b}{m}\omega\right)^2}}$$
* **3. Résonance et Battements** :
  * **Pulsation de résonance d'amplitude** : Le dénominateur de $\hat{\alpha}(\omega)$ est minimal lorsque $\frac{d}{d(\omega^2)}\left[(\omega_0^2 - \omega^2)^2 + 4\gamma^2\omega^2\right] = 0$, soit :
    $$\omega_r = \sqrt{\omega_0^2 - 2\gamma^2} = \sqrt{\frac{k}{m} - \frac{b^2}{2m^2}}$$
  * **Battements (Non-amorti $b=0$, forcé à $\omega \approx \omega_0$)** :
    Si $x(0)=0, \dot{x}(0)=0$ et $\ddot{x} + \omega_0^2 x = A\sin(\omega t)$, alors :
    $$x(t) = \frac{A}{\omega_0^2 - \omega^2}\left(\sin(\omega t) - \frac{\omega}{\omega_0}\sin(\omega_0 t)\right) \approx \frac{2A}{\omega_0^2 - \omega^2}\sin\left(\frac{\omega - \omega_0}{2}t\right)\cos\left(\frac{\omega + \omega_0}{2}t\right)$$
    À la résonance exacte sans amortissement ($\omega = \omega_0$), l'amplitude diverge linéairement : $x(t) \propto t\cos(\omega_0 t)$.

### 2. Comment ça s'applique (Pratique)

> [!example] Cas typiques de la Série 5 (Le Salaire de la Peur, Piston...)
> * **Excitation par la base / le support** : Si une masse en $z(t)$ est posée sur un ressort dont l'autre extrémité suit le profil d'une route $h(x)$ avec $x = vt$ :
>   1. Si la route fait des vagues de longueur $L$ et hauteur $H$ (crête à creux), alors $h(x) = \frac{H}{2}\sin\left(\frac{2\pi}{L}x\right) \implies h(t) = \frac{H}{2}\sin(\omega t)$ avec $\omega = \frac{2\pi v}{L}$.
>   2. La longueur du ressort est $z(t) - h(t)$. La force du ressort est donc $-k(z(t) - h(t) - l_0)$.
>   3. L'équation de Newton donne $m\ddot{z} = -mg - k(z - h(t) - l_0) \implies \ddot{z} + \frac{k}{m}z = \frac{k}{m}h(t) + \left(\frac{k}{m}l_0 - g\right)$.
>   4. Décale d'abord la constante gravitationnelle en posant $u(t) = z(t) - z_{\text{eq}}$ pour obtenir $\ddot{u} + \omega_0^2 u = \omega_0^2 \frac{H}{2}\sin(\omega t)$.
> * **Temps d'attente pour atteindre $P\%$ du régime stationnaire** : L'enveloppe du transitoire décroît en $1 - e^{-\gamma t}$. Si on veut atteindre $95\%$ de l'amplitude finale, on pose $e^{-\gamma t} = 1 - 0.95 = 0.05 \implies t = -\frac{\ln(0.05)}{\gamma}$.

![[phys101_oscillateur_amorti_resonance.png]]

---

## Semaine 6 : Rotations, Formule de Poisson & Coordonnées Curvilignes

### 1. La Théorie

* **Moments d'une force et Moment cinétique (par rapport à un point fixe $O$)** :
  $$\vec{M}_O = \vec{OP} \wedge \vec{F}, \quad \vec{L}_O = \vec{OP} \wedge m\vec{v}_P \implies \frac{d\vec{L}_O}{dt} = \vec{M}_O$$
* **Matrice de rotation plane (angle $\theta$ autour de $\hat{z}$)** :
  $$\begin{pmatrix} \vec{e}_r \\ \vec{e}_\theta \end{pmatrix} = \begin{pmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{pmatrix} \begin{pmatrix} \hat{x} \\ \hat{y} \end{pmatrix} \iff \begin{pmatrix} \hat{x} \\ \hat{y} \end{pmatrix} = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \begin{pmatrix} \vec{e}_r \\ \vec{e}_\theta \end{pmatrix}$$
* **Formule de Poisson (Dérivée d'un vecteur unitaire d'un repère tournant à $\vec{\omega}$)** :
  $$\frac{d\hat{e}_i}{dt} = \vec{\omega} \wedge \hat{e}_i$$
* **Systèmes de coordonnées curvilignes (À connaître ou savoir retrouver en 30 secondes)** :

| Système | Position $\vec{OP}$ et Rotation $\vec{\omega}$ | Vitesse $\vec{v}_P = \frac{d\vec{OP}}{dt}$ | Accélération $\vec{a}_P = \frac{d\vec{v}_P}{dt}$ | Élément de volume $dV$ |
| :--- | :--- | :--- | :--- | :--- |
| **Polaire / Cylindrique** $(\rho, \varphi, z)$ Base $(\vec{e}_\rho, \vec{e}_\varphi, \vec{e}_z)$ | $\vec{OP} = \rho\vec{e}_\rho + z\vec{e}_z$ <br><br> $\vec{\omega} = \dot{\varphi}\vec{e}_z$ | $\dot{\rho}\vec{e}_\rho + \rho\dot{\varphi}\vec{e}_\varphi + \dot{z}\vec{e}_z$ | $(\ddot{\rho} - \rho\dot{\varphi}^2)\vec{e}_\rho$ <br> $+ (\rho\ddot{\varphi} + 2\dot{\rho}\dot{\varphi})\vec{e}_\varphi$ <br> $+ \ddot{z}\vec{e}_z$ | $dV = \rho \, d\rho \, d\varphi \, dz$ |
| **Sphérique** $(r, \theta, \varphi)$ Base $(\vec{e}_r, \vec{e}_\theta, \vec{e}_\varphi)$ | $\vec{OP} = r\vec{e}_r$ <br><br> $\vec{\omega} = \dot{\varphi}\hat{z} + \dot{\theta}\vec{e}_\varphi$ $= \dot{\varphi}\cos\theta\vec{e}_r - \dot{\varphi}\sin\theta\vec{e}_\theta + \dot{\theta}\vec{e}_\varphi$ | $\dot{r}\vec{e}_r + r\dot{\theta}\vec{e}_\theta + r\sin\theta\dot{\varphi}\vec{e}_\varphi$ | $(\ddot{r} - r\dot{\theta}^2 - r\sin^2\theta\dot{\varphi}^2)\vec{e}_r$ <br> $+ (r\ddot{\theta} + 2\dot{r}\dot{\theta} - r\sin\theta\cos\theta\dot{\varphi}^2)\vec{e}_\theta$ <br> $+ (r\sin\theta\ddot{\varphi} + 2\dot{r}\dot{\varphi}\sin\theta + 2r\dot{\theta}\dot{\varphi}\cos\theta)\vec{e}_\varphi$ | $dV = r^2\sin\theta \, dr \, d\theta \, d\varphi$ |

### 2. Comment ça s'applique (Pratique)

> [!tip] Astuces pour les problèmes en repère tournant (Série 6)
> * **Simplifier AVANT de dériver !** Si un point matériel évolue dans un tube incliné d'un angle $\theta = \text{cste}$ qui tourne à $\dot{\varphi} = \omega = \text{cste}$ (Ex. 4 Série 6), ou sur un anneau de rayon $R = \text{cste}$ (Ex. 6 Série 6) :
>   * **Méthode rapide** : Pose directement les contraintes dans $\vec{OP}$ et dans $\vec{\omega}$ dès le départ !
>   * Exemple du tube (sphérique avec $\theta = \text{cste}$ et $\dot{\varphi} = \omega$) : $\vec{\omega} = \omega\cos\theta\vec{e}_r - \omega\sin\theta\vec{e}_\theta$.
>   * Dérive $\vec{OP} = r\vec{e}_r$ avec Poisson : $\vec{v} = \dot{r}\vec{e}_r + r(\vec{\omega} \wedge \vec{e}_r) = \dot{r}\vec{e}_r + r\omega\sin\theta\vec{e}_\varphi$.
>   * Redérive une fois : $\vec{a} = \ddot{r}\vec{e}_r + \dot{r}(\vec{\omega} \wedge \vec{e}_r) + \dot{r}\omega\sin\theta\vec{e}_\varphi + r\omega\sin\theta(\vec{\omega} \wedge \vec{e}_\varphi)$. C'est 10 fois plus rapide et sûr que d'apprendre la formule générale sphérique par cœur !
> * **Frottement sec (Statique vs Cinétique)** :
>   * **Statique (pas de glissement)** : $\|\vec{F}_f\| \le \mu_s \|\vec{N}\|$. Attention, $F_f$ est une **inconnue** que l'on détermine par l'équilibre, et on injecte ensuite dans l'inégalité pour trouver une condition limite (ex: $\omega_{\min}$ du manège).
>   * **Cinétique (ça glisse)** : $\vec{F}_f = -\mu_c \|\vec{N}\| \hat{v}_{\text{glissement}}$ (toujours opposée à la vitesse relative de glissement).

---

## Semaine 7 : Dynamique et Cinématique du Corps Solide

### 1. La Théorie

* **Cinématique du solide (Formule de transfert des vitesses / Varignon)** :
  Pour tous points $A$ et $B$ appartenant à un **même corps solide** animé d'une vitesse angulaire $\vec{\omega}$ :
  $$\vec{v}_B = \vec{v}_A + \vec{\omega} \wedge \vec{AB}$$
* **Condition de Roulement Sans Glissement (RSG)** :
  Si le solide $\mathcal{S}_1$ touche le solide $\mathcal{S}_2$ au point géométrique $C$, il y a RSG si et seulement si les points matériels en contact ont la même vitesse :
  $$\vec{v}_{C \in \mathcal{S}_1} = \vec{v}_{C \in \mathcal{S}_2}$$
  *(Si $\mathcal{S}_2$ est le sol fixe, alors $\vec{v}_{C \in \mathcal{S}_1} = \vec{0} \implies \vec{v}_G + \vec{\omega} \wedge \vec{GC} = \vec{0}$).*
* **Les Formules de Transfert (Moments et Moment Cinétique)** :
  * **Moment de force** : $\vec{M}_B = \vec{M}_A + \vec{BA} \wedge \vec{F}_{\text{tot}}$ (où $\vec{F}_{\text{tot}} = \sum \vec{F}_{\text{ext}}$).
  * **Moment cinétique** : $\vec{L}_A = \vec{L}_G + \vec{AG} \wedge M\vec{v}_G$.
* **Tenseur d'inertie en $G$ ($\mathbf{I}_G$) et Moment cinétique propre** :
  Dans un repère attaché au centre de masse $(G, \hat{x}, \hat{y}, \hat{z})$ avec $\vec{GP}_\alpha = (x_\alpha, y_\alpha, z_\alpha)^T$ :
  $$\vec{L}_G = \mathbf{I}_G \vec{\omega}, \quad \mathbf{I}_G = \begin{pmatrix} \sum m_\alpha(y_\alpha^2 + z_\alpha^2) & -\sum m_\alpha x_\alpha y_\alpha & -\sum m_\alpha x_\alpha z_\alpha \\ -\sum m_\alpha x_\alpha y_\alpha & \sum m_\alpha(x_\alpha^2 + z_\alpha^2) & -\sum m_\alpha y_\alpha z_\alpha \\ -\sum m_\alpha x_\alpha z_\alpha & -\sum m_\alpha y_\alpha z_\alpha & \sum m_\alpha(x_\alpha^2 + y_\alpha^2) \end{pmatrix}$$
  *(Pour un corps continu de densité $\rho$, remplacer $\sum m_\alpha$ par $\iiint \rho \, dV$).*
  * **Moments d'inertie classiques autour de l'axe de révolution** :
    * Anneau / Cylindre creux : $I_G = mR^2$.
    * Disque / Cylindre plein : $I_G = \frac{1}{2}mR^2$ (et $I_\perp = \frac{1}{12}m(L^2 + 3R^2)$).
    * Sphère pleine : $I_G = \frac{2}{5}mR^2$.
    * Tige fine de longueur $L$ (au centre) : $I_G = \frac{1}{12}mL^2$.
* **Théorème de Steiner (Axes parallèles)** :
  Si un axe passant par $O$ est parallèle à un axe passant par $G$ à une distance $d$ :
  $$I_O = I_G + Md^2$$
* **Changement de base du tenseur d'inertie** :
  Si on passe de la base $\mathcal{B}$ à $\mathcal{B}'$ via la matrice de rotation $R$ (telle que $\vec{\omega} = R\vec{\omega}'$) :
  $$\mathbf{I}'_G = R^T \mathbf{I}_G R$$
* **Lois de la Dynamique du Corps Solide** :
  $$\begin{cases} M\frac{d\vec{v}_G}{dt} = \sum \vec{F}_{\text{ext}} & \text{(Théorème du centre de masse)} \\ \frac{d\vec{L}_G}{dt} = \vec{M}_G & \text{(Théorème du moment cinétique en } G\text{)} \end{cases}$$
  *(Note : $\frac{d\vec{L}_O}{dt} = \vec{M}_O$ est aussi valide si $O$ est un point fixe, ou le point de contact instantané d'un cylindre circulaire roulant sans glisser sur un plan).*
* **Énergie Cinétique d'un Corps Solide (Théorème de Koenig)** :
  $$E_c = \underbrace{\frac{1}{2}M\vec{v}_G^2}_{\text{Translation}} + \underbrace{\frac{1}{2}\vec{\omega} \cdot (\mathbf{I}_G \vec{\omega})}_{\text{Rotation propre}}$$

### 2. Comment ça s'applique (Pratique)

> [!warning] Les 2 Méthodes pour le Roulement Sans Glissement (Cylindre sur plan / feuille)
> Soit un cylindre qui roule sans glisser. Comment trouver son accélération $\ddot{\theta}$ ?
> 
> **Méthode A : En passant par le centre de masse $G$ (La plus sûre)**
> 1. Écris la cinématique du RSG au point de contact $C$ : $\vec{v}_C = \vec{v}_G + \vec{\omega} \wedge \vec{GC} = \vec{v}_{\text{sol}}$. Dérive par rapport au temps pour relier $a_G$ et $\dot{\omega}$ (attention aux signes selon l'orientation de tes axes !).
> 2. Écris la résultante : $m\vec{a}_G = m\vec{g} + \vec{N} + \vec{T}$ (où $\vec{T}$ est la force de frottement statique de liaison, **inconnue** ! Ne pose surtout pas $T = \mu N$).
> 3. Écris les moments en $G$ : $I_G \dot{\vec{\omega}} = \vec{GC} \wedge \vec{T}$ (car $m\vec{g}$ et $\vec{N}$ passent par $G$, donc leur moment en $G$ est nul).
> 4. Isole $T$ dans l'équation des moments et injecte-le dans l'équation de translation pour éliminer $T$.
> 
> **Méthode B : Directement au point de contact $O$ (Ultra-rapide)**
> 1. Calcule l'inertie en $O$ par Steiner : $I_O = I_G + mR^2$ (ex: $\frac{1}{2}mR^2 + mR^2 = \frac{3}{2}mR^2$).
> 2. Écris $\frac{d\vec{L}_O}{dt} = \vec{M}_O$. Comme $\vec{T}$ et $\vec{N}$ s'appliquent en $O$, leur bras de levier est nul ($\vec{OO} \wedge \vec{T} = \vec{0}$) ! Seul le poids crée un moment : $I_O \ddot{\theta} = \pm Rm g\sin\alpha \implies \ddot{\theta} = \frac{g\sin\alpha}{\frac{3}{2}R} = \frac{2g\sin\alpha}{3R}$.

---

## Semaine 8 : Angles d'Euler, Gyroscopes & Mouvements Relatifs

### 1. La Théorie

* **Cinématique des Référentiels Accélérés** :
  Soit un repère fixe $(O, \hat{x}_i)$ et un repère mobile $(A, \hat{y}_i)$ tournant à la vitesse angulaire $\vec{\omega}$ :
  * **Position** : $\vec{OP} = \vec{OA} + \vec{AP}$ avec $\vec{AP} = \sum_{i=1}^3 y_i \hat{y}_i$.
  * **Vitesse absolue** :
    $$\vec{v}_{\text{abs}}(P) = \vec{v}(A) + \underbrace{\sum \dot{y}_i \hat{y}_i}_{\vec{v}_{\text{rel}}} + \vec{\omega} \wedge \vec{AP} = \underbrace{\vec{v}(A) + \vec{\omega} \wedge \vec{AP}}_{\vec{v}_{\text{entraînement}}} + \vec{v}_{\text{rel}}$$
  * **Accélération absolue** :
    $$\vec{a}_{\text{abs}}(P) = \vec{a}(A) + \vec{a}_{\text{rel}} + \underbrace{2\vec{\omega} \wedge \vec{v}_{\text{rel}}}_{\text{Coriolis}} + \dot{\vec{\omega}} \wedge \vec{AP} + \underbrace{\vec{\omega} \wedge (\vec{\omega} \wedge \vec{AP})}_{\text{Centrifuge / Centripète}}$$
* **Les Angles d'Euler (Convention classique $3 - 1 - 3$ : $\psi, \theta, \varphi$)** :
  Permettent d'orienter un corps solide (repère $(G, \hat{x}'''_i)$) par rapport au repère fixe $(G, \hat{x}_i)$ via 3 rotations successives :
  1. **Précession $\psi$** autour de l'axe $3$ ($\hat{x}_3 = \hat{x}'_3$) : $(G, \hat{x}_i) \xrightarrow{R_3(\psi)} (G, \hat{x}'_i)$ avec $\vec{\omega}_\psi = \dot{\psi}\hat{x}'_3$.
  2. **Nutation $\theta$** autour de l'axe $1'$ ($\hat{x}'_1 = \hat{x}''_1$, ligne des nœuds) : $(G, \hat{x}'_i) \xrightarrow{R_1(\theta)} (G, \hat{x}''_i)$ avec $\vec{\omega}_\theta = \dot{\theta}\hat{x}''_1$.
  3. **Rotation propre $\varphi$** autour de l'axe $3''$ ($\hat{x}''_3 = \hat{x}'''_3$, axe de symétrie du solide) : $(G, \hat{x}''_i) \xrightarrow{R_3(\varphi)} (G, \hat{x}'''_i)$ avec $\vec{\omega}_\varphi = \dot{\varphi}\hat{x}'''_3$.
* **Matrices de passage élémentaires (du repère nouveau vers l'ancien : $\vec{u}_{\text{ancien}} = R \vec{u}_{\text{nouveau}}$)** :
  $$R_3(\alpha) = \begin{pmatrix} \cos\alpha & -\sin\alpha & 0 \\ \sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{pmatrix}, \quad R_1(\theta) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos\theta & -\sin\theta \\ 0 & \sin\theta & \cos\theta \end{pmatrix}$$
  *(Attention : Pour projeter les coordonnées d'un vecteur du repère ancien vers le repère nouveau, on utilise la transposée $R^T$ !)*
* **Vecteur vitesse angulaire totale $\vec{\omega}$** :
  $$\vec{\omega} = \dot{\psi}\hat{x}'_3 + \dot{\theta}\hat{x}''_1 + \dot{\varphi}\hat{x}'''_3$$
  * **Exprimé dans le repère intermédiaire $(G, \hat{x}''_i)$ (très utilisé pour les corps de révolution !)** :
    $$\vec{\omega} = \begin{pmatrix} \dot{\theta} \\ \dot{\psi}\sin\theta \\ \dot{\psi}\cos\theta + \dot{\varphi} \end{pmatrix}_{\hat{x}''_i}$$
  * **Exprimé dans le repère attaché au solide $(G, \hat{x}'''_i)$** :
    $$\vec{\omega} = \begin{pmatrix} \omega_1 \\ \omega_2 \\ \omega_3 \end{pmatrix}_{\hat{x}'''_i} = \begin{pmatrix} \dot{\psi}\sin\theta\sin\varphi + \dot{\theta}\cos\varphi \\ \dot{\psi}\sin\theta\cos\varphi - \dot{\theta}\sin\varphi \\ \dot{\psi}\cos\theta + \dot{\varphi} \end{pmatrix}_{\hat{x}'''_i}$$
* **Équations dynamiques d'Euler (Dérivation de $\vec{L}_G$ dans un repère mobile)** :
  $$\left.\frac{d\vec{L}_G}{dt}\right|_{\text{fixe}} = \left.\frac{d\vec{L}_G}{dt}\right|_{\text{repère mobile}} + \vec{\omega}_{\text{repère}} \wedge \vec{L}_G = \vec{M}_G$$
  Si le repère mobile est fixé au solide ($\vec{\omega}_{\text{repère}} = \vec{\omega}$) et aligné avec ses axes principaux d'inertie ($\mathbf{I}_G = \text{diag}(I_1, I_2, I_3)$), cela donne les **3 équations d'Euler** :
  $$\begin{cases} I_1 \dot{\omega}_1 + (I_3 - I_2)\omega_2\omega_3 = M_{G, 1} \\ I_2 \dot{\omega}_2 + (I_1 - I_3)\omega_3\omega_1 = M_{G, 2} \\ I_3 \dot{\omega}_3 + (I_2 - I_1)\omega_1\omega_2 = M_{G, 3} \end{cases}$$

### 2. Comment ça s'applique (Pratique)

> [!tip] Dompter les Angles d'Euler et les Gyroscopes (Série 7 Ex. 4 "La Meule" & Série 8)
> * **Changer un vecteur de repère sans s'embrouiller** (Assimilation 8) :
>   Si on te donne $\vec{\omega}$ dans $(G, \hat{x}'''_i)$ et qu'on le veut dans $(G, \hat{x}''_i)$, puis $(G, \hat{x}'_i)$, puis $(G, \hat{x}_i)$, procède **étape par étape** en faisant un petit schéma 2D de chaque rotation :
>   * Entre $\hat{x}''$ et $\hat{x}'''$, l'axe $3$ ne bouge pas ($\hat{x}'''_3 = \hat{x}''_3$) et on tourne de $\varphi$ :
>     $$\hat{x}'''_1 = \cos\varphi\hat{x}''_1 + \sin\varphi\hat{x}''_2, \quad \hat{x}'''_2 = -\sin\varphi\hat{x}''_1 + \cos\varphi\hat{x}''_2$$
>   * Remplace simplement $\hat{x}'''_i$ par son expression en $\hat{x}''_i$, puis recommence avec $\theta$ (où $\hat{x}''_1 = \hat{x}'_1$), puis avec $\psi$ (où $\hat{x}'_3 = \hat{x}_3$).
> * **L'astuce suprême des Gyroscopes / Meules (Corps à symétrie cylindrique $I_1 = I_2 = I$)** :
>   Au lieu de projeter dans le repère du solide $\hat{x}'''_i$ (qui tourne avec $\varphi$), **travaille dans le repère intermédiaire $\hat{x}''_i$** (avant la rotation propre $\varphi$) !
>   * **Pourquoi ?** Parce que le cylindre est symétrique autour de $\hat{x}''_3$, donc sa matrice d'inertie $\mathbf{I}_G = \text{diag}(I, I, I_3)$ est **déjà diagonale et constante** dans la base $\hat{x}''_i$ !
>   * **Attention au piège crucial** : Dans ce cas, pour calculer $\vec{L}_G = \mathbf{I}_G \vec{\omega}_{\text{solide}}$, tu utilises la vitesse angulaire totale du solide ($\vec{\omega}_{\text{solide}} = \dot{\psi}\hat{x}'_3 + \dot{\theta}\hat{x}''_1 + \dot{\varphi}\hat{x}''_3$). Mais lorsque tu dérives $\vec{L}_G$ avec la formule de Poisson, le repère $\hat{x}''_i$ ne tourne qu'avec $\vec{\omega}_{\text{repère}} = \dot{\psi}\hat{x}'_3 + \dot{\theta}\hat{x}''_1$ (sans le $\dot{\varphi}$) :
>     $$\frac{d\vec{L}_G}{dt} = \left.\frac{d\vec{L}_G}{dt}\right|_{\hat{x}''_i} + \vec{\omega}_{\text{repère}} \wedge \vec{L}_G = \vec{M}_G$$

![[phys101_euler_angles_gyroscope.png]]

---

## Checklist de Révision par Semaine (Plan d'attaque)

- [ ] **Semaine 1** : Refaire un produit vectoriel, un déterminant $3\times 3$ (coplanarité) et une projection orthogonale.
- [ ] **Semaine 2** : Savoir réécrire les équations de la balistique avec frottement ($\ddot{x} = -\frac{b}{m}\dot{x}$) et la réduction du problème à 2 corps ($\mu$).
- [ ] **Semaine 3** : Refaire le pendule simple par les **3 méthodes** (Fixe, Polaire, Moments) sans regarder le corrigé, et maîtriser le changement de variable $u = x - x_{\text{eq}}$.
- [ ] **Semaine 4** : Vérifier qu'une force dérive d'un potentiel ($\vec{\nabla}\wedge\vec{F} = \vec{0}$), trouver les équilibres stables/instables ($V'=0, V'' \gtrless 0$) et linéariser une EDO aux petits angles (Série 4 Ex. 3).
- [ ] **Semaine 5** : Poser le système matriciel $2\times 2$ pour la solution particulière $x_p(t) = \alpha_0\sin(\omega t) + \alpha_1\cos(\omega t)$ et retrouver $\omega_r$.
- [ ] **Semaine 6** : Retrouver $\vec{v}$ et $\vec{a}$ en cylindriques et sphériques uniquement avec $\frac{d\hat{e}}{dt} = \vec{\omega} \wedge \hat{e}$, et refaire l'exercice du tube tournant ou de l'anneau tournant (Série 6 Ex. 4 & 6).
- [ ] **Semaine 7** : Maîtriser le roulement sans glissement ($\vec{v}_C = \vec{v}_G + \vec{\omega} \wedge \vec{GC}$), la rotation du tenseur d'inertie ($R^T \mathbf{I}_G R$) et refaire l'exercice des cylindres sur la feuille de papier (Série 7 Ex. 2).
- [ ] **Semaine 8** : Savoir projeter $\vec{\omega}$ dans les repères d'Euler ($\hat{x}''', \hat{x}'', \hat{x}', \hat{x}$) et comprendre le couple gyroscopique $\vec{\omega}_{\text{repère}} \wedge \vec{L}_G$ (Série 7 Ex. 4 "La meule" & Assimilation 8).

---

## Pour aller plus loin
- **Exercices corrigés (S1–S8)** : [[Exos_S1-S8_Mecanique_Solide_Euler|Série d'exercices — Mécanique, Oscillateurs, Corps Solide & Euler]]
- **Suite du programme** : [[Ch10_Lagrange_I|Ch. X — Lagrange I]] · [[Ch11_Lagrange_II|Ch. XI — Lagrange II]] · [[Ch12_Kepler_Forces_Centrales|Ch. XII — Kepler]]
- **Formulaire complet** : [[Formulaire_Physique_I|Formulaire Physique Générale I (S1–S12)]]
- **Pont inter-cours (MATH-111)** : La rotation du tenseur d'inertie $\mathbf{I}'_G = R^T \mathbf{I}_G R$ et l'existence d'axes principaux découlent du [[Kit_Survie_HW7-12#Homework 12 : Matrices symétriques, Théorème spectral et SVD|Théorème Spectral (MATH-111)]] !