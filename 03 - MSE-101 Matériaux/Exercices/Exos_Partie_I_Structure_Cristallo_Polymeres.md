---
title: "Exercices Corrigés — MSE-101 Partie I (Structure, Cristallographie, Céramiques & Polymères)"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-4"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
  - theme/cristallographie
  - theme/liaisons
  - theme/polymeres
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo|Exos Parties II–III]]

# Exercices Corrigés — MSE-101 Partie I (Semaines 1 à 4)

> [!info] Constantes utiles
> $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$ · $1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$ · $1\text{ nm} = 10^{-7}\text{ cm}$ · $1\text{ Å} = 10^{-10}\text{ m}$.

---

### Exercice 1 — Potentiel interatomique : Distance d'équilibre, Énergie de liaison & Raideur (S2) `[Niveau 2 : Série / Examen]`
- [ ] L'énergie potentielle d'interaction entre une paire d'ions opposés s'écrit :
$$U(r) = -\frac{A}{r} + \frac{B}{r^9}$$
avec $A = 2.31 \times 10^{-28}\text{ J}\cdot\text{m}$ et $B = 1.80 \times 10^{-106}\text{ J}\cdot\text{m}^9$.
1. Calculer la distance interatomique d'équilibre $r_0$ (en $\text{Å}$).
2. Calculer l'énergie de liaison $E_L = -U(r_0)$ en $\text{eV/paire}$ puis en $\text{kJ/mol}$.
3. Calculer la raideur de liaison $S_0 = \left.\dfrac{d^2U}{dr^2}\right|_{r_0}$ (en $\text{N/m}$) et expliquer qualitativement comment $U(r)$ gouverne le module de Young $E$, la température de fusion $T_f$ et le coefficient de dilatation thermique $\alpha$.

> [!tip]- Indice
> Résous $\frac{dU}{dr}(r_0) = 0$ pour isoler $r_0^8 = \frac{9B}{A}$, puis substitue $B = \frac{A r_0^8}{9}$ dans $U(r_0)$ et $U''(r_0)$ : les calculs se simplifient énormément !

