---
title: "Série Condensée 2 — Ressorts, Oscillateurs Libres & Problème à Deux Corps"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "3"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
  - theme/oscillateurs
  - theme/ressorts
  - theme/deux-corps
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|Guide S1–S8]] · [[Serie_Condensee_1_Vecteurs_Cinematique_Balistique|← Série Condensée 1]] · [[Serie_Condensee_3_Energie_Stabilite_Resonance|Série Condensée 3 →]]

# Série Condensée 2 — Ressorts, Oscillateurs Libres & Problème à Deux Corps

> [!info] Couverture & Sélection (Série 3 complète + pont S4 Ex 2)
> - **Inclus (4 problèmes complets multi-parties)** : `Série 3` Ex 1, 2, 3, 4.
> - **Skippés / Fusionnés** :
>   - La 2ᵉ résolution de `Série 3` Ex 1 en repère horizontal non aligné avec la pente (purement calculatoire : on retient la méthode canonique avec repère aligné sur la pente).
>   - `Série 4` Ex 2 (boule suspendue verticalement à un ressort) correspond directement au cas particulier $\alpha = \pi/2$ de l'Exercice 1 ci-dessous (voir remarque en fin de corrigé de l'Ex 1).

---

### Exercice 1 — Oscillateur harmonique sur plan incliné & changement de variable `[Série 3 Ex 1]`
- [ ] Un point matériel de masse $m$ glisse sans frottement le long d'une droite inclinée d'un angle $\alpha$ par rapport à l'horizontale. Il est retenu par un ressort de raideur $k$ et de longueur à vide $L$, fixé en haut de la pente au point $O$.
  a) Établir le bilan vectoriel des forces et projeter la 2ᵉ loi de Newton dans un repère adapté.
  b) Déterminer la position d'équilibre $\bar{x}$, écrire l'équation différentielle en posant l'écart à l'équilibre $e(t) = x(t) - \bar{x}$, et donner la solution générale $x(t)$ en fonction de $x(0)$ et $\dot{x}(0)$.
  c) Quelle est la période $T_{\text{osc}}$ des oscillations ? Dépend-elle de $\alpha$ ou de $g$ ?

