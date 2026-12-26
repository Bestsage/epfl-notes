---
title: "Module 2 — Oscillateurs : libre, couplé, forcé, amorti"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "3-5"
planning: "2026-12-26"
type: "exercices"
status: "en-cours"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_1_Cinematique_Balistique|← Module 1]] · [[Serie_Phys_3_Energie_Stabilite|Module 3 →]]

# Module 2 — Oscillateurs : libre, couplé, forcé, amorti

**Au planning :** Ex 1 à 5 faits, Ex 6 sam. 26 déc. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** le module 1 (repère, forces, projection).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Oscillateur harmonique sur plan incliné & changement de variable | Rapide |
| 2 | Accéléromètre à deux ressorts dans un sous-marin | Rapide |
| 3 | Palan à deux poulies couplé à un ressort | À fond |
| 4 | Deux points matériels reliés par un ressort & rupture en vol | À fond |
| 5 | Champ de bosses (« Le salaire de la peur ») : excitation cinématique | Rapide |
| 6 | Piston dans un bain d'huile couplé à une bielle : Résonance amortie & Système $2 \times 2$ | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Oscillateur harmonique sur plan incliné & changement de variable `[Série 3 Ex 1]`
- [x] Un point matériel de masse $m$ glisse sans frottement le long d'une droite inclinée d'un angle $\alpha$ par rapport à l'horizontale. Il est retenu par un ressort de raideur $k$ et de longueur à vide $L$, fixé en haut de la pente au point $O$.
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
- [x] Un accéléromètre embarqué dans un sous-marin est formé d'une masselotte $m$ guidée sans frottement le long d'une tige rectiligne $QR$ solidaire de la coque, maintenue entre deux ressorts identiques (raideur $k$, longueur à vide $l_0$) fixés en $Q$ et $R$. On note $\delta$ le déplacement algébrique de la masselotte le long de l'axe unitaire $\widehat{QR} = (\cos\theta, \sin\theta)^T$ du boîtier par rapport à sa position centrale $P_0$, où $\theta$ est l'angle d'assiette entre l'horizontale et $\widehat{QR}$ ($\theta > 0$ lorsque la proue à gauche pique vers le bas, $\widehat{QR}$ pointant vers la poupe en haut à droite).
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
- [x] Un palan vertical est fixé au plafond $O$ (situé à une hauteur $H$ au-dessus du sol $B$). Une masse $M$ est accrochée à la chape de la poulie mobile inférieure $P$. Une corde inextensible de longueur totale $L$ et de masse négligeable est attachée à la chape de la poulie supérieure fixe en $O$, descend sous la poulie mobile $P$, remonte sur la poulie fixe en $O$, puis redescend jusqu'à son extrémité $A$ qui est reliée au sol $B$ par un ressort vertical de raideur $k$ et longueur à vide $l_0$ (poulies de rayon, masse et inertie négligeables). On oriente l'axe $\hat{x}$ **vers le bas** depuis le plafond $O$ ($\vec{OP} = x\hat{x}$, $\vec{OB} = H\hat{x}$).
  1. Faire le bilan des for**42.50**ces sur la poulie mobile $P$ (masse $M$) et sur le nœud sans masse $A$ reliant la corde au ressort.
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
- [x] Deux points matériels de masses $m_1 = 3\text{ kg}$ et $m_2 = 1\text{ kg}$ sont reliés par un ressort de raideur $k = 100\text{ N/m}$ et de longueur à vide $l_0 = 0.5\text{ m}$, dans le plan vertical $(O, \hat{x}, \hat{y})$ où agit la pesanteur $\vec{g} = -g\hat{y}$ (on prendra $g = 10\text{ m/s}^2$).
  a) Écrire les équations différentielles vectorielles et scalaires 2D du système. Expliquer pourquoi un mouvement absolu purement horizontal ($\dot{y}_1(t) = \dot{y}_2(t) = 0, \forall t$) est **impossible**, tandis qu'un mouvement purement vertical est possible sous des conditions initiales que l'on précisera.
  b) Établir l'équation du mouvement du **centre de masse** $G$ du système.
  c) Dans le cas d'un mouvement purement vertical ($x_1 = x_2 = 0$), montrer que la coordonnée relative $z(t) = y_1(t) - y_2(t)$ (en supposant $z(t) > 0$) obéit à un oscillateur harmonique de masse réduite $\mu = \frac{m_1 m_2}{m_1 + m_2}$, et calculer la fréquence d'oscillation $f$.
  d) À $t = 0$, on comprime complètement le ressort à l'origine ($y_1(0) = y_2(0) = 0$, avec $y_1$ tendant à partir au-dessus de $y_2$) et on lance l'ensemble verticalement vers le haut à la vitesse initiale commune $\dot{y}_1(0) = \dot{y}_2(0) = v_0 = 3\text{ m/s}$. À l'instant $\bar{t}$ où le ressort atteint son **extension maximale**, il se rompt net. Déterminer $\bar{t}$ ainsi que les positions $y_1(20\text{ s})$ et $y_2(20\text{ s})$.

