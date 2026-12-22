---
title: "Ch. XII — Kepler : Forces Centrales et Dynamique Terrestre"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "12"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/cours
  - theme/kepler
  - theme/force-centrale
  - theme/coriolis
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch11_Lagrange_II|Précédent : Ch. XI Lagrange II]] · [[Resume_Ch12_Kepler|Version résumée]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]]

# XII. Kepler

> [!abstract] Vue d'ensemble du chapitre
> Ce chapitre étudie la dynamique des corps soumis à une **force centrale**, avec un accent particulier sur la gravitation et les **lois de Kepler**. Nous commencerons par les outils géométriques indispensables (les **coniques**), puis nous analyserons les propriétés générales d'un **mouvement central** (conservation du moment cinétique, loi des aires, formule de Binet). Nous appliquerons ensuite ces résultats aux forces en $\rho^{-2}$, généraliserons au **problème à deux corps**, et terminerons par la **dynamique terrestre** (force de Coriolis et pendule de Foucault).

## Programme du chapitre
1. [[#1. Les Coniques]]
2. [[#2. Le Mouvement Central]]
3. [[#3. Le Mouvement Central en 1/ρ²]]
4. [[#4. Le Problème à Deux Corps]]
5. [[#5. Dynamique Terrestre]]

---

## 1. Les Coniques

### Définition géométrique et excentricité

Pour décrire mathématiquement les trajectoires des planètes, des comètes ou des sondes spatiales, nous avons besoin d'une famille de courbes appelées **coniques**. Géométriquement, ces courbes correspondent à **l'intersection d'un cône de révolution avec un plan** (selon l'inclinaison du plan par rapport à l'axe du cône, on obtient un cercle, une ellipse, une parabole ou une hyperbole).

> [!info] Définition : Conique et excentricité
> Une conique est le lieu géométrique des points $P$ du plan tels que le rapport de leur distance à un point fixe $O$ (appelé le **foyer**) et de leur distance à une droite fixe $\Delta$ (appelée la **directrice**) reste constant.
>
> La valeur de ce rapport constant est appelée l'**excentricité**, notée $e$ :
> $$e := \frac{\|\vec{PO}\|}{\|\vec{PQ}\|} = \frac{\rho}{d - \rho \cos \phi}$$
> où :
> - $Q$ est le projeté orthogonal de $P$ sur la directrice $\Delta$,
> - $\rho = \|\vec{PO}\|$ est la distance radiale entre le foyer $O$ et le point $P$,
> - $d$ est la distance fixe entre la droite directrice $\Delta$ et le foyer $O$,
> - $\phi$ est l'angle polaire du point $P$ (mesuré par rapport à l'axe perpendiculaire à $\Delta$ passant par $O$).

#### Classification des types de coniques
La valeur de l'excentricité $e$ détermine entièrement la forme géométrique de la trajectoire :
- **$e = 0$ : Cercle** (la directrice est rejetée à l'infini, la distance au foyer est constante).
- **$0 < e < 1$ : Ellipse** (courbe fermée et bornée, typique des orbites planétaires).
- **$e = 1$ : Parabole** (courbe ouverte, cas limite entre une trajectoire liée et une trajectoire libre).
- **$1 < e < \infty$ : Hyperbole** (courbe ouverte composée de deux branches, typique des trajectoires de survol ou de diffusion).
- **$e = \infty$ : Droite** (cas dégénéré).

---

### Relations algébriques en coordonnées polaires $(\rho, \phi)$

En mécanique céleste, il est beaucoup plus naturel de placer l'origine du repère au foyer $O$ (là où se trouve l'astre attracteur, comme le Soleil) et d'utiliser les coordonnées polaires $(\rho, \phi)$.

En isolant $\rho$ dans la définition de l'excentricité et en introduisant le **paramètre de la conique** défini par :
$$p = ed$$
(où $d$ est la distance entre le foyer et la directrice), on obtient l'équation polaire fondamentale des coniques :

> [!important] Équations polaires des coniques
> - **Branche entourant le foyer** (valable pour le cercle, l'ellipse, la parabole et la branche attractive de l'hyperbole) :
> $$\frac{p}{\rho} = 1 + e \cos \phi$$
> - **Branche d'hyperbole qui n'entoure pas le foyer** (cas d'une force répulsive) :
> $$\frac{p}{\rho} = -1 + e \cos \phi$$

---

### Demi-grand axe $a$ et demi-petit axe $b$

Pour les coniques à centre (l'ellipse et l'hyperbole, c'est-à-dire $e \neq 1$), on caractérise souvent la géométrie par le **demi-grand axe $a$** et le **demi-petit axe $b$** :

$$a = \frac{p}{|1 - e^2|} \qquad ; \qquad b = \frac{p}{\sqrt{|1 - e^2|}}$$

De ces deux relations, on déduit deux formules extrêmement utiles pour passer des paramètres polaires $(p, e)$ aux paramètres géométriques $(a, b)$ :
$$p = \frac{b^2}{a} \qquad ; \qquad e^2 = 1 \pm \frac{b^2}{a^2}$$
*(Remarque : le signe $-$ correspond à l'ellipse où $e < 1$, et le signe $+$ correspond à l'hyperbole où $e > 1$.)*

#### Description géométrique des trois grands cas
1. **L'ellipse ($0 < e < 1$)** : C'est une courbe fermée de longueur totale $2a$ selon l'axe horizontal (grand axe) et de hauteur totale $2b$ selon l'axe vertical (petit axe). Elle possède deux foyers $O$ et $O'$ symétriques par rapport à son centre. Le point $P(\rho, \phi)$ est repéré depuis l'un des foyers.
2. **La parabole ($e = 1$)** : C'est une courbe ouverte qui s'étend à l'infini. Le foyer $O$ se situe à l'intérieur de la concavité de la courbe. Lorsque $\phi \to \pm \pi$, le dénominateur $1 + \cos\phi \to 0$, donc $\rho \to \infty$.
3. **L'hyperbole ($1 < e < +\infty$)** : Elle possède deux branches symétriques qui s'appuient sur deux droites asymptotes se croisant au centre du rectangle de côtés $2a$ et $2b$. Pour un même angle $\phi$ mesuré depuis le foyer $O$, on distingue le point $P(\rho_+, \phi)$ sur la branche entourant le foyer $O$ et le point $P(\rho_-, \phi)$ sur la branche opposée qui n'entoure pas le foyer.

![[phys101_kepler_coniques_coriolis.png]]

---

## 2. Le Mouvement Central

### Définition

> [!info] Définition : Mouvement central
> Le mouvement d'un point matériel $P$ est dit **central de centre $O$** si le support (la droite d'action) de son vecteur accélération $\vec{a}$ passe constamment par le point fixe $O$.

Autrement dit, à tout instant $t$, le vecteur accélération $\vec{a}$ est colinéaire au rayon vecteur $\vec{r} = \vec{OP}$. D'après la deuxième loi de Newton ($\vec{F} = m\vec{a}$), cela équivaut à dire que le point est soumis à une **force centrale** dirigée constamment vers (ou à l'opposé de) $O$.

---

### Constante du mouvement : le moment cinétique

La propriété la plus remarquable d'un mouvement central est qu'il possède immédiatement une grandeur vectorielle conservée.

> [!important] Conservation du moment cinétique
> Pour tout mouvement central de centre $O$, le produit vectoriel de la position par la vitesse est constant au cours du temps :
> $$\vec{r} \wedge \vec{v} = \vec{r}_0 \wedge \vec{v}_0 \quad \forall t$$
> Par conséquent, le **moment cinétique** par rapport au point $O$ est une constante du mouvement :
> $$\vec{L}_O = \vec{r} \wedge m\vec{v} = m(\vec{r} \wedge \vec{v}) = \text{constante}$$

> [!note]- Démonstration
> Dérivons la quantité $\vec{r} \wedge \vec{v}$ par rapport au temps $t$ en utilisant la règle de dérivation d'un produit vectoriel :
> $$\frac{d}{dt}(\vec{r} \wedge \vec{v}) = \underbrace{\vec{v} \wedge \vec{v}}_{=\,\vec{0}} + \vec{r} \wedge \vec{a} = \vec{r} \wedge \vec{a}$$
> Or, le produit vectoriel de deux vecteurs est nul si et seulement si ces deux vecteurs sont colinéaires :
> $$\frac{d}{dt}(\vec{r} \wedge \vec{v}) = \vec{0} \iff \vec{r} \text{ est colinéaire à } \vec{a} \iff \text{Force centrale}$$
> Ainsi, $\vec{r} \wedge \vec{v}$ est un vecteur constant.

**Conséquence géométrique majeure :** Puisque $\vec{r}$ est constamment perpendiculaire au vecteur constant $\vec{L}_O$, **tout mouvement central est nécessairement un mouvement plan** (il se déroule dans le plan passant par $O$ et normal à $\vec{L}_O$). On peut donc toujours l'étudier en coordonnées polaires $(\rho, \phi)$ dans ce plan.

---

### Vitesse aréolaire et constante des aires

> [!info] Définition : Vitesse aréolaire
> Soit $\Delta A_O$ l'aire de la surface balayée par le rayon vecteur $\vec{r} = \vec{OP}$ pendant un intervalle de temps $\Delta t$. La **vitesse aréolaire** $\dot{A}_O$ est définie comme le taux de balayage de cette aire :
> $$\dot{A}_O = \lim_{\Delta t \to 0} \frac{\Delta A_O}{|\Delta t|}$$

Lors d'un déplacement infinitésimal $\Delta \vec{x}$ pendant $\Delta t$, la surface balayée par le rayon vecteur est assimilable à un triangle infinitésimal de côtés $\vec{r}$ et $\Delta \vec{x}$. L'aire de ce triangle vaut $\frac{1}{2} \|\vec{r} \wedge \Delta \vec{x}\|$. Au passage à la limite :
$$\dot{A}_O = \lim_{\Delta t \to 0} \frac{1}{|\Delta t|} \frac{1}{2} \|\vec{r} \wedge \Delta \vec{x}\| = \frac{1}{2} \|\vec{r} \wedge \vec{v}\|$$

> [!important] Théorème : Constante des aires
> Pour un mouvement plan central, la quantité suivante est constante :
> $$\rho^2 \dot{\phi} = C$$
> où $C$ est appelée la **constante des aires**.

> [!note]- Démonstration
> En coordonnées polaires $(\rho, \phi)$ dans le plan du mouvement, la position s'écrit $\vec{r} = \rho \vec{e}_\rho$ et la vitesse s'écrit $\vec{v} = \dot{\rho}\vec{e}_\rho + \rho\dot{\phi}\vec{e}_\phi$. Calculons le produit vectoriel $\vec{r} \wedge \vec{v}$ :
> $$\vec{r} \wedge \vec{v} = \rho \vec{e}_\rho \wedge (\dot{\rho}\vec{e}_\rho + \rho\dot{\phi}\vec{e}_\phi) = \rho^2 \dot{\phi} (\vec{e}_\rho \wedge \vec{e}_\phi)$$
> Comme $\vec{e}_\rho \wedge \vec{e}_\phi = \vec{e}_z$ est un vecteur unitaire fixe orthogonal au plan du mouvement, le fait que $\vec{r} \wedge \vec{v}$ soit constant implique directement que le scalaire $\rho^2 \dot{\phi}$ est une constante $C$.

---

### Loi des aires (Deuxième loi de Kepler)

> [!important] Théorème : Loi des aires
> Un mouvement plan est central de centre $O$ **si et seulement si** le rayon vecteur balaye des aires égales pendant des intervalles de temps égaux et que le signe de $\dot{\phi}$ est constant (le mobile ne change pas de sens de rotation).
>
> De plus, si le mouvement est périodique de période $T$, la constante des aires est reliée à la surface totale $S$ enfermée par la trajectoire par :
> $$|C| = 2\dot{A}_O = \frac{2S}{T}$$

> [!note]- Démonstration
> Puisque $\dot{A}_O = \frac{1}{2} \|\vec{r} \wedge \vec{v}\| = \frac{1}{2}|C|$ est constante, l'aire balayée entre un instant $t$ et un instant $t + \Delta t$ vaut :
> $$\Delta A_O = \int_t^{t+\Delta t} \dot{A}_O \, dt = \frac{1}{2} |C| \Delta t$$
> Elle ne dépend donc que de la durée $\Delta t$, et non de la position sur l'orbite. Sur une période complète $\Delta t = T$, l'aire balayée est l'aire totale $S$ de la courbe fermée, d'où $S = \frac{1}{2}|C|T$, soit $|C| = \frac{2S}{T}$.

---

### La Formule de Binet

Dans l'étude des trajectoires, le temps $t$ est souvent une variable intermédiaire encombrante : on cherche plutôt l'équation géométrique de la trajectoire $\rho(\phi)$. La **formule de Binet** permet d'exprimer l'accélération radiale uniquement en fonction de $\rho$ et de ses dérivées par rapport à l'angle $\phi$, en éliminant totalement le temps grâce à la constante des aires.

> [!important] Formule de Binet
> Pour tout mouvement central de constante des aires $C$, la composante radiale de l'accélération s'écrit :
> $$a_\rho = -\frac{C^2}{\rho^2} \left[ \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho} \right]$$

> [!note]- Démonstration
> Partons de l'expression de l'accélération radiale en coordonnées polaires :
> $$a_\rho = \ddot{\rho} - \rho \dot{\phi}^2$$
> En utilisant la loi des aires $\dot{\phi} = \frac{C}{\rho^2}$, le deuxième terme devient immédiatement :
> $$\rho \dot{\phi}^2 = \rho \left(\frac{C}{\rho^2}\right)^2 = \frac{C^2}{\rho^3} \implies a_\rho = \ddot{\rho} - \frac{C^2}{\rho^3}$$
> Exprimons maintenant $\dot{\rho}$ et $\ddot{\rho}$ à l'aide de la règle de dérivation en chaîne :
> $$\dot{\rho} = \frac{d\rho}{dt} = \frac{d\rho}{d\phi}\frac{d\phi}{dt} = \dot{\phi}\frac{d\rho}{d\phi} = \frac{C}{\rho^2}\frac{d\rho}{d\phi} = -C \frac{d}{d\phi}\left(\frac{1}{\rho}\right)$$
> *(en effet, $\frac{d}{d\phi}\left(\frac{1}{\rho}\right) = -\frac{1}{\rho^2}\frac{d\rho}{d\phi}$).*
>
> Dérivons une seconde fois par rapport au temps :
> $$\ddot{\rho} = \frac{d\dot{\rho}}{dt} = \frac{d\dot{\rho}}{d\phi}\frac{d\phi}{dt} = \frac{d\dot{\rho}}{d\phi}\frac{C}{\rho^2} = -\frac{C^2}{\rho^2}\frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right)$$
> En injectant cette expression de $\ddot{\rho}$ dans $a_\rho = \ddot{\rho} - \frac{C^2}{\rho^3}$, on obtient bien la formule de Binet :
> $$a_\rho = -\frac{C^2}{\rho^2}\frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) - \frac{C^2}{\rho^3} = -\frac{C^2}{\rho^2} \left[ \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho} \right]$$

---

## 3. Le Mouvement Central en 1/ρ²

Nous nous intéressons désormais au cas fondamental en physique où l'accélération centrale décroît comme l'inverse du carré de la distance :
$$\vec{a} = -\chi \frac{\vec{r}}{\|\vec{r}\|^3} = -\frac{\chi}{\rho^2}\vec{e}_\rho$$
où $\chi$ est une constante caractérisant l'intensité de l'interaction :
- **Force de gravité** (toujours attractive, $\chi > 0$) : $\chi = GM$
- **Force électrostatique** (attractive si $qQ < 0$, répulsive si $qQ > 0$) : $\chi = -\frac{1}{m}\frac{1}{4\pi\epsilon_0} qQ$

---

### De la trajectoire conique à l'accélération en $\rho^{-2}$

Historiquement, Kepler a d'abord observé que les planètes décrivaient des ellipses, et Newton en a déduit la loi de gravitation en $\rho^{-2}$. C'est l'objet du théorème suivant.

> [!important] Théorème : Trajectoire conique $\implies$ accélération en $\rho^{-2}$
> Si la trajectoire d'un mouvement central de centre $O$ est une conique dont $O$ est le foyer, alors l'accélération est nécessairement en $\rho^{-2}$ :
> $$\vec{a} = -\chi \frac{\vec{r}}{\|\vec{r}\|^3}$$
> avec $\chi$ entièrement déterminé par la constante des aires $C$ et les paramètres géométriques $a$ et $b$ de la conique :
> $$|\chi| = C^2 \frac{a}{b^2}$$

> [!note]- Démonstration
> Partons de l'équation polaire de l'ellipse (branche entourant le foyer) :
> $$\frac{p}{\rho} = 1 + e\cos\phi \iff \frac{1}{\rho} = \frac{1 + e\cos\phi}{p}$$
> Calculons la dérivée seconde par rapport à $\phi$ :
> $$\frac{d}{d\phi}\left(\frac{1}{\rho}\right) = -\frac{e}{p}\sin\phi \implies \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) = -\frac{e}{p}\cos\phi$$
> Injectons ces expressions dans la formule de Binet :
> $$a_\rho = -\frac{C^2}{\rho^2}\left[ \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho} \right] = -\frac{C^2}{\rho^2}\left( -\frac{e}{p}\cos\phi + \frac{1 + e\cos\phi}{p} \right) = -\frac{C^2}{p}\frac{1}{\rho^2}$$
> On constate bien dans le cas de l'ellipse que l'accélération est en $\rho^{-2}$ :
> $$a_\rho = -\frac{\chi}{\rho^2} \quad \text{avec} \quad \chi = \frac{C^2}{p} = \frac{C^2 a}{b^2} > 0$$
> Dans le cas de la branche d'hyperbole qui n'entoure pas le foyer ($\frac{p}{\rho} = -1 + e\cos\phi$), le terme constant est $-1/p$ au lieu de $+1/p$, ce qui fait simplement **changer le signe de $\chi$** (la force est alors répulsive, $\chi < 0$).

---

### Lemme fondamental et conservation de l'énergie

Pour établir la conservation de l'énergie mécanique dans un mouvement central en $\rho^{-2}$, nous utilisons un lemme mathématique très général.

> [!info] Lemme fondamental
> Soit $x \in \mathbb{R}$ un scalaire vérifiant l'équation différentielle du second ordre :
> $$\ddot{x} = f(x)$$
> Alors la fonction :
> $$G(\dot{x}, x) = \frac{1}{2}\dot{x}^2 - \int_0^x f(\xi)\, d\xi$$
> est une **constante du mouvement**, c'est-à-dire $\frac{dG}{dt} = 0$.

> [!note]- Démonstration du lemme
> Dérivons $G(\dot{x}, x)$ par rapport au temps $t$ :
> $$\frac{dG}{dt} = \dot{x}\ddot{x} - f(x)\dot{x} = \dot{x}(\ddot{x} - f(x)) = 0$$
> car $\ddot{x} - f(x) = 0$ par hypothèse.

Appliquons maintenant ce lemme à notre mouvement central :

> [!important] Théorème : Conservation de l'énergie
> Si la trajectoire d'un mouvement central de centre $O$ est une conique dont $O$ est le foyer (donc avec une accélération en $\rho^{-2}$), alors la grandeur (énergie spécifique) :
> $$G(\vec{r}, \vec{v}) = \frac{1}{2}\vec{v} \cdot \vec{v} - \frac{\chi}{\|\vec{r}\|} =: K$$
> est une constante du mouvement.
>
> En multipliant par la masse $m$, cela revient à dire que l'**énergie mécanique totale** :
> $$E = T + V = \frac{1}{2}m\vec{v} \cdot \vec{v} - m\frac{\chi}{\|\vec{r}\|} = mK$$
> est une constante du mouvement.
>
> **Lien entre énergie et géométrie de la trajectoire :**
> - **Hyperbole** : $K > 0$ (énergie positive, trajectoire non liée)
> - **Parabole** : $K = 0$ (énergie nulle, vitesse de libération exacte)
> - **Ellipse** : $K < 0$ (énergie négative, trajectoire liée)

> [!note]- Démonstration
> Reprenons l'expression de l'accélération radiale $a_\rho = \ddot{\rho} - \frac{C^2}{\rho^3}$. On isole $\ddot{\rho}$ :
> $$\ddot{\rho} = a_\rho + \frac{C^2}{\rho^3} = -\frac{\chi}{\rho^2} + \frac{C^2}{\rho^3} =: f(\rho)$$
> C'est une équation de la forme $\ddot{\rho} = f(\rho)$. Calculons l'énergie potentielle effective associée en intégrant $-f(\xi)$ (à une constante additive près) :
> $$V_{\text{eff}}(\rho) = -\int \left(-\frac{\chi}{\xi^2} + \frac{C^2}{\xi^3}\right) d\xi = -\left(\chi\frac{1}{\xi} - \frac{C^2}{2}\frac{1}{\xi^2}\right) = -\frac{\chi}{\rho} + \frac{C^2}{2\rho^2}$$
> D'après le lemme fondamental, la quantité suivante est une constante $K$ :
> $$\frac{1}{2}\dot{\rho}^2 + \frac{C^2}{2\rho^2} - \frac{\chi}{\rho} = K$$
> Or, par la loi des aires, $C = \rho^2 \dot{\phi}$, donc $\frac{C^2}{2\rho^2} = \frac{1}{2}\rho^2 \dot{\phi}^2$. L'équation devient :
> $$\frac{1}{2}\dot{\rho}^2 + \frac{1}{2}\rho^2\dot{\phi}^2 - \frac{\chi}{\rho} = K$$
> Comme le carré de la norme de la vitesse en coordonnées polaires vaut $v^2 = \dot{\rho}^2 + \rho^2\dot{\phi}^2$, on obtient finalement :
> $$K = \frac{1}{2}v^2 - \frac{\chi}{\rho} = \text{constante}$$

---

### Période du mouvement (Troisième loi de Kepler)

Pour une trajectoire fermée (ellipse), on peut relier directement la période de révolution $T$ au demi-grand axe $a$ de l'orbite.

> [!important] Théorème : Troisième loi de Kepler
> La période $T$ d'un mouvement elliptique dans un champ central en $\rho^{-2}$ ne dépend que du demi-grand axe $a$ et de la constante $\chi$ :
> $$T = 2\pi \sqrt{\frac{a^3}{\chi}} \iff \frac{T^2}{a^3} = \frac{4\pi^2}{\chi}$$

> [!note]- Démonstration
> Dans le cas d'une ellipse (courbe fermée), nous disposons de trois relations déjà établies :
> 1. La loi des aires sur une période : $|C| = 2\dot{A}_O = \frac{2S}{T}$
> 2. L'aire d'une ellipse de demi-axes $a$ et $b$ : $S = \pi ab$
> 3. Le lien entre $\chi$ et la constante des aires : $|\chi| = C^2 \frac{a}{b^2}$ (avec $\chi > 0$ pour une ellipse)
>
> En égalisant les deux expressions de $|C|^2$, on obtient :
> $$|C|^2 = \left(\frac{2\pi ab}{T}\right)^2 = \chi \frac{b^2}{a}$$
> Le facteur $b^2$ se simplifie miraculeusement de chaque côté ! Il reste :
> $$\frac{4\pi^2 a^2}{T^2} = \frac{\chi}{a} \implies T^2 = \frac{(2\pi)^2}{\chi} a^3 \implies T = 2\pi \sqrt{\frac{a^3}{\chi}}$$

---

### Réciproque (Première loi de Kepler)

Nous avons montré qu'une conique implique une force en $\rho^{-2}$. Montrons maintenant la réciproque : toute force en $\rho^{-2}$ engendre nécessairement une trajectoire conique.

> [!important] Théorème : Réciproque
> Si l'évolution d'un point matériel est telle que :
> $$\vec{a} = -\chi \frac{\vec{r}}{\|\vec{r}\|^3}$$
> où $\chi$ est une constante, alors le mouvement est **central de centre $O$**, et la trajectoire est une **conique dont $O$ est le foyer**.

> [!note]- Démonstration
> L'accélération étant colinéaire à $\vec{r}$, le mouvement est central de centre $O$ et plan. Sa composante radiale vérifie à la fois l'hypothèse et la formule de Binet :
> $$a_\rho = -\frac{\chi}{\rho^2} \qquad \text{et} \qquad a_\rho = -\frac{C^2}{\rho^2}\left[ \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho} \right]$$
> En simplifiant par $-\frac{C^2}{\rho^2}$ (pour $C \neq 0$), on obtient l'équation différentielle de la trajectoire :
> $$\frac{\chi}{C^2} - \frac{1}{\rho} = \frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right)$$
> Puisque la dérivée d'une constante est nulle, on peut soustraire la constante $\frac{\chi}{C^2}$ à l'intérieur de la dérivée seconde :
> $$\frac{d^2}{d\phi^2}\left(\frac{1}{\rho} - \frac{\chi}{C^2}\right) = -\left(\frac{1}{\rho} - \frac{\chi}{C^2}\right)$$
> En effectuant le changement de variable $x(\phi) = \frac{1}{\rho} - \frac{\chi}{C^2}$, on reconnaît l'équation différentielle d'un **oscillateur harmonique** :
> $$\frac{d^2 x}{d\phi^2} = -x$$
> La solution générale est :
> $$x(\phi) = A\cos(\phi) + B\sin(\phi)$$
> En choisissant convenablement l'orientation de l'axe polaire (origine des angles $\phi$), on peut toujours s'arranger pour annuler $B$ ($B = 0$). On obtient alors :
> $$\frac{1}{\rho} = \frac{\chi}{C^2} + A\cos\phi$$
> En multipliant par $\frac{C^2}{|\chi|}$, on retrouve exactement l'équation polaire d'une conique :
> $$\frac{p}{\rho} = \pm 1 + e\cos\phi \quad \text{avec} \quad p = \frac{C^2}{|\chi|} \quad \text{et} \quad e = \frac{|A|C^2}{|\chi|}$$
> Ce sont les **conditions initiales** (position et vitesse initiales) qui déterminent la constante $A$, et donc l'excentricité $e$ (et par suite la nature de la conique).

---

## 4. Le Problème à Deux Corps

Dans la réalité, lorsqu'une planète tourne autour du Soleil (ou un électron autour d'un noyau), les deux corps s'attirent mutuellement et sont tous les deux en mouvement. Comment ramener ce problème à celui d'un seul point soumis à une force centrale fixe ?

