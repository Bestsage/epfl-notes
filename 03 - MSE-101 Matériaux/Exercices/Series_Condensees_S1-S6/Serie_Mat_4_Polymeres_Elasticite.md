---
title: "Module 4 — Polymères & Élasticité"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "5-6"
planning: "2027-01-19"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Mat_3_Cristaux|← Module 3]] · [[Serie_Mat_5_Plasticite_Durcissement|Module 5 →]]

# Module 4 — Polymères & Élasticité

**Au planning :** remplacé par le [[Serie_Mat_11_Mecanique_Examen|module 11]], à piocher en bonus · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** les modules 2 et 3 (Lennard-Jones, mailles).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Synthèse par polycondensation du Polyéthylène Téréphtalate (PET) | Rapide |
| 2 | Du potentiel de Lennard-Jones au module d'élasticité théorique $E$ d'un cristal | À fond |
| 3 | Câble de treuil & Allègement par carte d'Ashby ($E$ vs $\rho$) | Rapide |
| 4 | Dimensionnement mécanique d'un paquet suspendu par deux fils de Nylon | À fond |
| 5 | Vrai / Faux : Polymères, Céramiques & Élasticité Linéaire | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Synthèse par polycondensation du Polyéthylène Téréphtalate (PET) `[Série 5 Ex 5]`
- [ ] Le polyéthylène téréphtalate (**PET**, plastique des bouteilles d'eau et fibres textiles) est synthétisé par réaction entre l'éthylène glycol ($\text{C}_2\text{H}_6\text{O}_2$) et l'acide téréphtalique ($\text{C}_8\text{H}_6\text{O}_4$) selon le schéma incomplet ci-dessous :

![[mse101_sc3_pet_enonce.png|540]]

  a) Compléter la formule développée des réactifs et de l'unité répétitive du PET avec toutes les liaisons covalentes appropriées (simples et doubles), identifier la molécule de **résidu** éliminée et nommer ce mécanisme de polymérisation.
  b) Calculer la masse molaire $M_m$ d'un motif constitutif (unité répétée) du PET ($M_{\text{C}} = 12$, $M_{\text{H}} = 1$, $M_{\text{O}} = 16\text{ g/mol}$).
  c) On produit $10^3$ bouteilles de $10\text{ g}$ chacune à partir d'un PET présentant un degré de polymérisation moyen $n = 250$. Calculer la masse totale de résidu libérée lors de l'élaboration de ce lot de PET.

> [!tip]- Indice
> Chaque atome de Carbone doit former exactement **4 liaisons**, chaque Oxygène **2 liaisons** et chaque Hydrogène **1 liaison** (le cycle central à 6 carbones est un cycle aromatique benzénique à 3 doubles liaisons conjuguées !). Attention : former **1 unité répétitive** de PET nécessite **2 fonctions ester**, donc élimine **2 molécules d'eau** !

> [!success]- Correction détaillée — Exercice 1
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

### Exercice 2 — Du potentiel de Lennard-Jones au module d'élasticité théorique $E$ d'un cristal `[Série 5 Ex 6]`
- [ ] On modélise un cristal **cubique simple** parfait de paramètre de maille à l'équilibre $a = r_0 = 2\text{ Å}$ dans lequel les atomes premiers voisins interagissent le long des arêtes $\langle 100 \rangle$ via le potentiel de Lennard-Jones :
  $$V(r) = \varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^6\right]$$
  *(Attention : ici $r_0 = a$ désigne la **distance centre-à-centre d'équilibre** entre deux atomes voisins !)*
  a) Rappeler la force interatomique $F(r) = -\frac{dV}{dr}$ et la force extérieure $-F(r)$ à exercer pour écarter deux atomes à la distance $r$.
  b) En considérant une traction uniaxiale selon $[100]$ où chaque liaison atomique supporte l'effort sur l'aire élémentaire $A = a^2 = r_0^2$ d'une face de maille cubique simple, exprimer la contrainte macroscopique $\sigma(r)$ en fonction de $r$.
  c) En exprimant la déformation uniaxiale infinitésimale autour de $r_0$ par $d\varepsilon = \dfrac{dr}{r_0}$, démontrer l'expression analytique du module de Young théorique $E = \left.\dfrac{d\sigma}{d\varepsilon}\right|_{r = r_0}$ en fonction de $\varepsilon_0$ et $r_0$.
  d) Calculer numériquement $E$ (en $\text{GPa}$) pour $\varepsilon_0 = 1\text{ eV} = 1.6 \times 10^{-19}\text{ J}$ et $r_0 = 2\text{ Å}$, et comparer à la carte d'Ashby.

