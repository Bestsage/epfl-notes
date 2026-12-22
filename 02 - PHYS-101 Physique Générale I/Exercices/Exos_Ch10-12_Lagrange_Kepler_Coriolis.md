---
title: "Exercices Corrigés — PHYS-101 Chapitres X à XII (Lagrange, Kepler & Coriolis)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "10-12"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
  - theme/lagrange
  - theme/dalembert
  - theme/kepler
  - theme/coriolis
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch10_Lagrange_I|Lagrange I]] · [[Ch11_Lagrange_II|Lagrange II]] · [[Ch12_Kepler_Forces_Centrales|Kepler]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_S1-S8_Mecanique_Solide_Euler|Exos S1–S8]]

# Exercices Corrigés — PHYS-101 (Chapitres X à XII)

> [!info] Objectif
> Maîtriser les 3 grands piliers de la fin du semestre : **Formalisme de Lagrange & Variables cycliques (Ch. X–XI)**, **Coniques, Binet, Lois de Kepler & 2 Corps (Ch. XII)**, et **Dynamique terrestre / Coriolis (Ch. XII)**.

---

## Partie A — Formalisme de Lagrange & Principe de d'Alembert (Ch. X–XI)

### Exercice 1 — Pendule accroché à un chariot mobile (Lagrange & Variable cyclique) `[Niveau 2 : Série / Examen]`
- [ ] Un chariot de masse $M$ glisse sans frottement sur un rail horizontal ($\hat{x}$). Un pendule simple (tige rigide sans masse de longueur $l$, masse ponctuelle $m$ à son extrémité) est articulé au chariot et oscille dans le plan vertical $(x, z)$ en faisant un angle $\theta$ avec la verticale descendante.
1. Compter les degrés de liberté et choisir les coordonnées généralisées $(x, \theta)$.
2. Écrire l'énergie cinétique $T$, l'énergie potentielle $V$ et le Lagrangien $L(x, \theta, \dot{x}, \dot{\theta})$.
3. Écrire les équations d'Euler-Lagrange. Quelle coordonnée est **cyclique** ? Quelle grandeur physique conservée cela donne-t-il ?
4. Linéariser le système pour des petits angles ($\theta \ll 1$) et trouver la pulsation $\omega$ des petites oscillations !

> [!tip]- Indice
> Écris d'abord les coordonnées cartésiennes de la masse $m$ : $x_m = x + l\sin\theta$, $z_m = -l\cos\theta$, puis dérive par rapport au temps pour calculer $v_m^2 = \dot{x}_m^2 + \dot{z}_m^2$ !

> [!success]- Correction détaillée — Exercice 1
> 1. **Degrés de liberté** : $1$ (chariot sur le rail) $+ 1$ (angle du pendule) $= 2$ ddl : $q_1 = x$, $q_2 = \theta$.
> 2. **Énergies & Lagrangien** :
>    - Position de $m$ : $x_m = x + l\sin\theta$, $z_m = -l\cos\theta$.
>    - Vitesse de $m$ : $\dot{x}_m = \dot{x} + l\dot{\theta}\cos\theta$, $\dot{z}_m = l\dot{\theta}\sin\theta$, d'où :
>      $$v_m^2 = \dot{x}^2 + 2l\dot{x}\dot{\theta}\cos\theta + l^2\dot{\theta}^2$$
>    - Énergie cinétique totale :
>      $$T = \frac{1}{2}(M + m)\dot{x}^2 + ml\dot{x}\dot{\theta}\cos\theta + \frac{1}{2}ml^2\dot{\theta}^2$$
>    - Énergie potentielle : $V = -mgl\cos\theta$.
>    - Lagrangien :
>      $$L = \frac{1}{2}(M + m)\dot{x}^2 + ml\dot{x}\dot{\theta}\cos\theta + \frac{1}{2}ml^2\dot{\theta}^2 + mgl\cos\theta$$
> 3. **Équations de Lagrange & Variable cyclique** :
>    - **$x$ est cyclique** car $\dfrac{\partial L}{\partial x} = 0$ ! Donc le moment conjugué est conservé (quantité de mouvement horizontale totale $P_x$) :
>      $$p_x = \frac{\partial L}{\partial \dot{x}} = (M + m)\dot{x} + ml\dot{\theta}\cos\theta = \text{cste} \implies (M + m)\ddot{x} + ml\ddot{\theta}\cos\theta - ml\dot{\theta}^2\sin\theta = 0$$
>    - Pour $\theta$ : $\frac{\partial L}{\partial \dot{\theta}} = ml\dot{x}\cos\theta + ml^2\dot{\theta}$ et $\frac{\partial L}{\partial \theta} = -ml\dot{x}\dot{\theta}\sin\theta - mgl\sin\theta$.
>      En dérivant $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right) = ml\ddot{x}\cos\theta - ml\dot{x}\dot{\theta}\sin\theta + ml^2\ddot{\theta}$, les termes $-ml\dot{x}\dot{\theta}\sin\theta$ se simplifient exactement ! Il reste :
>      $$ml\ddot{x}\cos\theta + ml^2\ddot{\theta} + mgl\sin\theta = 0 \iff l\ddot{\theta} + \ddot{x}\cos\theta + g\sin\theta = 0$$
> 4. **Petites oscillations** ($\cos\theta \approx 1$, $\sin\theta \approx \theta$, $\dot{\theta}^2 \approx 0$) :
>    La 1ʳᵉ équation donne $\ddot{x} = -\dfrac{m}{M + m}l\ddot{\theta}$. On injecte dans la 2ᵉ :
>    $$l\ddot{\theta}\left(1 - \frac{m}{M+m}\right) + g\theta = 0 \iff \frac{M}{M+m}l\ddot{\theta} + g\theta = 0 \implies \omega = \sqrt{\frac{(M + m)g}{Ml}}$$
>    *(Check limite : si $M \to \infty$, le chariot est fixe et $\omega \to \sqrt{g/l}$ !)*

