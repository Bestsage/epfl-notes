---
title: "Module 5 — Plasticité & Durcissement"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "6"
planning: "2027-01-19"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Mat_4_Polymeres_Elasticite|← Module 4]] · [[Serie_Mat_6_Diagrammes_Phases|Module 6 →]]

# Module 5 — Plasticité & Durcissement

**Au planning :** remplacé par le [[Serie_Mat_11_Mecanique_Examen|module 11]], à piocher en bonus · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** le module 4 (loi de Hooke).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Analyse complète d'une courbe de traction élasto-plastique linéaire | À fond |
| 2 | Mouvement des dislocations, Micrographie HRTEM & Calculs de durcissement | À fond |
| 3 | Durcissement structural de l'Aluminium (Al pur vs Duralumin) | Rapide |
| 4 | Vrai / Faux & Le lit de clous du Fakir | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Analyse complète d'une courbe de traction élasto-plastique linéaire `[Série 6 Ex 2]`
- [ ] On réalise un essai de traction uniaxiale sur une éprouvette de section initiale $S_0 = 10\text{ mm}^2$ et de longueur utile $L_0 = 10\text{ cm}$, dont le comportement idéalisé $\sigma(\varepsilon)$ est représenté ci-dessous (avec un changement de pente en $\varepsilon = 1\%$, $\sigma = 300\text{ MPa}$, et passant par $\varepsilon = 5\%$, $\sigma = 450\text{ MPa}$).

![[mse101_sc4_traction_enonce.png|460]]

  a) Déterminer le module d'élasticité $E$ et la limite d'élasticité $\sigma_{\text{el}}$ (prise au point de changement de pente).
  b) Calculer la pente (coefficient linéaire) d'écrouissage dans le domaine plastique.
  c) Quelle est la part de **déformation élastique** $\varepsilon_{\text{el}}$ lorsque la contrainte appliquée atteint $\sigma = 500\text{ MPa}$ ?
  d) Sachant que le coefficient de Poisson vaut $\nu = 0.3$, calculer la variation de section $\Delta S$ à la fin du domaine élastique ($\sigma = 300\text{ MPa}$, en supposant une section carrée de côté $d_0$).
  e) Calculer la densité volumique d'énergie de déformation $w_{\text{el}}$ sous $\sigma = 300\text{ MPa}$, ainsi que l'énergie élastique totale $W_{\text{el}}$ emmagasinée dans l'éprouvette.
  f) On charge désormais l'éprouvette jusqu'à **$\sigma = 450\text{ MPa}$** : déterminer la déformation totale $\varepsilon_{\text{tot}}$, l'allongement total $\Delta L$ et la densité d'énergie totale $w_{\text{tot}}$ fournie au matériau.
  g) Depuis $\sigma = 450\text{ MPa}$, on **décharge** complètement l'éprouvette jusqu'à $\sigma = 0$ : décrire la trajectoire de décharge sur le graphe, calculer la déformation résiduelle (plastique) $\varepsilon_p$ et la densité d'énergie élastique restituée $w_{\text{rest}}$.
  h) Où est passée la différence $w_{\text{tot}} - w_{\text{rest}}$ ? Le volume de l'éprouvette a-t-il changé une fois revenue à charge nulle ? Quelle sera la nouvelle limite d'élasticité $\sigma'_{\text{el}}$ si l'on recharge l'éprouvette une seconde fois ?

> [!tip]- Indice
> **Règle d'or de l'élasto-plasticité** : à tout instant sous charge $\sigma$, $\varepsilon_{\text{tot}} = \varepsilon_{\text{el}} + \varepsilon_p$ avec $\varepsilon_{\text{el}} = \dfrac{\sigma}{E}$ ! La décharge se fait donc toujours selon une **droite parallèle à la pente élastique initiale $E$**, et la densité d'énergie $[\text{J/m}^3]$ est l'**aire sous la courbe $\sigma(\varepsilon)$** (attention : mettre $\sigma$ en $\text{Pa}$ et $\varepsilon$ sans `%`, ou $\sigma$ en $\text{MPa}$ $\to$ résultat directement en $\text{MJ/m}^3$ !).

