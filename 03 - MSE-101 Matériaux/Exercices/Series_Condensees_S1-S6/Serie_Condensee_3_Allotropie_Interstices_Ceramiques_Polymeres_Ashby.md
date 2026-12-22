---
title: "Série Condensée 3 — Allotropie, Sites Interstitiels, Céramiques, Polymères & Cartes d'Ashby"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "4-5"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
  - theme/sites-interstitiels
  - theme/ceramiques
  - theme/polymeres
  - theme/ashby
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Condensee_2_Cristallographie_Defauts_Miller_Diffraction|← Série Condensée 2]] · [[Serie_Condensee_4_Elasticite_Traction_Dislocations_Durcissement|Série Condensée 4 →]]

# Série Condensée 3 — Allotropie, Sites Interstitiels, Céramiques, Polymères & Cartes d'Ashby

> [!info] Couverture & Sélection (Série 5 complète)
> - **Inclus (6 exercices complets)** : `Série 5` Ex 1, 2, 3, 4, 5, 6 — toute la Série 5 est conservée car chacun de ses 6 exercices est un classique majeur d'examen (transformation $\text{Fe}_\alpha \leftrightarrow \text{Fe}_\gamma$ & sites interstitiels du carbone dans les aciers, céramique pérovskite $\text{BaTiO}_3$, sélection d'allègement sur carte d'Ashby $E/\rho$, polycondensation du PET et déduction théorique du module de Young $E$ depuis Lennard-Jones).

---

### Exercice 1 — Polymorphisme du Fer & Sites interstitiels du Carbone dans les aciers `[Série 5 Ex 2]`
- [ ] a) À $912^\circ\text{C}$, le fer subit une transformation allotropique en phase solide : il passe de la **ferrite $\text{Fe}_\alpha$** (réseau **CC**, stable à $T < 912^\circ\text{C}$, rayon atomique $r_{\text{CC}} = 0.124\text{ nm}$) à l'**austénite $\text{Fe}_\gamma$** (réseau **CFC**, stable à $T > 912^\circ\text{C}$, rayon atomique $r_{\text{CFC}} = 0.127\text{ nm}$). Avec $M_{\text{Fe}} = 56\text{ g/mol}$, calculer les masses volumiques $\rho_{\text{CC}}$ et $\rho_{\text{CFC}}$ ainsi que la variation relative de densité $\frac{\Delta\rho}{\rho}$ lors de cette transition.
- [ ] b) Dans les aciers, le carbone ($r_{\text{C}} \approx 0.077\text{ nm}$) s'insère dans les **sites interstitiels** du fer. À l'aide de la maille CFC ci-dessous (attention : les sphères dessinées ne sont pas à l'échelle de contact), calculer le rayon maximal $r_{i,\text{octa}}^{\text{CFC}}$ d'une sphère pouvant s'insérer sans distorsion dans le **site octaédrique** au centre d'une maille CFC du fer ($r_{\text{CFC}} = 0.127\text{ nm}$).

![[mse101_sc3_site_octa_enonce.png|240]]

- [ ] c) Dans la structure **CC** du fer, le plus grand site interstitiel est le **site tétraédrique** (situé par exemple en $(0, \frac{1}{2}, \frac{1}{4})$ sur une face), qui accepte une sphère de rayon maximal $r_{i,\text{tétra}}^{\text{CC}} = 0.036\text{ nm}$. Démontrer géométriquement cette valeur à partir de $r_{\text{CC}} = 0.124\text{ nm}$, et en déduire dans quelle phase ($\text{Fe}_\alpha$ CC ou $\text{Fe}_\gamma$ CFC) le carbone est beaucoup plus soluble !

> [!tip]- Indice
> - En **CFC**, coupe la maille par le plan médian $(020)$ (à mi-hauteur) : les 4 atomes des faces forment un carré de côté $\frac{a_{\text{CFC}}}{\sqrt{2}} = 2r_{\text{CFC}}$ et l'arête $a_{\text{CFC}}$ contient $2r_{\text{CFC}} + 2r_i$ !
> - En **CC**, place l'interstice en $(0, \frac{1}{2}, \frac{1}{4})$ sur une face $(100)$ : sa distance aux deux sommets $(0,0,0), (0,1,0)$ et aux deux centres de mailles $(\pm\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$ vaut $r_{\text{CC}} + r_i = \sqrt{(\frac{a}{2})^2 + (\frac{a}{4})^2} = \frac{\sqrt{5}}{4}a_{\text{CC}}$ !

