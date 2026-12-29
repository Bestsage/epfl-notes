---
title: "Module 3 — Cristaux : réseaux, Miller, sites, diffraction"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "4-5"
planning: "2027-01-19"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Mat_2_Liaisons|← Module 2]] · [[Serie_Mat_4_Polymeres_Elasticite|Module 4 →]]

# Module 3 — Cristaux : réseaux, Miller, sites, diffraction

**Au planning :** mar. 19 janv. (Ex 2, 4 et 5), le reste en bonus · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** le module 2 (liaisons).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Réseaux 2D/3D, Motifs & Défauts ponctuels | Rapide |
| 2 | Cristallographie quantitative du Nickel CFC : densité, plans $\{111\}$ & compacité | À fond |
| 3 | Polymorphisme du Fer & Sites interstitiels du Carbone dans les aciers | À fond |
| 4 | Indices de Miller des directions $[uvw]$ et des plans $(hkl)$ | À fond |
| 5 | Diffraction des Rayons X (Loi de Bragg & Indexation d'une poudre de Cuivre CFC) | À fond |
| 6 | Structure cristalline d'une céramique pérovskite ($\text{BaTiO}_3$) | Rapide |
| 7 | Vrai / Faux : Viscosité, Cristallin vs Amorphe, Réseaux de Bravais & Diffraction | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

**1.** Combien d'atomes par maille en CC et en CFC, et où se touchent-ils ?

> [!success]- Réponse 1
> CC : **2**, contact sur la grande diagonale ($4r=a\sqrt3$). CFC : **4**, contact sur la diagonale d'une face ($4r=a\sqrt2$).
>
> *Rappel.* Un atome au sommet compte pour $\frac18$, sur une face pour $\frac12$, au centre pour 1.

**2.** Un plan coupe les axes en $\frac12$, $1$ et $\infty$. Indices de Miller ?

> [!success]- Réponse 2
> Inverses : $2,1,0$, donc $\mathbf{(210)}$.
>
> *Rappel.* Intersections, puis inverses, puis entiers. Crochets $[uvw]$ : direction. Parenthèses $(hkl)$ : plan.

**3.** Un pic de diffraction est lu à 40° sur l'axe $2\theta$. Quel angle mettre dans la loi de Bragg ?

> [!success]- Réponse 3
> $\theta=\mathbf{20°}$.
>
> *Rappel.* $\lambda=2d\sin\theta$ et, en cubique, $d_{hkl}=\frac{a}{\sqrt{h^2+k^2+l^2}}$.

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
> - **Motif** : **$1$ ellipse horizontale + $1$ rond moyen + $1$ ellipse verticale + $2$ petits points noirs**. En translatant ce motif selon deux vecteurs orthogonaux de longueurs différentes ($\vec{a} \perp \vec{b}$, $\|\vec{a}\| \neq \|\vec{b}\|$), on pave tout le cristal : c'est un **réseau rectangulaire**.
> - **Les 3 défauts ponctuels** repérés sur le schéma corrigé ci-dessous :
>   1. **Lacune** (en haut) : un **rond moyen** manque sur son site normal.
>   2. **Interstitiel** (en haut à gauche) : un **rond moyen** supplémentaire, sous celui du site normal.
>   3. **Atome substitutionnel** (en bas à gauche, en rose sur le corrigé) : un atome étranger remplace une ellipse horizontale sur son site.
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

### Exercice 2 — Cristallographie quantitative du Nickel CFC : densité, plans $\{111\}$ & compacité `[Série 4 Ex 4]`
- [ ] Le nickel ($\text{Ni}$) cristallise dans une structure **cubique à faces centrées (CFC)** de paramètre de maille $a_0 = 352.4\text{ pm}$ et de masse molaire $M_A = 58.7\text{ g/mol}$ ($N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$).
  a) Calculer la masse volumique théorique $\rho$ du nickel (en $\text{kg/m}^3$ et en $\text{g/cm}^3$).
  b) Combien existe-t-il de plans **non-parallèles** dans la famille $\{111\}$ d'un cristal cubique ? Les lister explicitement.
  c) Calculer l'angle $\phi$ entre deux plans sécants de la famille $\{111\}$.
  d) En assimilant les atomes à des sphères dures de rayon $r$ au contact le long de la direction la plus dense, démontrer la relation entre $a_0$ et $r$, puis démontrer que la compacité d'un empilement CFC vaut $74\%$ (indépendamment du rayon atomique $r$).