---

### Exercice 2 — Corps solide par Lagrange : Cylindre plein dans un berceau circulaire `[Niveau 2 : Série / Examen]`
- [ ] Un cylindre plein homogène de masse $M$ et de petit rayon $r$ ($I_G = \frac{1}{2}Mr^2$) roule **sans glisser** au fond d'une auge cylindrique fixe de grand rayon $R > r$. On repère le centre $G$ du cylindre par l'angle $\theta$ que fait le rayon $OG$ avec la verticale descendante, et la rotation propre du cylindre par son angle absolu $\varphi$.
1. Écrire la condition de roulement sans glissement (RSG) reliant $\dot{\varphi}$ et $\dot{\theta}$.
2. Écrire le Lagrangien $L(\theta, \dot{\theta})$ (1 seul degré de liberté !).
3. En déduire l'EDM exacte, puis la période $T$ des petites oscillations autour de $\theta = 0$.

> [!tip]- Indice
> Le centre $G$ décrit un cercle de rayon $(R - r)$, donc $v_G = (R - r)\dot{\theta}$. Attention au sens de rotation : quand $\theta$ augmente (vers la droite), le cylindre tourne dans le sens **horaire** ($\dot{\varphi} < 0$), et $\vec{v}_C = \vec{0} \implies (R - r)\dot{\theta} + r\dot{\varphi} = 0$ !

> [!success]- Correction détaillée — Exercice 2
> 1. **Condition RSG** : Au point de contact $C$, $\vec{v}_C = \vec{v}_G + \vec{\omega}\wedge\vec{GC} = \vec{0}$. Comme $G$ se déplace tangentiellement à vitesse $(R - r)\dot{\theta}$ et $C$ est à distance $r$ de $G$ vers l'extérieur, on a :
>    $$(R - r)\dot{\theta} + r\dot{\varphi} = 0 \implies \dot{\varphi} = -\frac{R - r}{r}\dot{\theta}$$
> 2. **Lagrangien** :
>    - Énergie cinétique (translation de $G$ + rotation propre) :
>      $$T = \frac{1}{2}M v_G^2 + \frac{1}{2}I_G\dot{\varphi}^2 = \frac{1}{2}M(R-r)^2\dot{\theta}^2 + \frac{1}{2}\left(\frac{1}{2}Mr^2\right)\left(\frac{R-r}{r}\right)^2\dot{\theta}^2 = \frac{3}{4}M(R - r)^2\dot{\theta}^2$$
>    - Énergie potentielle (origine au centre $O$) : $V = -Mg(R - r)\cos\theta$.
>    - $L = \dfrac{3}{4}M(R - r)^2\dot{\theta}^2 + Mg(R - r)\cos\theta$.
> 3. **EDM & Petites oscillations** :
>    $$\frac{d}{dt}\left(\frac{3}{2}M(R-r)^2\dot{\theta}\right) + Mg(R-r)\sin\theta = 0 \implies \ddot{\theta} + \frac{2g}{3(R - r)}\sin\theta = 0$$
>    Pour $\theta \ll 1$, $\omega = \sqrt{\dfrac{2g}{3(R - r)}}$ et la période vaut :
>    $$T = 2\pi\sqrt{\frac{3(R - r)}{2g}}$$

