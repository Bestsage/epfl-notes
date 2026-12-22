---
title: "MSE-101 — Matériaux : De la chimie aux propriétés (Semaines 1 à 8)"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-8"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/cours
  - theme/cristallographie
  - theme/proprietes-mecaniques
  - theme/rupture-fatigue
  - theme/thermodynamique
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo & Pièges]] · [[Exos_Partie_I_Structure_Cristallo_Polymeres|Exos Partie I]] · [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo|Exos Parties II–III]]

# MSE 101 : Matériaux — De la chimie aux propriétés (Semaines 1 à 8)

> [!abstract] Objectif de cette note
> Ce document condense toute la **théorie brute** des semaines 1 à 8 du cours d'Introduction à la Science des Matériaux :
> - **Partie I (Semaines 1 à 4)** : De l'atome à la structure des matériaux (Structure atomique, liaisons, cristallographie, défauts, métaux, céramiques, polymères).
> - **Partie II (Semaines 5 à 8.1)** : Propriétés mécaniques (Élasticité linéaire, plasticité, dureté, ténacité, mécanique de la rupture, fatigue, usure et étude de cas).
> - **Partie III (Semaine 8.2)** : Introduction à la thermodynamique chimique (Énergie interne, enthalpie de réaction et d'origine des liaisons).

---

## Table des matières
1. [[#1. Introduction et Structure Atomique (Semaine 1)]]
2. [[#2. Liaisons Chimiques et Potentiel Interatomique (Semaine 2)]]
3. [[#3. Cristallographie, Défauts et Alliages Métalliques (Semaines 3 & 4.1)]]
4. [[#4. Structure des Céramiques et des Polymères (Semaine 4.2)]]
5. [[#5. Élasticité Linéaire (Semaine 5)]]
6. [[#6. Plasticité, Durcissement et Dureté (Semaine 6)]]
7. [[#7. Ténacité et Mécanique de la Rupture (Semaine 7.1)]]
8. [[#8. Fatigue, Usure et Étude de Cas (Semaines 7.2 & 8.1)]]
9. [[#9. Introduction à la Thermodynamique et Enthalpie (Semaine 8.2)]]
10. [[#10. Formulaire Brut & Ordres de Grandeur]]

---

# PARTIE I : De l'atome à la structure des matériaux

## 1. Introduction et Structure Atomique (Semaine 1)

### 1.1 Les grandes classes de matériaux
| Classe | Liaisons chimiques | Propriétés générales | Exemples |
| :--- | :--- | :--- | :--- |
| **Métaux et alliages** | Métallique | Ductiles, tenaces, bons conducteurs électriques et thermiques, opaques, densité moyenne à élevée. | $\text{Fe}$, Aciers, $\text{Al}$, $\text{Cu}$, $\text{Ti}$, $\text{Mg}$ |
| **Céramiques et verres** | Ionique et/ou Covalente | Durs, très rigides (grand $E$), fragiles (faible $K_{Ic}$), réfractaires (haut $T_f$), isolants électriques/thermiques. | $\text{Al}_2\text{O}_3$, $\text{SiC}$, $\text{ZrO}_2$, Silice ($\text{SiO}_2$) |
| **Polymères et élastomères** | Covalente (intra-chaîne) + Van der Waals / H (inter-chaînes) | Faible densité, faible rigidité ($E$), sensibles à la température (faible $T_f$ ou $T_g$), isolants, grande déformabilité. | $\text{PE}$, $\text{PP}$, $\text{PVC}$, Époxy, Caoutchouc |
| **Composites** | Combinaison (Matrice + Renfort) | Propriétés sur mesure : haute rigidité et résistance spécifiques ($E/\rho$, $\sigma_m/\rho$), meilleure ténacité que les céramiques seules. | $\text{CFRP}$ (Carbone/Époxy), $\text{GFRP}$ (Verre/Polyester) |

### 1.2 Constituants de l'atome et unités
- **Numéro atomique $Z$** : Nombre de protons dans le noyau ($=$ nombre d'électrons dans un atome neutre).
- **Nombre de masse $A$** : Nombre de nucléons ($A = Z + N$, où $N$ est le nombre de neutrons).
- **Isotopes** : Atomes ayant le même $Z$ mais un nombre de neutrons $N$ différent (même comportement chimique, masse différente).
- **Unité de masse atomique ($\text{uma}$ ou $\text{u}$)** : $\frac{1}{12}$ de la masse d'un atome de carbone $\text{}^{12}\text{C}$.
- **Nombre d'Avogadro $N_A$** :
  $$N_A = 6.022 \times 10^{23} \text{ mol}^{-1} \quad \implies \quad 1 \text{ u} = \frac{1}{N_A} \text{ g} = 1.66 \times 10^{-27} \text{ kg}$$

### 1.3 Structure électronique et nombres quantiques
Les électrons occupent des **orbitales atomiques** définies par 4 nombres quantiques :
1. **Nombre quantique principal $n \in \{1, 2, 3, \dots\}$** : Définit la couche électronique et le niveau d'énergie principal (pour l'hydrogène : $E_n = -\frac{13.6 \text{ eV}}{n^2}$).
2. **Nombre quantique secondaire (azimutal) $l \in \{0, 1, \dots, n-1\}$** : Définit la sous-couche et la géométrie de l'orbitale :
   - $l = 0 \implies s$ (sphérique, $1$ case quantique, max $2\text{ e}^-$)
   - $l = 1 \implies p$ (lobes directionnels selon $x, y, z$, $3$ cases, max $6\text{ e}^-$)
   - $l = 2 \implies d$ ($5$ cases, max $10\text{ e}^-$)
   - $l = 3 \implies f$ ($7$ cases, max $14\text{ e}^-$)
3. **Nombre quantique magnétique $m_l \in \{-l, \dots, +l\}$** : Définit l'orientation spatiale de l'orbitale ($2l+1$ valeurs possibles).
4. **Nombre quantique de spin $m_s \in \{-\frac{1}{2}, +\frac{1}{2}\}$** : Moment cinétique intrinsèque de l'électron.

> [!important] Règles de remplissage électronique
> - **Principe d'exclusion de Pauli** : Deux électrons d'un même atome ne peuvent pas avoir leurs 4 nombres quantiques identiques (max $2\text{ e}^-$ de spins opposés par case quantique).
> - **Règle de Klechkowski** : Remplissage par ordre croissant de $(n + l)$, et à $(n+l)$ égal, par ordre croissant de $n$ ($1s \to 2s \to 2p \to 3s \to 3p \to 4s \to 3d \to 4p \dots$).
> - **Règle de Hund** : Dans une même sous-couche, les électrons occupent un maximum d'orbitales avec des spins parallèles avant de s'apparier.
> - **Électrons de valence** : Électrons de la couche externe (déterminent les liaisons chimiques et la réactivité). Règle de l'octet : stabilité maximale avec sous-couches externes saturées ($ns^2 np^6$, configuration des gaz rares).

### 1.4 Tableau périodique et tendances périodiques
- **Électronégativité $\chi$ (échelle de Pauling, de $0.7$ à $4.0$)** : Capacité d'un atome à attirer les électrons de liaison vers lui.
  - *Dans une période (gauche $\to$ droite)* : $Z$ augmente, les électrons s'ajoutent sur la même couche $\implies$ le **rayon atomique diminue**, l'**énergie d'ionisation augmente**, l'**électronégativité $\chi$ augmente**.
  - *Dans une colonne (haut $\to$ bas)* : $n$ augmente (ajout de couches) $\implies$ le **rayon atomique augmente**, l'**énergie d'ionisation diminue**, l'**électronégativité $\chi$ diminue**.
- **Éléments électropositifs (Métaux)** : Faible $\chi$ (gauche/centre du tableau), cèdent facilement leurs électrons de valence pour former des cations.
- **Éléments électronégatifs (Non-métaux)** : Forte $\chi$ (haut/droite du tableau), captent ou partagent des électrons.

---

## 2. Liaisons Chimiques et Potentiel Interatomique (Semaine 2)

### 2.1 Potentiel d'interaction entre deux atomes
Lorsque deux atomes se rapprochent à une distance interatomique $r$, ils sont soumis à deux forces opposées :
- Une **force d'attraction** $F_{att}(r) > 0$ à longue portée (dépendant du type de liaison chimique).
- Une **force de répulsion** $F_{rep}(r) < 0$ à très courte portée (interpénétration des nuages électroniques des couches internes, principe d'exclusion de Pauli).

L'énergie potentielle d'interaction $U(r)$ (en prenant $U(\infty) = 0$) s'écrit sous la forme générale (potentiel de Mie / Lennard-Jones) :
$$U(r) = U_{att}(r) + U_{rep}(r) = -\frac{A}{r^m} + \frac{B}{r^n} \quad \text{avec } n > m$$
*(Pour Lennard-Jones : $m = 6$, $n = 12$ ; pour une liaison ionique : $m = 1$, $n \approx 9\text{--}12$).*

La force entre les deux atomes dérive du potentiel :
$$F(r) = -\frac{dU(r)}{dr} = -\frac{m A}{r^{m+1}} + \frac{n B}{r^{n+1}}$$

> [!important] Paramètres fondamentaux à l'équilibre ($T = 0\text{ K}$)
> 1. **Distance d'équilibre $r_0$** : Distance pour laquelle la force nette est nulle et l'énergie potentielle est minimale :
>    $$F(r_0) = -\left.\frac{dU}{dr}\right|_{r=r_0} = 0$$
> 2. **Énergie de liaison $E_L$ (ou profondeur du puits $U_0$)** : Énergie à fournir pour séparer complètement les deux atomes :
>    $$E_L = -U(r_0) = |U_0|$$
> 3. **Raideur de la liaison $S_0$** : Courbure du puits de potentiel en $r_0$, directement liée au **module de Young $E$** :
>    $$S_0 = \left.\frac{dF}{dr}\right|_{r=r_0} = \left.\frac{d^2U}{dr^2}\right|_{r=r_0} \quad \implies \quad E \propto \frac{S_0}{r_0} = \frac{1}{r_0}\left.\frac{d^2U}{dr^2}\right|_{r=r_0}$$
> 4. **Dilatation thermique $\alpha$** : Due à l'**asymétrie** de la courbe $U(r)$ (la branche répulsive $r < r_0$ est beaucoup plus raide que la branche attractive $r > r_0$). Lorsque la température $T$ augmente, l'énergie thermique $k_B T$ fait vibrer les atomes entre $r_{min}$ et $r_{max}$, et la position moyenne $r_{moy}(T) > r_0$ augmente. Plus le puits est profond et symétrique (grand $E_L$), plus $\alpha$ est faible et $T_f$ est élevé.

![[mse101_potentiel_interatomique.png]]

### 2.2 Les liaisons fortes (primaires : $E_L \approx 100 \text{ à } 1000\text{ kJ/mol}$, soit $1 \text{ à } 10\text{ eV/atome}$)

#### A. Liaison Ionique
- **Principe** : Transfert complet d'électrons de valence d'un métal (électropositif, devient cation) vers un non-métal (électronégatif, devient anion) lorsque la différence d'électronégativité $\Delta \chi$ est grande ($\Delta \chi \gtrsim 1.7$).
- **Énergie d'attraction coulombienne** :
  $$U_{att}(r) = -\frac{A_M \cdot |z_1 z_2| e^2}{4\pi \varepsilon_0 r}$$
  où $z_1, z_2$ sont les valences des ions, $e = 1.6 \times 10^{-19}\text{ C}$, $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$, et $A_M$ est la **constante de Madelung** (dépend de la géométrie du réseau cristallin).
- **Caractère** : **Non-directionnelle** (le champ électrostatique est isotrope). Les ions cherchent à s'entourer du maximum d'ions de signe opposé tout en respectant la neutralité électrique et l'encombrement stérique.

#### B. Liaison Covalente
- **Principe** : Mise en commun d'une ou plusieurs paires d'électrons de valence entre atomes à forte électronégativité et $\Delta \chi$ faible ou nul (ex : $\text{C}-\text{C}$, $\text{Si}-\text{Si}$, $\text{C}-\text{H}$). Recouvrement des orbitales atomiques.
- **Caractère** : **Fortement directionnelle** (angles de liaison fixes imposés par l'hybridation des orbitales).
  - *Hybridation $sp^3$* (ex : Diamant, méthane $\text{CH}_4$, chaîne polyéthylène) : $4$ liaisons simples $\sigma$ pointant vers les sommets d'un tétraèdre régulier (angle de $109.5^\circ$).
  - *Hybridation $sp^2$* (ex : Graphite, éthylène) : $3$ liaisons coplanaires à $120^\circ$ + $1$ orbitale $p$ perpendiculaire (liaison $\pi$ délocalisée).
- **Liaison iono-covalente (mixte)** : La plupart des céramiques ont un caractère partiellement ionique et partiellement covalent. La fraction ionique $f_{ionique}$ est donnée par la formule de Pauling :
  $$f_{ionique} = 1 - \exp\left[-\frac{1}{4}(\chi_A - \chi_B)^2\right]$$

#### C. Liaison Métallique
- **Principe** : Les atomes métalliques (faible $\chi$, peu d'électrons de valence) mettent en commun leurs électrons de valence dans un "gaz" ou une **"mer d'électrons" délocalisés** qui baigne un réseau d'ions positifs (cœurs ioniques).
- **Caractère** : **Non-directionnelle**. Permet des empilements atomiques très compacts, une excellente conductivité électrique/thermique et une grande ductilité (les plans atomiques peuvent glisser sans rompre la liaison globale).

### 2.3 Les liaisons faibles (secondaires : $E_L \approx 1 \text{ à } 40\text{ kJ/mol}$, soit $0.01 \text{ à } 0.4\text{ eV}$)
- **Forces de Van der Waals** ($U_{att} \propto -1/r^6$) : Attractions électrostatiques à courte portée entre dipôles électriques :
  1. *Forces de London (dipôle induit - dipôle induit)* : Fluctuations quantiques instantanées du nuage électronique (présentes dans toutes les molécules, ex : entre chaînes de polyéthylène $\text{PE}$, gaz rares).
  2. *Forces de Debye (dipôle permanent - dipôle induit)*.
  3. *Forces de Keesom (dipôle permanent - dipôle permanent)* : Entre molécules polaires asymétriques (ex : $\text{PVC}$ avec la liaison polaire $\text{C}-\text{Cl}$).
- **Liaison Hydrogène (Pont H)** : Cas particulier fort d'interaction dipolaire ($E_L \approx 10\text{--}40\text{ kJ/mol}$) lorsqu'un atome d'hydrogène $\text{H}$, lié de façon covalente à un atome très électronégatif ($\text{O}, \text{N}, \text{F}$), interagit avec le doublet non-liant d'un autre atome $\text{O}, \text{N}$ ou $\text{F}$ voisin (ex : eau $\text{H}_2\text{O}$, Polyamide / Nylon, Kevlar, cellulose).

---

## 3. Cristallographie, Défauts et Alliages Métalliques (Semaines 3 & 4.1)

### 3.1 État cristallin vs État amorphe
- **Cristal** : Ordre périodique à longue distance. Fond à une température franche $T_f$ avec une discontinuité du volume spécifique $V_s$ (chaleur latente de fusion).
- **Solide amorphe (verre)** : Ordre à courte distance uniquement (structure de liquide figé). Obtenu par refroidissement rapide (trempe) ou si la structure moléculaire est trop complexe/encombrée pour cristalliser. Pas de $T_f$, mais une **température de transition vitreuse $T_g$** (changement de pente dans la courbe $V_s(T)$, passage de l'état caoutchoutique/visqueux à l'état vitreux rigide).

### 3.2 Les structures cristallines des métaux
Un cristal est défini par un **réseau** (ensemble périodique de nœuds) + un **motif** (atomes associés à chaque nœud). La **maille élémentaire** est le plus petit volume qui reproduit tout le cristal par translation.
- **Coordinence (nombre de coordination $Z_c$)** : Nombre de plus proches voisins en contact direct avec un atome donné.
- **Compacité (Facteur d'empilement atomique, APF)** : Fraction du volume de la maille occupée par les atomes (assimilés à des sphères dures de rayon $R$) :
  $$C = \frac{N \cdot V_{atome}}{V_{maille}} = \frac{N \cdot \frac{4}{3}\pi R^3}{V_{maille}}$$
- **Masse volumique théorique $\rho$** :
  $$\rho = \frac{N \cdot M}{V_{maille} \cdot N_A}$$
  où $N$ est le nombre d'atomes contenus en propre dans la maille et $M$ est la masse molaire de l'élément.

| Structure | Atomes par maille ($N$) | Relation paramètre $a$ / Rayon $R$ | Direction de contact | Coordinence | Compacité ($C$) | Empilement des plans denses | Exemples |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| **Cubique Simple (CS)** | $8 \times \frac{1}{8} = 1$ | $a = 2R$ | Arête du cube | $6$ | $\frac{\pi}{6} \approx 0.52$ | AAAA... | Polonium ($\text{Po}$) |
| **Cubique Centré (CC / BCC)** | $8 \times \frac{1}{8} + 1 = 2$ | $a\sqrt{3} = 4R \implies a = \frac{4R}{\sqrt{3}}$ | Grande diagonale du cube | $8$ | $\frac{\pi\sqrt{3}}{8} \approx 0.68$ | Non-compact | $\text{Fe}_\alpha$ ($<912^\circ\text{C}$), $\text{Cr}$, $\text{W}$, $\text{Mo}$, $\text{V}$, $\text{Na}$ |
| **Cubique à Faces Centrées (CFC / FCC)** | $8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ | $a\sqrt{2} = 4R \implies a = 2\sqrt{2}R$ | Diagonale d'une face | $12$ | $\frac{\pi}{3\sqrt{2}} \approx 0.74$ | ABCABC... | $\text{Al}$, $\text{Cu}$, $\text{Ni}$, $\text{Au}$, $\text{Ag}$, $\text{Pb}$, $\text{Fe}_\gamma$ |
| **Hexagonal Compact (HC / HCP)** | $12 \times \frac{1}{6} + 2 \times \frac{1}{2} + 3 = 6$ *(maille triple)* | $a = 2R$ et $\frac{c}{a} = \sqrt{\frac{8}{3}} \approx 1.633$ | Dans le plan de base | $12$ | $\frac{\pi}{3\sqrt{2}} \approx 0.74$ | ABAB... | $\text{Mg}$, $\text{Zn}$, $\text{Ti}_\alpha$, $\text{Co}$, $\text{Cd}$, $\text{Be}$ |

> [!tip] Volume de la maille hexagonale (HC)
> L'aire de l'hexagone de base (composé de $6$ triangles équilatéraux de côté $a$) vaut $A_{base} = 6 \times \frac{\sqrt{3}}{4}a^2 = \frac{3\sqrt{3}}{2}a^2$. Le volume de la maille HC contenant $N = 6$ atomes est donc :
> $$V_{maille, HC} = \frac{3\sqrt{3}}{2} a^2 c$$
> *(Si on utilise la maille élémentaire losange à $N = 2$ atomes, son volume est $\frac{\sqrt{3}}{2}a^2 c$).*

![[mse101_structures_cristallines.png]]

### 3.3 Sites interstitiels
Les espaces vides entre les sphères atomiques forment des **sites interstitiels** :
- **Site tétraédrique (T)** : Entouré de $4$ atomes (coordinence $4$). Rayon maximal d'un atome en insertion sans déformer le réseau : $r_i / R = 0.225$ (dans CFC/HC) et $0.291$ (dans CC).
- **Site octaédrique (O)** : Entouré de $6$ atomes (coordinence $6$). Rayon maximal : $r_i / R = 0.414$ (dans CFC/HC) et $0.155$ (dans CC, site octaédrique irrégulier/aplati).
- *Dans la maille CFC ($N=4$)* : il y a **$4$ sites octaédriques** ($1$ au centre du cube $+ 12 \times \frac{1}{4}$ au milieu des arêtes) et **$8$ sites tétraédriques** (au centre des $8$ petits cubes d'arête $a/2$).
- *Dans la maille CC ($N=2$)* : bien que la compacité globale soit plus faible ($0.68 < 0.74$), les sites sont plus nombreux mais plus petits ($6$ sites octaédriques et $12$ sites tétraédriques par maille), ce qui explique pourquoi le carbone est beaucoup plus soluble dans le $\text{Fe}_\gamma$ (CFC, austénite) que dans le $\text{Fe}_\alpha$ (CC, ferrite).

### 3.4 Défauts cristallins et Alliages métalliques
1. **Défauts ponctuels (Dimension 0)** :
   - **Lacune** : Nœud du réseau inoccupé. Concentration d'équilibre thermodynamique croissante avec $T$ : $N_v = N \exp\left(-\frac{Q_v}{k_B T}\right)$ (indispensable à la diffusion atomique).
   - **Auto-interstitiel** : Atome du cristal placé dans un site interstitiel (forte distorsion).
   - **Atome étranger (soluté)** : Forme une **solution solide** dans la matrice (solvant) :
     - *Solution solide d'insertion (interstitielle)* : Petits atomes ($\text{H}, \text{C}, \text{N}, \text{O}, \text{B}$) dans les sites interstitiels.
     - *Solution solide de substitution* : L'atome étranger remplace un atome du réseau. La solubilité est totale (miscibilité complète) si les **règles de Hume-Rothery** sont respectées :
       1. Différence de rayon atomique $\Delta R = \frac{|R_A - R_B|}{R_A} < 15\%$.
       2. Même structure cristalline pour les deux métaux purs.
       3. Électronégativités proches ($\Delta \chi \approx 0$, sinon formation de composés intermétalliques).
       4. Même valence.
2. **Défauts linéaires (Dimension 1) — Les Dislocations** :
   - Demi-plan atomique supplémentaire (dislocation **coin**, ligne de dislocation $\perp$ au vecteur de Burgers $\vec{b}$) ou cisaillement hélicoïdal d'une rampe atomique (dislocation **vis**, ligne $\parallel \vec{b}$).
   - **Vecteur de Burgers $\vec{b}$** : Défaut de fermeture du circuit de Burgers autour de la ligne de dislocation. Sa norme correspond à la distance interatomique dans la direction dense de glissement.
3. **Défauts surfaciques (Dimension 2)** :
   - **Joints de grains** : Interface entre deux cristaux (grains) d'orientations cristallographiques différentes dans un matériau **polycristallin**. Zone désordonnée plus énergétique et chimiquement plus réactive.
   - **Joints de macle**, **défauts d'empilement**, **surfaces libres**.
4. **Défauts volumiques (Dimension 3)** :
   - Pores, microfissures, inclusions étrangères, **précipités** (seconde phase cristalline distincte formée lorsque la limite de solubilité est dépassée).

---

## 4. Structure des Céramiques et des Polymères (Semaine 4.2)

### 4.1 Structure des céramiques
Les céramiques sont des composés inorganiques combinant des éléments métalliques et non-métalliques (oxydes $\text{Al}_2\text{O}_3, \text{ZrO}_2, \text{SiO}_2, \text{MgO}$, carbures $\text{SiC}, \text{WC}$, nitrures $\text{Si}_3\text{N}_4$).
- Dans les céramiques **ioniques** ($A_m X_n$), la structure cristalline est dictée par deux règles :
  1. **La neutralité électrique** globale de la maille.
  2. **Le rapport des rayons ioniques $r_C / r_A$** (le cation $r_C$ ayant perdu ses électrons externes est presque toujours plus petit que l'anion $r_A$). Pour être stable, le cation doit être en contact avec tous ses anions voisins sans que ceux-ci ne se chevauchent :
     - $\frac{r_C}{r_A} \in [0.155, 0.225[ \implies$ Coordinence $3$ (triangulaire)
     - $\frac{r_C}{r_A} \in [0.225, 0.414[ \implies$ Coordinence $4$ (tétraédrique, ex : $\text{ZnS}$ Blende)
     - $\frac{r_C}{r_A} \in [0.414, 0.732[ \implies$ Coordinence $6$ (octaédrique, ex : $\text{NaCl}$, $\text{MgO}$, $\text{FeO}$)
     - $\frac{r_C}{r_A} \in [0.732, 1.0[ \implies$ Coordinence $8$ (cubique, ex : $\text{CsCl}$)
- **Exemples de structures types** :
  - **Type $\text{CsCl}$** : Anions aux sommets d'un cube simple, cation au centre du cube ($a\sqrt{3} = 2(r_C + r_A)$, $N = 1\text{ ion }\text{Cs}^+$ et $1\text{ ion }\text{Cl}^-$ par maille). Attention : ce n'est *pas* un réseau CC car les deux atomes sont de nature différente !
  - **Type $\text{NaCl}$ (Sel gemme)** : Réseau CFC d'anions $\text{Cl}^-$ avec les cations $\text{Na}^+$ occupant **tous** les sites octaédriques ($a = 2(r_C + r_A)$, $N = 4\text{ Na}^+$ et $4\text{ Cl}^-$ par maille).
  - **Silice ($\text{SiO}_2$) et Verres** : Unité de base tétraédrique $\text{SiO}_4^{4-}$ où chaque $\text{Si}$ partage ses $4$ oxygènes avec les tétraèdres voisins. Peut être cristallin (quartz, cristobalite) ou **amorphe (verre de silice)**. L'ajout d'oxydes modificateurs de réseau ($\text{Na}_2\text{O}, \text{CaO}$) coupe des ponts $\text{Si}-\text{O}-\text{Si}$, ce qui abaisse la viscosité et la température de mise en forme (verre sodocalcique).

### 4.2 Structure des polymères (matériaux organiques)
Les polymères sont constitués de **macromolécules** (longues chaînes carbonées covalentes) formées par l'assemblage d'unités de base appelées **monomères** via une réaction de polymérisation :
- **Polymérisation par addition (en chaîne)** : Ouverture d'une double liaison $\text{C}=\text{C}$ à l'aide d'un initiateur radicalaire (sans sous-produit). Ex : Éthylène $\text{CH}_2=\text{CH}_2 \to$ Polyéthylène $(-\text{CH}_2-\text{CH}_2-)_n$.
- **Polymérisation par condensation (par étapes)** : Réaction entre deux groupes fonctionnels avec élimination d'une petite molécule (souvent $\text{H}_2\text{O}$). Ex : Polyamides (Nylon), Polyesters ($\text{PET}$).

> [!important] Masse molaire et Degré de polymérisation ($DP$)
> Si $M_0$ est la masse molaire du motif de répétition ("mère") et $M$ la masse molaire de la chaîne :
> $$DP = \frac{M}{M_0}$$
> Comme les chaînes d'un polymère synthétique n'ont pas toutes exactement la même longueur, on définit une distribution statistique :
> - **Masse molaire moyenne en nombre** : $\bar{M}_n = \sum x_i M_i$ (où $x_i$ est la fraction en nombre de chaînes de masse $M_i$).
> - **Masse molaire moyenne en poids** : $\bar{M}_w = \sum w_i M_i$ (où $w_i$ est la fraction massique).
> - **Indice de polydispersité** : $I_p = \frac{\bar{M}_w}{\bar{M}_n} \ge 1$ ($I_p = 1$ si toutes les chaînes ont exactement la même taille).

#### Architecture et Cristallinité des Polymères
- **Tacticité** (pour un motif $-\text{CH}_2-\text{CHR}-$) :
  - *Isotactique* : Groupe latéral $\text{R}$ toujours du même côté de la chaîne $\implies$ régulier, peut cristalliser.
  - *Syndiotactique* : Groupe $\text{R}$ alterne régulièrement de part et d'autre $\implies$ régulier, peut cristalliser.
  - *Atactique* : Groupe $\text{R}$ placé aléatoirement $\implies$ désordonné, **100% amorphe** (ex : Polystyrène $\text{PS}$ standard, $\text{PMMA}$, $\text{PVC}$).
- **Semi-cristallinité** : Un polymère n'est jamais $100\%$ cristallin (taux de cristallinité typique de $30\%$ à $80\%$). Les chaînes se replient en lamelles cristallines (organisées en **sphérolites**) séparées par des zones amorphes. La cristallinité est favorisée par : des chaînes linéaires simples (ex : $\text{PE}$ haute densité vs $\text{PE}$ basse densité ramifié), régulières (isotactiques) et un refroidissement lent.

#### Les 3 grandes familles de polymères
| Famille | Structure moléculaire | Comportement thermique | Propriétés et Exemples |
| :--- | :--- | :--- | :--- |
| **Thermoplastiques (TP)** | Chaînes **linéaires ou ramifiées**, liées entre elles uniquement par des liaisons secondaires (Van der Waals / H). | **Réversible** : Ramollissent à $T > T_g$ (amorphes) et fondent à $T > T_f$ (semi-cristallins). Recyclables par fusion. | Ductiles ou rigides selon $T$ par rapport à $T_g$. Ex : $\text{PE}$, $\text{PP}$, $\text{PS}$, $\text{PVC}$, $\text{PET}$, $\text{PA}$ (Nylon), $\text{PC}$, $\text{PMMA}$. |
| **Thermodurcissables (TD)** | Réseau tridimensionnel **fortement réticulé** ($10\%$ à $50\%$ des mères sont reliés par des ponts **covalents**). | **Irréversible** : Ne fondent pas ! Si on chauffe trop, ils se dégradent chimiquement (pyrolyse/carbonisation). | Rigides, plus durs, fragiles, bonne tenue thermique et chimique. Ex : Résines Époxy, Polyesters insaturés, Phénoplastes (Bakélite). |
| **Élastomères** | Chaînes linéaires **légèrement réticulées** ($1$ pont covalent tous les $100$ à $500$ mères, ex : vulcanisation au soufre $\text{S}$) et utilisés à **$T > T_g$**. | **Irréversible** (car réticulés par des liaisons covalentes). Deviennent fragiles/vitreux si refroidis sous $T_g$. | Très grande déformation élastique réversible ($\varepsilon > 100\text{--}500\%$), module $E$ très faible ($\sim 1\text{--}10\text{ MPa}$). Ex : Polyisoprène (caoutchouc naturel), Néoprène, Silicone, $\text{SBR}$. |

---

# PARTIE II : Propriétés mécaniques des matériaux

## 5. Élasticité Linéaire (Semaine 5)

### 5.1 Contraintes et déformations (Essai de traction uniaxiale)
Soit une éprouvette de longueur initiale $l_0$ et de section initiale $A_0$ soumise à une force de traction $F$ (sa longueur devient $l$ et sa section instantanée devient $A$) :

> [!important] Contraintes et Déformations : Nominales vs Vraies
> - **Contrainte nominale (conventionnelle / de l'ingénieur)** :
>   $$\sigma_n = \frac{F}{A_0} \quad \text{[en Pa ou MPa = N/mm}^2\text{]}$$
> - **Déformation nominale (conventionnelle)** :
>   $$\varepsilon_n = \frac{l - l_0}{l_0} = \frac{\Delta l}{l_0} \quad \text{[sans unité ou en \%]}$$
> - **Contrainte vraie (réelle)** :
>   $$\sigma_v = \frac{F}{A}$$
> - **Déformation vraie (logarithmique)** :
>   $$\varepsilon_v = \int_{l_0}^{l} \frac{dl'}{l'} = \ln\left(\frac{l}{l_0}\right) = \ln(1 + \varepsilon_n)$$
> - **Conversion en régime plastique (conservation du volume $A \cdot l = A_0 \cdot l_0$)** :
>   $$\frac{A_0}{A} = \frac{l}{l_0} = 1 + \varepsilon_n \quad \implies \quad \sigma_v = \sigma_n (1 + \varepsilon_n)$$
> *(Remarque : En régime élastique linéaire, les déformations sont très petites $\varepsilon \ll 1$, donc $\sigma_v \approx \sigma_n$ et $\varepsilon_v \approx \varepsilon_n$).*

### 5.2 Loi de Hooke et constantes élastiques (Milieu isotrope)
Une déformation élastique est **instantanée et totalement réversible** (les atomes s'écartent légèrement de leur position d'équilibre $r_0$ sans rompre leurs liaisons).

1. **Traction / Compression simple (selon l'axe $z$)** :
   $$\sigma_z = E \cdot \varepsilon_z$$
   où $E$ est le **module de Young** (module d'élasticité longitudinale, en $\text{GPa}$).
2. **Coefficient de Poisson $\nu$** (contraction transversale lors d'un allongement longitudinal) :
   $$\nu = -\frac{\varepsilon_x}{\varepsilon_z} = -\frac{\varepsilon_y}{\varepsilon_z} \implies \varepsilon_x = \varepsilon_y = -\nu \varepsilon_z = -\frac{\nu}{E}\sigma_z$$
   - Variation relative de volume en petites déformations :
     $$\frac{\Delta V}{V_0} \approx \varepsilon_x + \varepsilon_y + \varepsilon_z = \varepsilon_z (1 - 2\nu) = \frac{\sigma_z}{E}(1 - 2\nu)$$
   - Pour un matériau **incompressible** ($\Delta V = 0$), on a $\nu = 0.5$ (cas des élastomères).
   - Valeurs typiques de $\nu$ : Céramiques $\approx 0.2$ ; Métaux $\approx 0.3$ ; Polymères thermoplastiques $\approx 0.4$ ; Élastomères $\approx 0.5$.
3. **Cisaillement pur** :
   $$\tau = \frac{F_{\parallel}}{A_0} = G \cdot \gamma \quad \text{avec } \gamma = \frac{\Delta x}{y_0} = \tan\theta \approx \theta \text{ [rad]}$$
   où $\tau$ est la cission (contrainte de cisaillement), $\gamma$ la déformation de cisaillement et $G$ le **module de cisaillement (ou de rigidité)**.
4. **Compression hydrostatique ($\sigma_x = \sigma_y = \sigma_z = -p$)** :
   $$p = -K \cdot \frac{\Delta V}{V_0}$$
   où $K$ est le **module de compressibilité volumique**.
5. **Relations fondamentales entre $E, G, K$ et $\nu$ (matériau isotrope)** :
   $$G = \frac{E}{2(1 + \nu)} \qquad \text{et} \qquad K = \frac{E}{3(1 - 2\nu)}$$
   *(Pour les métaux où $\nu \approx 0.3$, on a $G \approx \frac{3}{8}E \approx 0.38 E$ et $K \approx 0.83 E$).*
6. **Loi de Hooke généralisée en 3D (axes principaux $x, y, z$)** :
   $$\begin{cases} \varepsilon_x = \frac{1}{E}\left[\sigma_x - \nu(\sigma_y + \sigma_z)\right] \\ \varepsilon_y = \frac{1}{E}\left[\sigma_y - \nu(\sigma_x + \sigma_z)\right] \\ \varepsilon_z = \frac{1}{E}\left[\sigma_z - \nu(\sigma_x + \sigma_y)\right] \end{cases}$$
7. **Densité d'énergie élastique emmagasinée $w_{el}$** (aire sous la droite élastique, en $\text{J/m}^3$) :
   $$w_{el} = \int_0^{\varepsilon} \sigma \, d\varepsilon = \frac{1}{2} \sigma \varepsilon = \frac{1}{2} E \varepsilon^2 = \frac{\sigma^2}{2E}$$

### 5.3 Comportement élastique spécifique des polymères
- **Dépendance à la température $T$ et à la vitesse de sollicitation (Viscoélasticité)** :
  - **$T < T_g$ (État vitreux)** : Les mouvements de segments de chaînes sont figés. Seules les liaisons secondaires Van der Waals s'étirent $\implies E \approx 1 \text{ à } 4\text{ GPa}$, comportement rigide et souvent fragile.
  - **Autour de $T_g$ (Transition vitreuse)** : Chute brutale du module $E$ de $3$ ordres de grandeur ; comportement fortement **viscoélastique** (déformation dépendante du temps : fluage, relaxation).
  - **$T > T_g$ (Plateau caoutchoutique / Élastomères)** : Les chaînes s'agitent librement entre les nœuds de réticulation $\implies E \approx 1 \text{ à } 10\text{ MPa}$.
- **Élasticité entropique des élastomères** : Au repos, les chaînes sont pelotonnées (entropie $S$ maximale). Lorsqu'on tire dessus, on les aligne, ce qui diminue l'entropie ($\Delta S < 0$). D'après la thermodynamique ($F_{el} = \frac{dU}{dl} - T\frac{dS}{dl} \approx -T\frac{dS}{dl}$), la force de rappel est d'origine **entropique** : **le module de Young $E$ d'un élastomère augmente proportionnellement avec la température absolue $T$**, contrairement aux métaux et céramiques dont le module $E$ diminue quand $T$ augmente !

---

## 6. Plasticité, Durcissement et Dureté (Semaine 6)

### 6.1 Courbe de traction élasto-plastique et paramètres mécaniques
Au-delà de la limite d'élasticité, la déformation devient **irréversible (permanente)** : les atomes changent définitivement de voisins par glissement de plans atomiques.
- **Déformation totale** : À tout instant sous contrainte $\sigma$, $\varepsilon_{tot} = \varepsilon_{el} + \varepsilon_{pl} = \frac{\sigma}{E} + \varepsilon_{pl}$. Lors d'une décharge (retour à $\sigma = 0$), le matériau décharge parallèlement à la pente élastique initiale $E$ (recouvrance élastique $\varepsilon_{el} = \sigma / E$) et conserve la déformation permanente $\varepsilon_{pl}$.
- **Grandeurs caractéristiques sur la courbe nominale $\sigma_n(\varepsilon_n)$** :
  1. **Limite d'élasticité $\sigma_e$ (ou $R_e$)** : Contrainte à partir de laquelle apparaît la première déformation plastique. Si la transition est progressive, on définit la **limite d'élasticité conventionnelle à $0.2\%$**, notée **$\sigma_{0.2}$ (ou $R_{p0.2}$)**, correspondant à une déformation plastique résiduelle $\varepsilon_{pl} = 0.002 = 0.2\%$.
  2. **Écrouissage (consolidation)** : Entre $\sigma_e$ et le maximum de la courbe, il faut augmenter la contrainte pour continuer à déformer plastiquement le matériau. Si on décharge à une contrainte $\sigma_1 > \sigma_e$ puis qu'on recharge, la nouvelle limite d'élasticité vaut $\sigma_e' = \sigma_1 > \sigma_e$ (mais la ductilité restante avant rupture diminue).
  3. **Résistance à la traction $\sigma_m$ (ou $R_m$, UTS)** : Contrainte nominale maximale atteinte ($\sigma_{m} = \frac{F_{max}}{A_0}$). Elle marque le début de la **striction** (localisation de la déformation plastique dans une zone qui s'amincit rapidement ; la contrainte vraie $\sigma_v$ continue d'augmenter, mais la section $A$ diminue plus vite que l'écrouissage ne renforce le métal, donc la force $F$ chute).
  4. **Ductilité (allongement à la rupture $\varepsilon_r$ ou $A\%$)** : Déformation plastique permanente finale mesurée après rupture.
  5. **Loi d'écrouissage de Hollomon (en coordonnées vraies)** :
     $$\sigma_v = K \cdot \varepsilon_v^n$$
     où $n$ est le **coefficient d'écrouissage** ($n \in [0.1, 0.5]$ pour les métaux). La condition d'instabilité plastique (critère de Considère $\frac{dF}{dl} = 0 \implies \frac{d\sigma_v}{d\varepsilon_v} = \sigma_v$) montre que **la striction débute exactement lorsque $\varepsilon_v = n$**.

![[mse101_courbe_traction_ecrouissage.png]]

### 6.2 Mécanismes microscopiques de la plasticité dans les cristaux

#### A. Cisaillement théorique vs Rôle des dislocations
- Pour faire glisser simultanément tout un plan atomique rigide sur un autre dans un cristal parfait (modèle de Frenkel), il faudrait vaincre une cission théorique :
  $$\tau_{th} \approx \frac{G}{2\pi} \approx \frac{G}{10} \quad (\text{soit plusieurs GPa !})$$
- Or, expérimentalement, les métaux purs se déforment dès $\tau_c \approx 0.1 \text{ à } 10\text{ MPa}$ ($10^3$ à $10^4$ fois moins).
- **Explication** : Le glissement ne se fait pas en bloc, mais **de proche en proche par le déplacement de dislocations** (analogie du tapis ou de la chenille : on ne rompt qu'une seule rangée de liaisons à la fois).
- La contrainte minimale nécessaire pour déplacer une dislocation dans un réseau parfait est la **contrainte de friction de Peierls-Nabarro $\tau_{PN}$** :
  $$\tau_{PN} \propto G \exp\left(-\frac{2\pi d}{(1-\nu)b}\right)$$
  Pour que $\tau_{PN}$ soit le plus faible possible, le glissement se produit toujours sur les **plans les plus denses** (distance interréticulaire $d$ maximale) et selon les **directions les plus denses** (vecteur de Burgers $b$ minimal). L'ensemble `{plan dense + direction dense}` constitue un **système de glissement**.

#### B. Systèmes de glissement selon la structure cristalline
1. **Métaux CFC ($\text{Al}, \text{Cu}, \text{Au}, \text{Ni}, \text{Fe}_\gamma$)** : $4$ plans denses octaédriques $\times 3$ directions denses $= \mathbf{12}$ **systèmes de glissement très faciles** ($\tau_{PN}$ très faible). Ces métaux sont **intrinsèquement très ductiles**, même à très basse température (pas de transition ductile-fragile).
2. **Métaux CC ($\text{Fe}_\alpha$, aciers ferritiques, $\text{W}, \text{Cr}$)** : Pas de plan d'empilement compact parfait ($12$ à $48$ systèmes moins denses). $\tau_{PN}$ est plus élevée et **dépend fortement de la température** (agitation thermique nécessaire pour aider les dislocations à franchir les cols d'énergie). Conséquence : **présence d'une transition ductile-fragile à basse température** !
3. **Métaux HC ($\text{Mg}, \text{Zn}, \text{Ti}$)** : Seulement $\mathbf{3}$ **systèmes de glissement principaux** (dans le plan basal unique). Or, d'après le critère de Von Mises, il faut au moins $5$ systèmes de glissement indépendants pour accommoder une déformation plastique quelconque d'un polycristal sans créer de fissures aux joints de grains $\implies$ les métaux HC sont **peu ductiles** à température ambiante (sauf si d'autres plans pyramidaux/prismatiques ou le maclage s'activent).
4. **Céramiques (ioniques/covalentes)** : Dans les céramiques covalentes (diamant, $\text{SiC}$), les liaisons très directionnelles rendent $\tau_{PN}$ gigantesque. Dans les céramiques ioniques ($\text{NaCl}, \text{Al}_2\text{O}_3$), le glissement rapproche des ions de même signe (répulsion électrostatique violente), limitant très fortement les systèmes de glissement $\implies$ **aucune plasticité à température ambiante (rupture purement fragile)**.

#### C. Loi de Schmid (Monocristal vs Polycristal)
Soit un monocristal soumis à une contrainte de traction uniaxiale $\sigma$. Sur un plan de glissement dont la normale fait un angle $\phi$ avec l'axe de traction, et selon une direction de glissement faisant un angle $\lambda$ avec l'axe de traction (avec $\phi + \lambda \ge 90^\circ$, et $\phi + \lambda = 90^\circ$ uniquement si l'axe de traction, la normale et la direction de glissement sont coplanaires), la **cission résolue $\tau$** vaut :
$$\tau = \sigma \cos\phi \cos\lambda = \sigma \cdot m$$
où $m = \cos\phi \cos\lambda$ est le **facteur de Schmid** ($m_{max} = 0.5$ lorsque $\phi = \lambda = 45^\circ$).
- Le glissement plastique démarre lorsque $\tau$ atteint la **cission critique résolue $\tau_c$** (propriété intrinsèque du cristal) :
  $$\sigma_e = \frac{\tau_c}{\cos\phi \cos\lambda} \ge 2 \tau_c$$
- *Cas particulier* : Si $\phi = 90^\circ$ (plan parallèle à la traction) ou $\lambda = 90^\circ$ (plan perpendiculaire à la traction), alors $\tau = 0$ : aucun glissement ne peut se produire sur ce système.
- **Dans un polycristal isotrope** (grains orientés dans toutes les directions avec compatibilité des déformations aux joints de grains), le facteur moyen (facteur de Taylor) donne :
  $$\sigma_e \approx 3 \cdot \tau_c$$

### 6.3 Les 4 mécanismes de durcissement des métaux
Puisque la déformation plastique est due au mouvement des dislocations, **durcir un métal (augmenter $\sigma_e$) revient à créer des obstacles au déplacement des dislocations** (au prix, le plus souvent, d'une baisse de la ductilité $\varepsilon_r$) :

| Mécanisme | Principe physique | Loi d'évolution de $\sigma_e$ |
| :--- | :--- | :--- |
| **1. Durcissement par solution solide** | Des atomes étrangers en insertion ou en substitution créent un champ de déformation élastique local (compression ou dilatation) autour d'eux qui interagit avec le champ de contrainte des dislocations et les épingle. | $\Delta \sigma_e \propto G \cdot \varepsilon_{distorsion}^{3/2} \cdot \sqrt{c}$<br>*(où $c$ est la concentration atomique en soluté)* |
| **2. Durcissement par écrouissage (déformation à froid)** | La déformation plastique fait fonctionner les sources de dislocations (Frank-Read) : la densité de dislocations $\rho_d$ (en $\text{m/m}^3 = \text{m}^{-2}$) passe de $10^{10}\text{ m}^{-2}$ (métal recuit) à $10^{16}\text{ m}^{-2}$ (métal très écroui). Elles s'enchevêtrent et se bloquent mutuellement. | $\Delta \sigma_e \propto G b \sqrt{\rho_d}$ |
| **3. Durcissement structural (par précipitation / dispersion)** | De petits précipités d'une seconde phase (ex : $\text{Al}_2\text{Cu}$ dans les alliages d'aluminium série 2000) bloquent les dislocations. Celles-ci doivent soit **cisailler** les petits précipités cohérents, soit **contourner** les précipités incohérents en laissant une boucle (mécanisme d'Orowan). | Contournement d'Orowan :<br>$\Delta \tau_c \approx \frac{G b}{\lambda} \implies \Delta \sigma_e \propto \frac{1}{\lambda}$<br>*(où $\lambda$ est la distance entre précipités)* |
| **4. Affinement de la taille des grains** | Les joints de grains sont des barrières infranchissables pour les dislocations (changement d'orientation cristalline). Les dislocations s'empilent contre le joint de grain ; plus le grain est petit (diamètre moyen $d$), plus l'empilement est court et moins il concentre la contrainte sur le grain voisin. | **Loi de Hall-Petch** :<br>$\sigma_e = \sigma_0 + \dfrac{k_y}{\sqrt{d}}$<br>*(Unique mécanisme qui augmente à la fois $\sigma_e$ ET la ténacité $K_{Ic}$ !)* |

### 6.4 Plasticité des polymères et Essais de Dureté
- **Plasticité des polymères semi-cristallins / thermoplastiques** : Lors de l'étirage au-delà de $\sigma_e$, une striction se forme mais ne rompt pas tout de suite : les chaînes repliées dans les lamelles et les pelotes amorphes se déplient et **s'alignent fortement dans l'axe de traction** (étirage à froid). Cette zone étirée devient beaucoup plus résistante et rigide (liaisons covalentes alignées dans l'axe), forçant la striction à se propager le long de toute l'éprouvette avant la rupture finale.
- **Dureté $H$** : Résistance d'un matériau à la pénétration locale (déformation plastique localisée sous un pénétrateur rigide en diamant ou carbure de tungstène) :
  - **Dureté Vickers ($HV$)** : Pyramide en diamant à base carrée (angle $136^\circ$), $HV = \frac{F \text{ [kgf]}}{S_{empreinte} \text{ [mm}^2\text{]}}$.
  - **Relation fondamentale entre Dureté $H$ (en $\text{MPa}$) et Limite d'élasticité $\sigma_e$ (en $\text{MPa}$)** :
    $$H_{\text{[MPa]}} \approx 3 \cdot \sigma_e \quad \text{(pour les métaux peu écrouissables)}$$
    > [!warning] Attention aux unités avec la dureté Vickers ($HV$) !
    > Les tables donnent souvent $HV$ en $\text{kgf/mm}^2$. Or $1\text{ kgf/mm}^2 = 9.81\text{ N/mm}^2 \approx 10\text{ MPa}$.
    > Par conséquent :
    > $$H_{\text{[MPa]}} \approx 10 \times HV \quad \implies \quad \sigma_{e\text{ [MPa]}} \approx \frac{H_{\text{[MPa]}}}{3} \approx 3.3 \times HV$$

---

## 7. Ténacité et Mécanique de la Rupture (Semaine 7.1)

### 7.1 Concentration de contrainte (Formule d'Inglis)
Tout matériau réel contient de petits défauts (pores, inclusions, rayures de surface, microfissures de soudage). Soit une plaque soumise à une contrainte nominale $\sigma_0$ contenant une fissure elliptique débouchante de longueur $a$ (ou une fissure interne traversante de longueur totale $2a$) et de rayon de courbure $\rho$ en fond d'entaille :
$$\sigma_{max} = \sigma_0 \left(1 + 2\sqrt{\frac{a}{\rho}}\right) \approx 2\sigma_0 \sqrt{\frac{a}{\rho}} \quad \text{(si } a \gg \rho\text{)}$$
Le facteur de concentration de contrainte vaut $K_t = \frac{\sigma_{max}}{\sigma_0} \approx 2\sqrt{\frac{a}{\rho}}$.
- Pour une fissure aiguë où $\rho \to r_0$ (rayon atomique $\sim 0.2\text{ nm}$), $K_t$ devient immense : la contrainte locale $\sigma_{max}$ atteint facilement la contrainte théorique de rupture des liaisons atomiques ($\sigma_{th} \approx \frac{E}{\pi} \approx \frac{E}{10}$) pour une contrainte appliquée $\sigma_0$ très faible.

### 7.2 Approche énergétique de Griffith et d'Irwin-Orowan
Pour qu'une fissure de longueur $a$ (dans une plaque d'épaisseur $B$) puisse se propager d'une longueur $da$, la condition de contrainte locale ($\sigma_{max} \ge \sigma_{th}$) ne suffit pas : il faut aussi que le bilan énergétique global soit favorable ($\frac{dU_{tot}}{da} \le 0$).
1. **Énergie nécessaire pour créer deux nouvelles surfaces libres** (d'aire $dA = B \, da$ chacune) :
   $$dU_S = 2 \gamma_s B \, da \quad \text{(pour un matériau purement fragile)}$$
   où $\gamma_s$ est l'énergie libre de surface (en $\text{J/m}^2$, typiquement $\approx 1 \text{ à } 2\text{ J/m}^2$).
   - Dans un matériau présentant une **plastification locale en fond de fissure** (métaux, polymères), l'avancée de la fissure dissipe un travail plastique $G_p$ par unité de surface rompue ($G_p \approx 10^2 \text{ à } 10^5\text{ J/m}^2 \gg 2\gamma_s$). L'énergie critique de rupture par unité de surface de fissure (**taux critique de restitution d'énergie $G_c$**, en $\text{J/m}^2$) s'écrit :
     $$G_c = 2\gamma_s + G_p$$
2. **Énergie élastique relâchée par le matériau** lors de l'avancée de la fissure :
   En se propageant, la fissure décharge un volume approximativement semi-cylindrique de rayon $\propto a$ de part et d'autre de ses lèvres :
   $$U_{el} = -\frac{\pi \sigma^2 a^2 B}{2E} \quad \implies \quad -\frac{1}{B}\frac{dU_{el}}{da} = G = \frac{\pi \sigma^2 a}{E}$$
   où $G$ est le **taux de restitution d'énergie élastique** (force motrice de propagation de la fissure).
3. **Critère de Griffith-Irwin (Propagation instable lorsque $G \ge G_c$)** :
   $$\frac{\pi \sigma_r^2 a}{E} = G_c \quad \implies \quad \sigma_r = \sqrt{\frac{E \cdot G_c}{\pi a}}$$
   *(Pour une céramique purement fragile où $G_c = 2\gamma_s$, on retrouve la formule historique de Griffith : $\sigma_r = \sqrt{\frac{2 E \gamma_s}{\pi a}}$).*

### 7.3 Facteur d'intensité de contrainte $K_I$ et Ténacité $K_{Ic}$
En mécanique linéaire élastique de la rupture (Mode I = ouverture en traction perpendiculaire au plan de la fissure, le mode le plus sévère), le champ de contrainte à une distance $r$ en avant du front de fissure s'écrit $\sigma(r) = \frac{K_I}{\sqrt{2\pi r}}$, où $K_I$ est le **facteur d'intensité de contrainte** :

> [!important] Loi fondamentale de la Mécanique de la Rupture
> $$K_I = Y \cdot \sigma \sqrt{\pi a} \quad \text{[en MPa}\cdot\text{m}^{1/2}\text{]}$$
> - $\sigma$ : contrainte nominale appliquée loin de la fissure (en $\text{MPa}$).
> - $a$ : longueur d'une fissure débouchante de surface, ou **demi-longueur** d'une fissure interne de longueur totale $2a$ (en $\text{m}$).
> - $Y$ : facteur géométrique sans dimension ($Y = 1$ pour une fissure interne de taille $2a$ dans une plaque infinie ; $Y = 1.12$ pour une fissure débouchante de taille $a$ ; $Y = \frac{2}{\pi} \approx 0.64$ pour une fissure circulaire interne type "penny-shaped crack").
>
> **Critère de rupture brutale** : La fissure se propage de façon catastrophique (à la vitesse du son dans le matériau) dès que :
> $$K_I \ge K_{Ic} \quad \iff \quad \sigma_r = \frac{K_{Ic}}{Y \sqrt{\pi a}} \quad \iff \quad a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y \sigma}\right)^2$$
> où **$K_{Ic}$ est la ténacité du matériau** (propriété intrinsèque, reliée à $G_c$ en contrainte plane par $K_{Ic} = \sqrt{E \cdot G_c}$).

### 7.4 Zone plastique en fond de fissure et comparaison des matériaux
En approchant du fond de fissure ($r \to 0$), la contrainte théorique $\frac{K_I}{\sqrt{2\pi r}}$ dépasse la limite d'élasticité $\sigma_e$ du matériau : il se forme une **zone plastique de rayon $r_p$** en tête de fissure :
$$r_p \approx \frac{1}{2\pi} \left(\frac{K_I}{\sigma_e}\right)^2 \quad \implies \quad \text{à la rupture : } r_{p,c} \approx \frac{1}{2\pi} \left(\frac{K_{Ic}}{\sigma_e}\right)^2$$
- **Dans les métaux ductiles** : $\sigma_e$ est modéré, donc la zone plastique $r_p$ est grande (de l'ordre du $\text{mm}$). Cette plastification **émousse le fond de fissure** (augmente $\rho$, ce qui fait chuter la concentration de contrainte) et dissipe une immense énergie $G_p \implies$ **très haute ténacité $K_{Ic}$** ($20 \text{ à } 200\text{ MPa}\cdot\text{m}^{1/2}$).
- **Compromis Résistance ($\sigma_e$) / Ténacité ($K_{Ic}$)** : Pour un alliage métallique donné, si on le durcit fortement (écrouissage, précipitation) pour augmenter $\sigma_e$, on réduit la taille de la zone plastique $r_p$, ce qui **diminue sa ténacité $K_{Ic}$** !
- **Dans les céramiques** : $\sigma_e$ est gigantesque (pas de mouvement des dislocations), donc $r_p \to 0$ (pas d'émoussement, $G_p \approx 0$, $G_c = 2\gamma_s$) $\implies$ **très faible ténacité $K_{Ic}$** ($0.5 \text{ à } 5\text{ MPa}\cdot\text{m}^{1/2}$).
  - La résistance en traction des céramiques ($\sigma_{r, traction} = \frac{K_{Ic}}{Y\sqrt{\pi a_{max}}}$) dépend uniquement de la taille du plus gros pore/défaut de fabrication $a_{max}$ (statistique de Weibull : un grand volume a une probabilité plus élevée de contenir un gros défaut et casse à une contrainte moyenne plus basse qu'une petite fibre).
  - En **compression**, les fissures se referment et ne se propagent que de biais sous cisaillement : la résistance en compression d'une céramique est **$10 \text{ à } 15$ fois supérieure** à sa résistance en traction ($\sigma_{r, comp} \approx 10\text{--}15 \, \sigma_{r, trac}$).

---

## 8. Fatigue, Usure et Étude de Cas (Semaines 7.2 & 8.1)

### 8.1 Phénomène de Fatigue et Paramètres d'un cycle
La **fatigue** est l'endommagement progressif et la rupture d'une pièce soumise à des **efforts cycliques (variables dans le temps)**, pour des contraintes bien inférieures à $\sigma_m$ et très souvent **inférieures à la limite d'élasticité macroscopique $\sigma_e$** (responsable de $\sim 80\%$ à $90\%$ des ruptures mécaniques en service !).

Pour un chargement sinusoïdal oscillant entre $\sigma_{min}$ et $\sigma_{max}$ (avec la convention $\sigma > 0$ en traction et $\sigma < 0$ en compression) :
- **Étendue de variation de contrainte** : $\Delta \sigma = \sigma_{max} - \sigma_{min}$
- **Amplitude de contrainte** :
  $$\sigma_a = \frac{\Delta \sigma}{2} = \frac{\sigma_{max} - \sigma_{min}}{2}$$
- **Contrainte moyenne** :
  $$\sigma_{moy} = \frac{\sigma_{max} + \sigma_{min}}{2}$$
- **Rapport de charge $R$** :
  $$R = \frac{\sigma_{min}}{\sigma_{max}}$$
  *(Exemples : Cycle purement alterné symétrique $\implies \sigma_{min} = -\sigma_{max} \implies \sigma_{moy} = 0$ et $R = -1$ ; Cycle répété de traction $\implies \sigma_{min} = 0 \implies \sigma_{moy} = \sigma_a = \frac{\sigma_{max}}{2}$ et $R = 0$).*

### 8.2 Les 3 stades de la rupture par fatigue (Faciès de rupture)
1. **Stade I — Amorçage (Initiation)** : Même si $\sigma_{max} < \sigma_e$ globalement, des micro-déformations plastiques irréversibles de cisaillement se produisent localement en **surface** (là où les contraintes sont maximales et les grains moins bridés) ou sur un concentrateur de contrainte (rayure d'usinage, congé trop vif, inclusion, piqûre de corrosion). Le va-et-vient des dislocations crée des bandes de glissement persistantes avec **intrusions et extrusions** qui forment une microfissure initiale à $45^\circ$.
2. **Stade II — Propagation lente et stable** : La fissure s'oriente perpendiculairement à la contrainte principale de traction (Mode I) et avance d'une infime distance ($10^{-6}$ à $10^{-3}\text{ mm}$) à **chaque cycle** par émoussement plastique à l'ouverture puis repliement à la fermeture.
   - *À l'échelle microscopique (MEB)* : On observe des **stries de fatigue** (1 strie = 1 cycle).
   - *À l'échelle macroscopique (œil nu)* : Zone lisse et mate présentant des **lignes d'arrêt (ou lignes de rivage / "beach marks")** concentriques autour du point d'amorçage, correspondant aux changements de régime ou arrêts de la machine en service.
3. **Stade III — Rupture finale brutale** : Lorsque la fissure a réduit la section saine de la pièce au point que la longueur de fissure atteint la taille critique $a_c$ (telle que $K_{I,max} = Y \sigma_{max} \sqrt{\pi a_c} = K_{Ic}$) ou que la section restante plastifie intégralement ($\sigma_{nette} \ge \sigma_m$), la pièce rompt d'un seul coup au dernier cycle (zone d'aspect rugueux/fibreux ou cristallin).

### 8.3 Lois d'endurance (Approche globale : Courbe de Wöhler / S-N)
La **courbe de Wöhler** trace l'amplitude de contrainte $\sigma_a$ (ou $\Delta \sigma$) en fonction du logarithme du nombre de cycles à la rupture $\log(N_f)$ (établie à $\sigma_{moy} = 0$) :

1. **Fatigue oligocyclique (LCF, Low Cycle Fatigue : $N_f < 10^4 \text{ cycles}$)** : La contrainte dépasse $\sigma_e$, il y a déformation plastique macroscopique $\Delta \varepsilon_p$ à chaque cycle. Décrite par la **loi de Coffin-Manson** :
   $$\Delta \varepsilon_p \cdot N_f^\beta = C_2 \quad (\text{avec } \beta \approx 0.5\text{--}0.6)$$
2. **Fatigue à grand nombre de cycles (HCF, High Cycle Fatigue : $N_f > 10^4\text{--}10^5\text{ cycles}$)** : Régime purement élastique macroscopiquement ($\sigma_{max} < \sigma_e$). La partie décroissante de la courbe de Wöhler suit la **loi de Basquin** :
   $$\Delta \sigma \cdot N_f^a = C_1 \quad \iff \quad \sigma_a \cdot N_f^a = C_1' \quad (\text{avec } a \approx 0.05 \text{ à } 0.12)$$
3. **Limite d'endurance $\sigma_D$** :
   - Pour les **aciers ferritiques (CC)** et alliages de titane, la courbe de Wöhler présente une **asymptote horizontale à partir de $N \approx 10^6\text{--}10^7$ cycles** appelée **limite d'endurance $\sigma_D$** (souvent $\sigma_D \approx 0.4 \text{ à } 0.5 \, R_m$) : si $\sigma_a < \sigma_D$, la durée de vie théorique est **infinie** ($N_f \to \infty$).
   - Pour les **alliages d'aluminium (CFC)**, le cuivre et la plupart des polymères, il n'y a **pas d'asymptote horizontale** : la courbe continue de descendre indéfiniment (on définit alors une résistance à la fatigue conventionnelle à $10^7$ ou $10^8$ cycles).
4. **Effet d'une contrainte moyenne non nulle ($\sigma_{moy} > 0$) — Relation de Goodman** :
   Une contrainte moyenne de traction ($\sigma_{moy} > 0$) ouvre les microfissures et réduit l'amplitude admissible $\sigma_a$ pour une durée de vie $N_f$ donnée (par rapport à l'amplitude $\sigma_{a0}$ admissible lorsque $\sigma_{moy} = 0$) :
   $$\sigma_a = \sigma_{a0} \left(1 - \frac{\sigma_{moy}}{R_m}\right) \quad \iff \quad \frac{\sigma_a}{\sigma_{a0}} + \frac{\sigma_{moy}}{R_m} = 1$$
5. **Cumul linéaire du dommage sous chargements variables — Loi de Palmgren-Miner** :
   Si une pièce subit successivement $n_1$ cycles d'amplitude $\sigma_{a1}$ (pour laquelle la durée de vie totale serait $N_{f1}$), puis $n_2$ cycles d'amplitude $\sigma_{a2}$ (durée de vie $N_{f2}$), etc., la rupture intervient lorsque la somme des fractions de vie consommées atteint $1$ :
   $$\sum_{i} \frac{n_i}{N_{fi}} = \frac{n_1}{N_{f1}} + \frac{n_2}{N_{f2}} + \dots = 1$$

### 8.4 Propagation des fissures de fatigue (Loi de Paris)
Lorsqu'une pièce contient déjà un défaut ou une fissure de taille initiale $a_0$ (détectée par contrôle non destructif : ultrasons, rayons X, ressuage), la durée de vie correspond au nombre de cycles $N_f$ nécessaires pour faire grandir la fissure de $a_0$ jusqu'à la taille critique de rupture brutale $a_c$.
La vitesse de propagation par cycle $\frac{da}{dN}$ (en $\text{m/cycle}$) est gouvernée par l'étendue du facteur d'intensité de contrainte $\Delta K = K_{max} - K_{min} = Y \Delta\sigma \sqrt{\pi a}$ :
- Si $\Delta K < \Delta K_{th}$ (seuil de non-propagation) : la fissure ne se propage pas ($\frac{da}{dN} = 0$).
- En régime intermédiaire stable (Stade II), elle suit la **Loi de Paris** :
  $$\frac{da}{dN} = A (\Delta K)^m = A \left(Y \Delta\sigma \sqrt{\pi a}\right)^m$$
  où $A$ et $m$ sont des constantes du matériau ($m \approx 2 \text{ à } 4$ pour les métaux, $m$ très élevé pour les céramiques).
  > [!warning] Remarque sur $\Delta\sigma$ en Loi de Paris
  > Comme la partie compressive d'un cycle ($\sigma < 0$) ferme la fissure et ne contribue pas à l'ouverture en Mode I, si $\sigma_{min} < 0$, on ne prend généralement que la partie positive du cycle : $\Delta K = K_{max} - 0 = Y \sigma_{max} \sqrt{\pi a}$ (soit $\Delta\sigma_{eff} = \sigma_{max}$). Si $\sigma_{min} \ge 0$, alors $\Delta\sigma = \sigma_{max} - \sigma_{min}$.

- **Calcul du nombre de cycles à rupture par intégration de la Loi de Paris** (si $Y$ est constant et $m \neq 2$) :
  $$N_f = \int_{a_0}^{a_c} \frac{da}{A (Y \Delta\sigma \sqrt{\pi a})^m} = \frac{1}{A (Y \Delta\sigma \sqrt{\pi})^m} \int_{a_0}^{a_c} a^{-m/2} \, da = \frac{a_0^{1 - m/2} - a_c^{1 - m/2}}{\left(\frac{m}{2} - 1\right) A (Y \Delta\sigma \sqrt{\pi})^m}$$
  avec la taille critique de rupture finale donnée par :
  $$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y \sigma_{max}}\right)^2$$

![[mse101_rupture_fatigue_paris.png]]

> [!tip] Comment améliorer la résistance à la fatigue d'une pièce ?
> Puisque la fatigue s'amorce presque toujours en **surface** et sous **traction**, on améliore la durée de vie par :
> 1. **L'état de surface** : Polissage (éliminer les stries d'usinage qui concentrent les contraintes).
> 2. **La géométrie** : Éviter les angles vifs, augmenter les rayons de raccordement $\rho$ pour diminuer $K_t$.
> 3. **Les traitements de surface mettant la peau en compression résiduelle** ($\sigma_{moy, surface} < 0$) : **Grenaillage de précontrainte** (*shot-peening* : bombardement par des billes qui plastifie la surface), **cémentation** (diffusion de carbone) ou **nitruration** (diffusion d'azote).
> 4. **Pour les polymères** : Éviter les fréquences de sollicitation trop élevées (échauffement interne par hystérésis viscoélastique qui ramollit le polymère : fatigue thermique).

### 8.5 Frottement et Usure (Tribologie)
- **Aire réelle de contact $A_r$** : Deux surfaces même polies ne se touchent qu'au sommet de leurs aspérités microscopiques. Ces aspérités plastifient jusqu'à supporter la charge normale $F_n$, de sorte que l'aire réelle de contact ne dépend pas de l'aire apparente $A_0$, mais vaut :
  $$A_r \approx \frac{F_n}{H} \quad (\text{où } H \text{ est la dureté du matériau le plus mou})$$
- **Coefficient de frottement $\mu$** : $F_t = \mu F_n$. Il résulte du cisaillement des micro-soudures d'adhésion entre aspérités ($\tau_m \cdot A_r$) et du labourage par les aspérités dures.
- **Loi d'usure d'Archard** : Le volume de matière enlevé par usure adhésive/abrasive $V_{usé}$ sur une distance de glissement $L$ est inversement proportionnel à la dureté $H$ :
  $$V_{usé} = k \frac{F_n \cdot L}{H}$$

### 8.6 Étude de Cas : Dimensionnement d'un Réservoir sous Pression (Cours 8.1)
Soit un réservoir à paroi mince d'épaisseur $e$ et de rayon $R$ ($e \ll R$) contenant un fluide à la pression $p$ :
- **Contrainte dans la paroi** :
  - *Réservoir sphérique* : $\sigma = \frac{p R}{2e}$
  - *Réservoir cylindrique* : Contrainte circonférentielle (la plus critique) $\sigma_\theta = \frac{p R}{e}$ et contrainte longitudinale $\sigma_z = \frac{p R}{2e}$.
- **Les 3 critères de sécurité pour le choix du matériau** :
  1. **Pas de déformation plastique globale** : $\sigma \le \frac{\sigma_e}{S}$ (où $S$ est le coefficient de sécurité).
  2. **Pas de rupture brutale en présence d'un défaut de taille $a$** (détectable par contrôle non destructif, $a \le a_{detect}$) :
     $$\sigma \le \frac{K_{Ic}}{Y \sqrt{\pi a_{detect}}}$$
     La taille maximale de défaut tolérable lorsque la paroi atteint $\sigma_e$ vaut $a_c = \frac{1}{\pi Y^2} \left(\frac{K_{Ic}}{\sigma_e}\right)^2 \implies$ on cherche à maximiser le rapport **$\frac{K_{Ic}}{\sigma_e}$**.
  3. **Critère de "Fuite avant Rupture" (*Leak-Before-Break*, LBB)** : On souhaite qu'une fissure de fatigue puisse traverser toute l'épaisseur $e$ de la paroi (provoquant une fuite détectable par une chute de pression, $a_c \ge e$ ou $2a_c \ge e$) **avant** de déclencher l'explosion brutale du réservoir :
     $$a_c = \frac{1}{\pi Y^2}\left(\frac{K_{Ic}}{\sigma_e}\right)^2 \ge e = \frac{p R}{\sigma_e} \quad \implies \quad \text{Maximiser l'indice } \frac{K_{Ic}^2}{\sigma_e}$$
  4. **Minimisation de la masse $m$ du réservoir** : Pour une sphère ($m = 4\pi R^2 e \rho$) dimensionnée à la limite d'élasticité ($e = \frac{p R}{2\sigma_e}$), on a :
     $$m = 2\pi R^3 p \left(\frac{\rho}{\sigma_e}\right) \quad \implies \quad \text{Maximiser la résistance spécifique } \frac{\sigma_e}{\rho}$$

---

# PARTIE III : Thermodynamique et Réactions Chimiques

## 9. Introduction à la Thermodynamique et Enthalpie (Semaine 8.2)

### 9.1 Définitions thermodynamiques de base
- **Système thermodynamique** : Portion de l'univers que l'on étudie, séparée de l'**environnement (milieu extérieur)** par une frontière :
  - *Système ouvert* : Échange de la matière ET de l'énergie avec l'extérieur.
  - *Système fermé* : Échange uniquement de l'énergie (chaleur $Q$, travail $W$), **pas de matière**.
  - *Système isolé* : N'échange ni matière, ni énergie ($\Delta U = 0$).
- **Variables d'état** :
  - **Intensives** : Indépendantes de la quantité de matière (Température $T$ en $\text{K}$ avec $T\text{ [K]} = T\text{ [}^\circ\text{C]} + 273.15$, Pression $P$, concentration, masse volumique $\rho$).
  - **Extensives** : Proportionnelles à la quantité de matière (Volume $V$, nombre de moles $n$, masse $m$, Énergie interne $U$, Enthalpie $H$, Entropie $S$).
- **Fonction d'état** : Grandeur physique (comme $U, H, S, G$) dont la variation $\Delta X = X_{final} - X_{initial}$ au cours d'une transformation **ne dépend que de l'état initial et de l'état final**, et non du chemin suivi (contrairement au travail $W$ et à la chaleur $Q$ qui dépendent du chemin).
- **Convention des signes ("règle du banquier")** :
  - Tout ce qui **entre** dans le système (énergie reçue par le système) est **positif ($> 0$)**.
  - Tout ce qui **sort** du système (énergie cédée à l'extérieur) est **négatif ($< 0$)**.

### 9.2 Premier principe de la thermodynamique : Énergie interne $U$ et Enthalpie $H$
- **Énergie interne $U$** : Somme de toutes les énergies microscopiques du système (énergie cinétique d'agitation thermique : translation, rotation, vibration des atomes + énergie potentielle d'interaction et de liaison chimique entre atomes/électrons).
- **Premier Principe (Conservation de l'énergie pour un système fermé)** :
  $$\Delta U = Q + W \quad \text{(sous forme différentielle : } dU = \delta Q + \delta W\text{)}$$
  où $Q$ est la chaleur échangée et $W$ le travail des forces de pression extérieure :
  $$\delta W = -P_{ext} \, dV \quad \implies \quad W = -\int_{V_1}^{V_2} P_{ext} \, dV$$
  - Si la transformation a lieu à **volume constant (isochore, $dV = 0$)** : $W = 0 \implies \Delta U = Q_V$.
- **Enthalpie $H$ (Transformations à pression constante, cas le plus fréquent en chimie/matériaux)** :
  On définit la fonction d'état **Enthalpie $H$** par :
  $$H = U + P V$$
  Pour une transformation à **pression constante (isobare, $P = P_{ext} = \text{cste}$)** :
  $$\Delta H = \Delta U + P \Delta V = (Q_P - P \Delta V) + P \Delta V = Q_P$$
  > [!important] Interprétation physique de l'Enthalpie $\Delta H$
  > À pression constante, la variation d'enthalpie $\Delta H$ d'un système est exactement égale à la **chaleur $Q_P$ échangée avec l'extérieur** :
  > - **$\Delta H < 0$ : Réaction / transformation EXOTHERMIQUE** (le système libère de la chaleur vers l'extérieur, qui s'échauffe ; l'état final a une enthalpie plus basse, donc des liaisons globalement plus stables).
  > - **$\Delta H > 0$ : Réaction / transformation ENDOTHERMIQUE** (le système absorbe de la chaleur depuis l'extérieur, qui se refroidit ; ex : fusion d'un solide, vaporisation).

- **Capacités calorifiques molaires ($C_v$ et $C_p$, en $\text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$)** :
  En l'absence de changement de phase ou de réaction chimique, la chaleur fournie sert à élever la température $dT$ :
  $$C_v = \left(\frac{\partial U}{\partial T}\right)_V \implies \Delta U = n \int_{T_1}^{T_2} C_v \, dT \qquad \text{et} \qquad C_p = \left(\frac{\partial H}{\partial T}\right)_P \implies \Delta H = n \int_{T_1}^{T_2} C_p \, dT$$
  - Pour un **solide ou un liquide** (quasi-incompressible, $\Delta V \approx 0$) : $C_p \approx C_v$ (Loi de Dulong et Petit à haute température pour les solides : $C_v \approx 3 R \approx 24.9\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ par mole d'atomes).
  - Pour un **gaz parfait** ($PV = nRT$) : $\Delta H = \Delta U + \Delta(PV) = \Delta U + n R \Delta T \implies C_p - C_v = R$ (Relation de Mayer, avec $R = 8.314\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$).

### 9.3 D'où vient l'énergie des réactions chimiques ? (Enthalpie de réaction)
Une réaction chimique consiste à **rompre des liaisons** dans les réactifs (étape qui *coûte* de l'énergie : $> 0$) et à **former de nouvelles liaisons** dans les produits (étape qui *libère* de l'énergie : $< 0$).
1. **Estimation à partir des énergies de liaison $E_L$ (en phase gazeuse)** :
   $$\Delta_r H^\circ \approx \sum E_L(\text{liaisons rompues dans les réactifs}) - \sum E_L(\text{liaisons formées dans les produits})$$
   *(Une réaction est exothermique $\Delta_r H^\circ < 0$ si les liaisons formées dans les produits sont plus fortes/nombreuses que celles rompues dans les réactifs).*
2. **État standard ($^\circ$) et Enthalpie standard de formation $\Delta_f H^\circ$** :
   - **État standard** : Pression $P^\circ = 1\text{ bar}$ ($10^5\text{ Pa}$), corps pur dans son état physique le plus stable à la température $T$ considérée (souvent $T = 298.15\text{ K} = 25^\circ\text{C}$).
   - **Enthalpie standard de formation $\Delta_f H^\circ$** : Variation d'enthalpie lors de la formation d'$1\text{ mole}$ d'un composé à partir de ses éléments simples pris dans leur état standard de référence.
   - **Par convention** : $\Delta_f H^\circ(\text{corps simple dans son état standard stable}) = 0\text{ kJ/mol}$ (ex : $\Delta_f H^\circ(\text{O}_{2(g)}) = 0$, $\Delta_f H^\circ(\text{Fe}_{(s)}) = 0$, $\Delta_f H^\circ(\text{C}_{\text{graphite}}) = 0$, mais $\Delta_f H^\circ(\text{C}_{\text{diamant}}) \neq 0$).
3. **Loi de Hess** (application du fait que $H$ est une fonction d'état) :
   Pour toute réaction chimique $\sum \nu_i \text{Réactifs}_i \to \sum \nu_j \text{Produits}_j$ :
   $$\Delta_r H^\circ = \sum_{\text{produits } j} \nu_j \Delta_f H^\circ(\text{Produit}_j) - \sum_{\text{réactifs } i} \nu_i \Delta_f H^\circ(\text{Réactif}_i)$$

---

## 10. Formulaire Brut & Ordres de Grandeur

### 10.1 Tableau comparatif des propriétés mécaniques par classe de matériaux
| Matériau | Masse volumique $\rho$ ($\text{g/cm}^3$ ou $\text{Mg/m}^3$) | Module de Young $E$ ($\text{GPa}$) | Limite d'élasticité $\sigma_e$ ($\text{MPa}$) | Ténacité $K_{Ic}$ ($\text{MPa}\cdot\text{m}^{1/2}$) | Température de fusion $T_f$ ($^\circ\text{C}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Diamant** | $3.5$ | $1000$ | $50\,000$ *(en comp.)* | $3\text{--}5$ | $> 3500$ |
| **Céramiques techniques ($\text{Al}_2\text{O}_3, \text{SiC}$)** | $3.2\text{--}4.0$ | $300\text{--}450$ | $3000\text{--}5000$ *(comp.)*<br>$\sigma_{r,trac} \approx 200\text{--}400$ | $3\text{--}5$ | $2000\text{--}2800$ |
| **Verre de silice / sodocalcique** | $2.5$ | $70$ | $\sigma_{r,trac} \approx 50\text{--}100$ | $0.7\text{--}0.8$ | $T_g \approx 550\text{--}1000$ |
| **Aciers (alliages $\text{Fe}-\text{C}$)** | $7.8\text{--}7.9$ | $200\text{--}210$ | $200\text{--}1500$ | $20\text{--}150$ | $\sim 1450\text{--}1538$ |
| **Alliages de Titane ($\text{Ti}$)** | $4.5$ | $110\text{--}120$ | $300\text{--}1100$ | $50\text{--}100$ | $1668$ |
| **Alliages d'Aluminium ($\text{Al}$)** | $2.7$ | $70$ | $30\text{--}500$ | $20\text{--}45$ | $660$ |
| **Alliages de Magnésium ($\text{Mg}$)** | $1.7\text{--}1.8$ | $45$ | $70\text{--}250$ | $15\text{--}25$ | $650$ |
| **Polymères Thermoplastiques ($\text{PE}, \text{PS}, \text{PMMA}, \text{PA}$)** | $0.9\text{--}1.4$ | $0.5\text{--}4$ | $20\text{--}80$ | $1\text{--}5$ | $T_g / T_f \approx -100 \text{ à } 260$ |
| **Élastomères (Caoutchouc)** | $0.9\text{--}1.2$ | $0.001\text{--}0.01$ | $5\text{--}30$ *(à rupture)* | $0.1\text{--}1$ | $T_g \approx -70 \text{ à } -20$ |
| **Composite Carbone/Époxy ($\text{CFRP}$ unidirectionnel)** | $1.5\text{--}1.6$ | $130\text{--}180$ *(sens fibres)* | $\sigma_r \approx 1000\text{--}2000$ | $30\text{--}50$ | Dégradation matrice $\sim 200$ |

### 10.2 Check-list des formules indispensables pour les exercices
- **Cristallographie** :
  $$\rho = \frac{N \cdot M}{V_{maille} N_A}, \qquad C = \frac{N \cdot \frac{4}{3}\pi R^3}{V_{maille}}, \qquad a_{CC} = \frac{4R}{\sqrt{3}}, \qquad a_{CFC} = 2\sqrt{2}R$$
- **Polymères** :
  $$DP = \frac{M}{M_0}, \qquad \bar{M}_n = \sum x_i M_i, \qquad \bar{M}_w = \sum w_i M_i$$
- **Élasticité** :
  $$\sigma = E\varepsilon, \qquad \nu = -\frac{\varepsilon_{lat}}{\varepsilon_{long}}, \qquad G = \frac{E}{2(1+\nu)}, \qquad K = \frac{E}{3(1-2\nu)}, \qquad w_{el} = \frac{1}{2}\sigma\varepsilon = \frac{\sigma^2}{2E}$$
- **Plasticité & Dureté** :
  $$\sigma_v = \sigma_n(1+\varepsilon_n), \qquad \varepsilon_v = \ln(1+\varepsilon_n), \qquad \varepsilon_{tot} = \frac{\sigma}{E} + \varepsilon_{pl}, \qquad \tau = \sigma \cos\phi\cos\lambda$$
  $$\sigma_e = \sigma_0 + k_y d^{-1/2}, \qquad H_{\text{[MPa]}} \approx 3\sigma_e \approx 10 \times HV$$
- **Ténacité & Rupture** :
  $$\sigma_{max} = \sigma_0\left(1 + 2\sqrt{\frac{a}{\rho}}\right), \qquad K_I = Y\sigma\sqrt{\pi a} \le K_{Ic}, \qquad K_{Ic} = \sqrt{E G_c}, \qquad r_p \approx \frac{1}{2\pi}\left(\frac{K_{Ic}}{\sigma_e}\right)^2$$
- **Fatigue** :
  $$\sigma_a = \frac{\sigma_{max}-\sigma_{min}}{2}, \qquad \sigma_{moy} = \frac{\sigma_{max}+\sigma_{min}}{2}, \qquad R = \frac{\sigma_{min}}{\sigma_{max}}$$
  $$\sigma_a = \sigma_{a0}\left(1 - \frac{\sigma_{moy}}{R_m}\right), \qquad \sum_i \frac{n_i}{N_{fi}} = 1, \qquad \frac{da}{dN} = A(\Delta K)^m$$
- **Thermodynamique** :
  $$\Delta U = Q + W, \qquad W = -\int P_{ext}\,dV, \qquad H = U + PV, \qquad \Delta H_P = Q_P = \int n C_p\,dT$$
  $$\Delta_r H^\circ = \sum \nu_{prod} \Delta_f H^\circ(\text{prod}) - \sum \nu_{react} \Delta_f H^\circ(\text{réact})$$

---

## Pour aller plus loin
- **Fiche express examens** : [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo — Ordres de grandeur, Conversions & Pièges MSE-101]]
- **Entraînement Partie I** : [[Exos_Partie_I_Structure_Cristallo_Polymeres|Exercices corrigés — Potentiels, Cristallographie, Céramiques & Polymères]]
- **Entraînement Parties II & III** : [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo|Exercices corrigés — Élasticité, Plasticité, Rupture, Fatigue, LBB & Thermodynamique]]