### Équations du mouvement et découplage

Considérons deux corps isolés de masses $m_1$ et $m_2$, de positions $\vec{r}_1$ et $\vec{r}_2$, qui interagissent par une force mutuelle $\vec{F}^{1\to 2}$ (action de 1 sur 2). Par le principe d'action-réaction ($\vec{F}^{2\to 1} = -\vec{F}^{1\to 2}$), les équations de Newton s'écrivent :
$$m_1 \ddot{\vec{r}}_1 = -\vec{F}^{1\to 2}$$
$$m_2 \ddot{\vec{r}}_2 = \vec{F}^{1\to 2}$$

Effectuons deux combinaisons linéaires de ces équations :
1. **En les additionnant**, les forces internes s'annulent :
   $$m_1 \ddot{\vec{r}}_1 + m_2 \ddot{\vec{r}}_2 = \vec{0}$$
2. **En divisant chaque équation par sa masse puis en soustrayant** la première à la seconde :
   $$\ddot{\vec{r}}_2 - \ddot{\vec{r}}_1 = \left(\frac{1}{m_2} + \frac{1}{m_1}\right)\vec{F}^{1\to 2} = \frac{m_1 + m_2}{m_1 m_2}\vec{F}^{1\to 2}$$

Cela nous amène naturellement à définir deux masses caractéristiques et deux nouvelles variables de position :