---

### Exercice 3 — Principe de d'Alembert : Bloc glissant sur un coin mobile (Ch. XI) `[Niveau 3 : Défi EPFL]`
- [ ] Un bloc de masse $m$ glisse sans frottement sur la face inclinée d'angle $\alpha$ d'un coin de masse $M$, qui lui-même glisse sans frottement sur un sol horizontal. On note $X$ l'abscisse horizontale du coin (vers la droite) et $s$ la distance parcourue par le bloc le long de la pente descendante (vers la gauche/bas, faisant un angle $\alpha$ avec l'horizontale).
1. Exprimer les coordonnées cartésiennes $(x_m, z_m)$ du bloc en fonction de $(X, s)$, puis les déplacements virtuels $(\delta x_m, \delta z_m)$ en fonction de $(\delta X, \delta s)$.
2. Appliquer directement le **principe de d'Alembert** :
   $$(M\ddot{X}\,\delta X + m\ddot{x}_m\,\delta x_m + m\ddot{z}_m\,\delta z_m) = \vec{F}_{\text{données}} \cdot \delta\vec{r}$$
   pour obtenir les deux équations du mouvement sans jamais introduire la force de contact $\vec{N}$ entre le bloc et le coin !

> [!tip]- Indice
> Regroupe tous les termes qui multiplient $\delta X$ ensemble et tous ceux qui multiplient $\delta s$ ensemble. Comme $\delta X$ et $\delta s$ sont arbitraires et indépendants, chacun de leurs coefficients doit être nul !

> [!success]- Correction détaillée — Exercice 3
> 1. **Cinématique & Déplacements virtuels** :
>    - Coin : $x_M = X$, $z_M = \text{cste} \implies \delta x_M = \delta X$.
>    - Bloc (glissant vers la droite-bas si pente orientée vers $+x$) : posons $x_m = X + s\cos\alpha$ et $z_m = -s\sin\alpha$ ($\hat{z}$ vers le haut).
>    - Déplacements virtuels : $\delta x_m = \delta X + \cos\alpha\,\delta s$ et $\delta z_m = -\sin\alpha\,\delta s$.
>    - Accélérations : $\ddot{x}_m = \ddot{X} + \ddot{s}\cos\alpha$ et $\ddot{z}_m = -\ddot{s}\sin\alpha$.
> 2. **Principe de d'Alembert** (toutes les liaisons sont sans frottement donc parfaites ; seul le poids $-mg\hat{z}$ travaille) :
>    - Travail virtuel des forces données : $\delta W = -mg\,\delta z_m = +mg\sin\alpha\,\delta s$.
>    - Travail virtuel inertiel :
>      $$M\ddot{X}\,\delta X + m(\ddot{X} + \ddot{s}\cos\alpha)(\delta X + \cos\alpha\,\delta s) + m(-\ddot{s}\sin\alpha)(-\sin\alpha\,\delta s)$$
>      En regroupant selon $\delta X$ et $\delta s$ (et utilisant $\cos^2\alpha + \sin^2\alpha = 1$) :
>      $$\big[(M + m)\ddot{X} + m\ddot{s}\cos\alpha\big]\delta X + \big[m\ddot{X}\cos\alpha + m\ddot{s} - mg\sin\alpha\big]\delta s = 0$$
>    - Puisque $\delta X$ et $\delta s$ sont indépendants et arbitraires, chaque crochet est nul :
>      $$\begin{cases} (M + m)\ddot{X} + m\ddot{s}\cos\alpha = 0 \\ \ddot{X}\cos\alpha + \ddot{s} = g\sin\alpha \end{cases}$$
>    *(En éliminant $\ddot{X}$, on trouve même $\ddot{s} = \dfrac{(M+m)g\sin\alpha}{M + m\sin^2\alpha}$, qui tend bien vers $g\sin\alpha$ quand $M \to \infty$ !)*