![[phys101_sc2_ex4_enonce.png|700]]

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
>
> ![[phys101_sc2_ex4_trajectoires.png|600]]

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

---

### Exercice 5 — Champ de bosses (« Le salaire de la peur ») : excitation cinématique `[Série 5 Ex 1]`
- [x] On modélise un camion chargé de nitroglycérine roulant à vitesse horizontale constante $v$ sur une piste ondulée (« tôle ondulée »). La caisse supérieure (point matériel de masse $M$) est suspendue verticalement par un ressort de raideur $k$ (masse négligeable, longueur à vide prise nulle pour simplifier) à une roue sans masse qui épouse parfaitement le profil sinusoïdal de la route, de longueur d'onde spatiale $L$ et de hauteur crête-à-creux $H$.

![[phys101_sc3_champ_bosses.png|440]]

  a) En choisissant $t = 0$ lorsque la roue passe à mi-hauteur en montant entre un creux et une bosse, écrire l'équation horaire $h(t)$ de l'altitude du point de contact roue–route.
  b) Établir l'équation du mouvement vertical $z(t)$ de la masse $M$, puis la ramener à la forme canonique $M\ddot{u} + ku = F_0\sin(\omega t)$ par un changement de variable $u(t)$ que l'on précisera.
  c) Préciser quelles conditions initiales $(u(0), \dot{u}(0))$ permettent d'observer uniquement le régime forcé $u(t) = u_0\sin(\omega t)$ sans terme homogène. Calculer alors $u_0(v)$, la vitesse critique de résonance $v_r$, et discuter les trois régimes limites ($v \to 0$, $v \to v_r$, $v \to \infty$) pour le confort et la sécurité du camion.

> [!tip]- Indice
> Une hauteur crête-à-creux $H$ correspond à une **demi-amplitude** $H/2$ autour du niveau moyen : $h(x) = \frac{H}{2}\sin\!\left(\frac{2\pi x}{L}\right)$, avec $x = vt$.

> [!success]- Correction détaillée — Exercice 5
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

### Exercice 6 — Piston dans un bain d'huile couplé à une bielle : Résonance amortie & Système $2 \times 2$ `[Série 5 Ex 3]`
![[phys101_sc3_piston_bielle.png|580]]

- [ ] Un piston assimilé à un point matériel $P$ de masse $m$, coulissant horizontalement dans un bain d'huile exerçant un frottement visqueux $\vec{F}_f = -b\vec{v}$, est relié par un ressort (raideur $k$, longueur à vide $l_0$) à l'extrémité $Q$ d'une bielle de longueur $l$, elle-même entraînée par une roue motorisée de rayon $r$ et de centre $R$ ($\theta(t) = \omega t + \theta_0$).
  *Application numérique : $r = 0.1\text{ m}$, $l = 1\text{ m}$, $m = 1\text{ kg}$, $k = 0.3\text{ N/m}$, $b = 0.1\text{ N}\cdot\text{s/m}$, $l_0 = 0.6\text{ m}$.*
  1. **Validité de l'excitation harmonique** : exprimer exactement la distance $RQ(\theta)$, et déterminer à partir de quel rapport minimal $l/r$ l'approximation harmonique $RQ(\theta) \approx l + r\cos\theta$ est garantie avec une erreur relative inférieure à $10\%$ sur le terme sous la racine pour tout $\theta$.
  2. **Mise en équation & résolution matricielle $2 \times 2$** : en plaçant l'origine $O$ de l'abscisse $x$ du piston à sa position de repos lorsque $\theta = \pi/2$, établir l'EDO vérifiée par $x(t)$, donner la forme de la solution homogène $x_h(t)$, et déterminer la solution particulière stationnaire $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$ sous forme matricielle $2 \times 2$.
  3. **Optimisation à la résonance** : quelle vitesse angulaire $\omega_r$ faut-il choisir pour que le piston aille le plus loin possible en régime établi, et quelle est alors son excursion maximale $\hat{\alpha}_{\max}$ ?
  4. **Temps d'établissement du régime** : combien de temps faut-il attendre après l'enclenchement du moteur pour que le piston atteigne au moins $90\%$ de son excursion maximale ?

> [!tip]- Indice
> Pour la question 2, pose $x_p(t) = \alpha\sin(\omega t) + \beta\cos(\omega t)$, regroupe séparément les facteurs devant $\sin(\omega t)$ et $\cos(\omega t)$, puis inverse la matrice $2 \times 2$ obtenue. Pour la question 3, minimise le carré du dénominateur par rapport à $\nu = \omega^2$ !

> [!success]- Correction détaillée — Exercice 6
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