> [!success]- Correction détaillée — Exercice 1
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

### Exercice 2 — Structure cristalline d'une céramique pérovskite ($\text{BaTiO}_3$) `[Série 5 Ex 3]`
- [ ] Le titanate de baryum est un oxyde ferroélectrique cristallisant dans la structure **pérovskite** cubique représentée ci-dessous (avec un ion Titane à chacun des 8 sommets du cube dessiné, un ion Baryum au centre du cube et des ions Oxygène au milieu des 12 arêtes).

![[mse101_sc3_batio3_enonce.png|300]]

  a) Déterminer la **formule brute** (et donc le motif chimique) du titanate de baryum *(astuce : on peut compter directement sur la maille dessinée ou translater l'origine de la maille sur un atome de Baryum)*.
  b) En plaçant l'origine $(0,0,0)$ du cube sur un atome de **Baryum**, représenter schématiquement la disposition des atomes de $\text{Ba}$, $\text{Ti}$ et $\text{O}$ dans les plans **$(100)$**, **$(200)$**, **$(110)$** et **$(111)$**.
  c) Calculer le paramètre de maille $a$ (en $\text{Å}$) sachant que la masse volumique vaut $\rho = 6000\text{ kg/m}^3$ ($M_{\text{Ti}} = 48\text{ g/mol}$, $M_{\text{Ba}} = 137\text{ g/mol}$, $M_{\text{O}_2} = 32\text{ g/mol} \implies M_{\text{O}} = 16\text{ g/mol}$).

> [!tip]- Indice
> Attention à la distinction entre le plan **$(100)$** (face du cube en $x = a$ ou $x = 0$) et le plan **$(200)$** (plan parallèle coupant l'axe $x$ à **mi-maille** $x = a/2$, qui passe donc par le centre du cube !).

> [!success]- Correction détaillée — Exercice 2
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

### Exercice 3 — Câble de treuil & Allègement par carte d'Ashby ($E$ vs $\rho$) `[Série 5 Ex 4]`
- [ ] Le câble en acier d'un treuil possède une section utile $S = 20\text{ mm}^2$ et une longueur initiale $L_0 = 1\text{ m}$. Il sert à soulever verticalement à vitesse constante une charge de masse $m = 200\text{ kg}$ ($g = 9.81\text{ m/s}^2$, module de Young de l'acier $E = 210\text{ GPa}$).
  a) Calculer la contrainte normale $\sigma$ dans la section du câble.
  b) En supposant le régime purement élastique, calculer la déformation $\varepsilon$ (en $\%$) et l'allongement $\Delta L$ (en $\text{mm}$) du câble.
  c) On souhaite installer ce treuil sur un véhicule léger en remplaçant l'acier par un matériau présentant une **rigidité spécifique $E / \rho$ équivalente** pour réduire la masse. Expliquer comment tracer la droite de sélection correspondante sur la carte d'Ashby $(\log \rho, \log E)$ ci-dessous et identifier les familles de matériaux candidates.
  d) Citer au moins trois autres critères essentiels d'ingénierie à vérifier avant de valider ce matériau alternatif !

![[mse101_sc3_ashby_enonce.png|480]]

> [!tip]- Indice
> Rappel d'or d'unités : $\dfrac{\text{Force en N}}{\text{Section en mm}^2} = \text{Contrainte directement en }\textbf{MPa}$ ! Sur un diagramme log-log, $E/\rho = C \iff \log E = \log\rho + \log C$ est une **droite de pente $+1$** passant par le point de l'acier !

