---
title: "Série Condensée 2 — Cristallographie, Défauts, Indices de Miller & Diffraction RX"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "3"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
  - theme/cristallographie
  - theme/indices-miller
  - theme/diffraction-rx
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Condensee_1_Thermochimie_Atomistique_Liaisons|← Série Condensée 1]] · [[Serie_Condensee_3_Allotropie_Interstices_Ceramiques_Polymeres_Ashby|Série Condensée 3 →]]

# Série Condensée 2 — Cristallographie, Défauts, Indices de Miller & Diffraction RX

> [!info] Couverture & Sélection (Série 4 complète)
> - **Inclus (5 exercices complets)** : `Série 4` Ex 1, 2, 3, 4, 5 — l'intégralité de la Série 4 est conservée et enrichie car chacun des 5 exercices couvre une compétence incontournable d'examen (réseaux/motifs & piège $\text{CsCl}$, défauts ponctuels, indices de Miller $[uvw]/(hkl)$, calculs de densité/compacité CFC et indexation d'un spectre de diffraction des rayons X par la loi de Bragg).

---

### Exercice 1 — Réseaux 2D/3D, Motifs & Défauts ponctuels `[Série 4 Ex 2]`
- [ ] a) Sur le cristal bidimensionnel ci-dessous, identifier le **motif**, dessiner une **maille élémentaire** et déterminer le type de réseau de Bravais 2D (carré, rectangulaire ou hexagonal).
- [ ] b) Ce réseau 2D contient **trois défauts ponctuels** fondamentaux : les localiser et nommer chacun d'eux.

![[mse101_sc2_reseau2d_enonce.png|360]]

- [ ] c) Pour chacune des trois structures cristallines tridimensionnelles ci-dessous (**Fer $\text{Fe}_\alpha$**, **Chlorure de césium $\text{CsCl}$** et **Sel gemme $\text{NaCl}$**), déterminer :
  1. le **réseau de Bravais** (cubique simple CS, cubique centré CC ou cubique à faces centrées CFC) ;
  2. la nature du **motif** associé à chaque nœud du réseau ;
  3. le **nombre de motifs en propre** par maille cubique.

![[mse101_sc2_mailles_fe_cscl_nacl.png|520]]

> [!tip]- Indice
> **Cristal = Réseau de Bravais + Motif** : tous les nœuds d'un réseau de Bravais doivent avoir **exactement le même environnement chimique et géométrique** ! Attention donc à $\text{CsCl}$ : un ion $\text{Cs}^+$ au sommet et un ion $\text{Cl}^-$ au centre ne sont **pas** de même nature chimique !

