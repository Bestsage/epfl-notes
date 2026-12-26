---
title: "Module 3 — Énergie & Stabilité"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "4"
planning: "2026-12-27"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_2_Oscillateurs|← Module 2]] · [[Serie_Phys_4_Reperes_Tournants|Module 4 →]]

# Module 3 — Énergie & Stabilité

**Au planning :** dim. 27 déc. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** le module 2 (petites oscillations).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Saut depuis une balançoire & conservation de l'énergie | À fond |
| 2 | Potentiel, Bifurcation de Stabilité & Petites Oscillations : Pendule à ressorts | À fond |
| 3 | Toboggan circulaire, liaison parfaite & discrétisation énergétique | Bonus |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Saut depuis une balançoire & conservation de l'énergie `[Série 4 Ex 1]`
- [ ] Un enfant sur une balançoire est modélisé par un pendule simple (point matériel de masse $m$ au bout d'un fil sans masse de longueur $R$, attaché en $O$ à une hauteur $H > R$ au-dessus du sol horizontal). La balançoire oscille sans frottement jusqu'à une amplitude angulaire maximale $\theta_m$ par rapport à la verticale descendante.

![[phys101_sc3_balancoire.png|360]]

  a) Déterminer la norme $v_0$ de la vitesse de l'enfant lorsqu'il passe par un angle quelconque $\theta_0 \in [-\theta_m, \theta_m]$.
  b) À cet angle $\theta_0$, l'enfant lâche instantanément le fil (sans impulsion supplémentaire) et poursuit sa trajectoire en chute libre jusqu'au sol. Déterminer son énergie cinétique finale $T_f$ lorsqu'il touche le sol. Dépend-elle de $\theta_0$ ?

> [!tip]- Indice
> Tant sur la balançoire (la tension du fil est perpendiculaire à la vitesse et ne travaille pas) qu'en chute libre après le lâcher, seule la pesanteur travaille : l'énergie mécanique $E = T + V_g$ est conservée du début à la fin !

