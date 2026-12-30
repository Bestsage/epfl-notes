---
title: "Ch. VII — Corps solide"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch06_Rotations|Précédent]] · [[Ch08_Gyroscopes_Mouvement_Relatif|Suivant : Ch. VIII]]
> Source : slides « Leçon 7 » (`CorpsSolide_Complet.pdf`)

# VII. Corps solide

## 1. Cinématique

### 1.1 Qu'est-ce qu'un solide ?
Un solide (indéformable) est un ensemble de points dont les **distances mutuelles ne changent jamais**. Cette contrainte réduit énormément le nombre d'inconnues.

| Situation | Coordonnées nécessaires |
| :--- | :--- |
| Solide libre en 3D | **6** : 3 pour la position d'un point, 3 angles (Euler) |
| Solide avec un point fixe | 3 angles |
| Mouvement plan | **3** : $x_G$, $y_G$ et un angle $\theta$ |
| Rotation autour d'un axe fixe | 1 angle $\theta$ |
| Roulement sans glissement sur une droite | 1 : $x_G$ **ou** $\theta$, liés par la contrainte |

**Les mouvements possibles :**
- Tout déplacement qui garde un point fixe est **une seule rotation** autour d'un certain axe.
- Le cas général est une translation plus une rotation. On peut toujours choisir l'axe pour que la translation se fasse le long de lui : c'est le mouvement « en tire-bouchon ».

### 1.2 La formule des vitesses
$$\boxed{\vec v(P)=\vec v(A)+\vec\omega\wedge\vec{AP}}\qquad A,\,P\text{ deux points quelconques du même solide}$$

**Preuve.** On part de $\vec{OP}=\vec{OA}+\vec{AP}$ et on dérive : $\vec v(P)=\vec v(A)+\dfrac{d}{dt}\vec{AP}$. Dans un repère $(\hat e_1,\hat e_2,\hat e_3)$ lié au solide, $\vec{AP}=\sum c_i\,\hat e_i$ avec des $c_i$ **constants**. Seuls les $\hat e_i$ bougent, et Poisson donne $\dot{\hat e}_i=\vec\omega\wedge\hat e_i$ :
$$\frac{d}{dt}\vec{AP}=\sum c_i\,\vec\omega\wedge\hat e_i=\vec\omega\wedge\vec{AP}$$

![[phys101_ch07_vitesse_solide.png|900]]

**Ce qu'il faut en retenir :**
- **Un seul $\vec\omega$ pour tout le solide.** On dit « la vitesse du point $P$ », mais « la rotation **du solide** ». Changer de point $A$ change $\vec v(A)$, jamais $\vec\omega$.
- Si $\vec\omega=\vec0$, tous les points ont la même vitesse : c'est une translation, même si la trajectoire est courbe (nacelle de grande roue).
- $\vec v(P)$ et $\vec v(A)$ ont la même composante le long de $\vec{AP}$. Sinon, la distance $AP$ changerait.

> [!tip] En pratique, dans le plan
> Avec $\vec\omega=\omega\,\hat e_z$ et $\vec{AP}=(x,y)$ :
> $$\vec\omega\wedge\vec{AP}=\omega\,(-y,\;x)$$
> On échange les composantes et on change le signe de la première. $\omega>0$ correspond au sens antihoraire si $x$ va à droite et $y$ vers le haut.

### 1.3 Le point de vitesse nulle (centre instantané de rotation)
Dans un mouvement plan avec $\omega\ne0$, il existe à chaque instant un point $I$ (parfois hors du corps) où la vitesse est nulle. En prenant $A=I$ dans la formule :
$$\vec v(P)=\vec\omega\wedge\vec{IP}\qquad\Rightarrow\qquad v(P)=|\omega|\,\|\vec{IP}\|$$

**Pour le trouver :** $\vec v(P)\perp\vec{IP}$ pour tout $P$. On trace donc la perpendiculaire à la vitesse en deux points, et $I$ est à l'intersection.

> [!example] Échelle de longueur $L$ qui glisse contre un mur
> $\theta$ est l'angle avec le mur : $A=(0,\,L\cos\theta)$, $B=(L\sin\theta,\,0)$, donc $I=(L\sin\theta,\,L\cos\theta)$.
> - $v_B=\dot\theta\,\|\vec{IB}\|=L\dot\theta\cos\theta$. Contrôle : $\frac{d}{dt}(L\sin\theta)=L\dot\theta\cos\theta$.
> - $G$ est à $\frac L2$ de $I$, donc $v_G=\frac L2\dot\theta$, quel que soit $\theta$.

> [!warning] Vitesse nulle ne veut pas dire immobile
> $I$ change de place d'un instant à l'autre, et son **accélération** n'est en général pas nulle.