> [!success]- Correction détaillée — Exercice 1
> a) & b) **Réseau 2D, motif & défauts ponctuels** :
> - **Motif** : groupe formé d'**$1$ grand atome ovale turquoise + $2$ petits atomes noirs**. En translatant ce motif selon deux vecteurs orthogonaux de longueurs différentes ($\vec{a} \perp \vec{b}$, $\|\vec{a}\| \neq \|\vec{b}\|$), on pave tout le cristal : c'est un **réseau rectangulaire**.
> - **Les 3 défauts ponctuels** repérés sur le schéma corrigé ci-dessous :
>   1. **Lacune** (en haut) : absence d'un petit atome noir sur un site normalement occupé.
>   2. **Interstitiel** (au milieu à gauche) : petit atome noir supplémentaire inséré dans un espace vide entre les sites normaux.
>   3. **Atome substitutionnel** (en bas à gauche, en rose) : atome étranger remplaçant un grand atome du cristal hôte sur son site régulier.
>
> ![[mse101_sc2_reseau2d_corrige.png|420]]
>
> c) **Analyse des 3 structures cubiques 3D** :
> 1. **Fer $\text{Fe}_\alpha$** : tous les atomes sont identiques ($\text{Fe}$), présents aux 8 sommets et au centre du cube.
>    - **Réseau** : **Cubique Centré (CC / BCC)**.
>    - **Motif** : $1$ atome de $\text{Fe}$.
>    - **Nombre de motifs/maille** : $8 \times \frac{1}{8} + 1 = \mathbf{2}$ atomes $\text{Fe}$ par maille.
> 2. **Chlorure de césium $\text{CsCl}$** *(piège classique d'examen !)* : l'ion au centre du cube ($\text{Cl}^-$ en $(1/2, 1/2, 1/2)$) n'est **pas de même espèce chimique** que les ions aux 8 sommets ($\text{Cs}^+$ en $(0,0,0)$). Ce n'est donc **PAS** un réseau CC !
>    - **Réseau** : **Cubique Simple (CS)**.
>    - **Motif** : bicomposant formé de $2$ ions : **$1\,\text{Cs}^+$ en $(0,0,0) + 1\,\text{Cl}^-$ en $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$**.
>    - **Nombre de motifs/maille** : $8 \times \frac{1}{8} = 1$ ion $\text{Cs}^+$ et $1$ ion $\text{Cl}^-$ au centre, soit **$1$ motif $(\text{CsCl})$** par maille.
> 3. **Chlorure de sodium $\text{NaCl}$** : les ions $\text{Cl}^-$ occupent les 8 sommets et les centres des 6 faces ; les ions $\text{Na}^+$ occupent les milieux des 12 arêtes et le centre du cube (deux sous-réseaux CFC décalés de $\frac{a}{2}$ le long d'une arête).
>    - **Réseau** : **Cubique à Faces Centrées (CFC / FCC)**.
>    - **Motif** : **$1\,\text{Cl}^-$ en $(0,0,0) + 1\,\text{Na}^+$ en $(\frac{1}{2}, 0, 0)$** (ou $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$).
>    - **Nombre de motifs/maille** : $\text{Cl}^- : 8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; $\text{Na}^+ : 12\times\frac{1}{4} + 1 = 4$ $\implies$ **$4$ motifs $(\text{NaCl})$** par maille.

> [!abstract]- Théorie brute (Rappel de cours) — Cristal = Réseau + Motif, Décompte de Maille & Défauts Ponctuels
> - **Définition fondamentale** : $\textbf{Structure Cristalline} = \textbf{Réseau de Bravais (nœuds géométriques équivalents)} + \textbf{Motif (atomes/ions)}$.
>   *Règle absolue* : une translation du réseau doit envoyer chaque espèce chimique sur **la même espèce chimique**. Si le centre du cube contient un atome différent des sommets ($\text{CsCl}$, pérovskite), le réseau est **Cubique Simple** avec un motif pluri-atomique !
> - **Règles de partage des atomes d'une maille cubique (multiplicité / fraction appartenant en propre à 1 maille)** :
>   - **Intérieur (centre)** : partagé avec $1$ seule maille $\implies$ compte pour **$1$** ;
>   - **Face** : partagé entre $2$ mailles adjacentes $\implies$ compte pour **$1/2$** ;
>   - **Arête** : partagé entre $4$ mailles adjacentes $\implies$ compte pour **$1/4$** ;
>   - **Sommet** : partagé entre $8$ mailles adjacentes $\implies$ compte pour **$1/8$**.
> - **Défauts ponctuels (dimension 0D)** — présents à l'équilibre thermodynamique ou par alliage :
>   1. *Lacune* : site réticulaire vacant (concentration d'équilibre croissant exponentiellement avec $T$, indispensable à la diffusion atomique à l'état solide).
>   2. *Auto-interstitiel / Interstitiel étranger* : atome logé dans un site interstitiel (ex. $\text{C}$ ou $\text{N}$ dans $\text{Fe}$).
>   3. *Atome substitutionnel* : atome de soluté remplaçant un atome du solvant (favorisé par les règles de Hume-Rothery : $\Delta r/r < 15\%$, même structure cristalline, électronégativités et valences proches).

---

### Exercice 2 — Indices de Miller des directions $[uvw]$ et des plans $(hkl)$ `[Série 4 Ex 3]`
- [ ] Dans une maille cubique d'axes $(\vec{a}, \vec{b}, \vec{c})$ (avec $\vec{a}$ vers l'avant, $\vec{b}$ vers la droite, $\vec{c}$ vers le haut) :
  a) Dessiner les directions cristallographiques **$[101]$**, **$[1\bar{1}0]$** et **$[11\bar{2}]$**, ainsi que les plans **$(100)$**, **$(10\bar{1})$** et **$(11\bar{1})$**.
  b) Déterminer les indices de Miller des trois directions notées **1**, **2** et **3** dans le cube ci-dessous. Calculer l'angle entre les directions **1** et **3**, et déterminer à quel plan $(hkl)$ appartiennent simultanément les directions **1** et **3**.

![[mse101_sc2_miller_directions_enonce.png|240]]

  c) Déterminer les indices de Miller $(hkl)$ des deux plans représentés en rouge ci-dessous :

![[mse101_sc2_miller_plans_enonce.png|420]]

> [!tip]- Indice
> - **Direction $[uvw]$** : vecteur $\vec{v} = (\text{Arrivée} - \text{Départ})$ ramené aux plus petits entiers premiers entre eux (signe négatif noté avec une barre $\bar{u}$).
> - **Plan $(hkl)$** : si le plan passe par l'origine $(0,0,0)$, **décale d'abord l'origine** sur un autre sommet du cube ! Puis lis les intersections $(x_0, y_0, z_0)$ avec les 3 axes ($\infty$ si parallèle à un axe), prends les **inverses** $(1/x_0, 1/y_0, 1/z_0)$ et réduis au plus petit dénominateur entier commun !