> [!success]- Correction détaillée — Exercice 1
> a) **Module de Young $E$ & limite d'élasticité $\sigma_{\text{el}}$** :
>    - Pente linéaire initiale ($0 \le \varepsilon \le 1\% = 0.01$) : $E = \dfrac{300\text{ MPa}}{0.01} = 30\,000\text{ MPa} = \mathbf{30\text{ GPa}}$.
>    - Point de changement de pente : $\mathbf{\sigma_{\text{el}} = 300\text{ MPa}}$ (pour $\varepsilon_{\text{el}} = 1\%$). *(Note : sur une courbe réelle arrondie sans coude net, on utilise la limite conventionnelle $\sigma_{0.2}$ à $0.2\%$ de déformation plastique permanente pour les métaux.)*
>
> b) **Pente linéaire d'écrouissage** (entre $(1\%, 300\text{ MPa})$ et $(5\%, 450\text{ MPa})$) :
>    $$H_{\text{pente}} = \frac{450 - 300}{0.05 - 0.01} = \frac{150\text{ MPa}}{0.04} = 3750\text{ MPa} = \mathbf{3.75\text{ GPa}}$$
>
> c) **Déformation élastique sous $\sigma = 500\text{ MPa}$** :
>    Même en régime plastique, les liaisons atomiques supportent $\sigma$ et s'allongent élastiquement de :
>    $$\varepsilon_{\text{el}}(500\text{ MPa}) = \frac{\sigma}{E} = \frac{500}{30\,000} = \frac{1}{60} \approx \mathbf{1.67\%} \quad (\approx 1.7\%)$$
>
> d) **Variation de section élastique à $\sigma = 300\text{ MPa}$** ($\varepsilon_{xx} = 0.01$, $\nu = 0.3$, $S_0 = d_0^2 = 10\text{ mm}^2$) :
>    Contraction transverse : $\varepsilon_{yy} = \varepsilon_{zz} = -\nu\,\varepsilon_{xx} = -0.3 \times 0.01 = -0.003$.
>    Le nouveau côté vaut $d = d_0(1 + \varepsilon_{yy})$, d'où la nouvelle aire $S = d_0^2(1 + \varepsilon_{yy})^2 \approx S_0(1 + 2\varepsilon_{yy})$ :
>    $$\Delta S = S - S_0 \approx -2\nu\,\varepsilon_{xx}\,S_0 = -2(0.3)(0.01)(10\text{ mm}^2) = \mathbf{-0.06\text{ mm}^2}$$
>
> e) **Densité d'énergie & énergie élastique à $300\text{ MPa}$** (volume $V_0 = S_0 L_0 = 10^{-5}\text{ m}^2 \times 0.1\text{ m} = 10^{-6}\text{ m}^3$) :
>    $$w_{\text{el}} = \int_0^{0.01} \sigma\,d\varepsilon = \frac{1}{2}\sigma_{\text{el}}\,\varepsilon_{\text{el}} = \frac{1}{2}(300\text{ MPa})(0.01) = \mathbf{1.5\text{ MJ/m}^3}, \qquad W_{\text{el}} = w_{\text{el}}\,V_0 = \mathbf{1.5\text{ J}}$$
>
> f) **Chargement jusqu'à $\sigma = 450\text{ MPa}$** :
>    - Sur le graphe (ou via $300 + 3750(\varepsilon_{\text{tot}} - 0.01) = 450$) : $\mathbf{\varepsilon_{\text{tot}} = 5\% = 0.05}$, soit $\Delta L = 0.05 \times 10\text{ cm} = \mathbf{0.5\text{ cm} = 5\text{ mm}}$.
>    - Aire totale sous la courbe de $0$ à $5\%$ (triangle élastique $0\to 1\%$ + trapèze plastique $1\%\to 5\%$) :
>      $$w_{\text{tot}} = 1.5 + \frac{300 + 450}{2} \times (0.05 - 0.01) = 1.5 + 375 \times 0.04 = 1.5 + 15.0 = \mathbf{16.5\text{ MJ/m}^3}$$
>
> g) **Décharge depuis $450\text{ MPa}$ & énergie restituée** :
>    - La décharge suit une **droite de pente $E = 30\text{ GPa}$** (parallèle à la montée élastique initiale).
>    - La contraction élastique récupérée vaut $\varepsilon_{\text{el,rest}} = \dfrac{450}{30\,000} = 0.015 = 1.5\%$, laissant à $\sigma = 0$ la déformation permanente :
>      $$\varepsilon_p = \varepsilon_{\text{tot}} - \varepsilon_{\text{el,rest}} = 5\% - 1.5\% = \mathbf{3.5\%}$$
>    - Densité d'énergie élastique restituée (aire du triangle de décharge entre $3.5\%$ et $5\%$) :
>      $$w_{\text{rest}} = \frac{1}{2} \times 450\text{ MPa} \times 0.015 = \frac{450^2}{2 \times 30\,000} = \mathbf{3.375\text{ MJ/m}^3}$$
>
> ![[mse101_sc4_traction_corrige.png|480]]
>
> h) **Bilan physique après décharge & rechargement** :
>    - *Énergie non restituée ($16.5 - 3.375 = 13.125\text{ MJ/m}^3$)* : dissipée majoritairement ($\sim 90\text{–}95\%$) en **chaleur** par le frottement interne du mouvement des dislocations, le reste ($\sim 5\text{–}10\%$) demeurant **stocké dans le cristal sous forme d'énergie élastique des nouvelles dislocations créées**.
>    - *Volume à charge nulle* : **inchangé ($\Delta V = 0$)** ! La part élastique (qui changeait le volume) s'est annulée à $\sigma = 0$, et la déformation plastique restante s'effectue par glissement de plans atomiques **à volume constant**.
>    - *Rechargement* : le matériau remonte élastiquement le long de la droite de décharge jusqu'au maximum antérieur $\implies$ sa nouvelle limite d'élasticité est montée à **$\sigma'_{\text{el}} = 450\text{ MPa}$** (**durcissement par écrouissage**, au prix d'une réserve de ductilité réduite).