> [!success]- Correction détaillée — Exercice 3
> a) **Contrainte de traction dans le câble** :
>    $$\sigma = \frac{F}{S} = \frac{mg}{S} = \frac{200 \times 9.81\text{ N}}{20\text{ mm}^2} = \frac{1962\text{ N}}{20\text{ mm}^2} = \mathbf{98.1\text{ MPa}} \quad (\approx 100\text{ MPa avec } g = 10\text{ m/s}^2)$$
>
> b) **Déformation élastique & allongement** (loi de Hooke $\sigma = E\varepsilon$ avec $E = 210\text{ GPa} = 210\,000\text{ MPa}$) :
>    $$\varepsilon = \frac{\sigma}{E} = \frac{98.1}{210\,000} \approx \mathbf{4.67 \times 10^{-4} \approx 0.047\%}, \qquad \Delta L = \varepsilon\,L_0 \approx 4.67 \times 10^{-4} \times 1000\text{ mm} \approx \mathbf{0.47\text{ mm}}$$
>
> c) **Sélection sur la carte d'Ashby ($E / \rho = \text{cste}$)** :
>    Pour l'acier ($E \approx 210\text{ GPa}$, $\rho \approx 7.8\text{ Mg/m}^3$), $\dfrac{E}{\rho} \approx 27\text{ GPa}/(\text{Mg/m}^3)$.
>    En échelle bilogarithmique : $\log E = \mathbf{1}\cdot\log\rho + \log(E/\rho)$ est une **droite de pente $1$** passant par la bulle des aciers (par ex. passant par $(\rho = 7.8, E = 210)$ et $(\rho = 0.078, E = 2.1)$).
>    En suivant cette droite vers les faibles densités (en bas à gauche), on traverse :
>    - les alliages légers métalliques (**alliages d'aluminium, de titane, de magnésium**, qui ont tous sensiblement le **même rapport $E/\rho \approx 25\text{–}27$** que l'acier !) ;
>    - les **composites à fibres de carbone (CFRP)** (qui se situent *au-dessus* de la droite, donc offrent un rapport $E/\rho$ encore meilleur pour une densité $\sim 1.5\text{–}1.6\text{ Mg/m}^3$) ;
>    - le **bois sollicité parallèlement au fil** *(et certaines céramiques techniques comme $\text{SiC}, \text{Al}_2\text{O}_3$ très au-dessus, mais inutilisables en câble souple !)*.
>
> ![[mse101_sc3_ashby_corrige.png|480]]
>
> d) **Critères complémentaires indispensables pour un câble de treuil** :
>    1. **Limite d'élasticité $\sigma_y$ et résistance à la traction $\sigma_m$** (ne pas plastifier ni rompre sous $\sim 100\text{ MPa}$ avec un coefficient de sécurité : exclut les bois tendres ou polymères non orientés) ;
>    2. **Ténacité $K_{Ic}$ et ductilité** (tolérance aux chocs/entailles sans rupture fragile brutale : exclut d'emblée toutes les céramiques massives !) ;
>    3. **Souplesse d'enroulement en flexion sur le tambour** (nécessite de toronner des fibres fines : câble CFRP/aramide Kevlar/HMPE Dyneema ou câble métallique), **résistance à la fatigue / à l'abrasion / à la corrosion** et **coût**.

> [!abstract]- Théorie brute (Rappel de cours) — Loi de Hooke Uniaxiale & Méthode des Indices de Performance d'Ashby
> - **Contrainte & Déformation nominales (ingénieur) en traction uniaxiale** :
>   $$\sigma_n = \frac{F}{S_0}\text{ [Pa = N/m}^2\text{ ; MPa = N/mm}^2\text{]}, \qquad \varepsilon_n = \frac{L - L_0}{L_0} = \frac{\Delta L}{L_0}\text{ [-]}, \qquad \sigma_n = E\,\varepsilon_n$$
> - **Méthode de sélection de matériaux d'Ashby** :
>   1. Exprimer l'**objectif** à minimiser (ex. la masse $m = \rho S L_0$) et la **contrainte fonctionnelle** (ex. raideur imposée $k = \frac{F}{\Delta L} = \frac{E S}{L_0}$).
>   2. Éliminer la variable géométrique libre (la section $S = \frac{k L_0}{E}$) dans l'objectif :
>      $$m = k L_0^2 \left(\frac{\rho}{E}\right) \implies \text{minimiser } m \iff \text{maximiser l'indice } \mathbf{M_1 = \frac{E}{\rho}}$$
>   3. Sur une carte $\log E$ en fonction de $\log\rho$, une courbe iso-indice $E^\alpha / \rho = C$ devient la droite $\log E = \dfrac{1}{\alpha}\log\rho + \dfrac{1}{\alpha}\log C$ de **pente $1/\alpha$** :
>      - Tirant en traction ($M_1 = E/\rho$) $\longrightarrow$ **pente $1$** ;
>      - Poutre en flexion ($M_2 = E^{1/2}/\rho$) $\longrightarrow$ **pente $2$** ;
>      - Plaque en flexion ($M_3 = E^{1/3}/\rho$) $\longrightarrow$ **pente $3$**.
>      Tous les matériaux situés **sur** la droite sont équivalents ; ceux situés **au-dessus à gauche** sont plus performants (plus légers à même rigidité).

---

### Exercice 4 — Synthèse par polycondensation du Polyéthylène Téréphtalate (PET) `[Série 5 Ex 5]`
- [ ] Le polyéthylène téréphtalate (**PET**, plastique des bouteilles d'eau et fibres textiles) est synthétisé par réaction entre l'éthylène glycol ($\text{C}_2\text{H}_6\text{O}_2$) et l'acide téréphtalique ($\text{C}_8\text{H}_6\text{O}_4$) selon le schéma incomplet ci-dessous :

![[mse101_sc3_pet_enonce.png|540]]

  a) Compléter la formule développée des réactifs et de l'unité répétitive du PET avec toutes les liaisons covalentes appropriées (simples et doubles), identifier la molécule de **résidu** éliminée et nommer ce mécanisme de polymérisation.
  b) Calculer la masse molaire $M_m$ d'un motif constitutif (unité répétée) du PET ($M_{\text{C}} = 12$, $M_{\text{H}} = 1$, $M_{\text{O}} = 16\text{ g/mol}$).
  c) On produit $10^3$ bouteilles de $10\text{ g}$ chacune à partir d'un PET présentant un degré de polymérisation moyen $n = 250$. Calculer la masse totale de résidu libérée lors de l'élaboration de ce lot de PET.