> [!success]- Correction détaillée — Exercice 2
> a) **Tracé des directions $[101], [1\bar{1}0], [11\bar{2}]$ et des plans $(100), (10\bar{1}), (11\bar{1})$** :
>    - Pour $[1\bar{1}0]$ : décaler le départ en $(0, 1, 0)$ pour arriver en $(1, 0, 0)$ en restant dans le cube ; pour $[11\bar{2}]$ : partir du sommet haut $(0, 0, 1)$ vers $(\frac{1}{2}, \frac{1}{2}, 0)$ au centre de la face inférieure ($\Delta = (\frac{1}{2}, \frac{1}{2}, -1) \propto [11\bar{2}]$).
>    - Pour $(100)$ : intersections $(1, \infty, \infty)$ (face avant). Pour $(10\bar{1})$ : en plaçant l'origine au sommet haut-arrière-gauche $(0,0,1)$, intersections $(1, \infty, -1)$. Pour $(11\bar{1})$ : origine en $(0,0,1)$, intersections $(1, 1, -1)$.
>
> ![[mse101_sc2_miller_dessin_corrige.png|500]]
>
> b) **Lecture des directions 1, 2 et 3, angle et plan les contenant** :
>    - **Direction 1** : part de $(0, 0, 1)$ et arrive au centre de la face du bas $(\frac{1}{2}, \frac{1}{2}, 0) \implies \vec{d}_1 = (\frac{1}{2}, \frac{1}{2}, -1) \longrightarrow \mathbf{[11\bar{2}]}$.
>    - **Direction 2** : part de $(0, 0, 0)$ vers le sommet opposé $(1, 1, 1) \longrightarrow \mathbf{[111]}$.
>    - **Direction 3** : part de $(0, 1, 0)$ vers $(1, 0, 0) \implies \vec{d}_3 = (1, -1, 0) \longrightarrow \mathbf{[1\bar{1}0]}$.
>    - *Angle entre 1 et 3* : dans le système cubique (base orthogonale de même norme $a$), le produit scalaire vaut :
>      $$\vec{u}_1 \cdot \vec{u}_3 = 1(1) + 1(-1) + (-2)(0) = 0 \implies \text{les directions 1 et 3 sont \textbf{perpendiculaires} } (\mathbf{90^\circ}) !$$
>    - *Plan contenant 1 et 3* : sa normale est donnée par le produit vectoriel $(1, 1, -2) \wedge (1, -1, 0) = (-2, -2, -2) \propto (1, 1, 1)$ (on vérifie : $1(1) + 1(1) + 1(-2) = 0$ et $1(1) + 1(-1) + 1(0) = 0$). Elles appartiennent au **plan $(111)$**.
>
> c) **Indices de Miller des deux plans rouges** :
>    - **Cube de gauche** : le plan coupe l'axe $\vec{a}$ en $1$, l'axe $\vec{b}$ en $1$? Non : il passe par le sommet haut-arrière-gauche? Regardons ses 3 sommets : $(1, 0, \frac{1}{2})$? Non : $(1, 0, 0)$? Non : prenons l'origine au sommet haut-arrière-gauche $(0, 0, 1)$ ! Dans ce nouveau repère, le plan coupe $\vec{a}$ en $+1$, $\vec{b}$ en $+1$ et $\vec{c}$ à mi-hauteur en $-\frac{1}{2}$. Les inverses valent $\left(\frac{1}{1}, \frac{1}{1}, \frac{1}{-1/2}\right) = (1, 1, -2) \longrightarrow \mathbf{(11\bar{2})}$.
>    - **Cube de droite** : le plan est vertical (parallèle à $\vec{c} \implies z_0 = \infty$) et coupe $\vec{a}$ en $1$ et $\vec{b}$ en $1$. Les inverses valent $\left(\frac{1}{1}, \frac{1}{1}, \frac{1}{\infty}\right) = (1, 1, 0) \longrightarrow \mathbf{(110)}$.
>
> ![[mse101_sc2_miller_plans_corrige.png|440]]