> [!abstract]- Théorie brute (Rappel de cours) — Courbe de Traction, Partition Élasto-Plastique & Bilans d'Énergie
> - **Décomposition additive des petites déformations** : à toute contrainte $\sigma$, $\varepsilon_{\text{tot}} = \varepsilon_{\text{el}} + \varepsilon_p$ avec $\varepsilon_{\text{el}} = \dfrac{\sigma}{E}$. Lors d'une décharge complète ($\sigma \to 0$), $\varepsilon_{\text{el}} \to 0$ le long d'une droite de pente $E$ et seule subsiste $\varepsilon_p$.
> - **Densité volumique d'énergie de déformation ($[\text{J/m}^3] = [\text{Pa}]$, ou $[\text{MJ/m}^3]$ si $\sigma$ en $[\text{MPa}]$)** :
>   $$w = \frac{W}{V_0} = \int_0^{\varepsilon_{\text{tot}}} \sigma(\varepsilon)\,d\varepsilon \quad ; \quad \text{en régime purement élastique (ou restitué) : } w_{\text{el}} = \frac{1}{2}\sigma\,\varepsilon_{\text{el}} = \frac{\sigma^2}{2E} = \frac{1}{2}E\varepsilon_{\text{el}}^2$$
> - **Volume en élasticité vs en plasticité** :
>   - *Élasticité* : étirement des distances interatomiques $\implies \dfrac{\Delta V_{\text{el}}}{V_0} = (1 - 2\nu)\varepsilon_{\text{el}} \neq 0$ (sauf $\nu = 0.5$), réversible à la décharge.
>   - *Plasticité* : cisaillement par glissement de dislocations sans changement de densité atomique $\implies \mathbf{\Delta V_p = 0}$ (conservation du volume $S L = S_0 L_0$ en grande déformation plastique uniforme avant striction, d'où les grandeurs **vraies** $\sigma_v = \frac{F}{S} = \sigma_n(1 + \varepsilon_n)$ et $\varepsilon_v = \ln(1 + \varepsilon_n)$).

---

### Exercice 2 — Mouvement des dislocations, Micrographie HRTEM & Calculs de durcissement `[Série 6 Ex 4]`
- [ ] a) Une éprouvette monocristalline métallique est soumise à une traction verticale dans les deux configurations ci-dessous, où le symbole $\perp$ représente une **dislocation coin** posée sur son plan de glissement (horizontal dans le cas **①**, incliné à $\sim 45^\circ$ dans le cas **②**).
  Dans quel(s) cas la dislocation peut-elle glisser sous l'action de la traction ? Préciser le sens de son mouvement et dessiner la forme finale de l'éprouvette après émergence de la dislocation sur la surface libre.

![[mse101_sc4_dislocation_traction_enonce.png|240]]