> [!info] Définitions : Masse totale, masse réduite et nouvelles variables
> - **Masse totale** : $M = m_1 + m_2$
> - **Masse réduite** : $\mu = \frac{m_1 m_2}{m_1 + m_2}$
> - **Position du centre de masse** : $\vec{r}_G = \frac{m_1 \vec{r}_1 + m_2 \vec{r}_2}{m_1 + m_2}$
> - **Position relative** : $\vec{r} = \vec{r}_2 - \vec{r}_1$

Les équations du mouvement se réécrivent alors sous une forme totalement découplée :
$$M\ddot{\vec{r}}_G = \vec{0}$$
$$\mu\ddot{\vec{r}} = \vec{F}^{1\to 2} \qquad \text{où } \vec{F}^{1\to 2} = F(\|\vec{r}\|)\frac{\vec{r}}{\|\vec{r}\|}$$

> [!important] Conclusion fondamentale
> Le problème à deux corps est exactement équivalent à la superposition de deux problèmes simples :
> 1. Un point matériel fictif de **masse totale $M = m_1 + m_2$** situé au centre de masse $G$, en **translation rectiligne uniforme**.
> 2. Un point matériel fictif de **masse réduite $\mu = \frac{m_1 m_2}{m_1 + m_2}$** décrivant le mouvement relatif $\vec{r}$, soumis à une **force centrale** de centre fixe.