### 1.4 Roulement sans glissement (RSG)
**Définition** : au contact, les deux corps ont la **même vitesse**, $\vec v_A=\vec v_B$ ($A$ sur le premier, $B$ sur le second). Si le sol est immobile, $\vec v_C=\vec0$.

![[phys101_ch07_roulement.png|900]]

> [!example] Retrouver $v_G=R\omega$ avec la formule
> Roue vers la droite : elle tourne dans le sens horaire, donc $\vec\omega=-\omega\,\hat e_z$ (avec $\omega>0$), et $\vec{GC}=-R\,\hat e_y$.
> $$\vec v_C=\vec v_G+\vec\omega\wedge\vec{GC}=v_G\,\hat e_x+\omega R\,(\hat e_z\wedge\hat e_y)=(v_G-R\omega)\,\hat e_x=\vec0\quad\Rightarrow\quad\boxed{v_G=R\omega}$$
> La relation est vraie à tout instant, donc on peut la dériver : $a_G=R\dot\omega$.

**Autres contacts, même principe :**

| Situation | Condition |
| :--- | :--- |
| Roue sur sol fixe | $v_G=R\omega$ |
| Roue sur un tapis de vitesse $V$ (même sens que $v_G$) | $v_G-R\omega=V$ |
| Fil qui ne glisse pas sur une poulie de centre fixe | $\dot y=R\dot\theta$ |

**Et le frottement ?** En RSG sur sol fixe :
- C'est un frottement **statique** : une inconnue à déterminer, avec $|F|\le\mu_sN$. N'écris **pas** $F=\mu_sN$, sauf à la limite du glissement.
- Il ne travaille pas, car $\vec v_C=\vec0$. L'énergie mécanique est donc conservée (sans autre frottement).
- Si la roue **glisse**, $v_G=R\omega$ est faux. $x_G$ et $\theta$ sont alors indépendants, mais on connaît $F=\mu_dN$.

> [!warning] Les pièges classiques
> - **Le signe.** $\dot x=+R\dot\theta$ ou $-R\dot\theta$ dépend des sens choisis. Vérifie : si $x$ augmente, $\theta$ augmente-t-il ?
> - **L'accélération du contact.** $\vec v_C=\vec0$, mais $\vec a_C=R\omega^2$ dirigée vers $G$ (sol plat fixe). On ne peut pas dériver « $\vec v_C=\vec0$ » comme si $C$ était un point fixe de la roue.
> - **Utiliser la formule entre deux solides différents.** $A$ et $P$ doivent appartenir au même corps.

## 2. Point fixe $O$

### 2.1 Les trois formules
$$\vec M_O=\sum\vec{OP}_\alpha\wedge\vec F_\alpha\qquad\vec L_O=\sum\vec{OP}_\alpha\wedge m_\alpha\vec v_\alpha\qquad\boxed{\dot{\vec L}_O=\vec M_O}$$
- $\vec M_O$ (moment de force) : à quel point les forces **font tourner** autour de $O$ [N·m].
- $\vec L_O$ (moment cinétique) : la « quantité de rotation » autour de $O$ [kg·m²/s].
- $\dot{\vec L}_O=\vec M_O$ est l'équivalent de $\dot{\vec p}=\vec F$ pour la rotation.

**Preuve.** On dérive $\vec L_O$, avec $O$ fixe donc $\frac{d}{dt}\vec{OP}_\alpha=\vec v_\alpha$ :
$$\dot{\vec L}_O=\sum\underbrace{\vec v_\alpha\wedge m_\alpha\vec v_\alpha}_{=\,\vec0\text{ (parallèles)}}+\sum\vec{OP}_\alpha\wedge\underbrace{m_\alpha\vec a_\alpha}_{\vec F_\alpha}=\vec M_O$$

**Seules les forces extérieures comptent.** Les forces internes vont par paires opposées, portées par la droite $P_1P_2$ :
$$\vec{OP}_1\wedge\vec F+\vec{OP}_2\wedge(-\vec F)=\vec{P_2P_1}\wedge\vec F=\vec0$$

![[phys101_ch07_moment.png|900]]

### 2.2 Calculer un moment
Trois façons équivalentes, au choix selon l'exercice :
1. **Bras de levier** : $\|\vec M_O\|=F\,d$, avec $d$ la distance de $O$ à la **droite d'action** de la force. Signe : $+$ si la force pousse dans le sens de $\theta$ croissant, $-$ sinon.
2. **Angle** : $\|\vec M_O\|=\|\vec{OP}\|\,F\sin\beta$, avec $\beta$ l'angle entre $\vec{OP}$ et $\vec F$.
3. **Composantes** (plan) : $M_{O,z}=x\,F_y-y\,F_x$.