> [!tip]- Indice
> Attention aux unités en a) : $1\text{ pm} = 10^{-12}\text{ m} = 10^{-10}\text{ cm}$, et il y a $N = 4$ atomes en propre dans une maille CFC ! En b), n'oublie pas que multiplier les trois indices par $-1$ donne un plan **parallèle** : $(111) \parallel (\bar{1}\bar{1}\bar{1})$.

> [!success]- Correction détaillée — Exercice 2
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

### Exercice 3 — Polymorphisme du Fer & Sites interstitiels du Carbone dans les aciers `[Série 5 Ex 2]`
- [ ] a) À $912^\circ\text{C}$, le fer subit une transformation allotropique en phase solide : il passe de la **ferrite $\text{Fe}_\alpha$** (réseau **CC**, stable à $T < 912^\circ\text{C}$, rayon atomique $r_{\text{CC}} = 0.124\text{ nm}$) à l'**austénite $\text{Fe}_\gamma$** (réseau **CFC**, stable à $T > 912^\circ\text{C}$, rayon atomique $r_{\text{CFC}} = 0.127\text{ nm}$). Avec $M_{\text{Fe}} = 56\text{ g/mol}$, calculer les masses volumiques $\rho_{\text{CC}}$ et $\rho_{\text{CFC}}$ ainsi que la variation relative de densité $\frac{\Delta\rho}{\rho}$ lors de cette transition.
- [ ] b) Dans les aciers, le carbone ($r_{\text{C}} \approx 0.077\text{ nm}$) s'insère dans les **sites interstitiels** du fer. À l'aide de la maille CFC ci-dessous (attention : les sphères dessinées ne sont pas à l'échelle de contact), calculer le rayon maximal $r_{i,\text{octa}}^{\text{CFC}}$ d'une sphère pouvant s'insérer sans distorsion dans le **site octaédrique** au centre d'une maille CFC du fer ($r_{\text{CFC}} = 0.127\text{ nm}$).

![[mse101_sc3_site_octa_enonce.png|240]]

- [ ] c) Dans la structure **CC** du fer, le plus grand site interstitiel est le **site tétraédrique** (situé par exemple en $(0, \frac{1}{2}, \frac{1}{4})$ sur une face), qui accepte une sphère de rayon maximal $r_{i,\text{tétra}}^{\text{CC}} = 0.036\text{ nm}$. Démontrer géométriquement cette valeur à partir de $r_{\text{CC}} = 0.124\text{ nm}$, et en déduire dans quelle phase ($\text{Fe}_\alpha$ CC ou $\text{Fe}_\gamma$ CFC) le carbone est beaucoup plus soluble !

> [!tip]- Indice
> - En **CFC**, coupe la maille par le plan médian $(020)$ (à mi-hauteur) : les 4 atomes des faces forment un carré de côté $\frac{a_{\text{CFC}}}{\sqrt{2}} = 2r_{\text{CFC}}$ et l'arête $a_{\text{CFC}}$ contient $2r_{\text{CFC}} + 2r_i$ !
> - En **CC**, place l'interstice en $(0, \frac{1}{2}, \frac{1}{4})$ sur une face $(100)$ : sa distance aux deux sommets $(0,0,0), (0,1,0)$ et aux deux centres de mailles $(\pm\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$ vaut $r_{\text{CC}} + r_i = \sqrt{(\frac{a}{2})^2 + (\frac{a}{4})^2} = \frac{\sqrt{5}}{4}a_{\text{CC}}$ !