- [ ] b) La micrographie ci-dessous (prise en microscopie électronique en transmission à haute résolution, HRTEM, sur un cristal d'or $\text{Au}$) contient une dislocation dans le cadre : la localiser, identifier son type (**coin** ou **vis**) et indiquer son **vecteur de Burgers $\vec{b}$**.

![[mse101_sc4_hrtem_or_enonce.png|240]]

- [ ] c) Un câble de polyéthylène haute densité (HDPE, au-dessus de sa $T_g$) a déjà été fortement pré-étiré lors de sa mise en forme pour aligner ses macromolécules selon l'axe du câble. Sa **ductilité** lors d'un essai de traction ultérieur sera-t-elle plus grande ou plus petite que celle d'un HDPE non orienté (chaînes en pelotes aléatoires) ?
- [ ] d) **Durcissement par solution solide ($\text{Cu–Ni}$)** : l'ajout de $10\text{ at.\%}$ de nickel en solution solide dans le cuivre augmente sa limite d'élasticité de $\Delta\sigma_y = 80\text{ MPa}$. Sachant que $\Delta\sigma_y^{\text{SS}} \propto \sqrt{C}$, quelle augmentation $\Delta\sigma_y$ obtient-on pour $20\text{ at.\%}$ de nickel ?
- [ ] e) **Densité de dislocations & Loi de Taylor** : après laminage à froid, un aluminium pur contient une densité de dislocations $\rho_d = 1 \times 10^{15}\text{ m/m}^3$ ($\text{m}^{-2}$).
  1. Quelle longueur totale de lignes de dislocations contient un petit cube d'aluminium de **$1\text{ cm}$ de côté**, et combien de fois le tour de la Terre à l'équateur ($40\,075\text{ km}$) cela représente-t-il ?
  2. En modélisant toutes les dislocations comme parallèles à une arête d'un cube de $1\text{ m}^3$ et réparties régulièrement, calculer la **distance moyenne** entre deux dislocations voisines (en $\text{nm}$).
  3. Calculer la nouvelle limite d'élasticité $\sigma_y$ de cet aluminium écroui sachant que celle de l'aluminium recuit non déformé vaut $\sigma_{y,0} = 30\text{ MPa}$ et que $\Delta\sigma_y^{\text{ec}} = K_c G b \sqrt{\rho_d}$ ($K_c = 1.25$, module de cisaillement $G = 26\text{ GPa}$, norme du vecteur de Burgers $b = 2.86\text{ Å}$).

> [!tip]- Indice
> - Pour a), une dislocation ne glisse que sous l'effet d'une **contrainte de cisaillement résolue $\tau = \sigma\cos\phi\cos\lambda$** dans son plan et sa direction de glissement !
> - Pour e.3), passe tout en unités SI cohérentes ($G = 26 \times 10^9\text{ Pa}$, $b = 2.86 \times 10^{-10}\text{ m}$, $\sqrt{\rho_d} = \sqrt{10^{15}}\text{ m}^{-1}$) pour obtenir $\Delta\sigma_y^{\text{ec}}$ en $\text{Pa}$ puis en $\text{MPa}$.