> [!abstract]- Théorie brute (Rappel de cours) — Notations et Relations Géométriques des Indices de Miller (Système Cubique)
> - **Conventions typographiques strictes (à ne jamais confondre !)** :
>   - **$[uvw]$** *(crochets)* : une **direction** particulière ; **$\langle uvw \rangle$** *(chevrons)* : **famille** de toutes les directions cristallographiquement équivalentes par symétrie du cube (ex. $\langle 100 \rangle = \{[100], [010], [001], [\bar{1}00], [0\bar{1}0], [00\bar{1}]\}$).
>   - **$(hkl)$** *(parenthèses)* : une **famille de plans parallèles** équidistants ; **$\{hkl\}$** *(accolades)* : **ensemble des familles de plans** équivalentes par symétrie du cube (attention : $(hkl)$ et $(\bar{h}\bar{k}\bar{l})$ désignent **exactement le même plan parallèle**, avec simplement sa normale opposée !).
> - **Algorithme en 4 étapes pour trouver $(hkl)$ d'un plan** :
>   1. Si le plan passe par l'origine $O$, **translater l'origine** sur un autre nœud du cube non situé dans le plan (ou prendre un plan parallèle voisin).
>   2. Lire les intersections algébriques $(x_0, y_0, z_0)$ avec les axes $(\vec{a}, \vec{b}, \vec{c})$ en fractions de paramètre de maille ($\infty$ si le plan est parallèle à l'axe).
>   3. Prendre les **inverses** : $\left(\frac{1}{x_0},\; \frac{1}{y_0},\; \frac{1}{z_0}\right)$ (avec $\frac{1}{\infty} = 0$).
>   4. Multiplier par le plus petit entier positif éliminant les fractions (sans facteur commun, ou garder l'ordre de diffraction pour RX) et noter les signes moins par une barre au-dessus : $(hkl)$.
> - **Propriétés exclusives au système CUBIQUE ($a = b = c$, $\alpha = \beta = \gamma = 90^\circ$)** :
>   - La direction **$[hkl]$ est toujours orthogonale au plan $(hkl)$** de mêmes indices !
>   - Une direction $[uvw]$ appartient au plan $(hkl)$ (est parallèle au plan) $\iff hu + kv + lw = 0$.
>   - Angle $\phi$ entre deux directions $[u_1 v_1 w_1]$ et $[u_2 v_2 w_2]$ (ou entre deux plans $(h_1 k_1 l_1)$ et $(h_2 k_2 l_2)$) :
>     $$\cos\phi = \frac{h_1 h_2 + k_1 k_2 + l_1 l_2}{\sqrt{h_1^2 + k_1^2 + l_1^2}\,\sqrt{h_2^2 + k_2^2 + l_2^2}}$$

---

### Exercice 3 — Cristallographie quantitative du Nickel CFC : densité, plans $\{111\}$ & compacité `[Série 4 Ex 4]`
- [ ] Le nickel ($\text{Ni}$) cristallise dans une structure **cubique à faces centrées (CFC)** de paramètre de maille $a_0 = 352.4\text{ pm}$ et de masse molaire $M_A = 58.7\text{ g/mol}$ ($N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$).
  a) Calculer la masse volumique théorique $\rho$ du nickel (en $\text{kg/m}^3$ et en $\text{g/cm}^3$).
  b) Combien existe-t-il de plans **non-parallèles** dans la famille $\{111\}$ d'un cristal cubique ? Les lister explicitement.
  c) Calculer l'angle $\phi$ entre deux plans sécants de la famille $\{111\}$.
  d) En assimilant les atomes à des sphères dures de rayon $r$ au contact le long de la direction la plus dense, démontrer la relation entre $a_0$ et $r$, puis démontrer que la compacité d'un empilement CFC vaut $74\%$ (indépendamment du rayon atomique $r$).

> [!tip]- Indice
> Attention aux unités en a) : $1\text{ pm} = 10^{-12}\text{ m} = 10^{-10}\text{ cm}$, et il y a $N = 4$ atomes en propre dans une maille CFC ! En b), n'oublie pas que multiplier les trois indices par $-1$ donne un plan **parallèle** : $(111) \parallel (\bar{1}\bar{1}\bar{1})$.