---

## Partie B — Coniques, Kepler, Binet, 2 Corps & Coriolis (Ch. XII)

### Exercice 4 — Orbite de transfert elliptique autour de la Terre (Lois de Kepler) `[Niveau 1 : Fondamental]`
- [ ] Un satellite artificiel décrit une orbite elliptique autour de la Terre ($\chi = GM_T = 3.986 \times 10^{14}\text{ m}^3/\text{s}^2$) avec une distance au périgée $\rho_p = 7000\text{ km}$ et une distance à l'apogée $\rho_a = 42\,000\text{ km}$.
1. Calculer le demi-grand axe $a$, l'excentricité $e$ et le paramètre $p$ de l'ellipse.
2. Calculer la période de révolution $T$ (en heures) grâce à la 3ᵉ loi de Kepler.
3. En utilisant l'énergie spécifique $K = -\dfrac{\chi}{2a}$ et la conservation de $C = \rho^2\dot{\phi}$, déterminer les vitesses $v_p$ au périgée et $v_a$ à l'apogée.
4. Quelle augmentation de vitesse $\Delta v$ faut-il donner au périgée pour que le satellite s'échappe à l'infini sur une trajectoire parabolique ?

> [!tip]- Indice
> Au périgée et à l'apogée, $\rho_p = a(1 - e)$ et $\rho_a = a(1 + e)$ (donc $2a = \rho_p + \rho_a$ et $e = \frac{\rho_a - \rho_p}{\rho_a + \rho_p}$). La trajectoire parabolique correspond à $K = 0$ !