> [!tip]- Indice
> Utilise la règle de dérivation composée $\left.\dfrac{d\sigma}{d\varepsilon}\right|_{r_0} = \left.\dfrac{d\sigma}{dr / r_0}\right|_{r_0} = r_0\left.\dfrac{d\sigma}{dr}\right|_{r_0}$ ! Et vérifie bien que $\sigma(r_0) = 0$.

> [!success]- Correction détaillée — Exercice 2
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

### Exercice 4 — Dimensionnement mécanique d'un paquet suspendu par deux fils de Nylon `[Série 6 Ex 5]`
- [ ] Une masse $m = 100\text{ kg}$ est suspendue au point $A$ ($50\text{ cm}$ sous une poutre horizontale rigide) par deux fils cylindriques en nylon : le fil **$AB$** de diamètre $d_1 = 6\text{ mm}$ incliné à $60^\circ$ sous l'horizontale, et le fil **$AC$** de diamètre $d_2 = 5\text{ mm}$ incliné à $45^\circ$ sous l'horizontale (on néglige le poids propre des fils ; $g = 9.81\text{ m/s}^2$ ; pour le nylon : $E = 3\text{ GPa}$, $\nu = 0.35$, limite d'élasticité $\sigma_y = 45\text{ MPa}$).

![[mse101_sc4_fils_nylon_enonce.png|400]]

  a) En écrivant l'équilibre statique des forces au nœud $A$, calculer les tensions $F_1$ et $F_2$ dans les fils $AB$ et $AC$, puis les contraintes normales $\sigma_{AB}$ et $\sigma_{AC}$ qui s'exercent dans la section de chacun des deux fils.
  b) Calculer l'allongement élastique $\Delta L_{AB}$ et $\Delta L_{AC}$ mesuré sur chacun des deux fils. *(Le coefficient de Poisson $\nu$ intervient-il ici ? À quoi servirait-il ?)*
  c) Déterminer la **masse maximale $m_{\max}$** que cet assemblage peut soutenir sans qu'**aucun** des deux fils ne subisse de déformation plastique.

> [!tip]- Indice
> Attention aux **rayons** vs **diamètres** pour l'aire circulaire : $S_i = \pi r_i^2 = \frac{\pi d_i^2}{4}$ ! À la question b), calcule d'abord la longueur initiale exacte de chaque fil oblique par trigonométrie : $L_{AB} = \frac{50\text{ cm}}{\sin 60^\circ}$ et $L_{AC} = \frac{50\text{ cm}}{\sin 45^\circ}$. À la question c), c'est le fil qui subit la **plus grande contrainte** ($\sigma_{AC} > \sigma_{AB}$) qui plastifiera le premier et limite $m_{\max}$ !