**À savoir :**
- Le **poids** agit comme s'il était entièrement appliqué en $G$ : $\sum\vec{OP}_\alpha\wedge m_\alpha\vec g=M\,\vec{OG}\wedge\vec g$.
- Une force dont la droite passe par $O$ a un moment **nul**. C'est tout l'intérêt de choisir $O$ au pivot : la réaction inconnue disparaît.

### 2.3 Rotation autour d'un axe fixe
Si le solide tourne d'un angle $\theta$ autour d'un axe fixe passant par $O$, la composante de $\vec L_O$ sur l'axe vaut $I_O\dot\theta$ (section 3). Il reste une seule équation :
$$\boxed{I_O\,\ddot\theta=M_O}$$

**La méthode :**
1. Choisir $O$ sur l'axe et le sens positif de $\theta$.
2. Dessiner toutes les forces extérieures, chacune à son point d'application.
3. Calculer chaque moment, avec son signe.
4. Écrire $I_O\ddot\theta=\sum M_O$.
5. Si on demande la réaction au pivot : $M\vec a_G=\sum\vec F$, où elle réapparaît.

> [!example] Pendule pesant (corps quelconque, $OG=\ell$)
> $\theta$ est mesuré depuis la verticale vers le bas. Le poids a pour bras de levier $\ell\sin\theta$ et ramène vers $\theta=0$, d'où le signe $-$ :
> $$I_O\ddot\theta=-Mg\ell\sin\theta\quad\xrightarrow{\ \theta\ll1\ }\quad\ddot\theta+\frac{Mg\ell}{I_O}\theta=0\quad\Rightarrow\quad\omega_0=\sqrt{\frac{Mg\ell}{I_O}}$$
> Contrôle : pour une masse ponctuelle, $I_O=M\ell^2$ redonne bien $\sqrt{g/\ell}$.

> [!example] Poulie massive : les deux tensions sont différentes
> Fil sans glissement, tensions $T_1$ et $T_2$ de chaque côté, $\theta$ positif dans le sens où $T_1$ tire :
> $$(T_1-T_2)\,R=I_O\ddot\theta$$
> $T_1=T_2$ seulement si la poulie est sans masse, ou si $\ddot\theta=0$.

### 2.4 Conservation et équilibre
- **Si $\vec M_O=\vec0$, alors $\vec L_O$ est constant.** C'est vrai aussi pour une seule composante : si le moment selon l'axe est nul, $L_z$ est conservé.
- **À l'équilibre**, il faut les **deux** conditions : $\sum\vec F=\vec0$ et $\sum\vec M_O=\vec0$. Deux forces opposées mais décalées (un couple) ont une somme nulle et font quand même tourner.

> [!example] Projectile qui se plante dans une barre
> Barre au repos, d'inertie $I_O$, libre de tourner autour de $O$. Une masse $m$ arrive à la vitesse $v$, perpendiculairement à la barre, à la distance $d$ de $O$, et y reste plantée.
>
> Pendant le choc, la réaction du pivot est énorme, mais son moment en $O$ est nul. $L_O$ est donc conservé :
> $$m\,v\,d=(I_O+md^2)\,\omega\quad\Rightarrow\quad\omega=\frac{mvd}{I_O+md^2}$$
> La quantité de mouvement n'est en général **pas** conservée (le pivot pousse), et l'énergie non plus (choc mou).

### 2.5 Où peut-on prendre le point $O$ ?
$\dot{\vec L}=\vec M$ s'écrit sans terme en plus dans deux cas sûrs :
- $O$ est un **point fixe** dans un référentiel galiléen ;
- on se place en **$G$**, même s'il accélère (section 8).

Pour un point $A$ mobile quelconque, il y a un terme supplémentaire $-\vec v_A\wedge M\vec v_G$ (section 9). En cas de doute, prends $G$.

> [!warning] Les pièges classiques
> - **Mélanger les points** : $\vec L$ et $\vec M$ doivent être calculés au même point.
> - **Prendre $\|\vec{OP}\|$ comme bras de levier** alors que la force n'est pas perpendiculaire à $\vec{OP}$.
> - **Oublier le signe** du moment de rappel : le pendule partirait alors vers le haut.
> - **Inverser le produit vectoriel** : c'est $\vec{OP}\wedge\vec F$, pas $\vec F\wedge\vec{OP}$.