> [!success]- Correction détaillée — Exercice 2
> a) **Glissement de la dislocation coin sous traction (Loi de Schmid)** :
>    - **Cas ① (plan horizontal, $\phi = 0^\circ,\; \lambda = 90^\circ$)** : la traction verticale est purement normale au plan de glissement, donc la cission résolue le long du plan est **nulle** ($\tau = \sigma\cos 0^\circ\cos 90^\circ = 0$). **La dislocation ne se déplace pas** (la traction écarte seulement symétriquement les plans horizontaux).
>    - **Cas ② (plan incliné à $\sim 45^\circ$)** : la traction engendre une cission résolue maximale $\tau = \sigma\cos\phi\cos\lambda > 0$ sur le plan incliné ($\tau \ge \tau_c$). Pour accommoder l'allongement vertical de l'éprouvette en traction, le demi-plan atomique supérieur supplémentaire **glisse vers la droite** le long du plan incliné jusqu'à émerger sur la face latérale droite, laissant une **marche macroscopique de cisaillement** de hauteur $b$ :
>
> ![[mse101_sc4_dislocation_marche.png|420]]
>
> b) **Micrographie HRTEM de l'or ($\text{Au}$)** :
>    En suivant les colonnes atomiques verticales du bas vers le haut (ou en traçant un circuit de Burgers autour du cœur), on observe un **demi-plan atomique vertical supplémentaire** qui s'insère par le haut et s'arrête au centre du cadre : c'est une **dislocation coin** (ligne de dislocation perpendiculaire au plan de l'image), dont le **vecteur de Burgers $\vec{b}$** est horizontal (orthogonal à la ligne de dislocation, de norme égale à une distance interatomique $b$) :
>
> ![[mse101_sc4_hrtem_or_corrige.png|360]]
>
> c) **Ductilité d'un polymère pré-étiré (HDPE orienté) vs non orienté** :
>    Sa ductilité résiduelle sera **beaucoup plus PETITE** ! Dans un polymère en pelotes aléatoires ($T > T_g$), la grande déformation plastique provient du déploiement et de l'alignement progressif des chaînes dans le sens de la traction (étirage). Si les chaînes ont déjà été alignées lors de la fabrication du câble, elles ne peuvent quasiment plus se déplier davantage : on tire directement sur les liaisons covalentes du squelette carboné ($\implies$ module $E$ et résistance $\sigma_m$ beaucoup plus élevés, mais faible allongement avant rupture !).
>
> d) **Durcissement par solution solide $\text{Cu–Ni}$ ($\Delta\sigma_y^{\text{SS}} = K_{\text{SS}}\sqrt{C}$)** :
>    $$\frac{\Delta\sigma_y(20\%)}{\Delta\sigma_y(10\%)} = \sqrt{\frac{20}{10}} = \sqrt{2} \implies \Delta\sigma_y(20\%) = 80\sqrt{2} \approx \mathbf{113.1\text{ MPa}} \quad (\approx 113\text{ MPa})$$
>
> e) **Densité de dislocations dans l'aluminium laminé ($\rho_d = 10^{15}\text{ m}^{-2}$) & Loi de Taylor** :
>    1. *Longueur dans un cube de $1\text{ cm}^3 = (10^{-2}\text{ m})^3 = 10^{-6}\text{ m}^3$* :
>       $$L_{\text{tot}} = \rho_d \cdot V = 10^{15}\text{ m}^{-2} \times 10^{-6}\text{ m}^3 = 10^9\text{ m} = 10^6\text{ km} \implies N_{\text{tours}} = \frac{1\,000\,000\text{ km}}{40\,075\text{ km}} \approx \mathbf{25\text{ fois le tour de la Terre !}}$$
>    2. *Distance moyenne entre dislocations* : $10^{15}$ lignes parallèles de $1\text{ m}$ traversent une section de $1\text{ m}^2$, soit $\sqrt{10^{15}}$ lignes par mètre selon chaque axe transverse :
>       $$d_{\text{moy}} = \frac{1}{\sqrt{\rho_d}} = \frac{1}{\sqrt{10^{15}}}\text{ m} = 10^{-7.5}\text{ m} \approx \mathbf{3.16 \times 10^{-8}\text{ m} \approx 32\text{ nm}}$$
>       *(Le corrigé officiel tronque à $31\text{ nm}$.)*
>    3. *Nouvelle limite d'élasticité après écrouissage* :
>       $$\Delta\sigma_y^{\text{ec}} = K_c G b \sqrt{\rho_d} = 1.25 \times (26 \times 10^9\text{ Pa}) \times (2.86 \times 10^{-10}\text{ m}) \times \sqrt{10^{15}}\text{ m}^{-1} \approx 2.94 \times 10^8\text{ Pa} = 294\text{ MPa}$$
>       $$\sigma_y = \sigma_{y,0} + \Delta\sigma_y^{\text{ec}} = 30 + 294 = \mathbf{324\text{ MPa}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Dislocations (Coin vs Vis), Vecteur de Burgers & Loi de Schmid
> - **Pourquoi les métaux plastifient bien en dessous de la contrainte théorique ($\sigma_{\text{th}} \sim G/10 \sim\text{GPa}$)** :
>   Au lieu de cisailler simultanément toutes les liaisons d'un plan atomique entier, le cristal déplace les défauts linéaires (**dislocations**, dimension 1D) **une rangée atomique à la fois** (comme avancer un tapis en faisant propager un pli !).
> - **Caractérisation géométrique d'une dislocation (ligne $\vec{t}$, vecteur de Burgers $\vec{b}$)** :
>   - **Vecteur de Burgers $\vec{b}$** : défaut de fermeture d'un circuit atomique fermé entourant le cœur de la dislocation (dirigé selon la direction cristallographique la plus dense, norme $b = \text{distance interatomique minimale}$, ex. $b = \frac{a}{\sqrt{2}}$ en CFC et $b = \frac{a\sqrt{3}}{2}$ en CC).
>   - **Dislocation COIN ($\perp$)** : $\vec{b} \perp \vec{t}$ (demi-plan atomique supplémentaire ; la ligne se déplace parallèlement à $\vec{b}$).
>   - **Dislocation VIS** : $\vec{b} \parallel \vec{t}$ (rampe hélicoïdale ; la ligne se déplace perpendiculairement à $\vec{b}$, mais le cisaillement final produit est toujours $\vec{b}$ !).
> - **Loi de Schmid (cission résolue sur un système de glissement)** :
>   Sous une contrainte uniaxiale $\sigma$, soit $\phi$ l'angle entre l'axe de traction et la **normale au plan de glissement**, et $\lambda$ l'angle entre l'axe de traction et la **direction de glissement** ($\vec{b}$) :
>   $$\tau = \sigma\,\underbrace{\cos\phi\cos\lambda}_{\text{Facteur de Schmid } m \le 0.5}$$
>   Le glissement plastique débute dès que $\tau = \tau_c$ (cission critique résolue), soit $\sigma_y = \dfrac{\tau_c}{(\cos\phi\cos\lambda)_{\max}}$.
>   - *Maximum de $m$* : $\phi = \lambda = 45^\circ \implies m_{\max} = 0.5 \implies \sigma_{y,\min} = 2\tau_c$.
>   - *Blocage géométrique* : si le plan est $\perp$ à la traction ($\phi = 0^\circ \implies \lambda = 90^\circ$) ou $\parallel$ à la traction ($\phi = 90^\circ$), alors **$m = 0 \implies \tau = 0$** (aucun glissement possible sur ce système !).

---

### Exercice 3 — Durcissement structural de l'Aluminium (Al pur vs Duralumin) `[Série 6 Ex 3]`
- [ ] On compare ci-dessous les courbes de traction uniaxiale de l'**aluminium pur** et du **Duralumin** (alliage d'aluminium contenant $\approx 4\text{ wt\%}$ de cuivre, dont la micrographie après traitement thermique montre une matrice claire d'$\text{Al}$ parsemée de fins précipités sombres $\text{Al}_2\text{Cu}$).

![[mse101_sc4_duralumin.png|540]]

  a) Lequel des deux matériaux présente la plus grande **ductilité** ?
  b) Lequel possède la **limite d'élasticité $\sigma_y$** (et la résistance à la traction $\sigma_m$) la plus élevée ?
  c) Lequel possède le plus grand **module de Young $E$** ? Justifier physiquement !
  d) Citer et expliquer brièvement le principe physique commun des **4 mécanismes de durcissement** d'un alliage métallique.