> [!tip]- Indice
> Chaque atome de Carbone doit former exactement **4 liaisons**, chaque Oxygène **2 liaisons** et chaque Hydrogène **1 liaison** (le cycle central à 6 carbones est un cycle aromatique benzénique à 3 doubles liaisons conjuguées !). Attention : former **1 unité répétitive** de PET nécessite **2 fonctions ester**, donc élimine **2 molécules d'eau** !

> [!success]- Correction détaillée — Exercice 4
> a) **Formules développées, liaisons ester & résidu de polycondensation** :
>    - L'éthylène glycol est un diol ($\text{HO}-\text{CH}_2-\text{CH}_2-\text{OH}$, liaisons simples) ; l'acide téréphtalique est un diacide carboxylique aromatique ($\text{HOOC}-\text{C}_6\text{H}_4-\text{COOH}$, cycle benzénique à 3 doubles liaisons $\text{C}=\text{C}$ alternées et deux groupes $-\text{C}(=\text{O})-\text{OH}$).
>    - L'estérification entre $-\text{OH}$ et $-\text{COOH}$ forme un pont ester $-\text{O}-\text{C}(=\text{O})-$ en libérant une molécule d'**eau $\text{H}_2\text{O}$**. Pour enchaîner $n$ unités répétitives dans la chaîne, il se forme $2n$ liaisons ester (à une extrémité près), libérant **$2n$ molécules d'eau $\text{H}_2\text{O}$** : il s'agit d'une **polymérisation par condensation (polycondensation)**.
>
> ![[mse101_sc3_pet_corrige.png|540]]
>
> b) **Masse molaire de l'unité répétitive du PET ($\text{C}_{10}\text{H}_8\text{O}_4$)** :
>    *(Vérification : $\text{C}_2\text{H}_6\text{O}_2 + \text{C}_8\text{H}_6\text{O}_4 - 2\,\text{H}_2\text{O} = \text{C}_{10}\text{H}_8\text{O}_4$ !)*
>    $$M_m(\text{PET}) = 10 \times 12 + 8 \times 1 + 4 \times 16 = 120 + 8 + 64 = \mathbf{192\text{ g/mol}}$$
>
> c) **Masse totale d'eau libérée pour $10^3$ bouteilles de $10\text{ g}$ ($m_{\text{PET}} = 10\text{ kg}$)** :
>    - Masse molaire d'une chaîne macromoléculaire ($n = 250$) : $M_{\text{chaîne}} = n \cdot M_m = 250 \times 192\text{ g/mol} = 48\,000\text{ g/mol} = 48\text{ kg/mol}$.
>    - Nombre de moles de chaînes (ou plus directement nombre de moles de motifs répétés $N_{\text{motifs}} = \frac{10\,000\text{ g}}{192\text{ g/mol}} \approx 52.08\text{ mol}$) :
>      - *Calcul exact* : $2\text{ mol}$ d'$\text{H}_2\text{O}$ par mole de motif répété $\implies n_{\text{H}_2\text{O}} = 2 \times \frac{10\,000}{192} \approx 104.17\text{ mol} \implies m_{\text{H}_2\text{O}} = 104.17 \times 18 \approx \mathbf{1.875\text{ kg}}$.
>      - *(Note : en arrondissant intermédiairement $n_{\text{PET}} = 10/48 \approx 0.2\text{ mol}$ comme dans le corrigé, $500 \times 0.2 = 100\text{ mol}$ d'eau donne **$1.8\text{ kg}$**.)*

> [!abstract]- Théorie brute (Rappel de cours) — Chimie, Masses Molaires & Classification des Polymères
> - **Les 2 grands mécanismes de polymérisation** :
>   1. **Polyaddition (polymérisation en chaîne)** : ouverture d'une double liaison $\text{C}=\text{C}$ (ex. éthylène $\text{CH}_2=\text{CH}_2 \to \text{PE}$, styrène $\to \text{PS}$, chlorure de vinyle $\to \text{PVC}$) **sans élimination de sous-produit** ($M_{\text{motif}} = M_{\text{monomère}}$).
>   2. **Polycondensation (polymérisation par étapes)** : réaction chimique entre groupements fonctionnels (diol + diacide $\to$ polyester PET ; diamine + diacide $\to$ polyamide PA/Nylon) **avec élimination d'une petite molécule résidu** ($\text{H}_2\text{O}$, $\text{HCl}\dots$), donc $M_{\text{motif}} = \sum M_{\text{réactifs}} - \sum M_{\text{résidus}}$.
> - **Degré de polymérisation & Distribution des masses molaires** :
>   - $DP \equiv n = \dfrac{M_{\text{polymère}}}{M_m}$ (nombre moyen d'unités répétitives par chaîne).
>   - Moyenne en nombre $\bar{M}_n = \sum x_i M_i$ vs moyenne en masse $\bar{M}_w = \sum w_i M_i = \frac{\sum N_i M_i^2}{\sum N_i M_i}$ ; indice de polydispersité $I_p = \dfrac{\bar{M}_w}{\bar{M}_n} \ge 1$.
> - **Les 3 grandes familles thermomécaniques de polymères** :
>   - **Thermoplastiques (TP)** (PE, PP, PET, PS, PVC, PA) : chaînes linéaires ou ramifiées liées entre elles par liaisons secondaires (Van der Waals / ponts H) $\implies$ **fondent / ramollissent réversiblement** au chauffage (**recyclables** par refusion !).
>   - **Thermodurcissables (TD)** (époxy, phénoliques, polyesters insaturés) : réseau 3D fortement **réticulé par liaisons covalentes** inter-chaînes $\implies$ **ne fondent pas** (se dégradent chimiquement à haute température, rigides).
>   - **Élastomères** (caoutchoucs vulcanisés, silicones, utilisés à $T > T_g$) : chaînes souples faiblement réticulées $\implies$ très grandes déformations élastiques réversibles ($> 100\text{–}500\%$) d'origine **entropique** ($E$ faible de quelques $\text{MPa}$, et $E \propto T$ !).

---

### Exercice 5 — Du potentiel de Lennard-Jones au module d'élasticité théorique $E$ d'un cristal `[Série 5 Ex 6]`
- [ ] On modélise un cristal **cubique simple** parfait de paramètre de maille à l'équilibre $a = r_0 = 2\text{ Å}$ dans lequel les atomes premiers voisins interagissent le long des arêtes $\langle 100 \rangle$ via le potentiel de Lennard-Jones :
  $$V(r) = \varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^6\right]$$
  *(Attention : ici $r_0 = a$ désigne la **distance centre-à-centre d'équilibre** entre deux atomes voisins !)*
  a) Rappeler la force interatomique $F(r) = -\frac{dV}{dr}$ et la force extérieure $-F(r)$ à exercer pour écarter deux atomes à la distance $r$.
  b) En considérant une traction uniaxiale selon $[100]$ où chaque liaison atomique supporte l'effort sur l'aire élémentaire $A = a^2 = r_0^2$ d'une face de maille cubique simple, exprimer la contrainte macroscopique $\sigma(r)$ en fonction de $r$.
  c) En exprimant la déformation uniaxiale infinitésimale autour de $r_0$ par $d\varepsilon = \dfrac{dr}{r_0}$, démontrer l'expression analytique du module de Young théorique $E = \left.\dfrac{d\sigma}{d\varepsilon}\right|_{r = r_0}$ en fonction de $\varepsilon_0$ et $r_0$.
  d) Calculer numériquement $E$ (en $\text{GPa}$) pour $\varepsilon_0 = 1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$ et $r_0 = 2\text{ Å}$, et comparer à la carte d'Ashby.