> [!success]- Correction détaillée — Exercice 4
> a) **Équilibre statique en $A$ & contraintes normales** :
>
> ![[mse101_sc4_fils_nylon_forces.png|240]]
>
>    En projetant $\vec{F}_1 + \vec{F}_2 + m\vec{g} = \vec{0}$ sur l'axe horizontal $Ox$ et l'axe vertical $Oy$ :
>    $$\begin{cases} -F_1\cos 60^\circ + F_2\cos 45^\circ = 0 \implies F_2 = F_1\dfrac{\cos 60^\circ}{\cos 45^\circ} \\[6pt] F_1\sin 60^\circ + F_2\sin 45^\circ = mg \end{cases}$$
>    Comme $\sin 45^\circ = \cos 45^\circ$, la substitution dans l'équation verticale se simplifie immédiatement en $F_1(\sin 60^\circ + \cos 60^\circ) = mg$ :
>    $$F_1 = \frac{100 \times 9.81}{\frac{\sqrt{3}}{2} + \frac{1}{2}} = \frac{981}{1.3660} \approx \mathbf{718.1\text{ N}}, \qquad F_2 = 718.1 \times \frac{0.5}{\sqrt{2}/2} = \frac{F_1}{\sqrt{2}} \approx \mathbf{507.8\text{ N}}$$
>    Avec les rayons $r_1 = 3\text{ mm}$ ($S_1 = 9\pi \approx 28.27\text{ mm}^2$) et $r_2 = 2.5\text{ mm}$ ($S_2 = 6.25\pi \approx 19.635\text{ mm}^2$) :
>    $$\sigma_{AB} = \frac{F_1}{\pi r_1^2} = \frac{718.1\text{ N}}{28.274\text{ mm}^2} \approx \mathbf{25.4\text{ MPa}}, \qquad \sigma_{AC} = \frac{F_2}{\pi r_2^2} = \frac{507.8\text{ N}}{19.635\text{ mm}^2} \approx \mathbf{25.9\text{ MPa}}$$
>    *(Tous deux sont bien $< \sigma_y = 45\text{ MPa}$ : régime purement élastique ! Remarquer que bien que $F_2 < F_1$, le fil $AC$ est plus fin et subit la **contrainte la plus élevée** $\sigma_{AC} = 25.9\text{ MPa}$ !)*
>
> b) **Allongements élastiques des deux fils** ($E = 3\text{ GPa} = 3000\text{ MPa}$, hauteur $h = 50\text{ cm}$) :
>    Les longueurs initiales valent $L_{AB} = \dfrac{50\text{ cm}}{\sin 60^\circ} \approx 57.74\text{ cm}$ et $L_{AC} = \dfrac{50\text{ cm}}{\sin 45^\circ} \approx 70.71\text{ cm}$. Par la loi de Hooke $\Delta L = \varepsilon\,L = \dfrac{\sigma}{E}\,L$ :
>    $$\Delta L_{AB} = \frac{25.4}{3000} \times \frac{50\text{ cm}}{\sin 60^\circ} \approx \mathbf{0.49\text{ cm}}, \qquad \Delta L_{AC} = \frac{25.9}{3000} \times \frac{50\text{ cm}}{\sin 45^\circ} \approx \mathbf{0.61\text{ cm}}$$
>    *(Le coefficient de Poisson $\nu = 0.35$ n'intervient pas pour l'allongement longitudinal ; il servirait à calculer l'amincissement radial des fils $\Delta d_i / d_i = -\nu\,\varepsilon_i$.)*
>
> c) **Masse maximale admissible sans plastification ($\sigma_i \le \sigma_y = 45\text{ MPa}$)** :
>    Les contraintes étant linéairement proportionnelles à la masse suspendue $m$ :
>    - Limite imposée par le fil $AB$ : $m_{\max,1} = 100\text{ kg} \times \dfrac{45}{25.40} = \dfrac{\sigma_y\,\pi r_1^2(\sin 60^\circ + \cos 60^\circ)}{g} \approx 177.2\text{ kg}$.
>    - Limite imposée par le fil $AC$ : $m_{\max,2} = 100\text{ kg} \times \dfrac{45}{25.86} = \dfrac{\sigma_y\,\pi r_2^2(\sin 60^\circ + \cos 60^\circ)}{g}\,\frac{\cos 45^\circ}{\cos 60^\circ} \approx \mathbf{174.0\text{ kg}}$.
>
>    Pour qu'**aucun** des deux fils ne plastifie, il faut retenir le maillon limitant (le plus petit des deux) : **$m_{\max} = \mathbf{174.0\text{ kg}}$** (au-delà, le fil $AC$ entre en déformation plastique).

> [!abstract]- Théorie brute (Rappel de cours) — Méthodologie de Dimensionnement Élastique des Structures à Barres / Câbles
> Pour tout système mécanique formé de barres ou câbles en traction uniaxiale soutenant une charge extérieure :
> 1. **Statique (Mécanique rigide)** : isoler le nœud de liaison et projeter l'équilibre vectoriel $\sum \vec{F}_{\text{ext}} = \vec{0}$ sur deux axes orthogonaux $(Ox, Oy)$ pour exprimer chaque effort interne $F_i$ en fonction de la charge $mg$.
> 2. **Passage Effort $\to$ Contrainte interne** : diviser chaque force axiale par l'aire droite initiale de l'élément correspondant : $\sigma_i = \dfrac{F_i}{S_i}$ (pour un cylindre de diamètre $d_i$ : $S_i = \dfrac{\pi d_i^2}{4}$). *Attention : ce n'est pas forcément le câble supportant la plus grande force $F_i$ qui subit la plus grande contrainte $\sigma_i$ si les sections diffèrent !*
> 3. **Déformation & Déplacement élastique** (valide ssi $\sigma_i \le \sigma_y$ partout) : $\varepsilon_i = \dfrac{\sigma_i}{E_i} \implies \Delta L_i = \dfrac{F_i L_i}{E_i S_i}$.
> 4. **Critère de non-plastification (dimensionnement au maillon faible)** : imposer $\max_i(\sigma_i) \le \dfrac{\sigma_y}{s}$ (où $s \ge 1$ est le coefficient de sécurité ; ici $s = 1$), ce qui revient à calculer la charge critique $m_{\max,i}$ de chaque élément et à retenir **$\min_i(m_{\max,i})$**.

---

### Exercice 5 — Vrai / Faux : Polymères, Céramiques & Élasticité Linéaire `[Série 5 Ex 1]`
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

> [!success]- Correction détaillée — Exercice 5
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