### 2.6 Teste-toi (sections 1 et 2)
1. Une roue de rayon $R$ roule sans glisser à la vitesse $v_G$. Vitesse du point tout en haut ? Du point à l'avant, à hauteur de $G$ ?
2. Un cylindre roule sans glisser entre un sol fixe et une planche horizontale posée dessus, sans glissement non plus. La planche avance à $V$. Que vaut $v_G$ ?
3. Une barre horizontale ($M$, $L$), articulée à une extrémité, est lâchée sans vitesse. Que vaut $\ddot\theta$ juste après ? Et l'accélération du bout libre ?
4. Une voiture dérape roues bloquées. Peut-on écrire $v_G=R\omega$ ?

> [!success]- Réponses
> 1. En haut : $2v_G$. À l'avant : $\sqrt2\,v_G$, car ce point est à $\sqrt2\,R$ de $C$.
> 2. Le haut du cylindre a la vitesse de la planche : $2v_G=V$, donc $v_G=\frac V2$.
> 3. $\frac13ML^2\ddot\theta=Mg\frac L2$, donc $\ddot\theta=\frac{3g}{2L}$. Le bout accélère à $L\ddot\theta=\frac32g$, **plus que $g$**. Le pivot pousse vers le haut ($\frac14Mg$) : il freine $G$ (qui tombe à $\frac34g$), mais fait tourner la barre.
> 4. Non : $\omega=0$ et $v_G\ne0$. Le contact glisse, et le frottement est dynamique.

## 3. Inertie

### 3.1 L'idée
La masse dit à quel point un corps résiste quand on veut changer sa **vitesse**. Le moment d'inertie dit à quel point il résiste quand on veut changer sa **rotation**. Il dépend de la masse, mais surtout de **sa distance à l'axe**.

**D'où vient la formule.** Un point de masse $m$ tourne autour d'un axe $\Delta$, à la distance $d$. Sa vitesse est $v=d\,\omega$, donc
$$T=\tfrac12mv^2=\tfrac12\,\underbrace{(md^2)}_{I}\,\omega^2\qquad\qquad L_\Delta=d\cdot mv=\underbrace{(md^2)}_{I}\,\omega$$
Dans les deux cas, $md^2$ prend la place de la masse. Pour un solide, tous les points ont le même $\omega$, donc on additionne :
$$\boxed{I_\Delta=\sum_\alpha m_\alpha d_\alpha^2=\int d^2\,dm}\qquad[\text{kg·m}^2]$$

![[phys101_ch07_inertie_idee.png|900]]

Tout se transpose de la translation à la rotation (axe fixe) :

| Translation | Rotation |
| :--- | :--- |
| masse $m$ | inertie $I_\Delta$ |
| vitesse $v$ | vitesse angulaire $\omega$ |
| $p=mv$ | $L_\Delta=I_\Delta\,\omega$ |
| $F=m\dot v$ | $M_\Delta=I_\Delta\,\dot\omega$ |
| $T=\frac12mv^2$ | $T=\frac12I_\Delta\,\omega^2$ |

### 3.2 Quatre propriétés à connaître
1. **Pas d'inertie sans axe.** Écris toujours l'indice : $I_G$, $I_O$, $I_\Delta$.
2. **L'inertie s'additionne**, si toutes les inerties sont prises par rapport au **même axe**. Un trou se soustrait.
3. **La distance compte au carré** : une masse deux fois plus loin pèse quatre fois plus dans $I$.
4. **Glisser la masse le long de l'axe ne change rien.** Un cylindre plein a donc la même formule qu'un disque, $\frac12mR^2$, quelle que soit sa longueur.

> [!tip] Contrôle rapide
> Si toute la masse est à une distance $\le R$ de l'axe, alors $I=\beta mR^2$ avec $0\le\beta\le1$. Une boule à $\frac52mR^2$ est donc forcément fausse (c'est $\frac25$).

### 3.3 En 3D : le tenseur d'inertie
En 2D, un nombre suffit : $\vec L_O=I_O\,\vec\omega$. En 3D, l'axe de rotation peut avoir n'importe quelle direction : il faut une **matrice**, et $\vec L_O$ n'est pas forcément aligné avec $\vec\omega$.

**Dérivation.** Avec $O$ fixe et $\vec r=\vec{OP}=(x,y,z)$, on a $\vec v=\vec\omega\wedge\vec r$. Le produit triple donne
$$\vec L_O=\sum m\,\vec r\wedge(\vec\omega\wedge\vec r)=\sum m\left[r^2\,\vec\omega-(\vec r\cdot\vec\omega)\,\vec r\right]$$
La première composante vaut
$$L_x=\sum m\left[(x^2+y^2+z^2)\,\omega_x-(x\omega_x+y\omega_y+z\omega_z)\,x\right]=\sum m\left[(y^2+z^2)\,\omega_x-xy\,\omega_y-xz\,\omega_z\right]$$
C'est la première ligne de la matrice. Les deux autres s'obtiennent de même :
$$\boxed{\vec L_O=\mathsf I_O\,\vec\omega,\qquad\mathsf I_O=\sum m_\alpha\begin{pmatrix}y^2+z^2&-xy&-xz\\-xy&x^2+z^2&-yz\\-xz&-yz&x^2+y^2\end{pmatrix}_\alpha}$$