---

### Constantes du mouvement du système à deux corps

Pour exprimer l'énergie et le moment cinétique en fonction des nouvelles variables $(\vec{r}_G, \vec{r})$, on inverse les relations de définition :
$$\vec{r}_1 = \vec{r}_G - \frac{m_2}{M}\vec{r} \qquad ; \qquad \vec{r}_2 = \vec{r}_G + \frac{m_1}{M}\vec{r}$$
Et de même pour les vitesses :
$$\vec{v}_1 = \vec{v}_G - \frac{m_2}{M}\vec{v} \qquad ; \qquad \vec{v}_2 = \vec{v}_G + \frac{m_1}{M}\vec{v}$$

#### 1. Énergie cinétique (Théorème de König)
$$
\begin{aligned}
T &= \frac{1}{2}m_1 \vec{v}_1 \cdot \vec{v}_1 + \frac{1}{2}m_2 \vec{v}_2 \cdot \vec{v}_2 \\
  &= \frac{1}{2}m_1 \left(\vec{v}_G - \frac{m_2}{M}\vec{v}\right) \cdot \left(\vec{v}_G - \frac{m_2}{M}\vec{v}\right) + \frac{1}{2}m_2 \left(\vec{v}_G + \frac{m_1}{M}\vec{v}\right) \cdot \left(\vec{v}_G + \frac{m_1}{M}\vec{v}\right) \\
  &= \frac{1}{2}M \vec{v}_G \cdot \vec{v}_G + \frac{1}{2}\mu \vec{v} \cdot \vec{v}