> [!success]- Correction détaillée — Exercice 1
> a) **Vitesse sur la balançoire en $\theta_0$** :
>    En choisissant l'origine du potentiel gravitationnel au pivot $O$ ($z_O = 0$, axe vertical ascendant), l'altitude à l'angle $\theta$ vaut $z = -R\cos\theta$, d'où $V_g(\theta) = -mgR\cos\theta$.
>    La tension du fil étant orthogonale au déplacement ($\vec{T}\cdot d\vec{r} = 0$), l'énergie mécanique $E = \frac{1}{2}mv^2 - mgR\cos\theta$ est conservée. Au point de rebroussement $\theta = \theta_m$, la vitesse s'annule ($T = 0$), d'où :
>    $$\frac{1}{2}mv_0^2 - mgR\cos\theta_0 = 0 - mgR\cos\theta_m \implies v_0(\theta_0) = \mathbf{\sqrt{2gR\big(\cos\theta_0 - \cos\theta_m\big)}}$$
>
> b) **Énergie cinétique à l'impact au sol ($z_{\text{sol}} = -H$)** :
>    Le dispositif de largage n'apportant ni ne retirant d'énergie, le point matériel reste soumis uniquement au poids (conservatif) durant son vol balistique. Par conservation de $E$ entre $\theta = \theta_m$ ($T = 0$, $V_g = -mgR\cos\theta_m$) et le sol ($T = T_f$, $V_g = -mgH$) :
>    $$-mgR\cos\theta_m = T_f - mgH \implies \mathbf{T_f = mg\big(H - R\cos\theta_m\big)}$$
>    *(Remarque clé : $T_f$ — et donc la norme $v_f = \sqrt{2g(H - R\cos\theta_m)}$ de la vitesse d'impact — est **totalement indépendante de l'angle de lâcher $\theta_0$** ! Seul l'angle d'incidence de la vitesse à l'impact dépend de $\theta_0$.)*

> [!abstract]- Théorie brute (Rappel de cours) — Travail, Liaisons Parfaites & Conservation de l'Énergie Mécanique
> - **Travail élémentaire et puissance d'une force $\vec{F}$** :
>   $$\delta W = \vec{F}\cdot d\vec{r} = (\vec{F}\cdot\vec{v})\,dt, \qquad W_{A\to B}(\vec{F}) = \int_A^B \vec{F}\cdot d\vec{r}, \qquad \mathcal{P}(t) = \frac{\delta W}{dt} = \vec{F}\cdot\vec{v}$$
> - **Théorème de l'énergie cinétique** ($T \equiv E_c = \frac{1}{2}m\vec{v}^2$) :
>   $$\Delta T = T_B - T_A = \sum_{\text{toutes forces}} W_{A\to B}(\vec{F})$$
> - **Liaison parfaite (sans frottement, fixe)** : la force de liaison ($\vec{T}$ d'un fil inextensible ou $\vec{N}$ d'un support lisse) est en tout point orthogonale à la vitesse ($\vec{T}\cdot\vec{v} = 0$), donc **son travail est nul** ($W_{\text{liaison}} = 0$).
> - **Forces conservatives & Énergie potentielle $V$** :
>   Une force $\vec{F}$ est conservative si son travail entre $A$ et $B$ est **indépendant du chemin suivi** :
>   $$\vec{F} = -\vec{\nabla}V \iff \vec{\nabla}\wedge\vec{F} = \vec{0} \implies W_{A\to B}(\vec{F}) = V(A) - V(B) = -\Delta V$$
>   *Potentiels usuels* (définis à une constante additive près $\iff$ choix d'une origine de référence où $V = 0$) :
>   - Pesanteur uniforme ($\vec{g} = -g\hat{e}_z$, axe $\hat{e}_z$ vertical ascendant) : $V_g(z) = +mgz + \text{cste}$.
>   - Ressort linéaire de longueur $l$ et longueur à vide $l_0$ : $V_{\text{el}}(l) = \frac{1}{2}k(l - l_0)^2$.
> - **Conservation de l'énergie mécanique $E = T + V$** :
>   En présence uniquement de forces conservatives et de liaisons parfaites (aucune dissipation), $E = T + V = \text{cste}$ tout au long du mouvement : $T_A + V_A = T_B + V_B$.

---

### Exercice 2 — Potentiel, Bifurcation de Stabilité & Petites Oscillations : Pendule à ressorts `[Série 4 Ex 3]`
- [ ] Un pendule simple de masse $m$ et de longueur $l$ ($l < L/2$), articulé en $O$ et libre de faire des tours complets ($\theta \in [0, 2\pi)$, mesuré depuis la verticale descendante), est relié à deux ressorts identiques (raideur $k$, longueur à vide $L/2$). Grâce à deux glissières verticales parfaites en $A$ et $B$ sur deux parois distantes de $L$ ($L/2$ de part et d'autre de la verticale de $O$), les deux ressorts restent **toujours horizontaux**.
  On pose $\omega_g^2 = \dfrac{g}{l}$ et $\omega_k^2 = \dfrac{2k}{m}$, en supposant $\omega_g^2 \neq \omega_k^2$.

![[phys101_sc3_pendule_ressorts.png|420]]

  a) Établir l'expression de l'énergie potentielle totale $V(\theta)$ en fonction de $m, l, \omega_g, \omega_k$ et $\theta$.
  b) Déterminer toutes les positions d'équilibre $\theta_0$ (étudier $\theta_0 \in [0, \pi]$ puis conclure sur $[0, 2\pi)$ par symétrie) et discuter rigoureusement leur **stabilité** selon le rapport entre $\omega_g^2$ et $\omega_k^2$.
  c) Par conservation de l'énergie mécanique, établir l'équation du mouvement exacte en $\theta(t)$, puis en déduire la pulsation $\omega$ des petites oscillations autour de $\theta_0 = 0$.

> [!tip]- Indice
> Lorsque le pendule est à l'angle $\theta$, son abscisse horizontale vaut $x = l\sin\theta$ : l'un des ressorts est donc étiré de $+l\sin\theta$ et l'autre comprimé de $-l\sin\theta$. Factorise $V'(\theta)$ par $\sin\theta$ !