> [!success]- Correction détaillée — Exercice 3
> a) **Masses volumiques & saut de densité à $912^\circ\text{C}$** :
>    - **Ferrite CC** ($N = 2$, contact sur la grande diagonale $4r_{\text{CC}} = \sqrt{3}\,a_{\text{CC}} \implies a_{\text{CC}} = \frac{4}{\sqrt{3}}\times 0.124 \approx 0.2864\text{ nm}$, $V_{\text{CC}} = a_{\text{CC}}^3 \approx 0.0235\text{ nm}^3 = 2.35 \times 10^{-29}\text{ m}^3$ — ou $0.023\text{ nm}^3$ arrondi) :
>      $$\rho_{\text{CC}} = \frac{2 \times 56 \times 10^{-3}}{6.022 \times 10^{23} \times 0.0235 \times 10^{-27}} \approx \mathbf{7916\text{ kg/m}^3}$$
>    - **Austénite CFC** ($N = 4$, contact sur la diagonale de face $4r_{\text{CFC}} = \sqrt{2}\,a_{\text{CFC}} \implies a_{\text{CFC}} = 2\sqrt{2}\times 0.127 \approx 0.3592\text{ nm}$, $V_{\text{CFC}} = a_{\text{CFC}}^3 \approx 0.04635\text{ nm}^3$) :
>      $$\rho_{\text{CFC}} = \frac{4 \times 56 \times 10^{-3}}{6.022 \times 10^{23} \times 0.04635 \times 10^{-27}} \approx \mathbf{8036\text{ kg/m}^3}$$
>    - **Variation relative de densité** :
>      $$\text{De CC vers CFC (chauffage) : } \frac{\rho_{\text{CFC}} - \rho_{\text{CC}}}{\rho_{\text{CC}}} \approx \mathbf{+1.5\%} \qquad \left(\text{de CFC vers CC au refroidissement : } \mathbf{-1.5\%}\right)$$
>      *(En chauffant au-delà de $912^\circ\text{C}$, le fer se **contracte** car il passe de $68\%$ à $74\%$ de compacité ! Inversement, la trempe $\text{CFC} \to \text{CC/martensite}$ provoque une expansion volumique qui peut fissurer les pièces !)*
>      *(Sans arrondis intermédiaires, on trouve $+1.3\%$ ; le $1.5\%$ du corrigé officiel vient des arrondis sur les volumes.)*
>
> b) **Rayon du site octaédrique dans le Fer CFC** :
>    Dans le plan médian $(200)$ passant par le centre $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$ du cube CFC, l'atome interstitiel est aligné le long d'une direction $\langle 100 \rangle$ de longueur $a_{\text{CFC}}$ entre deux atomes de centres de faces opposées :
>    $$2 r_{\text{CFC}} + 2 r_{i,\text{octa}}^{\text{CFC}} = a_{\text{CFC}} = 2\sqrt{2}\,r_{\text{CFC}} \implies r_{i,\text{octa}}^{\text{CFC}} = \big(\sqrt{2} - 1\big)r_{\text{CFC}} \approx 0.414 \times 0.127 = \mathbf{0.0526\text{ nm} \approx 0.053\text{ nm}}$$
>
> c) **Rayon du site tétraédrique CC & Solubilité du Carbone** :
>    - Pour le site tétraédrique en $(0, \frac{1}{2}, \frac{1}{4})$ d'une face $(100)$ du réseau CC ($a_{\text{CC}} = \frac{4}{\sqrt{3}}r_{\text{CC}}$), la distance au sommet $(0, 0, 0)$ (ainsi qu'au centre $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$) vaut par Pythagore :
>      $$r_{\text{CC}} + r_{i,\text{tétra}}^{\text{CC}} = \sqrt{\left(\frac{a_{\text{CC}}}{2}\right)^2 + \left(\frac{a_{\text{CC}}}{4}\right)^2} = \frac{\sqrt{5}}{4}\,a_{\text{CC}} = \sqrt{\frac{5}{3}}\,r_{\text{CC}}$$
>      $$\implies r_{i,\text{tétra}}^{\text{CC}} = \left(\sqrt{\frac{5}{3}} - 1\right)r_{\text{CC}} \approx 0.291 \times 0.124 = \mathbf{0.036\text{ nm}}$$
>    - **Conséquence métallurgique majeure** : bien que la maille CFC soit globalement plus compacte ($74\%$) que la maille CC ($68\%$), ses interstices sont moins nombreux mais **nettement plus grands** ($0.053\text{ nm} > 0.036\text{ nm}$). Même si $r_{\text{C}} = 0.077\text{ nm}$ déforme toujours un peu le réseau, **la solubilité du carbone est près de 100 fois plus élevée dans l'austénite CFC** ($\sim 2.1\text{ wt\%}$ max) que dans la ferrite CC ($\sim 0.022\text{ wt\%}$ max à $727^\circ\text{C}$) !
>
> ![[mse101_sc3_sites_interstitiels_corrige.png|680]]