> [!success]- Correction détaillée — Exercice 4
> 1. **Géométrie de l'ellipse** :
>    - $a = \dfrac{\rho_p + \rho_a}{2} = \dfrac{7000 + 42\,000}{2} = \mathbf{24\,500\text{ km}} = 2.45 \times 10^7\text{ m}$.
>    - $e = \dfrac{\rho_a - \rho_p}{\rho_a + \rho_p} = \dfrac{35\,000}{49\,000} = \dfrac{5}{7} \approx \mathbf{0.7143}$.
>    - $p = a(1 - e^2) = 24\,500 \times \left(1 - \dfrac{25}{49}\right) = 24\,500 \times \dfrac{24}{49} = \mathbf{12\,000\text{ km}}$.
> 2. **Période (3ᵉ loi de Kepler)** :
>    $$T = 2\pi\sqrt{\frac{a^3}{GM_T}} = 2\pi\sqrt{\frac{(2.45 \times 10^7)^3}{3.986 \times 10^{14}}} \approx 38\,162\text{ s} \approx \mathbf{10.60\text{ h}}$$
> 3. **Vitesses au périgée et à l'apogée** :
>    L'énergie spécifique vaut $K = -\dfrac{GM_T}{2a} = \dfrac{1}{2}v^2 - \dfrac{GM_T}{\rho} \implies v = \sqrt{GM_T\left(\dfrac{2}{\rho} - \dfrac{1}{a}\right)}$ :
>    - $v_p = \sqrt{3.986\times 10^{14}\left(\dfrac{2}{7\times 10^6} - \dfrac{1}{2.45\times 10^7}\right)} \approx \mathbf{9880\text{ m/s}}$.
>    - $v_a = \dfrac{\rho_p}{\rho_a}v_p = \dfrac{1}{6}v_p \approx \mathbf{1647\text{ m/s}}$ *(vérifié aussi par l'énergie !)*.
> 4. **Vitesse de libération au périgée** ($K = 0 \implies \frac{1}{2}v_{\text{lib}}^2 = \frac{GM_T}{\rho_p}$) :
>    $$v_{\text{lib}} = \sqrt{\frac{2 GM_T}{\rho_p}} = \sqrt{\frac{2 \times 3.986\times 10^{14}}{7\times 10^6}} \approx 10\,672\text{ m/s}$$
>    Il suffit donc d'un supplément de vitesse $\Delta v = v_{\text{lib}} - v_p \approx \mathbf{792\text{ m/s}}$ !

---

### Exercice 5 — Application de la Formule de Binet `[Niveau 2 : Série / Examen]`
- [ ] Un point matériel de masse $m$ décrit une **spirale logarithmique** d'équation polaire $\rho(\phi) = \rho_0 e^{k\phi}$ ($k > 0$) sous l'action d'une force centrale de centre $O$ et de constante des aires $C \neq 0$.
En utilisant la **formule de Binet**, déterminer l'expression de la force centrale $F(\rho)$ en fonction de $\rho$.

> [!tip]- Indice
> Pose $u(\phi) = \frac{1}{\rho(\phi)} = \frac{1}{\rho_0}e^{-k\phi}$, dérive deux fois par rapport à $\phi$, puis injecte dans $a_\rho = -\frac{C^2}{\rho^2}\big(u''(\phi) + u(\phi)\big)$.

> [!success]- Correction détaillée — Exercice 5
> Posons $u(\phi) = \dfrac{1}{\rho(\phi)} = \dfrac{1}{\rho_0}e^{-k\phi}$. On dérive deux fois :
> $$u'(\phi) = -k u(\phi) \implies u''(\phi) = k^2 u(\phi)$$
> Injectons dans la formule de Binet :
> $$a_\rho = -\frac{C^2}{\rho^2}\big[u''(\phi) + u(\phi)\big] = -\frac{C^2}{\rho^2}(k^2 + 1)u(\phi) = -\frac{C^2(1 + k^2)}{\rho^3}$$
> La force centrale est donc attractive et inversement proportionnelle au **cube** de la distance :
> $$\vec{F}(\rho) = m a_\rho\,\vec{e}_\rho = \mathbf{-\frac{m C^2(1 + k^2)}{\rho^3}\,\vec{e}_\rho}$$

---

### Exercice 6 — Problème à Deux Corps : Étoile binaire (Ch. XII) `[Niveau 2 : Série / Examen]`
- [ ] Deux étoiles isolées de masses $m_1$ et $m_2$ gravitent l'une autour de l'autre sur des orbites circulaires autour de leur centre de masse $G$, à une distance constante $d = \|\vec{r}_2 - \vec{r}_1\|$ l'une de l'autre.
1. Montrer grâce au découplage du problème à deux corps (masse réduite $\mu$) que la période de révolution $T$ vérifie la **3ᵉ loi de Kepler généralisée** :
   $$T^2 = \frac{4\pi^2}{G(m_1 + m_2)}\, d^3$$
2. Exprimer les rayons $R_1$ et $R_2$ des orbites individuelles autour de $G$, ainsi que l'énergie mécanique totale relative $E_r$.

> [!tip]- Indice
> Écris $\mu \ddot{\vec{r}} = -\frac{G m_1 m_2}{r^3}\vec{r}$, divise par $\mu = \frac{m_1 m_2}{m_1 + m_2}$ et lis immédiatement la valeur de $\chi$ !

> [!success]- Correction détaillée — Exercice 6
> 1. **Loi de Kepler généralisée** :
>    L'équation du mouvement relatif est $\mu \ddot{\vec{r}} = -\dfrac{G m_1 m_2}{\|\vec{r}\|^3}\vec{r}$.
>    En divisant par $\mu = \dfrac{m_1 m_2}{m_1 + m_2}$, le produit $m_1 m_2$ se simplifie :
>    $$\ddot{\vec{r}} = -\frac{G(m_1 + m_2)}{\|\vec{r}\|^3}\vec{r} \implies \chi = G(m_1 + m_2)$$
>    Pour une orbite circulaire de rayon $a = d$, la 3ᵉ loi de Kepler donne immédiatement :
>    $$T = 2\pi\sqrt{\frac{d^3}{G(m_1 + m_2)}} \iff T^2 = \frac{4\pi^2}{G(m_1 + m_2)}\, d^3$$
> 2. **Rayons individuels & Énergie** :
>    - D'après $\vec{r}_1 - \vec{r}_G = -\dfrac{m_2}{M}\vec{r}$ et $\vec{r}_2 - \vec{r}_G = +\dfrac{m_1}{M}\vec{r}$, on obtient $R_1 = \dfrac{m_2}{m_1 + m_2}d$ et $R_2 = \dfrac{m_1}{m_1 + m_2}d$ *(l'étoile la plus lourde est la plus proche de $G$)*.
>    - Vitesse relative circulaire : $\frac{v^2}{d} = \frac{G(m_1+m_2)}{d^2} \implies v^2 = \frac{GM}{d}$.
>    - Énergie relative : $E_r = \frac{1}{2}\mu v^2 - \frac{G m_1 m_2}{d} = \frac{1}{2}\frac{m_1 m_2}{M}\frac{GM}{d} - \frac{G m_1 m_2}{d} = \mathbf{-\frac{G m_1 m_2}{2d}}$.