> [!success]- Correction détaillée — Exercice 1
> 1. **Distance d'équilibre $r_0$** :
>    $$\frac{dU}{dr} = \frac{A}{r^2} - \frac{9B}{r^{10}} = 0 \implies r_0^8 = \frac{9B}{A} = \frac{9 \times 1.80 \times 10^{-106}}{2.31 \times 10^{-28}} = 7.013 \times 10^{-78}\text{ m}^8$$
>    $$r_0 = (7.013 \times 10^{-78})^{1/8} \approx 2.268 \times 10^{-10}\text{ m} = \mathbf{2.27\text{ Å}}$$
> 2. **Énergie de liaison $E_L$** :
>    Comme $\dfrac{B}{r_0^9} = \dfrac{A}{9 r_0}$, on obtient $U(r_0) = -\dfrac{A}{r_0} + \dfrac{A}{9 r_0} = -\dfrac{8}{9}\dfrac{A}{r_0}$ :
>    $$E_L = \frac{8}{9}\cdot\frac{2.31 \times 10^{-28}}{2.268 \times 10^{-10}} \approx 9.05 \times 10^{-19}\text{ J}$$
>    - En $\text{eV}$ : $E_L = \dfrac{9.05 \times 10^{-19}}{1.602 \times 10^{-19}} \approx \mathbf{5.65\text{ eV}}$.
>    - En $\text{kJ/mol}$ : $E_L = 9.05 \times 10^{-19} \times 6.022 \times 10^{23} \times 10^{-3} \approx \mathbf{545\text{ kJ/mol}}$ *(ordre de grandeur typique d'une liaison primaire forte !)*.
> 3. **Raideur $S_0$ & Lien macroscopique** :
>    $$\frac{d^2 U}{dr^2} = -\frac{2A}{r^3} + \frac{90B}{r^{11}} \implies S_0 = -\frac{2A}{r_0^3} + \frac{10A}{r_0^3} = \frac{8A}{r_0^3} = \frac{8 \times 2.31\times 10^{-28}}{(2.268\times 10^{-10})^3} \approx \mathbf{158.3\text{ N/m}}$$
>    - Plus la courbure $S_0$ est grande, plus $E \propto S_0/r_0$ est élevé.
>    - Plus le puits $E_L$ est profond, plus $T_f$ est élevé et plus le puits est symétrique au fond, donc plus la dilatation thermique $\alpha$ est faible.

---

### Exercice 2 — Transformation allotropique du Fer : CC ($\text{Fe}_\alpha$) $\to$ CFC ($\text{Fe}_\gamma$) (S3) `[Niveau 2 : Série / Examen]`
- [ ] À $912^\circ\text{C}$, le fer pur ($M_{\text{Fe}} = 55.85\text{ g/mol}$) passe d'une structure **Cubique Centrée ($\text{Fe}_\alpha$)** de rayon atomique $R_\alpha = 0.1241\text{ nm}$ à une structure **Cubique à Faces Centrées ($\text{Fe}_\gamma$)** de rayon atomique $R_\gamma = 0.1270\text{ nm}$.
1. Calculer le paramètre de maille $a$ et la masse volumique théorique $\rho$ (en $\text{g/cm}^3$) de $\text{Fe}_\alpha$ et de $\text{Fe}_\gamma$.
2. Calculer la variation relative de volume $\dfrac{\Delta V}{V}$ (en $\%$) lors du chauffage de $\text{Fe}_\alpha \to \text{Fe}_\gamma$. Le fer se dilate-t-il ou se contracte-t-il à cette transition ?

> [!tip]- Indice
> Convertis $a$ en $\text{cm}$ ($1\text{ nm} = 10^{-7}\text{ cm}$). Pour comparer les volumes, compare le **volume par atome** ($V_{\text{maille}}/N$), car la maille CC contient $2$ atomes et la maille CFC en contient $4$ !

> [!success]- Correction détaillée — Exercice 2
> 1. **Paramètres et masses volumiques** :
>    - **$\text{Fe}_\alpha$ (CC, $N = 2$)** :
>      $$a_\alpha = \frac{4 R_\alpha}{\sqrt{3}} = \frac{4 \times 0.1241}{\sqrt{3}} \approx \mathbf{0.2866\text{ nm}} = 2.866 \times 10^{-8}\text{ cm}$$
>      $$\rho_\alpha = \frac{2 \times 55.85}{(2.866 \times 10^{-8})^3 \times 6.022 \times 10^{23}} \approx \mathbf{7.88\text{ g/cm}^3}$$
>    - **$\text{Fe}_\gamma$ (CFC, $N = 4$)** :
>      $$a_\gamma = 2\sqrt{2} R_\gamma = 2\sqrt{2} \times 0.1270 \approx \mathbf{0.3592\text{ nm}} = 3.592 \times 10^{-8}\text{ cm}$$
>      $$\rho_\gamma = \frac{4 \times 55.85}{(3.592 \times 10^{-8})^3 \times 6.022 \times 10^{23}} \approx \mathbf{8.00\text{ g/cm}^3}$$
> 2. **Variation relative de volume** :
>    Volume par atome : $v_\alpha = \dfrac{a_\alpha^3}{2} = 0.01177\text{ nm}^3$, $v_\gamma = \dfrac{a_\gamma^3}{4} = 0.01159\text{ nm}^3$.
>    $$\frac{\Delta V}{V} = \frac{v_\gamma - v_\alpha}{v_\alpha} = \frac{\rho_\alpha}{\rho_\gamma} - 1 \approx \mathbf{-1.55\%}$$
>    Le fer subit donc une **contraction volumique** de $1.55\%$ en chauffant au-delà de $912^\circ\text{C}$, car la compacité passe de $0.68$ (CC) à $0.74$ (CFC) !

---

### Exercice 3 — Maille Hexagonale Compacte (HC) : Magnésium (S3) `[Niveau 2 : Série / Examen]`
- [ ] Le magnésium ($\text{Mg}$, $M = 24.31\text{ g/mol}$) cristallise dans le système **Hexagonal Compact (HC)** avec $R = 0.160\text{ nm}$ et un rapport $c/a = 1.624$.
Calculer $a$, $c$, le volume de la maille hexagonale triple ($N = 6$), et la masse volumique théorique $\rho_{\text{Mg}}$.

> [!tip]- Indice
> En HC, les atomes se touchent dans le plan de base : $a = 2R$. L'aire de l'hexagone est $\frac{3\sqrt{3}}{2}a^2$.

> [!success]- Correction détaillée — Exercice 3
> - $a = 2R = 0.320\text{ nm} = 3.20 \times 10^{-8}\text{ cm}$.
> - $c = 1.624\, a = 0.520\text{ nm} = 5.20 \times 10^{-8}\text{ cm}$.
> - Volume de la maille triple ($N = 6$ atomes) :
>   $$V_{\text{HC}} = \frac{3\sqrt{3}}{2} a^2 c = \frac{3\sqrt{3}}{2} (0.320)^2 (0.520) \approx \mathbf{0.1383\text{ nm}^3} = 1.383 \times 10^{-22}\text{ cm}^3$$
> - Masse volumique théorique :
>   $$\rho_{\text{Mg}} = \frac{6 \times 24.31}{1.383 \times 10^{-22} \times 6.022 \times 10^{23}} \approx \mathbf{1.75\text{ g/cm}^3}$$
>   *(Très proche de la valeur expérimentale de $1.74\text{ g/cm}^3$ !)*

---

### Exercice 4 — Sites interstitiels & Règles de Hume-Rothery (S3–S4.1) `[Niveau 1 : Fondamental]`
- [ ] 1. Sachant que le rayon atomique du carbone est $r_{\text{C}} = 0.071\text{ nm}$, comparer le rayon du site octaédrique dans le fer $\text{Fe}_\alpha$ (CC, $R = 0.124\text{ nm}$) et dans le fer $\text{Fe}_\gamma$ (CFC, $R = 0.127\text{ nm}$). Expliquer pourquoi le carbone est beaucoup plus soluble dans l'austénite ($\text{Fe}_\gamma$) que dans la ferrite ($\text{Fe}_\alpha$).
2. On donne le tableau suivant. Quel élément ($\text{Ni}$, $\text{Zn}$ ou $\text{Ag}$) forme une **solution solide de substitution totalement miscible** avec le cuivre ($\text{Cu}$) ? Justifier avec les 4 règles de Hume-Rothery.

| Élément | Rayon $R$ (nm) | Structure | Électronégativité $\chi$ | Valence |
| :--- | :---: | :---: | :---: | :---: |
| **$\text{Cu}$ (matrice)** | $0.128$ | CFC | $1.9$ | $+1 / +2$ |
| **$\text{Ni}$** | $0.125$ | CFC | $1.8$ | $+2$ |
| **$\text{Zn}$** | $0.133$ | HC | $1.6$ | $+2$ |
| **$\text{Ag}$** | $0.144$ | CFC | $1.9$ | $+1$ |

> [!success]- Correction détaillée — Exercice 4
> 1. **Sites octaédriques du Fer** :
>    - Dans $\text{Fe}_\alpha$ (CC) : $r_{\text{octa}} = 0.155 \times 0.124 = \mathbf{0.019\text{ nm}} \ll r_{\text{C}} = 0.071\text{ nm}$ (très forte distorsion élastique $\implies$ solubilité maximale très faible, $\approx 0.02\%$ massique !).
>    - Dans $\text{Fe}_\gamma$ (CFC) : $r_{\text{octa}} = 0.414 \times 0.127 = \mathbf{0.053\text{ nm}}$ (près de $3\times$ plus grand $\implies$ distorsion bien moindre, solubilité jusqu'à $\approx 2.1\%$ massique !).
> 2. **Hume-Rothery avec $\text{Cu}$** :
>    - **$\text{Ni}$** : $\Delta R = \frac{|0.128 - 0.125|}{0.128} = 2.3\% < 15\%$ (OK) ; même structure CFC (OK) ; $\Delta\chi = 0.1 \approx 0$ (OK) ; valence compatible ($+2$) (OK) $\implies$ **Miscibilité totale !** (Alliages Cupro-Nickel).
>    - **$\text{Zn}$** : structure HC $\neq$ CFC (non) $\implies$ solubilité limitée (laitons).
>    - **$\text{Ag}$** : $\Delta R = \frac{0.144 - 0.128}{0.128} = 12.5\% < 15\%$ (limite haute), en pratique solubilité partielle seulement (système eutectique).

---

### Exercice 5 — Céramique ionique : Oxyde de magnésium $\text{MgO}$ (S4.2) `[Niveau 2 : Série / Examen]`
- [ ] Pour la céramique $\text{MgO}$, on donne $r_{\text{Mg}^{2+}} = 0.072\text{ nm}$, $r_{\text{O}^{2-}} = 0.140\text{ nm}$, $M_{\text{Mg}} = 24.31\text{ g/mol}$ et $M_{\text{O}} = 16.00\text{ g/mol}$.
1. Calculer le rapport des rayons ioniques $r_C / r_A$, en déduire la coordinence des cations $\text{Mg}^{2+}$ et le type de structure cristalline.
2. Calculer le paramètre de maille $a$ et la masse volumique théorique de $\text{MgO}$.
3. Calculer la fraction ionique $f_{\text{ionique}}$ de la liaison $\text{Mg}-\text{O}$ sachant $\chi_{\text{Mg}} = 1.2$ et $\chi_{\text{O}} = 3.5$.

> [!tip]- Indice
> Dans une structure type $\text{NaCl}$, un anion et un cation sont en contact le long de chaque arête : $a = 2(r_C + r_A)$, et la maille contient $4$ paires ioniques ($\text{Mg}^{2+} + \text{O}^{2-}$).

> [!success]- Correction détaillée — Exercice 5
> 1. $\dfrac{r_C}{r_A} = \dfrac{0.072}{0.140} \approx \mathbf{0.514} \in [0.414, 0.732[$ $\implies$ **coordinence $6$ (octaédrique)** $\implies$ structure de **type $\text{NaCl}$** (réseau CFC d'anions $\text{O}^{2-}$ avec $\text{Mg}^{2+}$ dans tous les sites octaédriques).
> 2. **Paramètre $a$ et masse volumique** :
>    - $a = 2(r_C + r_A) = 2(0.072 + 0.140) = \mathbf{0.424\text{ nm}} = 4.24 \times 10^{-8}\text{ cm}$.
>    - $N = 4$ unités formulaires $\text{MgO}$ par maille ($M_{\text{MgO}} = 24.31 + 16.00 = 40.31\text{ g/mol}$) :
>      $$\rho_{\text{MgO}} = \frac{4 \times 40.31}{(4.24 \times 10^{-8})^3 \times 6.022 \times 10^{23}} \approx \mathbf{3.51\text{ g/cm}^3}$$
> 3. **Formule de Pauling** :
>    $$f_{\text{ionique}} = 1 - \exp\left[-\frac{1}{4}(3.5 - 1.2)^2\right] = 1 - e^{-1.3225} \approx \mathbf{73.4\%}$$

---

### Exercice 6 — Polymères : Masses molaires, Polydispersité & Degré de polymérisation (S4.2) `[Niveau 1 : Fondamental]`
- [ ] Un échantillon de polyéthylène (PE, motif $-\text{CH}_2-\text{CH}_2-$, avec $M_{\text{C}} = 12\text{ g/mol}$ et $M_{\text{H}} = 1\text{ g/mol}$) est composé d'un mélange de deux populations de chaînes :
- $40\%$ **en nombre** de chaînes de masse molaire $M_1 = 50\,000\text{ g/mol}$,
- $60\%$ **en nombre** de chaînes de masse molaire $M_2 = 150\,000\text{ g/mol}$.
1. Calculer la masse molaire du motif $M_0$, la masse molaire moyenne en nombre $\bar{M}_n$, et le degré de polymérisation moyen en nombre $DP_n$.
2. Calculer les fractions **massiques** $w_1, w_2$, la masse molaire moyenne en poids $\bar{M}_w$, et l'indice de polydispersité $I_p$.

> [!tip]- Indice
> Attention : les pourcentages donnés sont des fractions **en nombre** ($x_1 = 0.4, x_2 = 0.6$). La fraction massique vaut $w_i = \dfrac{x_i M_i}{\bar{M}_n}$ !

> [!success]- Correction détaillée — Exercice 6
> 1. **$\bar{M}_n$ et $DP_n$** :
>    - Motif $\text{C}_2\text{H}_4$ : $M_0 = 2(12) + 4(1) = \mathbf{28\text{ g/mol}}$.
>    - $\bar{M}_n = x_1 M_1 + x_2 M_2 = 0.40(50\,000) + 0.60(150\,000) = 20\,000 + 90\,000 = \mathbf{110\,000\text{ g/mol}}$.
>    - $DP_n = \dfrac{\bar{M}_n}{M_0} = \dfrac{110\,000}{28} \approx \mathbf{3929}$.
> 2. **$\bar{M}_w$ et $I_p$** :
>    - Fractions massiques : $w_1 = \dfrac{20\,000}{110\,000} = \dfrac{2}{11}$ et $w_2 = \dfrac{90\,000}{110\,000} = \dfrac{9}{11}$.
>    - $\bar{M}_w = w_1 M_1 + w_2 M_2 = \dfrac{2}{11}(50\,000) + \dfrac{9}{11}(150\,000) = \dfrac{1\,450\,000}{11} \approx \mathbf{131\,818\text{ g/mol}}$.
>    - $I_p = \dfrac{\bar{M}_w}{\bar{M}_n} = \dfrac{131\,818}{110\,000} \approx \mathbf{1.20} > 1$.

---

### Exercice 7 — Questions Conceptuelles Rapides (Style QCM / Ouvertes) `[Niveau 1 : Fondamental]`
- [ ] Répondre brièvement à chacune des 4 questions :
1. Pourquoi le polyéthylène haute densité (PEHD, linéaire) a-t-il une densité et un module $E$ plus élevés que le polyéthylène basse densité (PEBD, ramifié) ?
2. Pourquoi le polystyrène atactique est-il transparent et $100\%$ amorphe ?
3. Pourquoi peut-on recycler un thermoplastique (ex : PET) par fusion, mais pas une résine époxy (thermodurcissable) ?
4. Pourquoi l'ajout de $\text{Na}_2\text{O}$ dans la silice $\text{SiO}_2$ abaisse-t-il la température de mise en forme du verre ?

> [!success]- Correction détaillée — Exercice 7
> 1. Les chaînes linéaires du PEHD s'empilent régulièrement en lamelles cristallines (taux de cristallinité élevé $\implies$ chaînes plus proches $\implies$ $\rho$ plus grande et liaisons Van der Waals plus efficaces $\implies E$ plus élevé), alors que les ramifications du PEBD gênent la cristallisation.
> 2. Les gros groupes phényles latéraux sont placés de façon aléatoire (atactique), empêchant tout empilement périodique $\implies$ structure $100\%$ amorphe (pas de frontières cristallin/amorphe diffusant la lumière $\implies$ transparence).
> 3. Dans un thermoplastique, les chaînes ne sont liées entre elles que par des liaisons **secondaires faibles** (réversibles par chauffage). Dans un thermodurcissable, un réseau 3D de **ponts covalents** empêche les chaînes de glisser : un chauffage excessif rompt les liaisons covalentes (dégradation/carbonisation irréversible).
> 4. $\text{Na}_2\text{O}$ est un oxyde **modificateur de réseau** : il brise des ponts covalents $\text{Si}-\text{O}-\text{Si}$ en créant des oxygènes non-pontants ($\text{Si}-\text{O}^-\;\text{Na}^+$), ce qui diminue la connectivité du réseau 3D, abaisse la viscosité et réduit $T_g$.