> [!abstract]- Théorie brute (Rappel de cours) — Allotropie & Géométrie des Sites Interstitiels (CFC vs CC)
> - **Polymorphisme / Allotropie** : faculté d'un corps pur solide (ex. $\text{Fe}, \text{Ti}, \text{C}, \text{ZrO}_2$) d'adopter différentes structures cristallines selon la température $T$ et la pression $P$.
> - **Tableau récapitulatif des sites interstitiels dans les métaux CFC et CC (rayon des atomes hôtes $= R$)** :
>
> | Réseau | Type de site | Coordinence du site | Positions types dans la maille | Nb de sites / maille | Rayon maximal $r_i / R$ |
> | :--- | :--- | :---: | :--- | :---: | :---: |
> | **CFC** ($N=4$, $a=2\sqrt{2}R$) | **Octaédrique** | $6$ | Centre $(\frac{1}{2},\frac{1}{2},\frac{1}{2})$ + milieux des 12 arêtes | $1 + \frac{12}{4} = \mathbf{4}$ | $\sqrt{2} - 1 \approx \mathbf{0.414\,R}$ |
> | **CFC** ($N=4$, $a=2\sqrt{2}R$) | **Tétraédrique** | $4$ | Centres des 8 petits huitièmes de cube $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$ | $\mathbf{8}$ | $\sqrt{\frac{3}{2}} - 1 \approx \mathbf{0.225\,R}$ |
> | **CC** ($N=2$, $a=\frac{4}{\sqrt{3}}R$) | **Tétraédrique** | $4$ | $4$ par face, ex. $(0, \frac{1}{2}, \frac{1}{4})$ | $6 \times \frac{4}{2} = \mathbf{12}$ | $\sqrt{\frac{5}{3}} - 1 \approx \mathbf{0.291\,R}$ |
> | **CC** ($N=2$, $a=\frac{4}{\sqrt{3}}R$) | **Octaédrique** *(irrégulier)* | $6$ | Centres des 6 faces + milieux des 12 arêtes | $\frac{6}{2} + \frac{12}{4} = \mathbf{6}$ | $\sqrt{\frac{4}{3}} - 1 \approx \mathbf{0.155\,R}$ |
>
> *À retenir absolument* : dans le CFC le plus grand site est **octaédrique ($0.414\,R$)**, tandis que dans le CC le plus grand site est **tétraédrique ($0.291\,R$)** (les deux restent plus petits que $0.414\,R$, d'où la très faible solubilité du carbone dans la ferrite $\text{Fe}_\alpha$ CC !).

---

### Exercice 4 — Indices de Miller des directions $[uvw]$ et des plans $(hkl)$ `[Série 4 Ex 3]`
- [ ] Dans une maille cubique d'axes $(\vec{a}, \vec{b}, \vec{c})$ (avec $\vec{a}$ vers l'avant, $\vec{b}$ vers la droite, $\vec{c}$ vers le haut) :
  a) Dessiner les directions cristallographiques **$[101]$**, **$[1\bar{1}0]$** et **$[1\bar{1}2]$**, ainsi que les plans **$(100)$**, **$(10\bar{1})$** et **$(11\bar{1})$**.
  b) Déterminer les indices de Miller des trois directions notées **1**, **2** et **3** dans le cube ci-dessous. Calculer l'angle entre les directions **1** et **3**, et déterminer à quel plan $(hkl)$ appartiennent simultanément les directions **1** et **3**.

![[mse101_sc2_miller_directions_enonce.png|240]]

  c) Déterminer les indices de Miller $(hkl)$ des deux plans représentés en rouge ci-dessous :

![[mse101_sc2_miller_plans_enonce.png|420]]