> [!tip]- Indice
> Choisis $\hat{x}$ parallèle à la pente vers le bas (origine $O$ au point d'attache supérieur du ressort) et $\hat{y}$ normal ascendant au plan : la réaction normale $\vec{T} = T\hat{y}$ s'élimine immédiatement de l'équation selon $\hat{x}$.

> [!success]- Correction détaillée — Exercice 1
> a) **Référentiel, repère & bilan des forces** :
>    Dans le référentiel du laboratoire (galiléen), on pose $(O, \hat{x}, \hat{y})$ avec $\hat{x}$ descendant le long du plan et $\hat{y}$ perpendiculaire au plan ($\vec{OP} = x\hat{x}$). Les forces exercées sur $m$ sont :
>    - le poids : $m\vec{g} = mg\sin\alpha\,\hat{x} - mg\cos\alpha\,\hat{y}$ ;
>    - la force de rappel élastique : $\vec{F}_{\text{el}} = -k(\vec{OP} - L\widehat{OP}) = -k(x - L)\hat{x}$ (pour $x > 0$) ;
>    - la réaction normale du plan (sans frottement) : $\vec{T} = T\hat{y}$.
>
>    La 2ᵉ loi de Newton $m\ddot{\vec{OP}} = m\vec{g} + \vec{F}_{\text{el}} + \vec{T}$ projetée sur $(\hat{x}, \hat{y})$ donne :
>    $$\begin{cases} m\ddot{x} = -k(x - L) + mg\sin\alpha & (\text{selon }\hat{x}) \\ 0 = T - mg\cos\alpha \implies T = mg\cos\alpha & (\text{selon }\hat{y}) \end{cases}$$
>
> b) **Position d'équilibre & résolution par changement de variable** :
>    - À l'équilibre ($\dot{x} = 0$ et $\ddot{x} = 0$) : $-k(\bar{x} - L) + mg\sin\alpha = 0 \implies \mathbf{\bar{x} = L + \dfrac{mg}{k}\sin\alpha}$.
>    - On pose l'écart à l'équilibre $e(t) := x(t) - \bar{x}$ (d'où $\ddot{e} = \ddot{x}$). Comme $mg\sin\alpha = k(\bar{x} - L)$, les termes constants s'annulent :
>      $$m\ddot{e} = -k(x - \bar{x}) = -ke \iff \ddot{e} + \frac{k}{m}e = 0$$
>    Avec $\omega_0 = \sqrt{k/m}$, $e(0) = x(0) - \bar{x}$ et $\dot{e}(0) = \dot{x}(0)$, la solution complète s'écrit :
>    $$x(t) = \bar{x} + \big(x(0) - \bar{x}\big)\cos\!\left(\sqrt{\frac{k}{m}}\,t\right) + \dot{x}(0)\sqrt{\frac{m}{k}}\sin\!\left(\sqrt{\frac{k}{m}}\,t\right)$$
>
> c) **Période des oscillations** :
>    $$T_{\text{osc}} = \frac{2\pi}{\omega_0} = \mathbf{2\pi\sqrt{\frac{m}{k}}}$$
>    La gravité $g$ et l'inclinaison $\alpha$ décalent uniquement le point d'équilibre $\bar{x}$, mais **ne modifient pas la période** d'un ressort linéaire.
>    *(Pont avec `Série 4 Ex 2` : pour une masse suspendue verticalement à un plafond de hauteur $H$, $\alpha = \pi/2$ donne $\bar{x} = L + mg/k$ depuis le plafond, soit une altitude $z_0 = H - L - mg/k$ depuis le sol, qu'on retrouve aussi en minimisant $V(z) = mgz + \frac{1}{2}k(H - z - L)^2$.)*

> [!abstract]- Théorie brute (Rappel de cours) — Loi de Hooke, Oscillateur Harmonique Libre & Décalage d'équilibre
> - **Loi de Hooke (ressort linéaire de raideur $k$ [N/m] et longueur à vide $l_0$ [m])** :
>   - *En 1D* (ressort fixé en $O$, extrémité en $x > 0$ selon $\hat{x}$) : $\vec{F}_{\text{el}} = -k(x - l_0)\hat{x}$.
>   - *Forme vectorielle générale 3D (Müllhaupt)* : force exercée par l'attache $P_1$ sur $P_2$ :
>     $$\vec{F}_{1\to 2} = -k\big(\vec{P_1 P_2} - l_0\widehat{P_1 P_2}\big) = -k\left(1 - \frac{l_0}{\|\vec{P_1 P_2}\|}\right)\vec{P_1 P_2}$$
> - **Liaison unilatérale / bilatérale sans frottement (plan incliné lisse)** : la force de contrainte $\vec{T}$ (ou $\vec{N}$) est purement **orthogonale** à la surface de glissement ($\vec{T} \perp \hat{x}$). Aligner un axe du repère le long de la trajectoire découple immédiatement l'équation du mouvement de l'inconnue de liaison $T$.
> - **Méthode du changement de variable autour de l'équilibre $\bar{x}$** (EDO avec second membre constant $\ddot{x} + \omega_0^2 x = C$) :
>   1. Trouver la **position d'équilibre statique** $\bar{x}$ en imposant $\dot{x} = 0$ et $\ddot{x} = 0$ (d'où $\omega_0^2 \bar{x} = C$).
>   2. Poser l'**écart à l'équilibre** $e(t) = x(t) - \bar{x}$ (alors $\dot{e} = \dot{x}$ et $\ddot{e} = \ddot{x}$). L'équation se ramène à l'oscillateur harmonique homogène :
>      $$\ddot{e} + \omega_0^2 e = 0, \qquad \text{avec } \omega_0 = \sqrt{\frac{k}{m}}\text{ [rad/s]}, \quad f = \frac{\omega_0}{2\pi}\text{ [Hz]}, \quad T_{\text{osc}} = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}}\text{ [s]}$$
>   3. **Solution générale en fonction des conditions initiales** :
>      $$e(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t) = e(0)\cos(\omega_0 t) + \frac{\dot{e}(0)}{\omega_0}\sin(\omega_0 t), \qquad x(t) = \bar{x} + e(t)$$

---

### Exercice 2 — Accéléromètre à deux ressorts dans un sous-marin `[Série 3 Ex 2]`
- [ ] Un accéléromètre embarqué dans un sous-marin est formé d'une masselotte $m$ guidée sans frottement le long d'une tige rectiligne $QR$ solidaire de la coque, maintenue entre deux ressorts identiques (raideur $k$, longueur à vide $l_0$) fixés en $Q$ et $R$. On note $\delta$ le déplacement algébrique de la masselotte le long de l'axe unitaire $\widehat{QR} = (\cos\theta, \sin\theta)^T$ du boîtier par rapport à sa position centrale $P_0$, où $\theta$ est l'angle d'assiette entre l'horizontale et $\widehat{QR}$ ($\theta > 0$ lorsque la proue à gauche pique vers le bas, $\widehat{QR}$ pointant vers la poupe en haut à droite).
  - **Calibration au repos ($a = 0$)** : à l'horizontale ($\theta = 0^\circ$), l'aiguille indique $\delta = 0$ ; incliné à l'arrêt de $\theta = 10^\circ$, elle indique $\delta = -10$.
  - **Mesure en navigation** : en régime d'accélération longitudinale constante $\vec{a} = a\,\widehat{QR}$ (la masselotte étant en équilibre relatif dans le boîtier), l'aiguille indique **$\delta = -4$**. Calculer l'accélération algébrique $a$ (et le vecteur $\vec{a}$ dans le repère fixe de la mer) lorsque :
    1. le sous-marin est horizontal ($\theta = 0^\circ$) ;
    2. le sous-marin est incliné dans le sens de la descente ($\theta = +5^\circ$) ;
    3. le sous-marin est incliné dans le sens de la montée ($\theta = -5^\circ$).
  *(Prendre $g = 10\text{ m/s}^2$ comme dans le corrigé officiel.)*