> [!tip]- Indice
> Utilise la règle de dérivation composée $\left.\dfrac{d\sigma}{d\varepsilon}\right|_{r_0} = \left.\dfrac{d\sigma}{dr / r_0}\right|_{r_0} = r_0\left.\dfrac{d\sigma}{dr}\right|_{r_0}$ ! Et vérifie bien que $\sigma(r_0) = 0$.

> [!success]- Correction détaillée — Exercice 5
> a) **Force interatomique & force de traction appliquée** :
>    $$F(r) = -\frac{dV}{dr} = -12\varepsilon_0\left(-\frac{r_0^{12}}{r^{13}} + \frac{r_0^6}{r^7}\right) \implies F_{\text{ext}}(r) = -F(r) = 12\varepsilon_0\left(\frac{r_0^6}{r^7} - \frac{r_0^{12}}{r^{13}}\right)$$
>
> b) **Contrainte de traction selon $[100]$ sur une aire par liaison $A = r_0^2$** :
>    $$\sigma(r) = \frac{F_{\text{ext}}(r)}{r_0^2} = \frac{12\varepsilon_0}{r_0^2}\left(\frac{r_0^6}{r^7} - \frac{r_0^{12}}{r^{13}}\right) \qquad \big(\text{on vérifie bien } \sigma(r_0) = 0\big)$$
>
> c) **Module d'élasticité théorique $E$ à l'équilibre $r = r_0$** :
>    Avec $\varepsilon = \dfrac{r - r_0}{r_0} \implies d\varepsilon = \dfrac{dr}{r_0}$, le module de Young est la pente tangente à l'origine ($\varepsilon = 0 \iff r = r_0$) :
>    $$E = \left.\frac{d\sigma}{d\varepsilon}\right|_{r_0} = r_0\left.\frac{d\sigma}{dr}\right|_{r_0} = \frac{12\varepsilon_0}{r_0}\left[-7\,\frac{r_0^6}{r^8} + 13\,\frac{r_0^{12}}{r^{14}}\right]_{r = r_0} = \frac{12\varepsilon_0}{r_0}\cdot\frac{6}{r_0^2} = \mathbf{\frac{72\,\varepsilon_0}{r_0^3} = \frac{72\,\varepsilon_0}{a^3}}$$
>    *(On retrouve directement $E = \dfrac{1}{r_0}\left.\dfrac{d^2 V}{dr^2}\right|_{r_0}$ : le module de Young est proportionnel à la **courbure du puits de potentiel** divisée par $r_0$ !)*
>
> d) **Application numérique** ($\varepsilon_0 = 1.6 \times 10^{-19}\text{ J}$, $r_0 = 2 \times 10^{-10}\text{ m} \implies r_0^3 = 8 \times 10^{-30}\text{ m}^3$) :
>    $$E = \frac{72 \times 1.6 \times 10^{-19}\text{ J}}{8 \times 10^{-30}\text{ m}^3} = 1.44 \times 10^{12}\text{ J/m}^3 = 1.44 \times 10^{12}\text{ Pa} = \mathbf{1440\text{ GPa}}$$
>    *Comparaison avec Ashby* : $1440\text{ GPa}$ se situe tout en haut du diagramme d'Ashby (comparable au diamant $\sim 1000\text{ GPa}$ ou carbures covalents très durs, supérieur aux métaux courants $70\text{–}400\text{ GPa}$ dont la distance $r_0 \sim 2.5\text{–}3\text{ Å}$ est un peu plus grande — comme $E \propto 1/r_0^3$, passer de $2\text{ Å}$ à $2.8\text{ Å}$ divise déjà $E$ par $(1.4)^3 \approx 2.75$, donnant $\sim 500\text{ GPa}$, le bon ordre de grandeur physique !).