> [!tip]- Indice
> - **Direction $[uvw]$** : vecteur $\vec{v} = (\text{Arrivée} - \text{Départ})$ ramené aux plus petits entiers premiers entre eux (signe négatif noté avec une barre $\bar{u}$).
> - **Plan $(hkl)$** : si le plan passe par l'origine $(0,0,0)$, **décale d'abord l'origine** sur un autre sommet du cube ! Puis lis les intersections $(x_0, y_0, z_0)$ avec les 3 axes ($\infty$ si parallèle à un axe), prends les **inverses** $(1/x_0, 1/y_0, 1/z_0)$ et réduis au plus petit dénominateur entier commun !

> [!success]- Correction détaillée — Exercice 4
> a) **Tracé des directions $[101], [1\bar{1}0], [1\bar{1}2]$ et des plans $(100), (10\bar{1}), (11\bar{1})$** :
>    - Pour $[1\bar{1}0]$ : décaler le départ en $(0, 1, 0)$ pour arriver en $(1, 0, 0)$ en restant dans le cube ; pour $[1\bar{1}2]$ : partir de $(0, 1, 0)$ vers $(\frac{1}{2}, \frac{1}{2}, 1)$ au centre de la face supérieure ($\Delta = (\frac{1}{2}, -\frac{1}{2}, 1) \propto [1\bar{1}2]$).
>    - Pour $(100)$ : intersections $(1, \infty, \infty)$ (face avant). Pour $(10\bar{1})$ : en plaçant l'origine au sommet haut-arrière-gauche $(0,0,1)$, intersections $(1, \infty, -1)$. Pour $(11\bar{1})$ : origine en $(0,0,1)$, intersections $(1, 1, -1)$.
>
> ![[mse101_sc2_miller_dessin_corrige.png|500]]
>
> b) **Lecture des directions 1, 2 et 3, angle et plan les contenant** :
>    - **Direction 1** : part de $(0, 0, 1)$ et arrive au centre de la face du bas $(\frac{1}{2}, \frac{1}{2}, 0) \implies \vec{d}_1 = (\frac{1}{2}, \frac{1}{2}, -1) \longrightarrow \mathbf{[11\bar{2}]}$.
>    - **Direction 2** : part de $(0, 0, 0)$ vers le sommet opposé $(1, 1, 1) \longrightarrow \mathbf{[111]}$.
>    - **Direction 3** : part de $a = (1, 0, 0)$ vers $b = (0, 1, 0) \implies \vec{d}_3 = (-1, 1, 0) \longrightarrow \mathbf{[\bar{1}10]}$.
>    - *Angle entre 1 et 3* : dans le système cubique (base orthogonale de même norme $a$), le produit scalaire vaut :
>      $$\vec{u}_1 \cdot \vec{u}_3 = 1(-1) + 1(1) + (-2)(0) = 0 \implies \text{les directions 1 et 3 sont \textbf{perpendiculaires} } (\mathbf{90^\circ}) !$$
>    - *Plan contenant 1 et 3* : sa normale est donnée par le produit vectoriel $(1, 1, -2) \wedge (-1, 1, 0) = (2, 2, 2) \propto (1, 1, 1)$ (on vérifie : $1(1) + 1(1) + 1(-2) = 0$ et $1(-1) + 1(1) + 1(0) = 0$). Elles appartiennent au **plan $(111)$**.
>
> c) **Indices de Miller des deux plans rouges** :
>    - **Cube de gauche** : le plan passe par les sommets et mi-arêtes $(0,0,0)$, $(1, 0, \frac{1}{2})$ et $(0, 1, \frac{1}{2})$. Comme il passe par l'origine, on la décale en $(0,0,1)$ : il coupe alors $\vec{a}$ en $2$, $\vec{b}$ en $2$ et $\vec{c}$ en $-1$. Les inverses valent $(\frac{1}{2}, \frac{1}{2}, -1) \longrightarrow \mathbf{(11\bar{2})}$.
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

### Exercice 5 — Diffraction des Rayons X (Loi de Bragg & Indexation d'une poudre de Cuivre CFC) `[Série 4 Ex 5]`
- [ ] On étudie la diffraction d'un faisceau monochromatique de rayons X ($\lambda = 1.54\text{ Å}$) sur un échantillon de cuivre ($\text{Cu}$, réseau **CFC** de paramètre de maille $a = 3.60\text{ Å}$).