![[phys101_sc2_accelerometre_sousmarin.png|560]]

> [!tip]- Indice
> Montre d'abord que la résultante des deux ressorts en opposition vaut simplement $\vec{F}_1 + \vec{F}_2 = -2k\delta\,\widehat{QR}$ indépendamment de $l_0$, puis projette $m\vec{g} + \vec{T} + \vec{F}_1 + \vec{F}_2 = m\vec{a}$ sur $\widehat{QR}$ et sur sa normale !

> [!success]- Correction détaillée — Exercice 2
> 1. **Modèle mécanique & équations générales** :
>    Dans le référentiel galiléen de la mer $(O, \hat{x}, \hat{y})$ ($\hat{y}$ vertical ascendant), posons $\hat{u} = \widehat{QR} = \begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix}$ et $\hat{n} = \begin{pmatrix} -\sin\theta \\ \cos\theta \end{pmatrix}$.
>    Au centre $P_0$, chaque ressort a sa longueur à vide $l_0$ ($\vec{QP_0} = l_0\hat{u}$ et $\vec{RP_0} = -l_0\hat{u}$). Pour $\vec{P_0 P} = \delta\hat{u}$, chaque ressort exerce $\vec{F}_1 = \vec{F}_2 = -k\delta\hat{u}$, soit une force élastique totale $\vec{F}_{\text{el}} = -2k\delta\hat{u}$.
>    Avec le poids $m\vec{g} = -mg\hat{y} = -mg\sin\theta\,\hat{u} - mg\cos\theta\,\hat{n}$, la réaction des parois $\vec{T} = T\hat{n}$ et l'accélération $\vec{a} = a\hat{u}$ :
>    $$m\vec{g} + \vec{T} + \vec{F}_{\text{el}} = m\vec{a} \implies \begin{cases} a = -g\sin\theta - 2\dfrac{k}{m}\delta & (\text{projection sur }\hat{u}) \\[6pt] \dfrac{T}{m} = g\cos\theta & (\text{projection sur }\hat{n}) \end{cases}$$
>
> 2. **Calibration ($\theta = 10^\circ$, $\delta = -10$, $a = 0$, $g = 10\text{ m/s}^2$)** :
>    $$0 = -10\sin(10^\circ) - 2\frac{k}{m}(-10) \implies \frac{k}{m} = \frac{10\sin(10^\circ)}{20} \approx \mathbf{0.0868\text{ s}^{-2}} \quad \left(\text{et } \frac{T}{m} = 10\cos 10^\circ \approx 9.85\text{ m/s}^2\right)$$
>
> 3. **Calcul de l'accélération pour $\delta = -4$** (où $-2\frac{k}{m}\delta = -2(0.0868)(-4) \approx +0.6946\text{ m/s}^2$) :
>    - **Cas 1 ($\theta = 0^\circ$)** :
>      $$a = 0 + 0.6946 \approx \mathbf{+0.695\text{ m/s}^2}, \qquad \vec{a} \approx \begin{pmatrix} 0.695 \\ 0 \end{pmatrix}\text{ m/s}^2$$
>    - **Cas 2 ($\theta = +5^\circ$, assiette à piquer)** :
>      $$a = -10\sin(5^\circ) + 0.6946 = -0.8716 + 0.6946 \approx \mathbf{-0.177\text{ m/s}^2}, \qquad \vec{a} = a\begin{pmatrix} \cos 5^\circ \\ \sin 5^\circ \end{pmatrix} \approx \begin{pmatrix} -0.176 \\ -0.015 \end{pmatrix}\text{ m/s}^2$$
>    - **Cas 3 ($\theta = -5^\circ$, assiette à cabrer)** :
>      $$a = -10\sin(-5^\circ) + 0.6946 = +0.8716 + 0.6946 \approx \mathbf{+1.566\text{ m/s}^2}, \qquad \vec{a} = a\begin{pmatrix} \cos(-5^\circ) \\ \sin(-5^\circ) \end{pmatrix} \approx \begin{pmatrix} 1.560 \\ -0.136 \end{pmatrix}\text{ m/s}^2$$

