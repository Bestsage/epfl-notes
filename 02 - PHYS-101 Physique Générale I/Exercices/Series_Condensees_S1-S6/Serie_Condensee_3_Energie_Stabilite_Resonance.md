---
title: "Série Condensée 3 — Énergie, Stabilité & Résonance Forcée"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "4-5"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
  - theme/energie-stabilite
  - theme/oscillateurs
  - theme/resonance
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|Guide S1–S8]] · [[Serie_Condensee_2_Ressorts_Oscillateurs_Deux_Corps|← Série Condensée 2]] · [[Serie_Condensee_4_Rotations_Poisson_Reperes_Tournants|Série Condensée 4 →]]

# Série Condensée 3 — Énergie, Stabilité & Résonance Forcée

> [!info] Couverture & Sélection (Série 4 + Série 5)
> - **Inclus (5 exercices complets)** : `Série 4` Ex 1, 3, 4 (condensé sur ses parties physiques et analytiques) · `Série 5` Ex 1, 3.
> - **Skippés (redondants)** :
>   - `Série 4` Ex 2 (boule suspendue verticalement à un ressort : équilibre statique élémentaire déjà couvert par `Série Condensée 2` Ex 1 et généralisé ici par l'Ex 2).
>   - `Série 4` Ex 4 Q4 (résolution quadratique segment par segment sans énergie : redondante et remplacée par la méthode énergétique directe de la Q6, beaucoup plus rapide et instructive).
>   - `Série 5` Ex 2 (oscillateur vertical excité par un piston sans amortissement : mathématiquement identique à `Série 5` Ex 1 avec $\cos(\omega t)$ au lieu de $\sin(\omega t)$ ; le changement de variable avec longueur à vide $l_0 \neq 0$ est inclus en remarque de l'Ex 4, et le cas général amorti est résolu en détail à l'Ex 5).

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
> - **1. Positions d'équilibre $q_0$** : ce sont les points stationnaires (extrema/cols) du potentiel, où la force généralisée généralisée $-V'(q)$ s'annule :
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

---

### Exercice 4 — Champ de bosses (« Le salaire de la peur ») : excitation cinématique `[Série 5 Ex 1]`
- [ ] On modélise un camion chargé de nitroglycérine roulant à vitesse horizontale constante $v$ sur une piste ondulée (« tôle ondulée »). La caisse supérieure (point matériel de masse $M$) est suspendue verticalement par un ressort de raideur $k$ (masse négligeable, longueur à vide prise nulle pour simplifier) à une roue sans masse qui épouse parfaitement le profil sinusoïdal de la route, de longueur d'onde spatiale $L$ et de hauteur crête-à-creux $H$.

![[phys101_sc3_champ_bosses.png|440]]

  a) En choisissant $t = 0$ lorsque la roue passe à mi-hauteur en montant entre un creux et une bosse, écrire l'équation horaire $h(t)$ de l'altitude du point de contact roue–route.
  b) Établir l'équation du mouvement vertical $z(t)$ de la masse $M$, puis la ramener à la forme canonique $M\ddot{u} + ku = F_0\sin(\omega t)$ par un changement de variable $u(t)$ que l'on précisera.
  c) Préciser quelles conditions initiales $(u(0), \dot{u}(0))$ permettent d'observer uniquement le régime forcé $u(t) = u_0\sin(\omega t)$ sans terme homogène. Calculer alors $u_0(v)$, la vitesse critique de résonance $v_r$, et discuter les trois régimes limites ($v \to 0$, $v \to v_r$, $v \to \infty$) pour le confort et la sécurité du camion.

> [!tip]- Indice
> Une hauteur crête-à-creux $H$ correspond à une **demi-amplitude** $H/2$ autour du niveau moyen : $h(x) = \frac{H}{2}\sin\!\left(\frac{2\pi x}{L}\right)$, avec $x = vt$.