> [!success]- Correction détaillée — Exercice 3
> a) **Masse volumique théorique du Nickel CFC** :
>    Une maille CFC contient $N = 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ atomes en propre, de masse totale $m_{\text{maille}} = \dfrac{4\,M_A}{N_A}$, dans un volume $V_{\text{maille}} = a_0^3$ :
>    $$\rho = \frac{N \cdot M_A}{N_A \cdot a_0^3} = \frac{4 \times 58.7 \times 10^{-3}\text{ kg/mol}}{6.022 \times 10^{23}\text{ mol}^{-1} \times (352.4 \times 10^{-12}\text{ m})^3} = \frac{3.899 \times 10^{-25}}{4.376 \times 10^{-29}} \approx \mathbf{8.91 \times 10^3\text{ kg/m}^3 = 8.91\text{ g/cm}^3}$$
>
> b) **Nombre de plans non-parallèles de la famille $\{111\}$** :
>    Il y a $2^3 = 8$ combinaisons de signes $(\pm 1, \pm 1, \pm 1)$, mais changer simultanément tous les signes ($(hkl) \to (\bar{h}\bar{k}\bar{l})$) donne la normale opposée donc le **même plan parallèle**. Il existe donc exactement $8 / 2 = \mathbf{4}$ **plans $\{111\}$ non-parallèles** (correspondant aux 4 paires de faces opposées d'un octaèdre régulier) :
>    $$\mathbf{(111), \quad (\bar{1}11), \quad (1\bar{1}1), \quad (11\bar{1})}$$
>    *(leurs opposés respectifs $(\bar{1}\bar{1}\bar{1}), (1\bar{1}\bar{1}), (\bar{1}1\bar{1}), (\bar{1}\bar{1}1)$ leur étant parallèles).*
>
> c) **Angle aigu $\phi$ entre deux plans $\{111\}$** (par ex. $(111)$ et $(\bar{1}11)$, de normales $[111]$ et $[\bar{1}11]$) :
>    $$\cos\phi = \frac{|1(-1) + 1(1) + 1(1)|}{\sqrt{1^2 + 1^2 + 1^2}\sqrt{(-1)^2 + 1^2 + 1^2}} = \frac{1}{3} \implies \phi = \arccos\!\left(\frac{1}{3}\right) \approx \mathbf{70.53^\circ}$$
>    *(L'angle obtus supplémentaire vaut $\arccos(-1/3) \approx 109.47^\circ$, l'angle tétraédrique !)*
>
> d) **Relation $a_0(r)$ et démonstration de la compacité CFC ($74\%$)** :
>    Dans un réseau CFC, les sphères se touchent le long de la **diagonale d'une face** $\langle 110 \rangle$, qui contient $1$ rayon + $1$ diamètre + $1$ rayon $= 4r$ :
>
> ![[mse101_sc2_cfc_compacite.png|240]]
>
>    $$(4r)^2 = a_0^2 + a_0^2 = 2a_0^2 \implies \mathbf{a_0 = 2\sqrt{2}\,r} \iff r = \frac{a_0}{2\sqrt{2}}$$
>    La compacité $C$ (fraction volumique occupée par les $N = 4$ sphères dans le cube $a_0^3$) vaut donc :
>    $$C_{\text{CFC}} = \frac{4 \times \frac{4}{3}\pi r^3}{a_0^3} = \frac{\frac{16}{3}\pi r^3}{(2\sqrt{2}\,r)^3} = \frac{\frac{16}{3}\pi}{16\sqrt{2}} = \mathbf{\frac{\pi}{3\sqrt{2}} \approx 0.7405 = 74\%} \quad (\text{soit } 26\% \text{ de vide})$$

> [!abstract]- Théorie brute (Rappel de cours) — Formules Maîtresses des Réseaux Métalliques (CS, CC, CFC, HC)
> - **Masse volumique théorique d'un cristal** :
>   $$\rho = \frac{m_{\text{maille}}}{V_{\text{maille}}} = \frac{\sum_i N_i M_i}{N_A \cdot V_{\text{maille}}} \quad \left(\text{pour un corps pur cubique : } \rho = \frac{N \cdot M}{N_A \cdot a^3}\right)$$
> - **Compacité (Atomic Packing Factor, APF)** : $C = \dfrac{N \cdot \frac{4}{3}\pi R^3}{V_{\text{maille}}}$ ($C_{\max} = \frac{\pi}{3\sqrt{2}} \approx 0.74$ est le maximum mathématique d'empilement de sphères identiques, théorème de Kepler-Hales, atteint par CFC et HC idéal).
> - **Tableau comparatif indispensable à connaître par cœur** :
>
> | Structure | Atomes/maille $N$ | Direction de contact dense | Paramètre $a(R)$ | Coordinence | Compacité $C$ |
> | :--- | :---: | :--- | :---: | :---: | :---: |
> | **Cubique Simple (CS)** | $1$ | Arête $\langle 100 \rangle$ ($2R = a$) | $a = 2R$ | $6$ | $\dfrac{\pi}{6} \approx \mathbf{52\%}$ |
> | **Cubique Centré (CC)** | $2$ | Grande diagonale $\langle 111 \rangle$ ($4R = a\sqrt{3}$) | $a = \dfrac{4R}{\sqrt{3}}$ | $8$ | $\dfrac{\pi\sqrt{3}}{8} \approx \mathbf{68\%}$ |
> | **Cubique Faces Centrées (CFC)** | $4$ | Diagonale de face $\langle 110 \rangle$ ($4R = a\sqrt{2}$) | $a = 2\sqrt{2}\,R$ | $12$ | $\dfrac{\pi}{3\sqrt{2}} \approx \mathbf{74\%}$ |
> | **Hexagonal Compact (HC)** | $2$ *(prisme)* / $6$ *(triple)* | Base hexagonale ($2R = a$) | $a = 2R,\; \frac{c}{a} = \sqrt{\frac{8}{3}} \approx 1.633$ | $12$ | $\dfrac{\pi}{3\sqrt{2}} \approx \mathbf{74\%}$ |

---

### Exercice 4 — Diffraction des Rayons X (Loi de Bragg & Indexation d'une poudre de Cuivre CFC) `[Série 4 Ex 5]`
- [ ] On étudie la diffraction d'un faisceau monochromatique de rayons X ($\lambda = 1.54\text{ Å}$) sur un échantillon de cuivre ($\text{Cu}$, réseau **CFC** de paramètre de maille $a = 3.60\text{ Å}$).

![[mse101_sc2_diffraction_enonce.png|600]]

  a) Pour un petit **monocristal** dont une famille de plans $(hkl)$ satisfait la condition de Bragg (schéma de gauche), tracer le faisceau diffracté et indiquer précisément où se lit l'angle $2\theta$.
  b) Comment se présente sur l'écran plan l'ensemble des faisceaux diffractés par une **poudre polycristalline** contenant un très grand nombre de petits grains orientés aléatoirement (schéma de droite) ?
  c) À l'aide d'un diffractomètre ($\lambda = 1.54\text{ Å}$), on enregistre le diffractogramme ci-dessous, présentant 3 pics intenses à **$2\theta = 43.5^\circ$, $50.5^\circ$ et $74.5^\circ$**. Sachant que pour un réseau CFC seuls diffractent les plans dont les indices $(h, k, l)$ ont **tous la même parité** (tous pairs ou tous impairs), indexer chacun des 3 pics visibles (diffraction d'ordre $n = 1$).

![[mse101_sc2_spectre_xrd_enonce.png|460]]

  d) En balayant à plus grand angle, on observe un quatrième pic à **$2\theta = 89.93^\circ$**. Quelle famille de plans $(hkl)$ en est responsable ?

