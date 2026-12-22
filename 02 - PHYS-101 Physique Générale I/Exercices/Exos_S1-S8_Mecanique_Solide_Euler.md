---
title: "Exercices Corrigés — PHYS-101 Semaines 1 à 8 (Mécanique, Solide & Euler)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-8"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
  - theme/cinematique
  - theme/oscillateurs
  - theme/corps-solide
  - theme/angles-euler
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|Guide S1–S8]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exos Ch. X–XII]]

# Exercices Corrigés — PHYS-101 (Semaines 1 à 8)

> [!info] Consigne méthodologique (Dr. Ph. Müllhaupt)
> Pour chaque exercice de dynamique, applique la **méthode en 7 étapes** (repère, liaisons, bilan des forces, lois de la dynamique, EDM, résolution, réponse). Prends $g = 9.81\text{ m/s}^2$.

---

### Exercice 1 — Balistique avec frottement visqueux (S2) `[Niveau 1 : Fondamental]`
- [ ] On lance un projectile de masse $m = 0.5\text{ kg}$ depuis l'origine $O(0,0)$ avec une vitesse initiale $v_0 = 20\text{ m/s}$ inclinée d'un angle $\alpha = 45^\circ$ au-dessus de l'horizontale $\hat{x}$ ($\hat{z}$ vertical ascendant). L'air exerce une force de frottement visqueux $\vec{F}_f = -b\vec{v}$ avec $b = 0.1\text{ kg/s}$.
1. Écrire les équations du mouvement (EDM) et définir $\beta = b/m$.
2. Sans résoudre l'EDO, trouver la vitesse limite verticale $v_{\lim}$ lorsque $t \to \infty$.
3. Intégrer $x(t)$ et en déduire la portée horizontale maximale asymptotique $x_{\max}$ que le projectile ne peut jamais dépasser.

> [!tip]- Indice
> En $t \to \infty$, l'accélération $\ddot{z} \to 0$. Pour $x(t)$, intègre $\ddot{x} + \beta\dot{x} = 0$ deux fois avec $x(0) = 0$ et $\dot{x}(0) = v_0\cos\alpha$.

> [!success]- Correction détaillée — Exercice 1
> 1. **EDM** : Dans le référentiel galiléen $(O, \hat{x}, \hat{z})$, les forces sont $m\vec{g} = -mg\hat{z}$ et $\vec{F}_f = -b(\dot{x}\hat{x} + \dot{z}\hat{z})$. Avec $\beta = \frac{b}{m} = \frac{0.1}{0.5} = 0.2\text{ s}^{-1}$ :
>    $$\begin{cases} \ddot{x} = -\beta\dot{x} \\ \ddot{z} = -g - \beta\dot{z} \end{cases}$$
> 2. **Vitesse limite verticale** : Lorsque $\ddot{z} \to 0$, on a $0 = -g - \beta v_{\lim} \implies$ :
>    $$v_{\lim} = -\frac{g}{\beta} = -\frac{9.81}{0.2} = \mathbf{-49.05\text{ m/s}}$$
> 3. **Portée asymptotique** : $\dot{x}(t) = v_0\cos\alpha \, e^{-\beta t}$, puis en intégrant avec $x(0) = 0$ :
>    $$x(t) = \frac{v_0\cos\alpha}{\beta}\left(1 - e^{-\beta t}\right)$$
>    Quand $t \to \infty$, $e^{-\beta t} \to 0$, d'où l'asymptote verticale :
>    $$x_{\max} = \frac{v_0\cos 45^\circ}{\beta} = \frac{20 \times \frac{\sqrt{2}}{2}}{0.2} = 50\sqrt{2} \approx \mathbf{70.71\text{ m}}$$

---