> [!success]- Correction détaillée — Exercice 4
> a) **Profil temporel imposé à la base du ressort** :
>    Le profil spatial est $h(x) = \dfrac{H}{2}\sin\!\left(\dfrac{2\pi x}{L}\right)$. Comme la roue avance à $x(t) = vt$ :
>    $$h(t) = \frac{H}{2}\sin(\omega t), \qquad \text{avec } \mathbf{\omega = \frac{2\pi v}{L}}$$
>
> b) **EDM verticale & changement de variable** (axe $\hat{z}$ vertical ascendant) :
>    Le bilan des forces sur $M$ comprend le poids $-Mg\hat{z}$ et le rappel du ressort $-k\big(z - h(t)\big)\hat{z}$ :
>    $$M\ddot{z} = -Mg - k\big(z - h(t)\big) \iff M\ddot{z} + kz + Mg = k\frac{H}{2}\sin(\omega t)$$
>    En posant l'écart à l'équilibre statique $u(t) = z(t) + \dfrac{Mg}{k}$ ($\ddot{u} = \ddot{z}$), le poids constant disparaît :
>    $$M\ddot{u} + ku = k\frac{H}{2}\sin(\omega t) \iff \ddot{u} + \omega_0^2 u = \omega_0^2\frac{H}{2}\sin(\omega t) \quad \left(\omega_0 = \sqrt{\frac{k}{M}}\right)$$
>    *(Pont avec `Série 5 Ex 2` : si le ressort a une longueur à vide $l_0 \neq 0$, il suffit de poser $u = z - l_0 + \frac{Mg}{k}$ en axe ascendant, ou $u = z - l_0 - \frac{Mg}{k}$ en axe descendant !)*
>
> c) **Conditions initiales, amplitude forcée & régimes de vitesse** :
>    - La solution générale est $u(t) = C_1\cos(\omega_0 t) + C_2\sin(\omega_0 t) + u_0\sin(\omega t)$. En l'absence d'amortissement, le mode propre en $\omega_0$ ne s'éteint pas tout seul : il est absent ($C_1 = C_2 = 0$) ssi $u(0) = u_p(0) = 0$ et $\dot{u}(0) = \dot{u}_p(0) = u_0\omega$.
>    - En injectant $u_p(t) = u_0\sin(\omega t)$ ($\ddot{u}_p = -\omega^2 u_0\sin(\omega t)$) dans l'EDO :
>      $$(k - M\omega^2)u_0 = k\frac{H}{2} \implies u_0(\omega) = \frac{H/2}{1 - \dfrac{M\omega^2}{k}} = \mathbf{\frac{H/2}{1 - \dfrac{4\pi^2 M v^2}{k L^2}}}$$
>    - **Pulsation et vitesse de résonance** (divergence de $|u_0| \to \infty$, explosion garantie !) :
>      $$\omega_r = \sqrt{\frac{k}{M}} \iff \mathbf{v_r = \frac{L}{2\pi}\sqrt{\frac{k}{M}}}$$
>    - **Trois régimes asymptotiques** :
>      1. *Très basse vitesse ($v \ll v_r$, $\omega \to 0$)* : $u_0 \to \dfrac{H}{2}$ — le camion suit fidèlement toutes les bosses en phase avec la route.
>      2. *Résonance ($v \to v_r$)* : $|u_0| \to \infty$ — zone critique à éviter absolument (ou à franchir très vite).
>      3. *Haute vitesse ($v \gg v_r$, $\omega \to \infty$)* : $u_0 \to 0^-$ (en opposition de phase) — **régime de confort optimal** : par inertie, la caisse $M$ n'a plus le temps de suivre les ondulations rapides et reste quasi immobile à l'horizontale tandis que la suspension absorbe les bosses !
>
> ![[phys101_sc3_champ_bosses_corrige.png|700]]