---

### Exercice 7 — Dynamique Terrestre : Déviation vers l'Est à l'EPFL & Pendule de Foucault `[Niveau 2 : Série / Examen]`
- [ ] On réalise deux expériences à Lausanne (EPFL, latitude $\phi = 46.5^\circ\text{ N}$, $\omega = 7.292 \times 10^{-5}\text{ rad/s}$, $g = 9.81\text{ m/s}^2$).
1. **Chute libre** : On lâche sans vitesse initiale une bille d'une tour de hauteur $h = 100\text{ m}$ ($x(0)=y(0)=0, z(0)=h$). À partir des équations scalaires du cours dans le repère Sud ($x$) – Est ($y$) – Zénith ($z$), montrer par intégration au premier ordre en $\omega$ que la bille est déviée vers l'**Est** d'une distance :
   $$y_{\text{Est}} = \frac{1}{3}\omega\cos\phi\, g\, t_f^3 = \frac{1}{3}\omega\cos\phi\sqrt{\frac{8h^3}{g}}$$
   Calculer $t_f$ et $y_{\text{Est}}$ en millimètres.
2. **Pendule de Foucault** : Combien d'heures faut-il au plan d'oscillation d'un pendule de Foucault installé à l'EPFL pour effectuer une rotation complète de $360^\circ$ ? *(Prendre un jour sidéral $T_{\text{sid}} = 23.934\text{ h}$.)*

> [!tip]- Indice
> À l'ordre 0 en $\omega$, le mouvement est une chute libre pure : $\dot{x} \approx 0$, $\dot{y} \approx 0$, $z(t) \approx h - \frac{1}{2}gt^2 \implies \dot{z}(t) \approx -gt$. Injecte $\dot{z}(t)$ dans $\ddot{y} = -2\dot{z}\omega\cos\phi - 2\dot{x}\omega\sin\phi$ !

> [!success]- Correction détaillée — Exercice 7
> 1. **Déviation vers l'Est** :
>    - À l'ordre $0$ ($\omega = 0$) : $\dot{x} = 0$, $\dot{y} = 0$, $z(t) = h - \frac{1}{2}gt^2 \implies \dot{z}(t) = -gt$.
>    - Durée de chute : $t_f = \sqrt{\dfrac{2h}{g}} = \sqrt{\dfrac{200}{9.81}} \approx \mathbf{4.52\text{ s}}$.
>    - À l'ordre $1$ en $\omega$, on injecte dans l'équation selon $y$ (Est) :
>      $$\ddot{y} = -2(-gt)\omega\cos\phi = 2g\omega\cos\phi\, t$$
>    - Deux intégrations successives avec $\dot{y}(0) = 0$ et $y(0) = 0$ :
>      $$\dot{y}(t) = g\omega\cos\phi\, t^2 \implies y(t) = \frac{1}{3}g\omega\cos\phi\, t^3$$
>    - À l'impact ($t = t_f = \sqrt{2h/g}$) :
>      $$y_{\text{Est}} = \frac{1}{3} \times 7.292\times 10^{-5} \times \cos(46.5^\circ) \times 9.81 \times (4.52)^3 \approx 0.0151\text{ m} = \mathbf{15.1\text{ mm}}$$
>      *(La déviation est positive selon $+y$, donc bien vers l'**Est** !)*
> 2. **Période du pendule de Foucault à l'EPFL** :
>    La rotation angulaire vaut $\Delta\theta = \omega t \sin\phi = 2\pi \implies T_F = \dfrac{2\pi}{\omega\sin\phi} = \dfrac{T_{\text{sid}}}{\sin\phi}$ :
>    $$T_F = \frac{23.934}{\sin(46.5^\circ)} \approx \mathbf{33.0\text{ heures}}$$