> [!tip]- Indice
> Regarde attentivement la **pente initiale à l'origine** des deux courbes de traction pour la question c) ! Et rappelle-toi : dans un métal, durcir ($\nearrow \sigma_y$) revient toujours à **gêner le mouvement des dislocations** !

> [!success]- Correction détaillée — Exercice 3
> a) **Plus grande ductilité** : l'**aluminium pur** (sa déformation plastique à la rupture $\varepsilon_r$ sur l'axe horizontal est nettement plus grande que celle du Duralumin).
> b) **Plus haute limite d'élasticité $\sigma_y$** : le **Duralumin** (son domaine linéaire monte beaucoup plus haut en contrainte avant de plastifier, grâce aux précipités $\text{Al}_2\text{Cu}$ qui bloquent les dislocations).
> c) **Module de Young $E$** : ils ont **quasiment le MÊME module de Young $E \approx 70\text{ GPa}$** (les deux courbes ont exactement la même pente initiale dans le domaine élastique !). En effet, $E$ dépend de la raideur des liaisons interatomiques $\text{Al}-\text{Al}$ majoritaires ($96\%$ d'$\text{Al}$), qui n'est pratiquement pas affectée par $4\%$ de $\text{Cu}$ ni par les précipités.
> d) **Les 4 mécanismes de durcissement d'un métal** (tous reposent sur la création d'**obstacles au glissement des dislocations**, au prix généralement d'une baisse de ductilité — sauf l'affinement des grains !) :
>    1. **Durcissement par écrouissage (déformation plastique à froid)** : multiplication de la densité de dislocations $\rho_d$ qui s'enchevêtrent et se bloquent mutuellement ($\Delta\sigma_y \propto G b \sqrt{\rho_d}$).
>    2. **Durcissement par solution solide** (interstitielle ou substitutionnelle) : les atomes étrangers de taille/module différents créent un champ de distorsion élastique local qui freine les dislocations ($\Delta\sigma_y \propto \sqrt{C}$).
>    3. **Durcissement par précipitation (structural)** *(cas principal du Duralumin avec $\text{Al}_2\text{Cu}$ !)* : de fins précipités d'une seconde phase obligent les dislocations à les cisailler ou à les contourner par courbure d'Orowan ($\Delta\sigma_y \propto 1/\lambda$, où $\lambda$ est l'espacement entre précipités).
>    4. **Durcissement par affinement de la taille des grains (loi de Hall-Petch)** : les joints de grains stoppent les dislocations (changement d'orientation cristalline), occasionnant des empilements : $\sigma_y = \sigma_0 + k_y\,d^{-1/2}$ *(seul mécanisme qui améliore simultanément $\sigma_y$ ET la ténacité $K_{Ic}$ !)*

> [!abstract]- Théorie brute (Rappel de cours) — Les 4 Mécanismes de Durcissement Métallurgique & Dureté
> | Mécanisme de durcissement | Obstacle créé contre les dislocations | Loi quantitative | Effet sur ductilité / ténacité $K_{Ic}$ |
> | :--- | :--- | :---: | :--- |
> | **1. Écrouissage** (laminage/étirage à froid) | Forêt d'autres dislocations ($\rho_d \nearrow$) | $\Delta\sigma_y^{\text{ec}} = K_c G b \sqrt{\rho_d}$ | Ductilité $\searrow$, $K_{Ic} \searrow$ (restauré par recuit) |
> | **2. Solution solide** (alliage monophasé) | Champ de contrainte d'atomes solutés ($C$) | $\Delta\sigma_y^{\text{SS}} \propto \sqrt{C}$ | Ductilité $\searrow$, $K_{Ic} \searrow$ |
> | **3. Précipitation** (biphasé, ex. $\text{Al}_2\text{Cu}$) | Particules finement dispersées (espacement $\lambda$) | $\Delta\sigma_y^{\text{préc}} \propto \dfrac{G b}{\lambda}$ | Ductilité $\searrow$ (attention au sur-vieillissement si $\lambda \nearrow$) |
> | **4. Affinement des grains** (taille $d \searrow$) | Joints de grains (barrières cristallographiques) | $\sigma_y = \sigma_0 + \dfrac{k_y}{\sqrt{d}}$ *(Hall-Petch)* | **$\sigma_y \nearrow$ ET $K_{Ic} \nearrow$ simultanément !** |
>
> *Lien avec l'essai de dureté Vickers ($HV$)* : la dureté mesure la résistance à la pénétration plastique locale : $H_{\text{[MPa]}} \approx 10 \times HV \approx 3\,\sigma_y$ (elle ne mesure **pas** $E$ !).

---

### Exercice 4 — Vrai / Faux & Le lit de clous du Fakir `[Série 6 Ex 1]`
- [ ] Indiquer si chaque affirmation est **Vraie** ou **Fausse** et justifier brièvement :
  a) Plus un matériau est ductile, plus sa déformation résiduelle après rupture est grande.
  b) Dans un métal, la limite d'élasticité $\sigma_y$ est contrôlée par le mouvement des défauts (dislocations), tandis que le module de Young $E$ ne dépend que de la raideur des liaisons interatomiques.
  c) Une fois la limite d'élasticité dépassée, si l'on relâche la contrainte appliquée sur une pièce, l'énergie élastique emmagasinée n'est plus restituée.
  d) La plasticité des polymères juste en dessous de leur transition vitreuse $T_g$ est liée au mouvement des macromolécules et à l'apparition de craquelures (*crazing*), et dépend fortement de la vitesse de sollicitation.
  e) Contrairement aux métaux (généralement ductiles), les céramiques ont de très hautes limites d'élasticité mais cassent de façon fragile avant de pouvoir se déformer plastiquement à température ambiante.
  f) Pour une dislocation **vis**, le vecteur de Burgers $\vec{b}$ est orthogonal à la ligne de dislocation.
  g) **Le Fakir** : un fakir de $60\text{ kg}$ peut s'allonger sans se percer la peau sur un lit comportant $1000$ clous ayant chacun une surface de pointe de $0.3\text{ mm}^2$ (résistance à la perforation de la peau : $\sigma_{\text{rupt}} = 2.5\text{ MPa}$, prendre $g = 10\text{ m/s}^2$).