> [!abstract]- Théorie brute (Rappel de cours) — Oscillateur Harmonique Forcé Non Amorti & Excitation par la Base
> - **Conversion d'un profil spatial périodique en excitation temporelle** :
>   Une ondulation spatiale sinusoïdale de période spatiale (longueur d'onde) $L$ et de hauteur crête-à-creux $H$ a pour amplitude $H/2$ : $h(x) = \frac{H}{2}\sin\!\left(\frac{2\pi x}{L}\right)$. Parcourue à vitesse horizontale constante $x = vt$, elle impose au point d'attache inférieur du ressort le déplacement harmonique $h(t) = \frac{H}{2}\sin(\omega t)$ de pulsation **$\omega = \dfrac{2\pi v}{L}$**.
> - **Mise en équation d'un oscillateur excité par son support mobile $h(t)$** :
>   Pour une masse $M$ à la cote $z(t)$ reliée au support mobile $h(t)$ par un ressort $(k, l_0)$ :
>   $$M\ddot{z} = -Mg - k\big(z - h(t) - l_0\big) \xrightarrow{u = z - l_0 + \frac{Mg}{k}} \ddot{u} + \omega_0^2 u = \omega_0^2 h(t) \quad \left(\omega_0 = \sqrt{\frac{k}{M}}\right)$$
> - **Structure de la solution de $\ddot{u} + \omega_0^2 u = F_0\sin(\omega t)$ (cas non amorti $b = 0$, $\omega \neq \omega_0$)** :
>   $$u(t) = \underbrace{C_1\cos(\omega_0 t) + C_2\sin(\omega_0 t)}_{u_h(t)\text{ : mode propre libre}} + \underbrace{u_0\sin(\omega t)}_{u_p(t)\text{ : réponse forcée}}, \qquad \text{avec } u_0(\omega) = \frac{F_0}{\omega_0^2 - \omega^2}$$
>   *(Sans amortissement, $u_h(t)$ ne s'éteint jamais : il n'est nul que pour les conditions initiales exactes $u(0) = u_p(0)$ et $\dot{u}(0) = \dot{u}_p(0)$ ; si $\omega \approx \omega_0$ avec $u(0)=\dot{u}(0)=0$, la superposition produit des **battements** ; à $\omega = \omega_0$, **résonance** : $|u_0| \to \infty$ et la solution exacte croît linéairement en $t\cos(\omega_0 t)$.)*
> - **Comportement fréquentiel universel** :
>   - *Quasi-statique ($\omega \ll \omega_0$)* : la masse suit le support en phase ($u_0 \to h_{\max}$).
>   - *Résonance ($\omega = \omega_r = \omega_0$)* : divergence de l'amplitude.
>   - *Isolation vibratoire haute fréquence ($\omega \gg \omega_0$)* : $u_0 \to 0$ en opposition de phase ($u_0 < 0$) — l'inertie filtre les vibrations rapides.

---

### Exercice 5 — Piston dans un bain d'huile couplé à une bielle : Résonance amortie & Système $2 \times 2$ `[Série 5 Ex 3]`
![[phys101_sc3_piston_bielle.png|580]]

- [ ] Un piston assimilé à un point matériel $P$ de masse $m$, coulissant horizontalement dans un bain d'huile exerçant un frottement visqueux $\vec{F}_f = -b\vec{v}$, est relié par un ressort (raideur $k$, longueur à vide $l_0$) à l'extrémité $Q$ d'une bielle de longueur $l$, elle-même entraînée par une roue motorisée de rayon $r$ et de centre $R$ ($\theta(t) = \omega t + \theta_0$).
  *Application numérique : $r = 0.1\text{ m}$, $l = 1\text{ m}$, $m = 1\text{ kg}$, $k = 0.3\text{ N/m}$, $b = 0.1\text{ N}\cdot\text{s/m}$, $l_0 = 0.6\text{ m}$.*
  1. **Validité de l'excitation harmonique** : exprimer exactement la distance $RQ(\theta)$, et déterminer à partir de quel rapport minimal $l/r$ l'approximation harmonique $RQ(\theta) \approx l + r\cos\theta$ est garantie avec une erreur relative inférieure à $10\%$ sur le terme sous la racine pour tout $\theta$.
  2. **Mise en équation & résolution matricielle $2 \times 2$** : en plaçant l'origine $O$ de l'abscisse $x$ du piston à sa position de repos lorsque $\theta = \pi/2$, établir l'EDO vérifiée par $x(t)$, donner la forme de la solution homogène $x_h(t)$, et déterminer la solution particulière stationnaire $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$ sous forme matricielle $2 \times 2$.
  3. **Optimisation à la résonance** : quelle vitesse angulaire $\omega_r$ faut-il choisir pour que le piston aille le plus loin possible en régime établi, et quelle est alors son excursion maximale $\hat{\alpha}_{\max}$ ?
  4. **Temps d'établissement du régime** : combien de temps faut-il attendre après l'enclenchement du moteur pour que le piston atteigne au moins $90\%$ de son excursion maximale ?

> [!tip]- Indice
> Pour la question 2, pose $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$, regroupe séparément les facteurs devant $\sin(\omega t)$ et $\cos(\omega t)$, puis inverse la matrice $2 \times 2$ obtenue. Pour la question 3, minimise le carré du dénominateur par rapport à $\nu = \omega^2$ !

> [!success]- Correction détaillée — Exercice 5
> ![[phys101_sc3_piston_bielle_geometrie.png|700]]
>
> 1. **Critère géométrique $l/r$ pour une excitation harmonique à $10\%$** :
>    Par le théorème de Pythagore (hauteur $h = r\sin\theta = l\sin\varphi$ de l'articulation manivelle-bielle) :
>    $$RQ(\theta) = r\cos\theta + l\cos\varphi = r\cos\theta + l\sqrt{1 - \frac{r^2}{l^2}(1 - \cos^2\theta)}$$
>    Pour que $1 - \dfrac{r^2}{l^2}(1 - \cos^2\theta)$ approche $1$ à moins de $10\%$ près pour tout $\theta$ (sachant que $\max_\theta(1 - \cos^2\theta) = 1$) :
>    $$\frac{r^2}{l^2} \le 0.1 \iff \mathbf{\frac{l}{r} \ge \sqrt{10} \approx 3.162}$$
>    *(Ici $l/r = 1/0.1 = 10 \gg 3.162$ : l'approximation harmonique est excellente !)*
>
> 2. **Équation différentielle, solution libre & système matriciel $2 \times 2$** :
>    Avec l'origine $O$ choisie au repos pour $\theta = \pi/2$ ($\vec{OR} = -(l + l_0)\hat{x}$ et $\vec{OQ} = \vec{OR} + \vec{RQ} \approx (r\cos\theta - l_0)\hat{x}$), la force du ressort vaut $\vec{F}_{Q\to P} = -k\big((x - (r\cos\theta - l_0)) - l_0\big)\hat{x} = -k(x - r\cos\theta)\hat{x}$.
>    Avec $\vec{F}_f = -b\dot{x}\hat{x}$ et $\cos(\omega t + \theta_0) = \cos\theta_0\cos(\omega t) - \sin\theta_0\sin(\omega t)$, la 2ᵉ loi de Newton donne :
>    $$\ddot{x} + \frac{b}{m}\dot{x} + \frac{k}{m}x = \frac{rk}{m}\cos(\omega t + \theta_0) = \frac{rk}{m}\cos\theta_0\cos(\omega t) - \frac{rk}{m}\sin\theta_0\sin(\omega t)$$
>    - *Solution homogène* : numériquement $\dfrac{b}{2m} = 0.05\text{ s}^{-1} < \sqrt{\dfrac{k}{m}} \approx 0.548\text{ rad/s}$ (**régime sous-critique**), donc :
>      $$x_h(t) = e^{-\frac{b}{2m}t}\left[A\cos\!\left(\sqrt{\frac{k}{m} - \frac{b^2}{4m^2}}\,t\right) + B\sin\!\left(\sqrt{\frac{k}{m} - \frac{b^2}{4m^2}}\,t\right)\right]$$
>    - *Solution particulière $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$* : en injectant $x_p, \dot{x}_p, \ddot{x}_p$ et en identifiant les coefficients de $\sin(\omega t)$ et $\cos(\omega t)$, on obtient le système linéaire $2 \times 2$ :
>      $$\begin{pmatrix} \frac{k}{m} - \omega^2 & -\frac{b}{m}\omega \\[4pt] \frac{b}{m}\omega & \frac{k}{m} - \omega^2 \end{pmatrix}\begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \frac{rk}{m}\begin{pmatrix} -\sin\theta_0 \\ \cos\theta_0 \end{pmatrix}$$
>      De déterminant $\Delta(\omega) = \left(\dfrac{k}{m} - \omega^2\right)^2 + \dfrac{b^2}{m^2}\omega^2 > 0$, son inversion donne :
>      $$\begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \frac{rk/m}{\left(\frac{k}{m} - \omega^2\right)^2 + \frac{b^2}{m^2}\omega^2}\begin{pmatrix} \frac{k}{m} - \omega^2 & \frac{b}{m}\omega \\[4pt] -\frac{b}{m}\omega & \frac{k}{m} - \omega^2 \end{pmatrix}\begin{pmatrix} -\sin\theta_0 \\ \cos\theta_0 \end{pmatrix}$$
>
> 3. **Pulsation de résonance $\omega_r$ & amplitude maximale $\hat{\alpha}_{\max}$** :
>    En régime établi ($x_h \to 0$), $x_p(t) = \hat{\alpha}\sin(\omega t + \varphi)$ a pour amplitude :
>    $$\hat{\alpha}(\omega) = \sqrt{\alpha^2 + \beta^2} = \frac{rk/m}{\sqrt{\left(\frac{k}{m} - \omega^2\right)^2 + \frac{b^2}{m^2}\omega^2}}$$
>    En posant $\nu = \omega^2$, on minimise $D(\nu) = \left(\frac{k}{m} - \nu\right)^2 + \frac{b^2}{m^2}\nu = \nu^2 + \left(\frac{b^2}{m^2} - \frac{2k}{m}\right)\nu + \frac{k^2}{m^2}$ :
>    $$D'(\nu_r) = 2\nu_r + \frac{b^2}{m^2} - \frac{2k}{m} = 0 \implies \mathbf{\omega_r = \sqrt{\frac{k}{m} - \frac{b^2}{2m^2}}} = \sqrt{0.3 - \frac{0.01}{2}} = \sqrt{0.295} \approx \mathbf{0.543\text{ rad/s}}$$
>    L'excursion maximale atteinte par le piston vaut alors :
>    $$\hat{\alpha}_{\max} = \hat{\alpha}(\omega_r) = \frac{0.1 \times 0.3}{\sqrt{(0.3 - 0.295)^2 + 0.01 \times 0.295}} = \frac{0.03}{\sqrt{0.002975}} \approx \mathbf{0.55\text{ m}}$$
>    *(Facteur d'amplification remarquable : l'excursion $0.55\text{ m}$ est $5.5$ fois supérieure au rayon $r = 0.1\text{ m}$ de la manivelle !)*
>
> 4. **Temps d'attente pour atteindre $90\%$ de l'excursion maximale** :
>    L'écart dû au régime transitoire décroît selon l'enveloppe exponentielle $e^{-\frac{b}{2m}t}$. Pour qu'il ne représente plus qu'au maximum $10\%$ de l'amplitude stationnaire ($1 - e^{-\frac{b}{2m}t} \ge 0.90 \iff e^{-\frac{b}{2m}t} \le 0.10$) :
>    $$t_{90} = -\ln(0.1)\,\frac{2m}{b} = \frac{2 \times 1}{0.1}\ln(10) \approx \mathbf{46.1\text{ s}}$$
>
> ![[phys101_sc3_piston_bielle_transitoire.png|600]]
>
> ![[phys101_oscillateur_amorti_resonance.png]]

> [!abstract]- Théorie brute (Rappel de cours) — Oscillateur Amorti Forcé, Méthode Matricielle $2\times 2$ & Résonance
> L'équation canonique normalisée d'un oscillateur de masse $m$, raideur $k$ et frottement visqueux $\vec{F}_f = -b\vec{v}$ soumis à une excitation harmonique à la pulsation $\omega$ s'écrit (avec $\omega_0 = \sqrt{\frac{k}{m}}$ et $\gamma = \frac{b}{2m}$) :
> $$\ddot{x} + \frac{b}{m}\dot{x} + \frac{k}{m}x = F_0\sin(\omega t) + F_1\cos(\omega t) \iff \ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = F_0\sin(\omega t) + F_1\cos(\omega t)$$
> *(Attention : toujours **diviser l'EDO par $m$** avant de lire $F_0$ et $F_1$ !)*
> - **1. Solution homogène $x_h(t)$ (régime transitoire libre)** — cas sous-critique $\gamma < \omega_0$ ($\frac{b}{2m} < \sqrt{\frac{k}{m}}$) :
>   $$x_h(t) = e^{-\gamma t}\Big[A\cos(\Omega t) + B\sin(\Omega t)\Big], \qquad \Omega = \sqrt{\omega_0^2 - \gamma^2} = \sqrt{\frac{k}{m} - \frac{b^2}{4m^2}}$$
>   - Temps de relaxation énergétique : $\tau = \dfrac{1}{2\gamma} = \dfrac{m}{b}$ ; facteur de qualité : $Q = \Omega\tau$.
>   - Temps d'établissement à une fraction $p \in (0,1)$ du régime permanent (ex. $p = 0.90$) : l'enveloppe résiduelle vaut $e^{-\gamma t_p} = 1 - p \implies t_p = -\dfrac{\ln(1 - p)}{\gamma} = -\dfrac{2m}{b}\ln(1 - p)$.
> - **2. Solution particulière stationnaire $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$ (Méthode matricielle $2\times 2$ de Müllhaupt)** :
>   En substituant $x_p, \dot{x}_p, \ddot{x}_p$ et en annulant séparément les facteurs devant $\sin(\omega t)$ (ligne 1) et $\cos(\omega t)$ (ligne 2) :
>   $$\begin{pmatrix} \omega_0^2 - \omega^2 & -2\gamma\omega \\ 2\gamma\omega & \omega_0^2 - \omega^2 \end{pmatrix}\begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \begin{pmatrix} F_0 \\ F_1 \end{pmatrix} \implies \begin{pmatrix} \alpha \\ \beta \end{pmatrix} = \frac{1}{(\omega_0^2 - \omega^2)^2 + (2\gamma\omega)^2}\begin{pmatrix} \omega_0^2 - \omega^2 & 2\gamma\omega \\ -2\gamma\omega & \omega_0^2 - \omega^2 \end{pmatrix}\begin{pmatrix} F_0 \\ F_1 \end{pmatrix}$$
> - **3. Amplitude stationnaire $\hat{\alpha}(\omega)$ & Pulsation de résonance d'amplitude $\omega_r$** :
>   $$\hat{\alpha}(\omega) = \sqrt{\alpha^2 + \beta^2} = \frac{\sqrt{F_0^2 + F_1^2}}{\sqrt{(\omega_0^2 - \omega^2)^2 + (2\gamma\omega)^2}}$$
>   Le minimum de $D(\nu) = (\omega_0^2 - \nu)^2 + 4\gamma^2\nu$ par rapport à $\nu = \omega^2$ ($D'(\nu_r) = 0$) donne la **pulsation de résonance** (qui existe ssi $\omega_0^2 > 2\gamma^2$) :
>   $$\omega_r = \sqrt{\omega_0^2 - 2\gamma^2} = \sqrt{\frac{k}{m} - \frac{b^2}{2m^2}} < \Omega < \omega_0$$