> [!success]- Correction détaillée — Exercice 2
> a) **Énergie potentielle totale $V(\theta)$** :
>    - Pesanteur (référence en $\theta = 0$) : $V_g(\theta) = mgl(1 - \cos\theta)$.
>    - Ressorts : les longueurs instantanées valent $\frac{L}{2} + l\sin\theta$ et $\frac{L}{2} - l\sin\theta$, soit des déformations $\pm l\sin\theta$ par rapport à la longueur à vide $\frac{L}{2}$ :
>      $$V_{r1}(\theta) + V_{r2}(\theta) = \frac{1}{2}k(l\sin\theta)^2 + \frac{1}{2}k(-l\sin\theta)^2 = kl^2\sin^2\theta$$
>    Avec $\omega_g^2 = \frac{g}{l}$ et $\omega_k^2 = \frac{2k}{m}$ ($kl^2 = \frac{1}{2}ml^2\omega_k^2$) :
>    $$V(\theta) = mgl(1 - \cos\theta) + kl^2\sin^2\theta = \mathbf{ml^2\left(\omega_g^2(1 - \cos\theta) + \frac{1}{2}\omega_k^2\sin^2\theta\right)}$$
>
> b) **Positions d'équilibre & stabilité** :
>    On annule la dérivée première :
>    $$\frac{dV}{d\theta}(\theta_0) = ml^2\sin\theta_0\big(\omega_g^2 + \omega_k^2\cos\theta_0\big) = 0$$
>    et on calcule la dérivée seconde :
>    $$\frac{d^2V}{d\theta^2}(\theta_0) = ml^2\Big[\cos\theta_0\big(\omega_g^2 + \omega_k^2\cos\theta_0\big) - \omega_k^2\sin^2\theta_0\Big]$$
>    Sur $[0, \pi]$, on identifie jusqu'à 3 équilibres :
>    1. **$\theta_0 = 0$ (position basse)** : $V''(0) = ml^2(\omega_g^2 + \omega_k^2) > 0 \implies$ **toujours STABLE** (quelles que soient $k$ et $g$).
>    2. **$\theta_0 = \pi$ (position haute inversée)** : $V''(\pi) = ml^2(\omega_k^2 - \omega_g^2)$ :
>       - Si **$\omega_k^2 < \omega_g^2$** (ressorts souples) : $V''(\pi) < 0 \implies$ **INSTABLE**.
>       - Si **$\omega_k^2 > \omega_g^2$** (ressorts raides, $2kl > mg$) : $V''(\pi) > 0 \implies$ **STABLE** (les ressorts stabilisent le pendule inversé !).
>    3. **$\cos\theta_0 = -\dfrac{\omega_g^2}{\omega_k^2}$** : n'existe que si $\left|\dfrac{\omega_g^2}{\omega_k^2}\right| < 1 \iff \mathbf{\omega_k^2 > \omega_g^2}$. Cela donne $\theta^* = \arccos\!\left(-\dfrac{\omega_g^2}{\omega_k^2}\right) \in \left(\dfrac{\pi}{2}, \pi\right)$ (et par symétrie $V(-\theta) = V(\theta)$, le quatrième équilibre $2\pi - \theta^* \in (\pi, \frac{3\pi}{2})$). En ces deux angles obliques, la parenthèse $(\omega_g^2 + \omega_k^2\cos\theta^*) = 0$, donc :
>       $$V''(\theta^*) = -ml^2\omega_k^2\sin^2\theta^* < 0 \implies \textbf{INSTABLES}$$
>       *(Ce sont les deux cols de potentiel séparant les deux puits stables $\theta_0 = 0$ et $\theta_0 = \pi$ lorsque $\omega_k^2 > \omega_g^2$ !)*
>
> c) **Équation du mouvement & pulsation autour de $\theta_0 = 0$** :
>    Avec $T = \frac{1}{2}ml^2\dot{\theta}^2$, la conservation $\dfrac{dE}{dt} = \dfrac{d}{dt}(T + V) = 0$ donne pour $\dot{\theta} \not\equiv 0$ :
>    $$ml^2\dot{\theta}\Big[\ddot{\theta} + \sin\theta\big(\omega_g^2 + \omega_k^2\cos\theta\big)\Big] = 0 \implies \ddot{\theta} + \sin\theta\big(\omega_g^2 + \omega_k^2\cos\theta\big) = 0$$
>    Pour $|\theta| \ll 1$ ($\sin\theta \simeq \theta$, $\cos\theta \simeq 1$) :
>    $$\ddot{\theta} + \big(\omega_g^2 + \omega_k^2\big)\theta = 0 \implies \mathbf{\omega = \sqrt{\omega_g^2 + \omega_k^2} = \sqrt{\frac{g}{l} + \frac{2k}{m}}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Potentiel $V(q)$, Équilibres, Stabilité & Petites Oscillations
> Pour un système conservatif à **1 degré de liberté** $q$ (longueur $x$ avec $T = \frac{1}{2}m\dot{x}^2$, ou angle $\theta$ avec $T = \frac{1}{2}ml^2\dot{\theta}^2$), d'énergie potentielle totale $V(q) = \sum V_i(q)$ :
> - **1. Positions d'équilibre $q_0$** : ce sont les points stationnaires (extrema/cols) du potentiel, où la force généralisée $-V'(q)$ s'annule :
>   $$\left.\frac{dV}{dq}\right|_{q = q_0} = 0$$
> - **2. Critère de stabilité locale (signe de la courbure $V''(q_0)$)** :
>   Par développement de Taylor à l'ordre 2 autour de $q_0$ : $V(q) \simeq V(q_0) + \frac{1}{2}V''(q_0)(q - q_0)^2$ :
>   - Si **$V''(q_0) > 0$** : minimum local strict de $V$ (puits de potentiel) $\implies$ **équilibre STABLE**.
>   - Si **$V''(q_0) < 0$** : maximum local strict de $V$ (sommet de potentiel) $\implies$ **équilibre INSTABLE**.
>   - Si **$V''(q_0) = 0$** : cas critique (**bifurcation** lorsque dépend d'un paramètre) — pousser le développement aux ordres supérieurs.
> - **3. Obtention de l'équation du mouvement par dérivation de l'énergie $E = T + V = \text{cste}$** :
>   $$\frac{dE}{dt} = \frac{d}{dt}\left(\frac{1}{2}I_{\text{eff}}\dot{q}^2 + V(q)\right) = \dot{q}\left(I_{\text{eff}}\ddot{q} + \frac{dV}{dq}\right) = 0 \implies I_{\text{eff}}\ddot{q} + \frac{dV}{dq}(q) = 0$$
>   (avec $I_{\text{eff}} = m$ si $q = x$, ou $I_{\text{eff}} = ml^2$ si $q = \theta$).
> - **4. Pulsation $\omega$ des petites oscillations autour d'un équilibre stable $q_0$ ($u = q - q_0 \ll 1$)** :
>   En linéarisant $V'(q_0 + u) \simeq V''(q_0)\,u$ (ou via $\sin u \simeq u$, $\cos u \simeq 1$), l'EDO devient $I_{\text{eff}}\ddot{u} + V''(q_0)u = 0$, d'où directement :
>   $$\omega = \sqrt{\frac{V''(x_0)}{m}} \quad (\text{translation } x) \qquad \text{ou} \qquad \omega = \sqrt{\frac{V''(\theta_0)}{ml^2}} \quad (\text{rotation } \theta)$$

---

### Exercice 3 — Toboggan circulaire, liaison parfaite & discrétisation énergétique `[Série 4 Ex 4 condensé]`
- [ ] Un enfant (point matériel de masse $m$) glisse sans frottement dans le plan vertical $(O, \hat{x}, \hat{y})$ du point $A(0, 3\text{ m})$ au point $B(5\text{ m}, 0)$ le long d'un toboggan en arc de cercle de centre $(x_R, y_R)$ et de rayon $R$.
  1. À l'aide de l'équation du cercle $(x - x_R)^2 + (y - y_R)^2 = R^2$ et de sa forme différentielle $(x - x_R)dx + (y - y_R)dy = 0$, déterminer $(x_R, y_R)$ et le rayon $R$ pour que la vitesse d'arrivée en $B$ soit **purement horizontale**.
  2. On approche l'arc de cercle par une succession de segments rectilignes $[C_k, C_{k+1}]$ de sommets $(x_k, y_k)$ sur le cercle, avec liaison parfaite ($\vec{T}\cdot\vec{C_k C_{k+1}} = 0$ et conservation du module de la vitesse aux jonctions). Établir l'accélération $(a_x, a_y)$ sur le segment $k$, puis exprimer le temps de traversée $\Delta t_k = t_{k+1} - t_k$ directement grâce à la **conservation de l'énergie mécanique**.
  3. Application numérique pour **2 segments** d'abscisses uniformément espacées $x_0 = 0$, $x_1 = 2.5\text{ m}$, $x_2 = 5\text{ m}$ ($g = 9.81\text{ m/s}^2$) : calculer $y_1$, puis les instants $t_1$ et $t_2$ (en partant du repos en $A$ à $t_0 = 0$).

> [!tip]- Indice
> En $B$, une vitesse horizontale impose $dy = 0$ pour $dx \neq 0$, d'où $x_R = x_B$. Sur chaque segment, la conservation de l'énergie donne immédiatement la norme de la vitesse aux sommets : $v_k = \sqrt{2g(y_0 - y_k)}$ !

> [!success]- Correction détaillée — Exercice 3
> 1. **Centre et rayon de l'arc de cercle** :
>    En évaluant $(x - x_R)dx + (y - y_R)dy = 0$ au point $B(x_B, y_B) = (5, 0)$, la condition de tangente horizontale ($dy = 0$ pour tout $dx \neq 0$, avec $y_B \neq y_R$) impose :
>    $$(x_B - x_R)dx = 0 \implies \mathbf{x_R = x_B = 5\text{ m}}$$
>    Comme $B(5, 0)$ appartient au cercle (situé sous son centre pour un toboggan concave) : $(0)^2 + (0 - y_R)^2 = R^2 \implies \mathbf{y_R = R}$.
>    Enfin, le passage par $A(0, 3)$ donne :
>    $$(x_A - x_B)^2 + (y_A - R)^2 = R^2 \iff 25 + 9 - 6R + R^2 = R^2 \implies \mathbf{R = \frac{x_B^2 + y_A^2}{2y_A} = \frac{34}{6} = \frac{17}{3} \approx 5.67\text{ m}}$$
>
> 2. **Dynamique sur un segment & méthode énergétique pour $\Delta t_k$** :
>    Posons $\Delta x_k = x_{k+1} - x_k > 0$, $\Delta y_k = y_{k+1} - y_k < 0$ et la longueur du segment $L_k = \sqrt{\Delta x_k^2 + \Delta y_k^2}$.
>    - Avec $m\ddot{x} = T_x$, $m\ddot{y} = T_y - mg$, l'absence de frottement ($\vec{T}\cdot\vec{C_k C_{k+1}} = T_x\Delta x_k + T_y\Delta y_k = 0$) et la colinéarité de l'accélération au segment ($\frac{\ddot{x}}{\Delta x_k} = \frac{\ddot{y}}{\Delta y_k}$) donnent :
>      $$\ddot{x}\Delta x_k + (\ddot{y} + g)\Delta y_k = 0 \implies a_{x,k} = -\frac{\Delta x_k\,\Delta y_k}{L_k^2}\,g > 0, \qquad a_{y,k} = -\frac{\Delta y_k^2}{L_k^2}\,g < 0$$
>    - Par conservation de l'énergie mécanique depuis $A$ ($v_0 = 0$), la norme de la vitesse en tout sommet $C_k$ vaut $\|\vec{v}_k\| = \sqrt{2g(y_0 - y_k)}$. Sur le segment $k$, la vitesse est dirigée selon $\frac{1}{L_k}(\Delta x_k, \Delta y_k)^T$, donc ses composantes horizontales à l'entrée ($t_k^+$) et à la sortie ($t_{k+1}^-$) du segment valent :
>      $$v_x(t_k^+) = \sqrt{2g(y_0 - y_k)}\,\frac{\Delta x_k}{L_k}, \qquad v_x(t_{k+1}^-) = \sqrt{2g(y_0 - y_{k+1})}\,\frac{\Delta x_k}{L_k}$$
>    - Comme $v_x(t_{k+1}^-) - v_x(t_k^+) = a_{x,k}(t_{k+1} - t_k)$ et $\dfrac{\Delta x_k / L_k}{a_{x,k}} = -\dfrac{L_k}{g\,\Delta y_k}$, on obtient la formule directe sans résoudre d'équation du 2nd degré :
>      $$\Delta t_k = t_{k+1} - t_k = \frac{v_x(t_{k+1}^-) - v_x(t_k^+)}{a_{x,k}} = \mathbf{\frac{L_k}{g|\Delta y_k|}\Big(\sqrt{2g(y_0 - y_{k+1})} - \sqrt{2g(y_0 - y_k)}\Big)}$$
>
> 3. **Application numérique pour 2 segments ($x_0 = 0, x_1 = 2.5\text{ m}, x_2 = 5\text{ m}$)** :
>    - Ordonnée du point intermédiaire sur le cercle $(x_1 - 5)^2 + (y_1 - \frac{17}{3})^2 = (\frac{17}{3})^2$ :
>      $$y_1 = \frac{17}{3} - \sqrt{\left(\frac{17}{3}\right)^2 - (2.5)^2} = \frac{34 - 7\sqrt{19}}{6} \approx \mathbf{0.5813\text{ m}}$$
>    - **Segment 1** ($A \to C_1$ : $\Delta x_0 = 2.5$, $|\Delta y_0| = 2.4187$, $L_0 \approx 3.4785\text{ m}$, $v_0 = 0$, $v_1 = \sqrt{2 \times 9.81 \times 2.4187} \approx 6.890\text{ m/s}$) :
>      $$t_1 = \frac{3.4785}{9.81 \times 2.4187}\,(6.890 - 0) \approx \mathbf{1.010\text{ s}}$$
>    - **Segment 2** ($C_1 \to B$ : $\Delta x_1 = 2.5$, $|\Delta y_1| = 0.5813$, $L_1 \approx 2.5667\text{ m}$, $v_2 = \sqrt{2 \times 9.81 \times 3} \approx 7.672\text{ m/s}$) :
>      $$\Delta t_1 = \frac{2.5667}{9.81 \times 0.5813}\,(7.672 - 6.890) \approx 0.352\text{ s} \implies t_2 = t_1 + \Delta t_1 \approx \mathbf{1.363\text{ s}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Contraintes holonômes implicites, Tangente & Raccord énergétique
> - **Contrainte géométrique implicite $f(x, y) = 0$ & vecteur normal / tangent** :
>   Si un point matériel est astreint à suivre une courbe $f(x, y) = 0$ (ex. le cercle $(x - x_R)^2 + (y - y_R)^2 - R^2 = 0$), tout déplacement élémentaire $d\vec{r} = (dx, dy)^T$ compatible avec la liaison vérifie la différentielle totale :
>   $$df = \frac{\partial f}{\partial x}dx + \frac{\partial f}{\partial y}dy = \vec{\nabla}f \cdot d\vec{r} = 0$$
>   Le gradient $\vec{\nabla}f$ est donc **normal** à la courbe en tout point, et une tangente horizontale ($dy = 0$ pour $dx \neq 0$) impose $\frac{\partial f}{\partial x} = 0$ (avec $\frac{\partial f}{\partial y} \neq 0$).
> - **Élimination d'une force de liaison parfaite $\vec{T}$ par orthogonalité** :
>   Lorsque la liaison est sans frottement, la réaction $\vec{T}$ est colinéaire à $\vec{\nabla}f$, c'est-à-dire orthogonale au déplacement tangent $\Delta\vec{r}$ :
>   $$\vec{T}\cdot\Delta\vec{r} = 0 \implies (m\vec{a} - m\vec{g})\cdot\Delta\vec{r} = 0$$
>   Sur un segment rectiligne incliné de vecteur directeur $\hat{u} = \frac{\Delta\vec{r}}{\|\Delta\vec{r}\|}$, l'accélération est simplement la projection de $\vec{g}$ sur le segment : $\vec{a} = (\vec{g}\cdot\hat{u})\hat{u}$.
> - **Couplage Énergie + Newton pour calculer un temps de parcours** :
>   La conservation de l'énergie mécanique $E = \frac{1}{2}mv^2 + mgy = \text{cste}$ donne instantanément la norme de la vitesse $v(y) = \sqrt{v_0^2 + 2g(y_0 - y)}$ en fonction de la hauteur seule (indépendamment de la forme de la piste lisse !), mais ne contient pas explicitement le temps. Sur tout tronçon à accélération constante $\vec{a}$, le temps de parcours s'en déduit sans équation quadratique via $\Delta t = \dfrac{v_{\text{sortie}} - v_{\text{entrée}}}{a_{\text{tangentiel}}}$.