\end{aligned}
$$
*(Les termes croisés en $\vec{v}_G \cdot \vec{v}$ s'annulent exactement : $-\frac{m_1 m_2}{M} + \frac{m_2 m_1}{M} = 0$.)*

#### 2. Énergie mécanique totale
Puisque l'énergie potentielle d'interaction $V$ ne dépend que de la distance relative $\|\vec{r}_1 - \vec{r}_2\| = r$, l'énergie totale se sépare également en une énergie du centre de masse et une énergie relative :
$$E = T + V = T + V(\|\vec{r}_1 - \vec{r}_2\|) = T_G + \big(T_r + V(r)\big) = E_G + E_r$$

#### 3. Moment cinétique total
De manière analogue, le moment cinétique par rapport à une origine $O$ se décompose en le moment cinétique du centre de masse et le moment cinétique du mouvement relatif :
$$
\begin{aligned}
\vec{L}_O &= \vec{r}_1 \wedge m_1 \vec{v}_1 + \vec{r}_2 \wedge m_2 \vec{v}_2 \\
          &= \left(\vec{r}_G - \frac{m_2}{M}\vec{r}\right) \wedge m_1 \left(\vec{v}_G - \frac{m_2}{M}\vec{v}\right) + \left(\vec{r}_G + \frac{m_1}{M}\vec{r}\right) \wedge m_2 \left(\vec{v}_G + \frac{m_1}{M}\vec{v}\right) \\
          &= \vec{r}_G \wedge M\vec{v}_G + \vec{r} \wedge \mu\vec{v}
\end{aligned}
$$

---

## 5. Dynamique Terrestre

Nous étudions maintenant le mouvement d'un corps à la surface de la Terre. La Terre tournant sur elle-même à la vitesse angulaire $\vec{\omega}$, un référentiel lié au sol terrestre n'est **pas galiléen** : il faut tenir compte des accélérations d'entraînement et de Coriolis.

### Rappel cinématique et équation dynamique

Soit $O$ le centre de la Terre (supposé fixe dans le référentiel géocentrique) et $A$ un point fixe à la surface du sol, origine du repère terrestre. La formule de composition des accélérations (avec $\vec{\Omega} = \vec{\omega}$) donne :
$$\vec{a}_a(P) = \vec{a}_a(A) + \vec{a}_r(P) + 2\vec{\omega} \wedge \vec{v}_r(P) + \vec{\omega} \wedge (\vec{\omega} \wedge \vec{AP}) + \dot{\vec{\omega}} \wedge \vec{AP}$$

Appliquons la deuxième loi de Newton ($m\vec{a}_a(P) = m\vec{g}_0 + \vec{F}$, où $\vec{g}_0$ est la gravitation pure et $\vec{F}$ les autres forces appliquées) en sachant que la rotation terrestre est uniforme ($\dot{\vec{\omega}} = \vec{0}$) :
$$m\left[\vec{a}_r(P) + \vec{a}_a(A) + \vec{\omega} \wedge (\vec{\omega} \wedge \vec{AP}) + 2\vec{\omega} \wedge \vec{v}_r(P)\right] = m\vec{g}_0 + \vec{F}$$

Comme le point $A$ sur la Terre suit un mouvement circulaire uniforme autour de l'axe des pôles, son accélération absolue est purement centripète :
$$\vec{a}_a(A) = \vec{\omega} \wedge (\vec{\omega} \wedge \vec{OA})$$

En isolant $m\vec{a}_r(P)$ et en regroupant $\vec{OA} + \vec{AP} = \vec{OP}$ par la relation de Chasles, on obtient :
$$m\vec{a}_r(P) = m\vec{g}_0 - m\vec{\omega} \wedge (\vec{\omega} \wedge \vec{OP}) + \vec{F} - 2m\vec{\omega} \wedge \vec{v}_r(P)$$

> [!important] Pesanteur apparente et accélération de Coriolis
> En intégrant la **correction centrifuge** $-\vec{\omega} \wedge (\vec{\omega} \wedge \vec{OP})$ dans le champ de pesanteur mesuré localement $\vec{g} = \vec{g}_0 - \vec{\omega} \wedge (\vec{\omega} \wedge \vec{OP})$, l'équation du mouvement relatif devient :
> $$\vec{a}_r(P) = \vec{g} + \frac{\vec{F}}{m} - 2\vec{\omega} \wedge \vec{v}_r(P)$$
> Le terme $2\vec{\omega} \wedge \vec{v}_r(P)$ est l'**accélération de Coriolis** (et $-2m\vec{\omega} \wedge \vec{v}_r(P)$ est la force de Coriolis).

---

### Mouvement à la surface de la Terre

En l'absence d'autres forces ($\vec{F} = \vec{0}$), l'accélération relative est :
$$\vec{a}_r(P) = \vec{g} - 2\vec{\omega} \wedge \vec{v}_r(P)$$

Définissons un **repère local lié à la Terre** $(A, x, y, z)$ en un point $A$ situé à la latitude $\phi$ :
- L'axe **$x$** pointe vers le **Sud**,
- L'axe **$y$** pointe vers l'**Est**,
- L'axe **$z$** pointe vers le **Cosmos** (verticale ascendante / Zénith).

Dans ce repère, les vecteurs s'expriment en composantes par :
$$\vec{\omega} = \begin{pmatrix} -\omega \cos\phi \\ 0 \\ \omega \sin\phi \end{pmatrix} \qquad ; \qquad \vec{v}_r(P) = \begin{pmatrix} \dot{x} \\ \dot{y} \\ \dot{z} \end{pmatrix} \qquad ; \qquad \vec{g} = \begin{pmatrix} 0 \\ 0 \\ -g \end{pmatrix}$$

Calculons le terme de Coriolis $2\vec{\omega} \wedge \vec{v}_r(P)$ par le déterminant :
$$2\vec{\omega} \wedge \vec{v}_r(P) = 2 \begin{vmatrix} \vec{e}_x & -\omega\cos\phi & \dot{x} \\ \vec{e}_y & 0 & \dot{y} \\ \vec{e}_z & \omega\sin\phi & \dot{z} \end{vmatrix} = \begin{pmatrix} -2\dot{y}\omega\sin\phi \\ 2\dot{x}\omega\sin\phi + 2\dot{z}\omega\cos\phi \\ -2\dot{y}\omega\cos\phi \end{pmatrix}$$

En reportant ce résultat dans $\vec{a}_r(P) = \vec{g} - 2\vec{\omega} \wedge \vec{v}_r(P)$, on obtient le système des **équations scalaires du mouvement** :
$$
\begin{cases}
\ddot{x} = 2\dot{y}\omega\sin\phi \\
\ddot{y} = -2\dot{z}\omega\cos\phi - 2\dot{x}\omega\sin\phi \\
\ddot{z} = 2\dot{y}\omega\cos\phi - g
\end{cases}
$$

---

### Approximation lorsque $z$ est constant ($\dot{z} = 0$)

Considérons un mouvement essentiellement horizontal, par exemple un **pendule suffisamment long** dont l'écart par rapport à la verticale reste petit. On peut alors poser $\dot{z} = 0$. Les équations horizontales se simplifient en :
$$\ddot{x} = +2\omega\dot{y}\sin\phi$$
$$\ddot{y} = -2\omega\dot{x}\sin\phi$$

Pour observer l'effet de la rotation terrestre sur un temps court, on procède par **intégration successive** en ne retenant que le **premier ordre en $\omega$** (car $\omega$ est très petit) :

1. **Première intégration découplée** (en supposant $x(0) = y(0) = 0$) :
   $$\dot{x}(t) = 2\omega\sin\phi\, y(t) + \dot{x}(0)$$
   $$\dot{y}(t) = -2\omega\sin\phi\, x(t) + \dot{y}(0)$$

2. **Deuxième intégration découplée** : comme $\omega$ est petit, on remplace $x(t)$ et $y(t)$ dans les termes en $\omega$ par leur approximation d'ordre zéro (mouvement rectiligne uniforme : $x(t) \approx \dot{x}(0)t$ et $y(t) \approx \dot{y}(0)t$). En intégrant par rapport à $t$, on obtient :
   $$x(t) = \omega\sin\phi\, \dot{y}(0) t^2 + \dot{x}(0)t + x(0)$$
   $$y(t) = -\omega\sin\phi\, \dot{x}(0) t^2 + \dot{y}(0)t + y(0)$$

---

### Perturbation du mouvement et Pendule de Foucault

En supposant $x(0) = y(0) = 0$, la **déflection $s$** (l'écart latéral par rapport au mouvement rectiligne qu'aurait le mobile sur une Terre immobile) est définie par :
$$s := \sqrt{\big(x - \dot{x}(0)t\big)^2 + \big(y - \dot{y}(0)t\big)^2}$$

En substituant les expressions trouvées ci-dessus :
$$s = \sqrt{\big(\omega\sin\phi\,\dot{y}(0)t^2\big)^2 + \big(-\omega\sin\phi\,\dot{x}(0)t^2\big)^2} = \omega\sin\phi\, v_0 t^2$$
où $v_0 = \sqrt{\dot{x}(0)^2 + \dot{y}(0)^2}$ est la norme de la vitesse initiale horizontale.

> [!important] Déviation du pendule de Foucault
> Pendant un temps $t$, le mobile parcourt approximativement une distance $v_0 t$ et subit une déviation latérale $s = \omega \sin\phi\, v_0 t^2$. La **déviation angulaire $\Delta\phi$** du plan d'oscillation vaut donc :
> $$\Delta\phi = \frac{s}{v_0 t} = \omega t \sin\phi$$

#### Application numérique
La vitesse de rotation de la Terre vaut $\omega = \frac{2\pi}{86\,164\text{ s}} \approx 7 \times 10^{-5}\text{ rad/s}$.
Après **10 minutes** ($t = 10 \times 60 = 600\text{ s}$), on trouve une déviation angulaire de :
$$\Delta\phi = \sin\phi \cdot 7 \times 10^{-5} \times 10 \times 60 = \sin\phi \cdot 0.042\text{ rad} \approx \sin\phi \cdot 2.4^\circ$$
*(À une latitude de $45^\circ$, le plan d'oscillation du pendule de Foucault tourne donc d'environ $1.7^\circ$ toutes les 10 minutes !)*

---

## Pour aller plus loin
- **Fiche express** : [[Resume_Ch12_Kepler|Résumé pédagogique — Ch. XII Kepler]]
- **Formulaire complet** : [[Formulaire_Physique_I|Formulaire Physique Générale I]]
- **Mise en pratique** : [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices corrigés — Lagrange, Kepler & Coriolis]]