> [!tip]- Indice
> **Piège n°1 en diffraction RX** : l'abscisse du spectre est **$2\theta$**, il faut donc **diviser par 2** pour obtenir $\theta$ avant de calculer $d_{hkl} = \dfrac{\lambda}{2\sin\theta}$ ! Ensuite, calcule $h^2 + k^2 + l^2 = \left(\dfrac{a}{d_{hkl}}\right)^2$ (qui doit être un entier dont $(h,k,l)$ sont tous pairs ou tous impairs : $3, 4, 8, 11, 12, \dots$).

> [!success]- Correction détaillée — Exercice 4
> a) & b) **Géométrie du faisceau diffracté : Monocristal vs Poudre (Debye-Scherrer)** :
> - *Monocristal (gauche)* : le plan $(hkl)$ fait un angle $\theta$ avec le faisceau incident (sa normale fait $90^\circ - \theta$ avec le faisceau). Par réflexion spéculaire de Bragg, le faisceau diffracté est dévié d'un angle **$2\theta$ par rapport à la direction du faisceau incident transmis** ($\implies$ une tache ponctuelle sur l'écran, ou quelques taches symétriques).
> - *Poudre polycristalline (droite)* : parmi les millions de grains orientés aléatoirement dans l'espace, tous ceux dont les plans $(hkl)$ font l'angle $\theta$ avec le faisceau incident diffractent à l'angle $2\theta$ tout autour de l'axe du faisceau. Cela engendre un **cône de diffraction de demi-angle au sommet $2\theta$** (un cône par distance $d_{hkl}$), dont l'intersection avec l'écran plan forme des **anneaux concentriques** !
>
> ![[mse101_sc2_diffraction_corrige.png|600]]
>
> c) **Indexation des 3 premiers pics du Cuivre CFC** ($\lambda = 1.54\text{ Å}$, $a = 3.60\text{ Å}$) :
>    D'après la loi de Bragg ($n = 1$) et la distance interréticulaire cubique :
>    $$d_{hkl} = \frac{\lambda}{2\sin\theta} = \frac{a}{\sqrt{h^2 + k^2 + l^2}} \implies h^2 + k^2 + l^2 = \left(\frac{a}{d_{hkl}}\right)^2 = \left(\frac{2a\sin\theta}{\lambda}\right)^2$$
>    - **Pic 1** : $2\theta_1 = 43.5^\circ \implies \theta_1 = 21.75^\circ \implies d_1 = \dfrac{1.54}{2\sin(21.75^\circ)} \approx \mathbf{2.08\text{ Å}}$, d'où $\left(\dfrac{3.60}{2.08}\right)^2 \approx 3.0 = 1^2 + 1^2 + 1^2$ ($1,1,1$ tous impairs) $\longrightarrow$ **plan $(111)$** *(distance théorique $3.60/\sqrt{3} = 2.08\text{ Å}$)*.
>    - **Pic 2** : $2\theta_2 = 50.5^\circ \implies \theta_2 = 25.25^\circ \implies d_2 = \dfrac{1.54}{2\sin(25.25^\circ)} \approx \mathbf{1.805\text{ Å}}$, d'où $\left(\dfrac{3.60}{1.805}\right)^2 \approx 4.0 = 2^2 + 0^2 + 0^2$ ($2,0,0$ tous pairs, car $0$ est pair !) $\longrightarrow$ **plan $(200)$** *(théorique $3.60/2 = 1.80\text{ Å}$)*.
>    - **Pic 3** : $2\theta_3 = 74.5^\circ \implies \theta_3 = 37.25^\circ \implies d_3 = \dfrac{1.54}{2\sin(37.25^\circ)} \approx \mathbf{1.27\text{ Å}}$, d'où $\left(\dfrac{3.60}{1.27}\right)^2 \approx 8.0 = 2^2 + 2^2 + 0^2$ ($2,2,0$ tous pairs) $\longrightarrow$ **plan $(220)$** *(théorique $3.60/\sqrt{8} = 1.273\text{ Å}$)*.
>
> ![[mse101_sc2_spectre_xrd_corrige.png|460]]
>
> d) **Quatrième pic à $2\theta_4 = 89.93^\circ$ ($\theta_4 = 44.965^\circ$)** :
>    $$d_4 = \frac{1.54}{2\sin(44.965^\circ)} \approx \mathbf{1.089\text{ Å}} \implies h^2 + k^2 + l^2 = \left(\frac{3.60}{1.089}\right)^2 \approx \mathbf{11} = 3^2 + 1^2 + 1^2$$
>    Les indices $(3, 1, 1)$ sont tous impairs (autorisés en CFC) : il s'agit de la famille **$\{311\}$** (plan **$(311)$**, $(131)$, $(113)$, etc.).