> [!abstract]- Théorie brute (Rappel de cours) — Origine Atomique du Module d'Élasticité $E$
> - **Lien fondamental Microscopique $\longleftrightarrow$ Macroscopique** :
>   La déformation élastique linéaire correspond à un **très léger étirement réversible des liaisons interatomiques** autour de leur position d'équilibre $r_0$ ($\varepsilon \ll 1\%$). En développant le potentiel $V(r)$ à l'ordre 2 autour de $r_0$ :
>   $$V(r) \approx V(r_0) + \frac{1}{2}\underbrace{\left.\frac{d^2 V}{dr^2}\right|_{r_0}}_{S_0\text{ (raideur liaison)}}(r - r_0)^2 \implies F_{\text{ext}}(r) \approx S_0\,(r - r_0)$$
>   Pour une liaison par surface $\sim r_0^2$ et $r - r_0 = r_0\,\varepsilon$, on obtient $\sigma = \dfrac{F_{\text{ext}}}{r_0^2} \approx \left(\dfrac{S_0}{r_0}\right)\varepsilon$, d'où la loi universelle :
>   $$E \sim \frac{S_0}{r_0} = \frac{1}{r_0}\left.\frac{d^2 V}{dr^2}\right|_{r_0}$$
> - **Conséquence capitale en métallurgie** : comme $E$ ne dépend que de la nature chimique des liaisons majoritaires et de la distance interatomique $r_0$, **les traitements microstructuraux** (écrouissage, taille de grains, faible ajout d'éléments d'alliage, précipitation dans le Duralumin ou trempe d'un acier) **ne modifient quasiment PAS le module de Young $E$**, alors qu'ils multiplient la limite d'élasticité $\sigma_y$ par $5$ à $10$ !

---

### Exercice 6 — Vrai / Faux : Polymères, Céramiques & Élasticité Linéaire `[Série 5 Ex 1]`
- [ ] Indiquer si chaque affirmation est **Vraie** ou **Fausse** et justifier brièvement :
  a) Un polymère **thermodurcissable** contient des liaisons covalentes entre les chaînes qui l'empêchent de fondre lorsqu'il est chauffé (il finit par se dégrader si on chauffe trop).
  b) Les céramiques ont tendance à former des structures cristallines plus complexes et plus difficiles à cristalliser que les métaux.
  c) La masse molaire d'un polymère dépend du type d'atomes qui le forment, mais pas de son degré de polymérisation.
  d) La déformation $\varepsilon$ est sans dimension, tandis que la contrainte $\sigma$ a la dimension d'une pression ($[\text{Pa}] = [\text{N/m}^2]$).
  e) Si le module de Young $E$ d'un matériau est très grand, cela signifie qu'il est très **résistant à la rupture**.
  f) Lors d'une déformation **élastique** linéaire, le volume du matériau est toujours conservé.
  g) Le module de Young d'un polymère est en général très inférieur à celui d'une céramique.