> [!tip]- Indice
> Pour g), additionne l'aire totale de contact des $1000$ clous en $\text{mm}^2$ et divise directement le poids en $\text{N}$ par cette aire en $\text{mm}^2$ pour obtenir la contrainte en $\text{MPa}$ !

> [!success]- Correction détaillée — Exercice 4
> - **a) VRAI.** Par définition, la ductilité mesure la capacité d'un matériau à se déformer plastiquement avant de rompre (allongement rémanent à rupture $\varepsilon_{p,r}\%$).
> - **b) VRAI.** C'est la distinction physique fondamentale du cours : $E \leftrightarrow$ courbure $U''(r_0)$ des liaisons atomiques (insensible à la microstructure) ; $\sigma_y \leftrightarrow$ mobilité / blocage des dislocations (extrêmement sensible à la microstructure !).
> - **c) FAUX.** Même en régime plastique, les liaisons atomiques sont étirées élastiquement de $\varepsilon_{\text{el}} = \sigma/E$ : au relâchement de la charge, **la part d'énergie élastique $\frac{\sigma^2}{2E}$ est toujours restituée** (retour élastique / *springback* en mise en forme des tôles !).
> - **d) VRAI.** Viscoélasticité / viscoplasticité des polymères : à grande vitesse de tirage ou basse température, les chaînes n'ont pas le temps de se réorganiser et le polymère devient plus rigide et plus fragile.
> - **e) VRAI.** Dans les céramiques, les liaisons covalentes directionnelles ou la répulsion électrostatique d'ions de même signe empêchent les dislocations de glisser à $T_{\text{amb}}$ ($\tau_c$ gigantesque) : les microfissures propagent une rupture fragile bien avant tout écoulement plastique.
> - **f) FAUX.** $\vec{b} \perp \vec{t}$ caractérise une dislocation **coin** ; pour une dislocation **vis**, le vecteur de Burgers est **parallèle** à la ligne de dislocation ($\vec{b} \parallel \vec{t}$).
> - **g) VRAI (il dort tranquille !).** Surface totale de contact : $S_{\text{tot}} = 1000 \times 0.3\text{ mm}^2 = 300\text{ mm}^2$ ($= 3 \times 10^{-4}\text{ m}^2$). Force totale (en supposant le poids uniformément réparti sur les 1000 clous) : $F = mg = 60 \times 10 = 600\text{ N}$. La contrainte moyenne vaut :
>   $$\sigma = \frac{F}{S_{\text{tot}}} = \frac{600\text{ N}}{300\text{ mm}^2} = \mathbf{2.0\text{ MPa} < 2.5\text{ MPa}}$$
>   *(Par contre, s'il pose le pied sur 10 clous seulement en s'installant, $\sigma = 200\text{ MPa} \gg 2.5\text{ MPa}$ !)*