![[mse101_sc2_diffraction_enonce.png|600]]

  a) Pour un petit **monocristal** dont une famille de plans $(hkl)$ satisfait la condition de Bragg (schéma de gauche), tracer le faisceau diffracté et indiquer précisément où se lit l'angle $2\theta$.
  b) Comment se présente sur l'écran plan l'ensemble des faisceaux diffractés par une **poudre polycristalline** contenant un très grand nombre de petits grains orientés aléatoirement (schéma de droite) ?
  c) À l'aide d'un diffractomètre ($\lambda = 1.54\text{ Å}$), on enregistre le diffractogramme ci-dessous, présentant 3 pics intenses à **$2\theta = 43.5^\circ$, $50.5^\circ$ et $74.5^\circ$**. Sachant que pour un réseau CFC seuls diffractent les plans dont les indices $(h, k, l)$ ont **tous la même parité** (tous pairs ou tous impairs), indexer chacun des 3 pics visibles (diffraction d'ordre $n = 1$).

![[mse101_sc2_spectre_xrd_enonce.png|460]]

  d) En balayant à plus grand angle, on observe un quatrième pic à **$2\theta = 89.93^\circ$**. Quelle famille de plans $(hkl)$ en est responsable ?

> [!tip]- Indice
> **Piège n°1 en diffraction RX** : l'abscisse du spectre est **$2\theta$**, il faut donc **diviser par 2** pour obtenir $\theta$ avant de calculer $d_{hkl} = \dfrac{\lambda}{2\sin\theta}$ ! Ensuite, calcule $h^2 + k^2 + l^2 = \left(\dfrac{a}{d_{hkl}}\right)^2$ (qui doit être un entier dont $(h,k,l)$ sont tous pairs ou tous impairs : $3, 4, 8, 11, 12, \dots$).

> [!success]- Correction détaillée — Exercice 5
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

### Exercice 6 — Structure cristalline d'une céramique pérovskite ($\text{BaTiO}_3$) `[Série 5 Ex 3]`
- [ ] Le titanate de baryum est un oxyde ferroélectrique cristallisant dans la structure **pérovskite** cubique représentée ci-dessous (avec un ion Titane à chacun des 8 sommets du cube dessiné, un ion Baryum au centre du cube et des ions Oxygène au milieu des 12 arêtes).

![[mse101_sc3_batio3_enonce.png|300]]

  a) Déterminer la **formule brute** (et donc le motif chimique) du titanate de baryum *(astuce : on peut compter directement sur la maille dessinée ou translater l'origine de la maille sur un atome de Baryum)*.
  b) En plaçant l'origine $(0,0,0)$ du cube sur un atome de **Baryum**, représenter schématiquement la disposition des atomes de $\text{Ba}$, $\text{Ti}$ et $\text{O}$ dans les plans **$(100)$**, **$(200)$**, **$(110)$** et **$(111)$**.
  c) Calculer le paramètre de maille $a$ (en $\text{Å}$) sachant que la masse volumique vaut $\rho = 6000\text{ kg/m}^3$ ($M_{\text{Ti}} = 48\text{ g/mol}$, $M_{\text{Ba}} = 137\text{ g/mol}$, $M_{\text{O}_2} = 32\text{ g/mol} \implies M_{\text{O}} = 16\text{ g/mol}$).