**Comment la lire :**
- **Diagonale** : l'inertie autour de chaque axe. $y^2+z^2$ est le carré de la distance à l'axe $x$, qui ne contient donc pas $x$.
- **Hors diagonale** (produits d'inertie) : ils mesurent l'asymétrie. S'ils ne sont pas nuls, tourner autour de $x$ crée aussi du moment cinétique selon $y$ ou $z$.
- La matrice est **symétrique** : 6 nombres suffisent.
- Autour d'un axe quelconque de vecteur unitaire $\hat u$ passant par $O$ : $I_{\hat u}=\hat u\cdot\mathsf I_O\,\hat u$.

**Pourquoi un repère lié au solide ?** Dans ce repère, $x,y,z$ de chaque point sont constants, donc $\mathsf I$ est constant. Dans un repère fixe, il faudrait recalculer $\mathsf I$ à chaque instant.

### 3.4 Axes principaux
Une matrice symétrique est diagonalisable dans une base orthonormée (théorème spectral, MATH-111). Il existe donc toujours trois axes orthogonaux où
$$\mathsf I=\begin{pmatrix}I_1&0&0\\0&I_2&0\\0&0&I_3\end{pmatrix}\qquad\Rightarrow\qquad\vec L=I_1\omega_1\hat e_1+I_2\omega_2\hat e_2+I_3\omega_3\hat e_3$$
Ce sont les **axes principaux**. Si $\vec\omega$ est le long de l'un d'eux, $\vec L$ est parallèle à $\vec\omega$.

**Les trouver sans calcul :**
- Un **plan de symétrie** : sa normale est un axe principal. Avec le plan $z=0$, chaque masse en $+z$ a sa jumelle en $-z$, donc $\sum mxz=\sum myz=0$.
- Un **axe de révolution** : c'est un axe principal, et tous les axes perpendiculaires passant par le même point ont la même inertie, $I_1=I_2$ (cylindre, cône, disque).
- Boule ou cube, en leur centre : $I_1=I_2=I_3$, tous les axes sont principaux.

> [!example] Deux masses en diagonale
> Deux masses $m$ en $(a,a,0)$ et $(-a,-a,0)$, reliées par une tige légère :
> $$\mathsf I_O=2ma^2\begin{pmatrix}1&-1&0\\-1&1&0\\0&0&2\end{pmatrix}$$
> - Rotation autour de $x$ : $\vec\omega=\omega\hat e_x$ donne $\vec L_O=2ma^2\omega\,(1,-1,0)$. **$\vec L_O$ n'est pas parallèle à $\vec\omega$.**
> - Axes principaux : $(1,1,0)$ avec $I=0$ (la tige, les masses sont dessus), puis $(1,-1,0)$ et $\hat e_z$ avec $I=4ma^2$.
> - Contrôle : chaque masse est à $\sqrt2\,a$ de ces deux derniers axes, donc $I=2\cdot m\cdot2a^2=4ma^2$.

## 4. Steiner

### 4.1 La formule
On connaît $I_G$ (formulaire), on veut $I_A$ autour d'un axe **parallèle**, à la distance $d$ :
$$\boxed{I_A=I_G+Md^2}$$

![[phys101_ch07_inertie_steiner.png|900]]

**Preuve (cas plan).** Avec $\vec{AP}=\vec{AG}+\vec{GP}$ :
$$I_A=\sum m_\alpha\|\vec{AP}_\alpha\|^2=\underbrace{M\|\vec{AG}\|^2}_{Md^2}+2\,\vec{AG}\cdot\underbrace{\sum m_\alpha\vec{GP}_\alpha}_{=\,\vec0}+\underbrace{\sum m_\alpha\|\vec{GP}_\alpha\|^2}_{I_G}$$
Le terme du milieu est nul **parce que $G$ est le centre de masse**. C'est pour cela que la formule doit partir de $G$.

**À retenir :**
- $Md^2\ge0$ : parmi tous les axes parallèles, celui qui passe par $G$ a l'inertie **minimale**.
- $d$ est la distance entre les deux **axes**, mesurée perpendiculairement.
- De $A$ vers $B$, on passe par $G$ : $I_B=I_A-Md_A^2+Md_B^2$.

> [!example] Les deux cas les plus fréquents
> - Barre, axe au bout ($d=\frac L2$) : $I_O=\frac1{12}ML^2+\frac14ML^2=\frac13ML^2$.
> - Disque qui roule, axe au point de contact ($d=R$) : $I_C=\frac12mR^2+mR^2=\frac32mR^2$.

### 4.2 Version tenseur
Axes parallèles, $\vec{AG}=(\gamma_x,\gamma_y,\gamma_z)$ :
$$\mathsf I_A=\mathsf I_G+M\begin{pmatrix}\gamma_y^2+\gamma_z^2&-\gamma_x\gamma_y&-\gamma_x\gamma_z\\-\gamma_x\gamma_y&\gamma_x^2+\gamma_z^2&-\gamma_y\gamma_z\\-\gamma_x\gamma_z&-\gamma_y\gamma_z&\gamma_x^2+\gamma_y^2\end{pmatrix}$$
La matrice ajoutée est simplement le tenseur d'**un point de masse $M$ placé en $G$**, vu depuis $A$. Le signe de $\vec{AG}$ ne compte pas : tout est quadratique.

### 4.3 Solides composés
1. Découper en corps simples.
2. Pour chacun : $I_{G_i}$ dans le formulaire.
3. Steiner vers l'axe **commun**, avec la masse $m_i$ et la distance $d_i$ de ce morceau.
4. Additionner (soustraire les trous).

> [!example] Barre $M$ + disque $m$ soudé au bout, axe en $O$
> | Morceau | Inertie propre | Steiner | Total |
> | :--- | :---: | :---: | :---: |
> | Barre | $\frac1{12}ML^2$ | $M\frac{L^2}4$ | $\frac13ML^2$ |
> | Disque (centre à $L$) | $\frac12mR^2$ | $mL^2$ | $\frac12mR^2+mL^2$ |
>
> Le terme $\frac12mR^2$ est là parce que le disque est **soudé** : il tourne avec la barre. S'il était monté sur un axe sans frottement, il ne tournerait pas avec elle et ce terme disparaîtrait de l'équation du mouvement.

> [!example] Corps troué (méthode de la [[Fiche-inertie-à-trou.pdf|fiche de Müllhaupt]])
> $$\mathsf I_{G,\text{troué}}=\mathsf I_{G,\text{plein}}-\mathsf I_{G,\text{trou}}$$
> $\mathsf I_{G,\text{trou}}$ se prend par rapport au centre $G$ du corps **plein**, donc avec Steiner. La masse du trou est celle du matériau enlevé.
>
> **Exemple.** Disque plein ($M$, $R$, centre $G$), percé d'un trou de rayon $\frac R2$ centré à $\frac R2$ de $G$.
> - Masse enlevée (proportionnelle à l'aire) : $m=\frac M4$.
> - Trou vu de $G$ : $\frac12\cdot\frac M4\left(\frac R2\right)^2+\frac M4\left(\frac R2\right)^2=\frac3{32}MR^2$.
> - Résultat : $I_G=\frac12MR^2-\frac3{32}MR^2=\frac{13}{32}MR^2$, où $M$ est la masse du disque **avant** perçage.
>
> Attention : $G$ n'est plus le centre de masse du corps troué, qui s'est déplacé de $\frac R6$ du côté opposé au trou.

## 5. Corps continus

### 5.1 La recette
1. **Densité** : $\mu=m/L$, $m/A$ ou $m/V$ selon le corps.
2. **Morceau $dm$** : le choisir pour que tous ses points soient à la **même distance** de l'axe, ou pour que son inertie soit déjà connue.
3. **Intégrer** $dI$ sur tout le corps.
4. **Remplacer $\mu$** par la masse à la fin, puis vérifier que $I=\beta mR^2$ avec un $\beta$ plausible.

Éléments de volume : $dm=\mu\,dx\,dy\,dz=\mu\,\rho\,d\rho\,d\phi\,dz=\mu\,r^2\sin\theta\,dr\,d\theta\,d\phi$.

![[phys101_ch07_inertie_tranches.png|900]]

### 5.2 Les calculs à savoir refaire

> [!example] Barre fine
> $I_G=\int_{-L/2}^{L/2}x^2\,\frac mL\,dx=\frac mL\left[\frac{x^3}3\right]_{-L/2}^{L/2}=\frac1{12}mL^2$
>
> Depuis le bout, seules les bornes changent : $\int_0^Lx^2\,\frac mL\,dx=\frac13mL^2$. Même résultat qu'avec Steiner.

> [!example] Disque ou cylindre plein, par anneaux
> L'anneau de rayon $\rho$ a une aire $2\pi\rho\,d\rho$, donc $dm=\frac{m}{\pi R^2}2\pi\rho\,d\rho=\frac{2m}{R^2}\rho\,d\rho$ :
> $$I=\int_0^R\rho^2\,\frac{2m}{R^2}\rho\,d\rho=\frac{2m}{R^2}\cdot\frac{R^4}4=\frac12mR^2$$
> Tube épais, de $R_1$ à $R_2$ : même calcul, $I=\frac12m(R_1^2+R_2^2)$. Attention, c'est bien un **plus**.

> [!example] Triangle uniforme ($-L\le x\le0$, $0\le y\le L+x$)
> $\mu=2m/L^2$. À $x$ fixé, la bande a pour hauteur $L+x$, donc $dm=\mu(L+x)\,dx$ :
> $$I_y=\mu\int_{-L}^0x^2(L+x)\,dx=\mu\frac{L^4}{12}=\frac16mL^2$$

> [!example] Boule pleine, deux méthodes
> **En sphériques** : la distance à l'axe $z$ vérifie $x^2+y^2=r^2\sin^2\theta$, donc
> $$I_z=\mu\int_0^Rr^4dr\int_0^{2\pi}d\phi\int_0^\pi\sin^3\theta\,d\theta=\mu\cdot\frac{R^5}5\cdot2\pi\cdot\frac43=\frac8{15}\pi\mu R^5$$
> Avec $m=\frac43\pi\mu R^3$ : $I_z=\frac25mR^2$. La primitive $\int\sin^3\theta\,d\theta=-\frac34\cos\theta+\frac1{12}\cos3\theta$ est fournie à l'examen.
>
> **Par disques** : à la hauteur $z$, un disque de rayon$^2$ $R^2-z^2$ et d'inertie $\frac12(R^2-z^2)\,dm$ :
> $$I_z=\frac{\mu\pi}2\int_{-R}^R(R^2-z^2)^2dz=\frac{\mu\pi}2\cdot\frac{16}{15}R^5=\frac8{15}\pi\mu R^5$$

> [!example] Sphère creuse, sans intégrale
> Par symétrie $I_x=I_y=I_z=I$. On additionne les trois :
> $$3I=\sum m_\alpha\left[(y^2+z^2)+(x^2+z^2)+(x^2+y^2)\right]=2\sum m_\alpha r_\alpha^2=2mR^2\quad\Rightarrow\quad I=\frac23mR^2$$

> [!example] Cône plein, axe de symétrie
> Sommet à l'origine : à la hauteur $z$, disque de rayon $r=\frac{Rz}h$, $dm=\mu\pi r^2dz$ et $dI=\frac12r^2dm$ :
> $$I_\parallel=\frac{\mu\pi}2\frac{R^4}{h^4}\int_0^hz^4dz=\frac{\mu\pi R^4h}{10}\quad\text{et}\quad m=\frac{\mu\pi R^2h}3\quad\Rightarrow\quad I_\parallel=\frac3{10}mR^2$$

> [!example] Cylindre, axe transversal passant par $G$
> **Plaque plate** : si toute la masse est dans le plan $xy$, alors $I_z=I_x+I_y$, car $x^2+y^2$ est la somme des deux carrés. Pour un disque mince, $I_x=I_y$, donc $I_x=\frac12\cdot\frac12mR^2=\frac14mR^2$.
>
> Le cylindre est un empilement de disques, et chacun est à la distance $z$ de l'axe (Steiner) :
> $$I_\perp=\int\left(\tfrac14R^2+z^2\right)dm=\tfrac14mR^2+\tfrac1{12}mL^2$$

### 5.3 Tableau récapitulatif

| Corps | Axe | Inertie | Au formulaire d'examen ? |
| :--- | :--- | :---: | :---: |
| Barre fine $L$ | par $G$, perpendiculaire | $\frac1{12}mL^2$ | oui |
| Barre fine $L$ | par un bout | $\frac13mL^2$ | non (Steiner) |
| Anneau, cylindre creux mince | axe de symétrie | $mR^2$ | non |
| Disque, cylindre plein | axe de symétrie | $\frac12mR^2$ | oui |
| Cylindre plein | par $G$, transversal | $\frac14mR^2+\frac1{12}mL^2$ | oui |
| Disque mince | un diamètre | $\frac14mR^2$ | oui (cylindre avec $L=0$) |
| Parallélépipède $a,b,c$ | par $G$, parallèle à $a$ | $\frac1{12}m(b^2+c^2)$ | oui |
| Sphère creuse | par le centre | $\frac23mR^2$ | oui |
| Boule pleine | par le centre | $\frac25mR^2$ | oui |
| Cône plein | axe de symétrie | $\frac3{10}mR^2$ | oui |
| Cône plein | par le **sommet**, transversal | $\frac35m\left(\frac{R^2}4+h^2\right)$ | oui |

Pour le cône, le formulaire donne les valeurs **au sommet**, pas en $G$.

### 5.4 Quelle inertie utiliser dans un exercice ?

| Situation | Inertie | Équations |
| :--- | :---: | :--- |
| Point fixe $O$ (pendule, poulie) | $I_O$ | $I_O\ddot\theta=M_O$ et $T=\frac12I_O\omega^2$ |
| Corps libre, ou en cas de doute | $I_G$ | $I_G\ddot\theta=M_G$ et $T=\frac12Mv_G^2+\frac12I_G\omega^2$ |
| Roulement sans glissement, contact $C$ | $I_C$ | $T=\frac12I_C\omega^2$ (car $\vec v_C=\vec0$) |

> [!warning] Les pièges classiques
> - **Compter la translation deux fois.** $\frac12Mv_G^2+\frac12I_O\omega^2$ est faux : $I_O$ contient déjà $Md^2$. C'est $I_G$ avec $v_G$, **ou** $I_O$ tout seul.
> - **Appliquer Steiner sans partir de $G$.**
> - **Utiliser la masse totale** dans le Steiner d'un seul morceau.
> - **Oublier l'inertie propre** d'un disque soudé en le traitant comme un point.
> - **Confondre rayon et diamètre**, ou $L$ et $\frac L2$, dans $d$.

### 5.5 Teste-toi
1. On double la longueur d'un cylindre plein sans changer $m$ ni $R$. Que devient l'inertie autour de son axe de symétrie ?
2. Barre $M$, $L$ : inertie autour d'un axe perpendiculaire situé à $\frac L4$ d'une extrémité ?
3. Boule pleine : inertie autour d'un axe tangent à sa surface ?
4. Barre $M$, $L$, avec un disque de masse $M$ et de rayon $\frac L4$ soudé au bout (centre à la distance $L$ de $O$, dans le plan d'oscillation). $I_O$ ?
5. Un disque plein roule sans glisser. Quelle part de son énergie cinétique est de la rotation autour de $G$ ?

> [!success]- Réponses
> 1. Rien, elle reste $\frac12mR^2$ : la distance à l'axe n'a pas changé.
> 2. L'axe est à $d=\frac L2-\frac L4=\frac L4$ de $G$ : $\frac1{12}ML^2+\frac1{16}ML^2=\frac7{48}ML^2$.
> 3. $\frac25mR^2+mR^2=\frac75mR^2$.
> 4. $\frac13ML^2+\frac12M\frac{L^2}{16}+ML^2=\frac{131}{96}ML^2$.
> 5. $\dfrac{\frac12\cdot\frac12mR^2\omega^2}{\frac12\cdot\frac32mR^2\omega^2}=\frac13$.

## 6. Énergie cinétique
$$T=\tfrac12Mv_G^2+\tfrac12\vec\omega\cdot\mathsf I_G\vec\omega$$
$$T=\tfrac12Mv_A^2+M\vec v_A\cdot(\vec\omega\wedge\vec{AG})+\tfrac12\vec\omega\cdot\mathsf I_A\vec\omega\quad(A\text{ quelconque du solide})$$

## 7. Exemple : cylindre sur plan incliné (angle $\alpha$, roulement sans glissement)
$O$ = point de contact, $I_O=\frac12mR^2+mR^2=\frac32mR^2$. Seul le poids a un moment : $mgR\sin\alpha$. Donc
$$\tfrac32mR^2\,\ddot\theta=mgR\sin\alpha\Rightarrow\boxed{\ddot\theta=\frac{2g\sin\alpha}{3R}}$$

## 8. Dynamique au centre de masse
$$M\dot{\vec v}_G=\sum\vec F^{ext}\qquad\dot{\vec L}_G=\vec M_G^{ext}\qquad\vec L_G=\mathsf I_G\vec\omega$$
$\dot{\vec L}_G=\vec M_G$ est vrai même si $G$ accélère (car $\sum m_\alpha\vec{GP}_\alpha=0$, donc $\vec L_O=M\vec{OG}\wedge\vec v_G+\vec L_G$).

## 9. Transferts (point $A$ quelconque)
$$\vec L_A=\vec L_O+\vec{AO}\wedge M\vec v_G\qquad\vec M_A=\vec M_O+\vec{AO}\wedge\sum\vec F$$
$$\dot{\vec L}_A=\vec M_A^{ext}-\vec v_A\wedge M\vec v_G\qquad\vec L_A=\vec{AG}\wedge M\vec v_A+\mathsf I_A\vec\omega$$