### Exercice 2 — Oscillateur harmonique vertical avec poulie (S3) `[Niveau 2 : Série / Examen]`
- [ ] Une masse $m$ est suspendue à l'axe d'une poulie mobile de masse négligeable. Une corde inextensible de longueur $L$ passe sous cette poulie : une extrémité est fixée au plafond, et l'autre extrémité est reliée à un ressort vertical de raideur $k$ et longueur à vide $l_0$, lui-même fixé au plafond. On repère la position de la poulie (et de $m$) par la coordonnée $x$ vers le bas depuis le plafond, et l'allongement du ressort par $y$ (position de l'extrémité libre du ressort vers le bas).
1. Écrire la contrainte géométrique de la corde et relier $\ddot{x}$ à $\ddot{y}$.
2. Faire le bilan des forces sur la masse $m$ et sur la poulie sans masse pour relier la tension $T$ de la corde à la force du ressort.
3. En déduire l'EDM en $x$, la position d'équilibre $\bar{x}$, et la pulsation $\omega$ des oscillations (en posant $u = x - \bar{x}$).

> [!tip]- Indice
> La corde comporte deux brins verticaux autour de la poulie : l'un de longueur $x$, l'autre de longueur $(x - y)$, donc $2x - y = \text{cste}$. Sur une poulie sans masse, la résultante des forces est nulle !

> [!success]- Correction détaillée — Exercice 2
> 1. **Contrainte de corde** : $x + (x - y) + \pi R = L \implies y = 2x - C \implies \dot{y} = 2\dot{x}$ et $\ddot{y} = 2\ddot{x}$.
> 2. **Bilan des forces** (axe $\hat{x}$ vers le bas) :
>    - Sur le ressort (extrémité sans masse) : la tension de la corde $T$ tire vers le bas, le ressort tire vers le haut : $T = k(y - l_0)$.
>    - Sur l'ensemble {poulie sans masse + masse $m$} : deux brins tirent vers le haut ($-2T$) et le poids tire vers le bas ($+mg$) :
>      $$m\ddot{x} = mg - 2T = mg - 2k(y - l_0) = mg - 2k(2x - C - l_0)$$
> 3. **EDM, équilibre et pulsation** :
>    $$\ddot{x} + \frac{4k}{m}x = g + \frac{2k}{m}(C + l_0)$$
>    - À l'équilibre ($\ddot{x} = 0$) : $\bar{x} = \dfrac{mg}{4k} + \dfrac{C + l_0}{2}$.
>    - En posant $u(t) = x(t) - \bar{x}$ ($\ddot{u} = \ddot{x}$), la constante disparaît :
>      $$\ddot{u} + \frac{4k}{m}u = 0 \implies \omega = \sqrt{\frac{4k}{m}} = \mathbf{2\sqrt{\frac{k}{m}}}$$
>    *(La poulie double le bras de déformation du ressort et multiplie la raideur apparente par $4$ !)*

---

### Exercice 3 — Équilibre, Stabilité & Petites Oscillations : Perle sur un anneau tournant (S4 & S6) `[Niveau 3 : Défi EPFL]`
- [ ] Une perle de masse $m$ glisse sans frottement sur un anneau circulaire vertical de rayon $R = 0.5\text{ m}$ qui tourne autour de son diamètre vertical à vitesse angulaire constante $\Omega$. On repère la perle par l'angle $\theta \in [0, \pi]$ mesuré depuis le bas de l'anneau.
1. Montrer que l'équation du mouvement s'écrit $mR^2\ddot{\theta} = -\dfrac{dV_{\text{eff}}}{d\theta}$ avec le potentiel effectif :
   $$V_{\text{eff}}(\theta) = -mgR\cos\theta - \frac{1}{2}m\Omega^2 R^2 \sin^2\theta$$
2. Trouver toutes les positions d'équilibre $\theta_0$ et discuter leur stabilité selon que $\Omega < \Omega_c$ ou $\Omega > \Omega_c$ (déterminer $\Omega_c$).
3. Application numérique pour $\Omega = 6.0\text{ rad/s}$ : calculer $\Omega_c$, l'angle d'équilibre stable $\theta_0$, et la pulsation $\omega$ des petites oscillations autour de $\theta_0$.

> [!tip]- Indice
> Résous $V'_{\text{eff}}(\theta) = 0$ en factorisant par $\sin\theta$, puis évalue $V''_{\text{eff}}(\theta_0)$. Pour les petites oscillations, rappelle-toi $\omega = \sqrt{\frac{V''_{\text{eff}}(\theta_0)}{mR^2}}$.

> [!success]- Correction détaillée — Exercice 3
> 1. **EDM** : En coordonnées sphériques avec $r = R = \text{cste}$ et $\dot{\varphi} = \Omega = \text{cste}$ (angle $\theta$ depuis la verticale descendante, donc altitude $z = -R\cos\theta$), l'accélération selon $\vec{e}_\theta$ vaut $a_\theta = R\ddot{\theta} - R\sin\theta\cos\theta\,\Omega^2$. La projection de $m\vec{g} + \vec{N} = m\vec{a}$ sur $\vec{e}_\theta$ (où $N_\theta = 0$) donne :
>    $$mR\ddot{\theta} - mR\Omega^2\sin\theta\cos\theta = -mg\sin\theta \implies mR^2\ddot{\theta} = -\big(mgR\sin\theta - m\Omega^2 R^2\sin\theta\cos\theta\big) = -\frac{dV_{\text{eff}}}{d\theta}$$
> 2. **Équilibres et stabilité** :
>    $$V'_{\text{eff}}(\theta) = mR\sin\theta\big(g - \Omega^2 R\cos\theta\big) = 0$$
>    $$V''_{\text{eff}}(\theta) = mR\cos\theta\big(g - \Omega^2 R\cos\theta\big) + m\Omega^2 R^2\sin^2\theta$$
>    Posons la vitesse critique $\Omega_c = \sqrt{\dfrac{g}{R}}$ :
>    - **$\theta = \pi$ (sommet)** : $V''(\pi) = -mR(g + \Omega^2 R) < 0 \implies$ **toujours instable**.
>    - **$\theta = 0$ (bas)** : $V''(0) = mR(g - \Omega^2 R)$ :
>      - Si $\Omega < \Omega_c$ : $V''(0) > 0 \implies$ **stable** (unique équilibre stable).
>      - Si $\Omega > \Omega_c$ : $V''(0) < 0 \implies$ **devient instable** (bifurcation !).
>    - **$\theta_0 = \arccos\!\left(\dfrac{g}{\Omega^2 R}\right)$** (existe uniquement si $\Omega > \Omega_c$) :
>      $$V''_{\text{eff}}(\theta_0) = m\Omega^2 R^2 \sin^2\theta_0 > 0 \implies \textbf{STABLE !}$$
> 3. **Application numérique** ($R = 0.5\text{ m}$, $\Omega = 6.0\text{ rad/s}$) :
>    - $\Omega_c = \sqrt{\frac{9.81}{0.5}} \approx \mathbf{4.43\text{ rad/s}}$. Comme $\Omega = 6.0 > \Omega_c$, le bas est instable.
>    - $\cos\theta_0 = \frac{9.81}{36 \times 0.5} = 0.545 \implies \theta_0 \approx \mathbf{56.98^\circ}$.
>    - Pulsation des petites oscillations :
>      $$\omega = \sqrt{\frac{V''_{\text{eff}}(\theta_0)}{mR^2}} = \Omega\sin\theta_0 = 6.0 \times \sin(56.98^\circ) \approx \mathbf{5.03\text{ rad/s}}$$
>
> ![[phys101_potentiel_stabilite_anneau.png]]

---

### Exercice 4 — Oscillateur amorti et forcé : Méthode matricielle $2 \times 2$ (S5) `[Niveau 2 : Série / Examen]`
- [ ] Une masse $m = 2\text{ kg}$ attachée à un ressort ($k = 32\text{ N/m}$) et un amortisseur ($b = 4\text{ kg/s}$) subit une force sinusoïdale $F_{\text{ext}}(t) = 20\sin(3t)\text{ [N]}$.
1. Écrire l'EDO normalisée et déterminer $\omega_0$, $\gamma$, la pseudo-pulsation libre $\Omega$, le temps de relaxation $\tau$ et le facteur de qualité $Q$.
2. Par la méthode matricielle $2 \times 2$ de Müllhaupt, trouver la solution stationnaire $x_p(t) = \alpha_0\sin(3t) + \alpha_1\cos(3t)$ et son amplitude $\hat{\alpha}$.
3. Calculer la pulsation de résonance d'amplitude $\omega_r$, ainsi que le temps $t_{95}$ au bout duquel l'enveloppe transitoire a chuté de $95\%$.

> [!tip]- Indice
> Divise l'EDO par $m = 2$ AVANT de lire $F_0$ ! Le membre de droite devient $10\sin(3t)$, donc $F_0 = 10, F_1 = 0$.

> [!success]- Correction détaillée — Exercice 4
> 1. **EDO normalisée** : $2\ddot{x} + 4\dot{x} + 32x = 20\sin(3t) \iff \ddot{x} + 2\dot{x} + 16x = 10\sin(3t)$.
>    - $\omega_0 = \sqrt{16} = \mathbf{4\text{ rad/s}}$
>    - $2\gamma = 2 \implies \gamma = \mathbf{1\text{ s}^{-1}}$ ($\gamma < \omega_0$ : régime sous-critique)
>    - $\Omega = \sqrt{\omega_0^2 - \gamma^2} = \sqrt{15} \approx \mathbf{3.87\text{ rad/s}}$
>    - $\tau = \dfrac{1}{2\gamma} = \mathbf{0.5\text{ s}}$, et $Q = \Omega\tau = \dfrac{\sqrt{15}}{2} \approx \mathbf{1.94}$.
> 2. **Système matriciel $2 \times 2$** ($\omega = 3$, $\omega_0^2 - \omega^2 = 16 - 9 = 7$, $2\gamma\omega = 6$) :
>    $$\begin{pmatrix} 7 & -6 \\ 6 & 7 \end{pmatrix} \begin{pmatrix} \alpha_0 \\ \alpha_1 \end{pmatrix} = \begin{pmatrix} 10 \\ 0 \end{pmatrix}$$
>    Le déterminant vaut $7^2 + 6^2 = 85$, d'où :
>    $$\begin{pmatrix} \alpha_0 \\ \alpha_1 \end{pmatrix} = \frac{1}{85}\begin{pmatrix} 7 & 6 \\ -6 & 7 \end{pmatrix}\begin{pmatrix} 10 \\ 0 \end{pmatrix} = \begin{pmatrix} 14/17 \\ -12/17 \end{pmatrix}$$
>    Donc $x_p(t) = \dfrac{14}{17}\sin(3t) - \dfrac{12}{17}\cos(3t)$, d'amplitude :
>    $$\hat{\alpha} = \frac{10}{\sqrt{85}} \approx \mathbf{1.085\text{ m}}$$
> 3. **Résonance & Transitoire** :
>    - $\omega_r = \sqrt{\omega_0^2 - 2\gamma^2} = \sqrt{16 - 2} = \sqrt{14} \approx \mathbf{3.74\text{ rad/s}}$.
>    - $e^{-\gamma t_{95}} = 0.05 \implies t_{95} = -\dfrac{\ln(0.05)}{1} \approx \mathbf{3.00\text{ s}}$.

---

### Exercice 5 — Cinématique en repère tournant via Poisson (S6) `[Niveau 2 : Série / Examen]`
- [ ] Un tube rectiligne sans frottement est incliné d'un angle fixe $\theta_0$ par rapport à la verticale ascendante $\hat{z}$ et tourne autour de $\hat{z}$ à vitesse angulaire constante $\dot{\varphi} = \omega$. Une bille de masse $m$ coulisse dans le tube à la distance $r(t)$ du pivot $O$.
1. Exprimer $\vec{\omega}$ dans la base sphérique $(\vec{e}_r, \vec{e}_\theta, \vec{e}_\varphi)$, puis retrouver $\vec{v}$ et $\vec{a}$ directement à l'aide de la formule de Poisson ($\frac{d\hat{e}_i}{dt} = \vec{\omega} \wedge \hat{e}_i$).
2. Écrire l'EDM radiale pour $r(t)$ et en déduire la position d'équilibre $r_{\text{eq}}$ (est-elle stable ou instable ?).

> [!tip]- Indice
> Pose les contraintes ($\theta = \theta_0 = \text{cste}$, $\dot{\theta} = 0$) AVANT de dériver $\vec{OP} = r\vec{e}_r$ !

> [!success]- Correction détaillée — Exercice 5
> 1. **Vecteur rotation & Poisson** :
>    Comme $\hat{z} = \cos\theta_0\,\vec{e}_r - \sin\theta_0\,\vec{e}_\theta$, on a $\vec{\omega} = \omega\cos\theta_0\,\vec{e}_r - \omega\sin\theta_0\,\vec{e}_\theta$.
>    - **Vitesse** : $\vec{OP} = r\vec{e}_r \implies \vec{v} = \dot{r}\vec{e}_r + r(\vec{\omega} \wedge \vec{e}_r) = \dot{r}\vec{e}_r + r\omega\sin\theta_0\,\vec{e}_\varphi$ *(car $-\vec{e}_\theta \wedge \vec{e}_r = +\vec{e}_\varphi$)*.
>    - **Accélération** : On redérive $\vec{v}$ avec $\vec{\omega} \wedge \vec{e}_\varphi = -\omega\sin\theta_0\,\vec{e}_r - \omega\cos\theta_0\,\vec{e}_\theta$ :
>      $$\vec{a} = \ddot{r}\vec{e}_r + \dot{r}(\omega\sin\theta_0\,\vec{e}_\varphi) + \dot{r}\omega\sin\theta_0\,\vec{e}_\varphi + r\omega\sin\theta_0\big(-\omega\sin\theta_0\,\vec{e}_r - \omega\cos\theta_0\,\vec{e}_\theta\big)$$
>      $$\vec{a} = \big(\ddot{r} - r\omega^2\sin^2\theta_0\big)\vec{e}_r - r\omega^2\sin\theta_0\cos\theta_0\,\vec{e}_\theta + 2\dot{r}\omega\sin\theta_0\,\vec{e}_\varphi$$
> 2. **EDM radiale** : Le poids vaut $m\vec{g} = -mg\hat{z} = -mg\cos\theta_0\,\vec{e}_r + mg\sin\theta_0\,\vec{e}_\theta$, et la réaction normale $\vec{N} \perp \vec{e}_r$. En projetant sur $\vec{e}_r$ :
>    $$m\big(\ddot{r} - r\omega^2\sin^2\theta_0\big) = -mg\cos\theta_0 \implies \ddot{r} - \omega^2\sin^2\theta_0\, r = -g\cos\theta_0$$
>    - Équilibre ($\ddot{r} = 0$) : $r_{\text{eq}} = \dfrac{g\cos\theta_0}{\omega^2\sin^2\theta_0}$.
>    - En posant $u = r - r_{\text{eq}}$, on a $\ddot{u} - (\omega^2\sin^2\theta_0)u = 0$ : les solutions divergent en $e^{+\omega\sin\theta_0\, t}$, donc cet équilibre est **instable** !

---

### Exercice 6 — Corps Solide : Cylindre en Roulement Sans Glissement par 2 méthodes (S7) `[Niveau 2 : Série / Examen]`
- [ ] Un cylindre plein homogène de masse $m$ et rayon $R$ ($I_G = \frac{1}{2}mR^2$) descend sans glisser un plan incliné d'angle $\alpha = 30^\circ$ avec l'horizontale.
1. Calculer l'accélération $a_G$ du centre de masse par la **Méthode A** (théorèmes en $G$) et déterminer la force de frottement statique $T$.
2. Retrouver $a_G$ en 3 lignes par la **Méthode B** (moment cinétique au point de contact instantané $C$ + Steiner).
3. Quelle est la valeur minimale du coefficient de frottement statique $\mu_s$ pour que le cylindre ne glisse pas ?

> [!tip]- Indice
> Attention : tant qu'il y a RSG, $T$ est une **inconnue** de liaison (ne pose jamais $T = \mu_s N$ dans les équations du mouvement !). La condition $|T| \le \mu_s N$ ne s'utilise qu'à la question 3 !

> [!success]- Correction détaillée — Exercice 6
> 1. **Méthode A (en $G$)** : Axe $\hat{x}$ le long de la pente vers le bas, $\hat{y}$ normal ascendant, $\hat{z} = \hat{x} \wedge \hat{y}$ sortant.
>    - Cinématique RSG en $C$ ($\vec{GC} = -R\hat{y}$, $\vec{\omega} = -\dot{\theta}\hat{z}$ en descendant vers $+x$) :
>      $\vec{v}_C = v_G\hat{x} + (-\dot{\theta}\hat{z})\wedge(-R\hat{y}) = (v_G - R\dot{\theta})\hat{x} = \vec{0} \implies a_G = R\ddot{\theta}$.
>    - Résultante : $m a_G = mg\sin\alpha - T$ et $0 = N - mg\cos\alpha \implies N = mg\cos\alpha$.
>    - Moment en $G$ : $I_G (-\ddot{\theta}\hat{z}) = (-R\hat{y}) \wedge (-T\hat{x}) = -RT\hat{z} \implies \frac{1}{2}mR^2\ddot{\theta} = RT \implies T = \frac{1}{2}m a_G$.
>    - Injection dans la résultante : $m a_G = mg\sin\alpha - \frac{1}{2}m a_G \implies \frac{3}{2}a_G = g\sin\alpha$, d'où :
>      $$a_G = \frac{2}{3}g\sin\alpha = \frac{g}{3} \approx \mathbf{3.27\text{ m/s}^2}, \qquad T = \frac{1}{3}mg\sin\alpha$$
> 2. **Méthode B (au contact $C$)** :
>    - Steiner : $I_C = I_G + mR^2 = \frac{3}{2}mR^2$.
>    - $\vec{T}$ et $\vec{N}$ ont un moment nul en $C$, seul le poids crée un moment $M_C = Rmg\sin\alpha$ :
>      $$\frac{3}{2}mR^2\ddot{\theta} = Rmg\sin\alpha \implies a_G = R\ddot{\theta} = \frac{2}{3}g\sin\alpha$$
> 3. **Condition de non-glissement** :
>    $$T \le \mu_s N \iff \frac{1}{3}mg\sin\alpha \le \mu_s mg\cos\alpha \iff \mu_s \ge \frac{1}{3}\tan 30^\circ = \frac{1}{3\sqrt{3}} \approx \mathbf{0.193}$$

---

### Exercice 7 — Gyroscope / Toupie en précession uniforme (S8 — Angles d'Euler) `[Niveau 3 : Défi EPFL]`
- [ ] Une toupie symétrique de masse $M$ (tenseur d'inertie en son point fixe $O$ diagonal dans le repère intermédiaire $\hat{x}''_i$ : $\mathbf{I}_O = \operatorname{diag}(I, I, I_3)$) a son centre de masse $G$ situé à la distance $l$ de $O$ le long de son axe de symétrie $\hat{x}''_3$. Elle effectue une **précession uniforme** à angle de nutation constant ($\theta = \theta_0 = \text{cste}$, $\dot{\psi} = \Omega_p = \text{cste}$, $\dot{\varphi} = \omega_s = \text{cste}$).
1. Exprimer $\vec{\omega}_{\text{solide}}$, $\vec{\omega}_{\text{repère } \hat{x}''}$ et $\vec{L}_O$ dans la base intermédiaire $(\hat{x}''_1, \hat{x}''_2, \hat{x}''_3)$.
2. Calculer le moment du poids $\vec{M}_O = \vec{OG} \wedge M\vec{g}$ dans cette même base.
3. En appliquant $\left.\frac{d\vec{L}_O}{dt}\right|_{\hat{x}''} + \vec{\omega}_{\text{repère}} \wedge \vec{L}_O = \vec{M}_O$, établir la relation exacte de précession uniforme, puis l'approximation gyroscopique rapide ($\omega_s \gg \Omega_p$).

> [!tip]- Indice
> Dans $\hat{x}''_i$, $\vec{L}_O$ a des composantes **constantes** en précession uniforme, donc $\left.\frac{d\vec{L}_O}{dt}\right|_{\hat{x}''} = \vec{0}$ ! N'oublie pas que $\vec{\omega}_{\text{repère}}$ ne contient PAS $\dot{\varphi}$ !

> [!success]- Correction détaillée — Exercice 7
> 1. **Vecteurs dans la base $\hat{x}''_i$** (avec $\dot{\theta} = 0$) :
>    $$\vec{\omega}_{\text{solide}} = \begin{pmatrix} 0 \\ \Omega_p\sin\theta_0 \\ \Omega_p\cos\theta_0 + \omega_s \end{pmatrix}_{\hat{x}''}, \qquad \vec{\omega}_{\text{repère}} = \begin{pmatrix} 0 \\ \Omega_p\sin\theta_0 \\ \Omega_p\cos\theta_0 \end{pmatrix}_{\hat{x}''}$$
>    $$\vec{L}_O = \mathbf{I}_O \vec{\omega}_{\text{solide}} = \begin{pmatrix} 0 \\ I\,\Omega_p\sin\theta_0 \\ I_3(\Omega_p\cos\theta_0 + \omega_s) \end{pmatrix}_{\hat{x}''}$$
> 2. **Moment du poids en $O$** : $\vec{OG} = l\hat{x}''_3$ et $M\vec{g} = -Mg\hat{x}_3 = -Mg(\sin\theta_0\,\hat{x}''_2 + \cos\theta_0\,\hat{x}''_3)$ :
>    $$\vec{M}_O = (l\hat{x}''_3) \wedge (-Mg\sin\theta_0\,\hat{x}''_2) = +Mgl\sin\theta_0\,\hat{x}''_1$$
> 3. **Équation dynamique** : Les composantes de $\vec{L}_O$ dans $\hat{x}''_i$ sont constantes ($\dot{\theta} = \ddot{\psi} = \ddot{\varphi} = 0$), donc il ne reste que $\vec{\omega}_{\text{repère}} \wedge \vec{L}_O = \vec{M}_O$. La seule composante non nulle est selon $\hat{x}''_1$ :
>    $$(\Omega_p\sin\theta_0)\cdot I_3(\Omega_p\cos\theta_0 + \omega_s) - (\Omega_p\cos\theta_0)\cdot (I\Omega_p\sin\theta_0) = Mgl\sin\theta_0$$
>    En simplifiant par $\sin\theta_0 \neq 0$, on obtient la **relation exacte de précession** :
>    $$(I_3 - I)\Omega_p^2\cos\theta_0 + I_3\omega_s\Omega_p = Mgl$$
>    Dans l'**approximation gyroscopique rapide** ($\omega_s \gg \Omega_p$), le terme quadratique est négligeable :
>    $$\Omega_p \approx \mathbf{\frac{Mgl}{I_3 \omega_s}}$$
>    *(Remarquablement indépendant de l'angle $\theta_0$ !)*