> [!abstract]- Théorie brute (Rappel de cours) — Loi de Bragg, Distance Interréticulaire & Règles d'Extinction Cubiques
> - **Condition d'interférence constructive de Bragg** :
>   Lorsque des rayons X de longueur d'onde $\lambda$ (de l'ordre de l'Angström, comparable aux distances atomiques !) frappent une famille de plans cristallins parallèles espacés de $d_{hkl}$ sous l'angle rasant $\theta$, la différence de marche entre deux plans successifs vaut $2 d_{hkl}\sin\theta$. Il y a pic de diffraction constructif ssi :
>   $$n\lambda = 2\,d_{hkl}\sin\theta \qquad (n \in \mathbb{N}^*, \text{ en pratique absorbé dans les indices } (nh, nk, nl) \text{ avec } n=1)$$
> - **Distance interréticulaire dans un réseau cubique de paramètre $a$** :
>   $$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}} \implies \sin^2\theta = \frac{\lambda^2}{4a^2}\big(h^2 + k^2 + l^2\big)$$
> - **Règles de sélection / d'extinction systématique des réseaux de Bravais cubiques** (dues aux interférences destructives avec les atomes centrés ou sur les faces) :
>   - **Cubique Simple (CS)** : **tous** les $(h,k,l)$ diffractent $\implies h^2+k^2+l^2 = 1, 2, 3, 4, 5, 6, 8, \dots$
>   - **Cubique Centré (CC / BCC)** : seuls diffractent les plans tels que **$h + k + l = \text{pair}$** $\implies h^2+k^2+l^2 = 2\,(110),\; 4\,(200),\; 6\,(211),\; 8\,(220),\; 10\,(310),\dots$
>   - **Cubique à Faces Centrées (CFC / FCC)** : seuls diffractent les plans où **$h, k, l$ ont tous la même parité** (tous pairs ou tous impairs ; rappel : **$0$ est pair** !) $\implies h^2+k^2+l^2 = 3\,(111),\; 4\,(200),\; 8\,(220),\; 11\,(311),\; 12\,(222),\dots$
>   *(Astuce : le rapport des $\sin^2\theta$ des deux premiers pics permet de distinguer immédiatement un métal CFC en $3:4$ d'un métal CC en $2:4 = 1:2$ !)*

---

### Exercice 5 — Vrai / Faux : Viscosité, Cristallin vs Amorphe, Réseaux de Bravais & Diffraction `[Série 4 Ex 1]`
- [ ] Indiquer si chaque affirmation est **Vraie** ou **Fausse** et justifier brièvement :
  a) La viscosité $\eta$ d'un liquide cisaillé entre deux plaques de surface $S$ distantes de $d$ à la vitesse $v$ vaut le rapport entre la contrainte de cisaillement $F/S$ et le gradient de vitesse $v/d$.
  b) En général (sauf exceptions comme l'eau $\text{H}_2\text{O}$ ou le silicium $\text{Si}$), la masse volumique augmente lors du passage gaz $\to$ liquide $\to$ solide.
  c) En refroidissant suffisamment rapidement un liquide, on peut le « figer » dans une structure amorphe métastable (y compris pour des alliages métalliques : verres métalliques).
  d) Comme on peut choisir le motif à volonté, il existe une infinité de réseaux de Bravais en 3D.
  e) Dans une structure **cubique**, toutes les droites contenues dans un plan $(hkl)$ sont perpendiculaires à la direction $[hkl]$.
  f) Tous les solides possèdent un arrangement régulier périodique d'atomes à longue distance.
  g) Pour caractériser un cristal par diffraction, la longueur d'onde $\lambda$ des rayons X doit être de l'ordre de la distance interatomique ($\sim 0.1\text{ nm} = 1\text{ Å}$).
  h) Une poudre polycristalline donne sur un écran plan une figure de diffraction formée de points isolés distincts.