> [!tip]- Indice
> Attention à la distinction entre le plan **$(100)$** (face du cube en $x = a$ ou $x = 0$) et le plan **$(200)$** (plan parallèle coupant l'axe $x$ à **mi-maille** $x = a/2$, qui passe donc par le centre du cube !).

> [!success]- Correction détaillée — Exercice 6
> a) **Décompte des atomes par maille & formule brute** :
>    - Sur la maille centrée sur $\text{Ba}$ : $1\,\text{Ba}$ au centre ($1 \times 1 = \mathbf{1}$), $8\,\text{Ti}$ aux sommets ($8 \times \frac{1}{8} = \mathbf{1}$), et $12\,\text{O}$ aux milieux des arêtes ($12 \times \frac{1}{4} = \mathbf{3}$).
>    - *(Équivalent si l'on translate l'origine sur $\text{Ba}$ : $8\times\frac{1}{8} = 1\,\text{Ba}$ aux sommets, $1\,\text{Ti}$ au centre du cube $(\frac{1}{2},\frac{1}{2},\frac{1}{2})$, et $6\times\frac{1}{2} = 3\,\text{O}$ aux centres des 6 faces.)*
>    - La maille Cubique Simple contient donc $1$ motif de formule brute **$\mathbf{\text{BaTiO}_3}$** *(et l'électroneutralité est bien respectée : $\text{Ba}^{2+} + \text{Ti}^{4+} + 3\,\text{O}^{2-} \to +2 + 4 - 6 = 0$)*.
>
> b) **Coupes atomiques avec origine $(0,0,0)$ sur un atome de Baryum** :
>    - **Plan $(100)$** (face du cube $x = a$, carré $a \times a$) : $4\,\text{Ba}$ aux 4 sommets + $1\,\text{O}$ au centre de la face.
>    - **Plan $(200)$** (coupe médiane $x = a/2$, carré $a \times a$) : $1\,\text{Ti}$ au centre + $4\,\text{O}$ aux milieux des 4 côtés (centres des 4 faces adjacentes).
>    - **Plan $(110)$** (plan diagonal vertical, rectangle $a\sqrt{2} \times a$) : $4\,\text{Ba}$ aux sommets, $1\,\text{Ti}$ au centre du rectangle, $2\,\text{O}$ aux milieux des côtés supérieur/inférieur (centres des faces haute et basse) — et pas d'$\text{O}$ sur les arêtes verticales qui partent des sommets $\text{Ba}$ !
>    - **Plan $(111)$** (triangle équilatéral de côté $a\sqrt{2}$ reliant $(1,0,0), (0,1,0), (0,0,1)$) : $3\,\text{Ba}$ aux 3 sommets du triangle + $3\,\text{O}$ aux milieux des 3 côtés du triangle (centres des faces $(100), (010), (001)$).
>
> ![[mse101_sc3_batio3_corrige.png|640]]
>
> c) **Paramètre de maille $a$** :
>    Masse molaire d'un motif $\text{BaTiO}_3$ ($N = 1$ motif par maille) :
>    $$M_{\text{BaTiO}_3} = 137 + 48 + 3(16) = 233\text{ g/mol} = 0.233\text{ kg/mol}$$
>    $$\rho = \frac{1 \times M_{\text{BaTiO}_3}}{N_A \cdot a^3} \implies a = \left(\frac{0.233}{6.022 \times 10^{23} \times 6000}\right)^{1/3} = \left(6.449 \times 10^{-29}\text{ m}^3\right)^{1/3} \approx \mathbf{4.01 \times 10^{-10}\text{ m} \approx 4.0\text{ Å}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Structures des Céramiques Ioniques ($AX$, $AX_2$, $ABX_3$)
> - **Les deux lois gouvernant toute structure céramique ionique** :
>   1. **Neutralité électrique stricte** de la maille élémentaire ($\sum N_i q_i = 0$).
>   2. **Critère géométrique de stabilité de Pauling (rapport des rayons $r_{\text{cation}} / r_{\text{anion}}$)** : les cations (plus petits, ayant perdu leur couche externe) s'entourent du maximum d'anions (plus gros) sans que les anions ne s'interpénètrent avant de toucher le cation :
>      - $0.225 \le r_C/r_A < 0.414 \implies$ coordinence **$4$** (tétraédrique, ex. $\text{ZnS}$ blende) ;
>      - $0.414 \le r_C/r_A < 0.732 \implies$ coordinence **$6$** (octaédrique, ex. $\text{NaCl}, \text{MgO}$) ;
>      - $0.732 \le r_C/r_A < 1 \implies$ coordinence **$8$** (cubique, ex. $\text{CsCl}$).
> - **Plan $(nh\; nk\; nl)$ vs plan $(hkl)$** : en cristallographie descriptive, conserver un facteur entier comme dans **$(200)$** désigne le plan parallèle à $(100)$ passant à la fraction **$1/2$** de l'axe $\vec{a}$ (distance à l'origine $d_{200} = a/2$), essentiel à la fois pour visualiser les plans intérieurs d'un motif complexe et pour la diffraction RX !

---

### Exercice 7 — Vrai / Faux : Viscosité, Cristallin vs Amorphe, Réseaux de Bravais & Diffraction `[Série 4 Ex 1]`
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

> [!success]- Correction détaillée — Exercice 7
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