> [!tip]- Indice
> Attention aux deux confusions classiques : **rigidité ($E$)** $\neq$ **résistance ($\sigma_y, \sigma_m$)** ou **ténacité ($K_{Ic}$)**, et la conservation du volume a lieu en **plasticité** (ou en élasticité uniquement si le coefficient de Poisson vaut $\nu = 0.5$, comme les élastomères) !

> [!success]- Correction détaillée — Exercice 6
> - **a) VRAI.** Les ponts covalents de réticulation 3D empêchent tout écoulement visqueux des chaînes (non fusible, non recyclable par refusion).
> - **b) VRAI.** Les motifs pluri-atomiques et les contraintes d'électroneutralité/directionalité rendent la cristallisation plus lente et complexe que pour les métaux purs monoatomiques (d'où la formation aisée de verres silicatés !).
> - **c) FAUX.** $M_{\text{polymère}} = DP \times M_{\text{motif}}$ : elle est directement proportionnelle au **degré de polymérisation** $DP$ (atteignant des dizaines ou centaines de $\text{kg/mol}$).
> - **d) VRAI.** $\varepsilon = \Delta L / L_0$ $[-]$ et $\sigma = F / S_0$ $[\text{N/m}^2 = \text{Pa}]$.
> - **e) FAUX.** Un grand module de Young $E$ signifie que le matériau est très **rigide** (peu déformable élastiquement), pas qu'il résiste à la rupture ! Exemple : une craie ou une céramique poreuse est très rigide (grand $E$) mais casse facilement en traction à cause des microfissures (faible ténacité $K_{Ic}$).
> - **f) FAUX.** En traction élastique uniaxiale, la variation relative de volume vaut $\dfrac{\Delta V}{V_0} \approx (1 - 2\nu)\varepsilon$ : le volume **augmente** en traction pour tous les matériaux courants ($\nu \approx 0.2\text{–}0.35 < 0.5$). Il n'est conservé en élasticité que si **$\nu = 0.5$** (élastomères incompressibles). *(À l'inverse, la déformation **plastique** par glissement de dislocations conserve le volume !)*
> - **g) VRAI.** Sur la carte d'Ashby, $E_{\text{polymères}} \sim 10^{-3}\text{ à }5\text{ GPa}$ (on tire surtout sur les liaisons secondaires Van der Waals entre chaînes), contre $E_{\text{céramiques}} \sim 100\text{ à }1000\text{ GPa}$ (liaisons iono-covalentes 3D très raides).