> [!abstract]- Théorie brute (Rappel de cours) — Ressorts en opposition, Projection sur base inclinée & Accélérométrie
> - **Association de deux ressorts en parallèle / en opposition** :
>   Lorsqu'une masse $m$ coulisse sur un axe de vecteur unitaire $\hat{u}$ entre deux ressorts de raideurs $k_1, k_2$ attachés à un bâti rigide et qu'on mesure le déplacement $\delta$ **depuis la position d'équilibre sans gravité** $P_0$, les tensions initiales de précontrainte s'annulent mutuellement et les forces de rappel s'additionnent :
>   $$\vec{F}_{\text{el}} = -(k_1 + k_2)\delta\,\hat{u} \quad \text{(pour deux ressorts identiques } k_1 = k_2 = k : \; \vec{F}_{\text{el}} = -2k\delta\,\hat{u}\text{, indépendant de } l_0\text{)}$$
> - **Choix de la base de projection pour un système incliné d'un angle $\theta$** :
>   Plutôt que de résoudre un système couplé en $(x, y)$, on définit dans le référentiel galiléen la base orthonormée tournée $(\hat{u}, \hat{n})$ avec $\hat{u} = (\cos\theta, \sin\theta)^T$ (axe du mouvement) et $\hat{n} = (-\sin\theta, \cos\theta)^T$ (normale). Pour tout vecteur vertical $\vec{P} = -mg\hat{y}$ :
>   $$\vec{P} = (\vec{P}\cdot\hat{u})\hat{u} + (\vec{P}\cdot\hat{n})\hat{n} = -mg\sin\theta\,\hat{u} - mg\cos\theta\,\hat{n}$$
> - **Principe physique d'un accéléromètre mécanique** :
>   En régime permanent d'accélération constante $\vec{a}$ du véhicule, la masselotte est immobile par rapport au boîtier ($\ddot{\delta} = 0$) : elle subit la **même accélération galiléenne $\vec{a}$** que le véhicule. La 2ᵉ loi de Newton dans le référentiel galiléen ($m\vec{g} + \vec{T} - 2k\delta\hat{u} = m\vec{a}$) montre qu'un accéléromètre mesure toujours la combinaison $a + g\sin\theta$ (**principe d'équivalence** : sans connaître l'inclinaison $\theta$, un capteur inertiel ne peut pas distinguer une accélération linéaire d'une composante de la gravité !).

---

### Exercice 3 — Palan à deux poulies couplé à un ressort `[Série 3 Ex 3]`
- [ ] Un palan vertical est fixé au plafond $O$ (situé à une hauteur $H$ au-dessus du sol $B$). Une masse $M$ est accrochée à la chape de la poulie mobile inférieure $P$. Une corde inextensible de longueur totale $L$ et de masse négligeable est attachée à la chape de la poulie supérieure fixe en $O$, descend sous la poulie mobile $P$, remonte sur la poulie fixe en $O$, puis redescend jusqu'à son extrémité $A$ qui est reliée au sol $B$ par un ressort vertical de raideur $k$ et longueur à vide $l_0$ (poulies de rayon, masse et inertie négligeables). On oriente l'axe $\hat{x}$ **vers le bas** depuis le plafond $O$ ($\vec{OP} = x\hat{x}$, $\vec{OB} = H\hat{x}$).
  1. Faire le bilan des forces sur la poulie mobile $P$ (masse $M$) et sur le nœud sans masse $A$ reliant la corde au ressort.
  2. Exprimer la contrainte géométrique de la corde reliant $x_A$ à $x$, puis établir l'équation différentielle du mouvement en $x(t)$.
  3. Déterminer la position d'équilibre $\bar{x}$ de la masse $M$ ainsi que l'allongement $\Delta l$ du ressort à l'équilibre. Quel est l'effet mécanique du palan ?
  4. À $t = 0$, on écarte la masse de $d$ à partir de $\bar{x}$ sans vitesse initiale. Exprimer $x(t)$ et calculer numériquement $x(1\text{ s})$.
  *Application numérique : $M = 2\text{ kg}$, $H = 3\text{ m}$, $L = 4\text{ m}$, $k = 100\text{ N/m}$, $l_0 = 0.7\text{ m}$, $d = 0.03\text{ m}$, $g = 10\text{ m/s}^2$.*

![[phys101_sc2_palan_enonce.png|230]]

> [!tip]- Indice
> La corde possède deux brins de longueur $x$ entre $O$ et $P$ et un brin de longueur $x_A$ entre $O$ et $A$, donc $2x + x_A = L$. Au nœud sans masse $A$, la résultante des forces est nulle ($\vec{T} + \vec{F}_r = \vec{0}$).

> [!success]- Correction détaillée — Exercice 3
> ![[phys101_sc2_palan_forces.png|420]]
>
> 1. **Bilans des forces** (axe $\hat{x}$ vers le bas, $\vec{g} = +g\hat{x}$) :
>    La corde étant sans masse et les poulies sans inertie, la norme $T$ de la tension est uniforme le long de la corde :
>    - Sur l'équipage mobile $P$ (masse $M$, soutenue par **2 brins** vers le haut) : $M\ddot{x}\hat{x} = Mg\hat{x} - 2T\hat{x}$.
>    - Sur le point d'attache sans masse $A$ (tiré vers le haut par 1 brin $-T\hat{x}$ et retenu vers le bas par le ressort $\vec{F}_r$) : $\vec{0} = -T\hat{x} + \vec{F}_r$.
>
> 2. **Contrainte de corde & EDM** :
>    - Inextensibilité : $\|\vec{OA}\| + 2\|\vec{OP}\| = L \implies x_A = L - 2x$ (avec $0 < x_A < H$).
>    - Le ressort s'étend entre $B$ ($x_B = H$) et $A$ ($x_A = L - 2x < H$), sa longueur vaut $H - x_A = H - L + 2x$. Il tire $A$ vers le bas avec la force :
>      $$\vec{F}_r = +k\big((H - L + 2x) - l_0\big)\hat{x} \implies T = k\big(2x + H - L - l_0\big)$$
>    - En injectant $T$ dans l'équation de $M$ :
>      $$M\ddot{x} = Mg - 2k\big(2x + H - L - l_0\big) \iff \mathbf{M\ddot{x} + 4kx = 2k(l_0 + L - H) + Mg}$$
>
> 3. **Équilibre $\bar{x}$ & allongement du ressort** :
>    - Pour $\ddot{x} = 0$ :
>      $$\bar{x} = \frac{1}{2}\left(\frac{Mg}{2k} + l_0 + L - H\right) = \frac{1}{2}\left(\frac{2 \times 10}{200} + 0.7 + 4 - 3\right) = \frac{1}{2}(0.1 + 1.7) = \mathbf{0.90\text{ m}}$$
>    - Position de $A$ : $\bar{x}_A = L - 2\bar{x} = 4 - 1.8 = 2.2\text{ m}$. La longueur du ressort vaut $H - \bar{x}_A = 3 - 2.2 = 0.8\text{ m}$, soit un allongement :
>      $$\Delta l = (H - \bar{x}_A) - l_0 = 0.8 - 0.7 = \mathbf{0.10\text{ m}}\; (10\text{ cm})$$
>      *(Effet du palan : sans palan, $\Delta l$ vaudrait $Mg/k = 20\text{ cm}$. Le palan divise l'effort sur le ressort par $2$, mais double le déplacement du brin pour un déplacement donné de $M$, ce qui **quadruple la raideur apparente** $k_{\text{eff}} = 4k$ !)*
>
> 4. **Oscillations suite à la perturbation ($x(0) = \bar{x} + d$, $\dot{x}(0) = 0$)** :
>    L'équation homogène $\ddot{x}_h + \dfrac{4k}{M}x_h = 0$ a pour pulsation $\omega = 2\sqrt{\dfrac{k}{M}} = 2\sqrt{\dfrac{100}{2}} = 10\sqrt{2} \approx 14.1421\text{ rad/s}$.
>    Avec les conditions initiales :
>    $$x(t) = \bar{x} + d\cos\!\left(2\sqrt{\frac{k}{M}}\,t\right)$$
>    À $t = 1\text{ s}$ *(attention : calculatrice en **radians**)* :
>    $$x(1) = 0.9 + 0.03\cos(10\sqrt{2}) \approx 0.9 + 0.03 \times (-0.0049) \approx \mathbf{0.89985\text{ m}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Cordes sans masse, Poulies idéales & Contraintes de Palan
> - **Tension uniforme dans un fil idéal & nœuds sans masse** :
>   Pour un élément de corde ou une poulie de **masse et d'inertie nulles** ($m_c = 0, I_p = 0$), la 2ᵉ loi de Newton $\sum\vec{F} = m_c\vec{a} = \vec{0}$ impose que la résultante des forces sur tout tronçon de corde (ou sur tout nœud d'attache sans masse $A$) soit **nulle à chaque instant** — même lorsque le système accélère !
>   - *Conséquence 1* : la norme $T = \|\vec{T}\|$ de la tension est constante tout le long d'une même corde passant sur des poulies sans inertie ni frottement.
>   - *Conséquence 2* : si une corde est reliée en un point sans masse $A$ à un ressort exerçant $F_r$, alors $T = F_r$ à tout instant.
>   - *Conséquence 3* : une poulie mobile soutenue par $n$ brins parallèles subit une force de traction totale $n T$.
> - **Contrainte géométrique d'une corde inextensible de longueur $L$** :
>   On exprime la somme des longueurs de tous les brins rectilignes en fonction des coordonnées de position (en négligeant ou en incluant dans $L$ les demi-circonférences constantes $\pi R$ d'enroulement) :
>   $$\sum_{\text{brins}} \ell_i(t) = L = \text{cste} \implies \text{par exemple } 2x_P(t) + x_A(t) = L \implies \dot{x}_A = -2\dot{x}_P, \quad \ddot{x}_A = -2\ddot{x}_P$$
> - **Raideur apparente d'un palan à facteur $n$** :
>   Si un déplacement $\Delta x$ de la masse entraîne un allongement $n\,\Delta x$ du ressort ($F_r = k(n\,\Delta x)$) et que $n$ brins tirent sur la masse ($F_{\text{tot}} = n F_r = n^2 k\,\Delta x$), la raideur effective vaut **$k_{\text{eff}} = n^2 k$** (ici $n = 2 \implies k_{\text{eff}} = 4k$ et $\omega = \sqrt{4k/M} = 2\sqrt{k/M}$).
> - **Résolution d'une EDO linéaire à coefficients constants $M\ddot{x} + k_{\text{eff}} x = F_{\text{cste}}$** :
>   $x(t) = x_p + x_h(t)$, où la solution particulière constante est l'équilibre $x_p = \bar{x} = \dfrac{F_{\text{cste}}}{k_{\text{eff}}}$ et la solution homogène est $x_h(t) = C_1\cos(\omega t) + C_2\sin(\omega t)$ avec $\omega = \sqrt{k_{\text{eff}}/M}$.

---

### Exercice 4 — Deux points matériels reliés par un ressort & rupture en vol `[Série 3 Ex 4]`
- [ ] Deux points matériels de masses $m_1 = 3\text{ kg}$ et $m_2 = 1\text{ kg}$ sont reliés par un ressort de raideur $k = 100\text{ N/m}$ et de longueur à vide $l_0 = 0.5\text{ m}$, dans le plan vertical $(O, \hat{x}, \hat{y})$ où agit la pesanteur $\vec{g} = -g\hat{y}$ (on prendra $g = 10\text{ m/s}^2$).
  a) Écrire les équations différentielles vectorielles et scalaires 2D du système. Expliquer pourquoi un mouvement absolu purement horizontal ($\dot{y}_1(t) = \dot{y}_2(t) = 0, \forall t$) est **impossible**, tandis qu'un mouvement purement vertical est possible sous des conditions initiales que l'on précisera.
  b) Établir l'équation du mouvement du **centre de masse** $G$ du système.
  c) Dans le cas d'un mouvement purement vertical ($x_1 = x_2 = 0$), montrer que la coordonnée relative $z(t) = y_1(t) - y_2(t)$ (en supposant $z(t) > 0$) obéit à un oscillateur harmonique de masse réduite $\mu = \frac{m_1 m_2}{m_1 + m_2}$, et calculer la fréquence d'oscillation $f$.
  d) À $t = 0$, on comprime complètement le ressort à l'origine ($y_1(0) = y_2(0) = 0$, avec $y_1$ tendant à partir au-dessus de $y_2$) et on lance l'ensemble verticalement vers le haut à la vitesse initiale commune $\dot{y}_1(0) = \dot{y}_2(0) = v_0 = 3\text{ m/s}$. À l'instant $\bar{t}$ où le ressort atteint son **extension maximale**, il se rompt net. Déterminer $\bar{t}$ ainsi que les positions $y_1(20\text{ s})$ et $y_2(20\text{ s})$.