> [!tip]- Indice
> Distingue bien le **réseau de Bravais** (purement géométrique : seuls 14 existent en 3D !) du **motif** chimique, et rappelle-toi la différence entre la figure de diffraction d'un monocristal (taches ponctuelles) et d'une poudre (cônes $\to$ anneaux concentriques) !

> [!success]- Correction détaillée — Exercice 5
> - **a) VRAI.** Loi de Newton de la viscosité dynamique : $\tau = \dfrac{F}{S} = \eta\,\dfrac{v}{d} \implies \eta = \dfrac{F/S}{v/d}$ en $[\text{Pa}\cdot\text{s}]$.
> - **b) VRAI.** L'empilement cristallin ordonné est généralement plus compact que le liquide désordonné (exceptions notables à liaisons directionnelles tétraédriques ouvertes : l'eau/glace et le silicium se dilatent en solidifiant !).
> - **c) VRAI.** Une trempe suffisamment rapide bloque la diffusion atomique et fige le liquide surfondu en un verre amorphe hors équilibre (état métastable d'énergie supérieure au cristal).
> - **d) FAUX.** Le motif n'a rien à voir avec la classification géométrique des réseaux de points invariants par translation : en 3D, la symétrie n'autorise qu'**exactement 14 réseaux de Bravais** (répartis dans les 7 systèmes cristallins) !
> - **e) VRAI.** Dans le système cubique (et uniquement de façon générale en cubique !), le vecteur $[hkl]$ est la **normale** au plan $(hkl)$, donc il est orthogonal à toute droite incluse dans $(hkl)$.
> - **f) FAUX.** Seuls les solides **cristallins** possèdent un ordre à longue distance ; les solides **amorphes** (verres, polymères amorphes) n'ont qu'un ordre local à courte distance.
> - **g) VRAI.** La loi de Bragg $\lambda = 2 d_{hkl}\sin\theta$ impose $\lambda \le 2 d_{hkl}$, soit $\lambda \sim 1\text{ Å} = 10^{-10}\text{ m}$.
> - **h) FAUX.** Un monocristal donne des taches ponctuelles, tandis qu'une **poudre polycristalline** (toutes orientations présentes) engendre des **cônes de diffraction** qui forment des **cercles (anneaux) concentriques** sur l'écran !

> [!abstract]- Théorie brute (Rappel de cours) — Viscosité, Les 14 Réseaux de Bravais & État Amorphe vs Cristallin
> - **Viscosité dynamique d'un fluide newtonien** : $\tau = \dfrac{F}{S} = \eta\,\dot{\gamma} = \eta\,\dfrac{dv}{dy}$ en $[\text{Pa}\cdot\text{s}]$. Lors du refroidissement d'un liquide formateur de verre sans cristallisation, $\eta(T)$ augmente de plusieurs ordres de grandeur jusqu'à figer la structure à la **transition vitreuse $T_g$** ($\eta \sim 10^{12}\text{ Pa}\cdot\text{s}$).
> - **Les 7 systèmes cristallins et 14 réseaux de Bravais 3D** :
>   - *Cubique* ($a = b = c,\; \alpha = \beta = \gamma = 90^\circ$) : $3$ réseaux de Bravais (**CS/P**, **CC/I**, **CFC/F**).
>   - *Quadratique, Orthorhombique, Hexagonal ($a = b \neq c,\; \alpha = \beta = 90^\circ,\; \gamma = 120^\circ$), Rhomboédrique, Monoclinique, Triclinique* : totalisent exactement **14 réseaux de Bravais** en 3D (et 5 en 2D).
> - **Thermodynamique Cristal vs Verre (Amorphe)** : le cristal est l'état d'**équilibre stable** (minimum global d'énergie libre, ordre à longue portée, fusion franche à $T_f$) ; le verre est un état **métastable** hors équilibre (ordre à courte portée seulement, ramollissement continu autour de $T_g < T_f$).