> [!abstract]- Théorie brute (Rappel de cours) — Constantes Élastiques Isotopes ($E, G, K, \nu$) & Ordres de Grandeur
> - **Coefficient de Poisson $\nu$ & Variation relative de volume en élasticité linéaire** (traction selon $x$, $\sigma_{xx} = \sigma$) :
>   $$\varepsilon_{xx} = \frac{\sigma}{E}, \qquad \varepsilon_{yy} = \varepsilon_{zz} = -\nu\,\varepsilon_{xx}, \qquad \frac{\Delta V}{V_0} \approx \varepsilon_{xx} + \varepsilon_{yy} + \varepsilon_{zz} = (1 - 2\nu)\varepsilon_{xx}$$
>   Valeurs typiques de $\nu$ : **Céramiques $\approx 0.20\text{–}0.25$** · **Métaux $\approx 0.30\text{–}0.35$** · **Thermoplastiques $\approx 0.35\text{–}0.42$** · **Élastomères $\approx 0.50$** (incompressibles : $\Delta V = 0$).
> - **Relations entre module de Young $E$, module de cisaillement $G$ et module de compressibilité $K$ (matériau isotrope)** :
>   $$G = \frac{E}{2(1 + \nu)}, \qquad K = \frac{E}{3(1 - 2\nu)}$$
> - **Ordres de grandeur du module de Young $E$ à connaître par cœur** :
>   - **Élastomères** : $0.001\text{ à }0.05\text{ GPa}$ ($1\text{–}50\text{ MPa}$)
>   - **Polymères courants (PE, PP, PET, Nylon, Époxy)** : $0.5\text{ à }4\text{ GPa}$
>   - **Métaux** : $\text{Mg }45\text{ GPa}$ · **$\text{Al }70\text{ GPa}$** · $\text{Ti }110\text{ GPa}$ · $\text{Cu }120\text{ GPa}$ · **Aciers $210\text{ GPa}$** · $\text{W }400\text{ GPa}$
>   - **Verre de silice** : $\sim 70\text{ GPa}$ · **Céramiques techniques ($\text{Al}_2\text{O}_3, \text{SiC}$, Diamant)** : $300\text{ à }1000\text{ GPa}$.