> [!tip]- Indice
> Découple totalement le problème en $\{y_G(t),\; z(t) = y_1(t) - y_2(t)\}$ : les forces internes du ressort s'annulent par action-réaction dans $\ddot{\vec{OG}} = \vec{g}$, tandis que la gravité disparaît de l'équation relative en $\ddot{z}$ !

> [!success]- Correction détaillée — Exercice 4
> a) **Équations 2D & compatibilité avec les contraintes de direction** :
>    Avec $\vec{P_1 P_2} = (x_2 - x_1, y_2 - y_1)^T$ de norme $r = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$, la loi de Hooke vectorielle donne $\vec{F}_{1\to 2} = -k\left(1 - \dfrac{l_0}{r}\right)\vec{P_1 P_2} = -\vec{F}_{2\to 1}$, d'où :
>    $$\begin{cases} m_1\ddot{\vec{r}}_1 = m_1\vec{g} + \vec{F}_{2\to 1} \\ m_2\ddot{\vec{r}}_2 = m_2\vec{g} + \vec{F}_{1\to 2} \end{cases}$$
>    - *Mouvement purement horizontal impossible* : même si $y_1(0) = y_2(0) = 0$ et $\dot{y}_1(0) = \dot{y}_2(0) = 0$, on a $\ddot{y}_1(0) = \ddot{y}_2(0) = -g \neq 0$, donc les deux masses tombent immédiatement sous l'effet de la gravité.
>    - *Mouvement purement vertical possible* : si **$x_1(0) = x_2(0)$ et $\dot{x}_1(0) = \dot{x}_2(0) = 0$**, alors la composante horizontale de la force du ressort est nulle, d'où $\ddot{x}_1 = \ddot{x}_2 = 0$ et $x_1(t) = x_2(t) = x_1(0)$ à tout instant $t \ge 0$.
>    - *Mouvement **relatif** horizontal possible* : si **$y_1(0) = y_2(0)$ et $\dot{y}_1(0) = \dot{y}_2(0)$**, les deux masses tombent ensemble ($y_1(t) = y_2(t)$), le ressort reste horizontal et $z = x_1 - x_2$ vérifie $\mu\ddot{z} = -k\big(z - l_0\operatorname{sgn}(z)\big)$ : même pulsation $\sqrt{k/\mu}$ qu'en vertical.
>
> b) **Mouvement du centre de masse $G$** :
>    En sommant les deux équations de Newton ($\vec{F}_{1\to 2} + \vec{F}_{2\to 1} = \vec{0}$) avec $\vec{OG} = \dfrac{m_1\vec{OP}_1 + m_2\vec{OP}_2}{m_1 + m_2}$ :
>    $$(m_1 + m_2)\ddot{\vec{OG}} = (m_1 + m_2)\vec{g} \implies \mathbf{\ddot{\vec{OG}} = \vec{g}} \quad \left(\text{chute libre : } y_G(t) = -\frac{1}{2}gt^2 + \dot{y}_G(0)t + y_G(0)\right)$$
>
> c) **Équation relative verticale & fréquence** :
>    En vertical, $\ddot{y}_1 = -\frac{k}{m_1}(y_1 - y_2 - l_0\operatorname{sgn}(y_1 - y_2)) - g$ et $\ddot{y}_2 = -\frac{k}{m_2}(y_2 - y_1 - l_0\operatorname{sgn}(y_2 - y_1)) - g$. En soustrayant la 2ᵉ de la 1ʳᵉ, **$g$ s'élimine** ! Avec $z = y_1 - y_2$ et la masse réduite $\mu = \dfrac{m_1 m_2}{m_1 + m_2} = \dfrac{3 \times 1}{4} = 0.75\text{ kg}$ :
>    $$\mu\ddot{z} = -k\big(z - l_0\operatorname{sgn}(z)\big) \implies \omega = \sqrt{\frac{k}{\mu}} = \sqrt{\frac{100}{0.75}} = \frac{20}{\sqrt{3}} \approx 11.547\text{ rad/s}$$
>    $$f = \frac{\omega}{2\pi} = \frac{1}{2\pi}\sqrt{k\frac{m_1 + m_2}{m_1 m_2}} \approx \mathbf{1.84\text{ Hz}}$$
>    Pour $z \ge 0$, la solution générale est $z(t) = l_0 + (z(0) - l_0)\cos(\omega t) + \dfrac{\dot{z}(0)}{\omega}\sin(\omega t)$.
>
> d) **Rupture à l'extension maximale & positions à $t = 20\text{ s}$** :
>    - Avec $z(0) = 0^+$ et $\dot{z}(0) = 3 - 3 = 0$, on a $z(t) = l_0\big(1 - \cos(\omega t)\big)$.
>    - L'extension maximale $z(\bar{t}) = 2l_0 = 1.0\text{ m}$ (où la vitesse relative s'annule : $\dot{z}(\bar{t}) = 0$) est atteinte à la demi-période :
>      $$\bar{t} = \frac{\pi}{\omega} = \pi\sqrt{\frac{\mu}{k}} = \pi\sqrt{\frac{3}{400}} \approx \mathbf{0.272\text{ s}}$$
>    - À $t = \bar{t}$, le centre de masse (parti de $y_G(0) = 0$ avec $\dot{y}_G(0) = 3\text{ m/s}$) est en :
>      $$y_G(\bar{t}) = -5\bar{t}^2 + 3\bar{t} \approx 0.446\text{ m}, \qquad \dot{y}_G(\bar{t}) = -10\bar{t} + 3 \approx 0.28\text{ m/s}$$
>    - Comme $\dot{z}(\bar{t}) = 0$, les deux masses ont **exactement la même vitesse** $\dot{y}_1(\bar{t}) = \dot{y}_2(\bar{t}) = \dot{y}_G(\bar{t})$ au moment où le ressort casse ! Après rupture ($t \ge \bar{t}$), elles tombent en chute libre à la même vitesse, donc leur écart reste figé à $y_1(t) - y_2(t) = 2l_0 = 1.0\text{ m}$ pour tout $t \ge \bar{t}$, tandis que $y_G(t) = -5t^2 + 3t$ poursuit sa parabole !
>    - À $t = 20\text{ s}$, $y_G(20) = -5(20)^2 + 3(20) = -1940.0\text{ m}$. Avec $\frac{3y_1 + y_2}{4} = y_G$ et $y_1 - y_2 = 1\text{ m}$ ($y_1 = y_G + \frac{m_2}{m_1+m_2}\cdot 1 = y_G + 0.25$ et $y_2 = y_G - 0.75$) :
>      $$y_1(20\text{ s}) = \mathbf{-1939.75\text{ m}}, \qquad y_2(20\text{ s}) = \mathbf{-1940.75\text{ m}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Problème à Deux Corps, Centre de Masse & Masse Réduite
> Soient deux points matériels $P_1(m_1)$ et $P_2(m_2)$ en interaction mutuelle ($\vec{F}_{1\to 2} = -\vec{F}_{2\to 1}$, 3ᵉ loi de Newton) et soumis à des forces extérieures $\vec{F}_{\text{ext},1}$ et $\vec{F}_{\text{ext},2}$ :
> $$\begin{cases} m_1\ddot{\vec{r}}_1 = \vec{F}_{\text{ext},1} + \vec{F}_{2\to 1} \\ m_2\ddot{\vec{r}}_2 = \vec{F}_{\text{ext},2} + \vec{F}_{1\to 2} \end{cases}$$
> - **1. Coordonnée du Centre de Masse $G$ & Théorème du Centre de Masse** :
>   En posant $M = m_1 + m_2$ et $\vec{r}_G = \vec{OG} = \dfrac{m_1\vec{r}_1 + m_2\vec{r}_2}{m_1 + m_2}$, la somme des deux équations élimine toutes les forces internes :
>   $$M\ddot{\vec{r}}_G = \vec{F}_{\text{ext},1} + \vec{F}_{\text{ext},2} \quad \left(\text{sous pesanteur seule } \vec{F}_{\text{ext},i} = m_i\vec{g} \implies \ddot{\vec{r}}_G = \vec{g}\text{, chute libre parabolique !}\right)$$
> - **2. Coordonnée relative $\vec{r} = \vec{r}_1 - \vec{r}_2$ & Masse Réduite $\mu$** :
>   En divisant chaque équation par sa masse respective puis en les soustrayant, on introduit la **masse réduite** :
>   $$\mu = \frac{m_1 m_2}{m_1 + m_2} \iff \frac{1}{\mu} = \frac{1}{m_1} + \frac{1}{m_2} \quad (\text{toujours } \mu < \min(m_1, m_2))$$
>   $$\mu\ddot{\vec{r}} = \vec{F}_{2\to 1} + \mu\left(\frac{\vec{F}_{\text{ext},1}}{m_1} - \frac{\vec{F}_{\text{ext},2}}{m_2}\right)$$
>   Dans un champ de gravité uniforme ($\vec{F}_{\text{ext},i}/m_i = \vec{g}$), **la gravité disparaît exactement de l'équation relative** : $\mu\ddot{\vec{r}} = \vec{F}_{2\to 1}$ ! Pour un ressort de raideur $k$ et longueur à vide $l_0$, la distance relative oscille donc comme une masse unique $\mu$ attachée à un ressort $k$, de pulsation $\omega = \sqrt{k/\mu}$.
> - **3. Reconstruction des positions individuelles $(\vec{r}_1, \vec{r}_2)$ à partir de $(\vec{r}_G, \vec{r} = \vec{r}_1 - \vec{r}_2)$** :
>   $$\vec{r}_1 = \vec{r}_G + \frac{m_2}{m_1 + m_2}\vec{r}, \qquad \vec{r}_2 = \vec{r}_G - \frac{m_1}{m_1 + m_2}\vec{r}$$