> [!abstract]- Théorie brute (Rappel de cours) — Synthèse Comparative du Comportement Mécanique des 3 Classes de Matériaux
> | Classe de matériau | Module $E$ | Mécanisme de plasticité à $T_{\text{amb}}$ | Comportement à rupture | Sensibilité à $T$ et $\dot{\varepsilon}$ |
> | :--- | :---: | :--- | :--- | :--- |
> | **Métaux & Alliages** | Élevé ($45\text{–}400\text{ GPa}$) | Glissement facile des **dislocations** sur plans denses | **Ductile** ($K_{Ic}$ élevé, zone plastique en pointe de fissure ; attention transition ductile-fragile des CC à froid) | Modérée à $T_{\text{amb}}$ (fluage pour $T > 0.4\,T_f$) |
> | **Céramiques & Verres** | Très élevé ($70\text{–}1000\text{ GPa}$) | **Aucun** (dislocations bloquées par liaisons covalentes / répulsion ionique) | **Fragile** dès l'élasticité (très sensible aux défauts en traction : $K_{Ic}$ faible, mais très résistant en compression !) | Quasi nulle jusqu'à très haute $T$ |
> | **Polymères** | Faible ($10^{-3}\text{–}4\text{ GPa}$) | Glissement visqueux, déploiement des chaînes & craquelures (*crazing*) | Fragile si $T \ll T_g$ (PS, PMMA), très **étirable/ductile** si $T \gtrsim T_g$ (PE, PA), hyper-élastique si élastomère | **Extrêmement forte** (viscoélastique : chauffer $\equiv$ tirer lentement) |
