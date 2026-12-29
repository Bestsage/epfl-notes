---
title: "Module 2 — Liaisons & Potentiel interatomique"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "3"
planning: "2026-12-26"
type: "exercices"
status: "en-cours"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Mat_1_Atomes_Reactions|← Module 1]] · [[Serie_Mat_3_Cristaux|Module 3 →]]

# Module 2 — Liaisons & Potentiel interatomique

**Au planning :** Ex 1 sam. 26 déc., Ex 2 mar. 19 janv., Ex 3 en bonus · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** le module 1 (configurations électroniques).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Polarité des liaisons, Hybridation du Carbone ($sp^3, sp^2, sp$) & Diamant vs Graphite | Rapide |
| 2 | Énergie et Force interatomique de Lennard-Jones | À fond |
| 3 | Vrai / Faux sélectionnés des Séries 1, 2 et 3 | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_gal_liaisons.png|760]]

**1.** Sur la courbe $E(r)$, où se trouve la distance d'équilibre $r_0$ ?

> [!success]- Réponse 1
> Au **minimum** de l'énergie, au fond du puits.
>
> *Rappel.* Trop près, les atomes se repoussent ; trop loin, ils s'attirent. Au minimum, la force est nulle.

**2.** Comment passe-t-on de l'énergie à la force entre atomes ?

> [!success]- Réponse 2
> $F=-\frac{dE}{dr}$.
>
> *Rappel.* La force pousse vers les énergies plus basses. Pour maintenir les atomes en place, il faut exercer l'opposé, $+\frac{dE}{dr}$.

**3.** Un puits de potentiel plus profond : quel effet sur la température de fusion ?

> [!success]- Réponse 3
> Elle est **plus haute** : il faut plus d'énergie pour casser les liaisons.
>
> *Rappel.* Profondeur : énergie de liaison. Courbure au fond : rigidité $E$. Asymétrie : dilatation thermique.

---

### Exercice 1 — Polarité des liaisons, Hybridation du Carbone ($sp^3, sp^2, sp$) & Diamant vs Graphite `[Série 3 Ex 2]`
- [ ] a) Qualifier la nature et la polarité des liaisons dans chacun des systèmes suivants : **$\text{HBr}$**, **$\text{Al}$**, **$\text{KF}$**, la liaison $\text{C}-\text{C}$ dans le propane **$\text{CH}_3\text{CH}_2\text{CH}_3$**, **$\text{BaCl}_2$**, **$\text{CO}$**, **$\text{O}_2$**, et l'ion **$\text{Cl}^-_{(aq)}$** dissous dans l'eau. *(Électronégativités : $\text{K }0.8$, $\text{Ba }0.9$, $\text{H }2.1$, $\text{C }2.5$, $\text{Br }2.8$, $\text{Cl }3.0$, $\text{O }3.5$, $\text{F }4.0$.)*
- [ ] b) Déterminer le type d'hybridation ($sp^3$, $sp^2$ ou $sp$) des atomes de carbone dans : l'**éthylène** ($\text{C}_2\text{H}_4$), le **méthane** ($\text{CH}_4$), le **benzène** ($\text{C}_6\text{H}_6$) et l'**acétylène** ($\text{C}_2\text{H}_2$).
- [ ] c) Comparer la structure, l'hybridation et la conductivité électrique du **diamant** et du **graphite**, puis expliquer pourquoi les **métaux** conduisent l'électricité.

> [!tip]- Indice
> Pour l'hybridation d'un carbone (4 électrons de valence, aucun doublet non liant), compte simplement le **nombre d'atomes voisins** auxquels il est directement lié : $4\text{ voisins} \to sp^3$, $3\text{ voisins} \to sp^2$, $2\text{ voisins} \to sp$ !

> [!success]- Correction détaillée — Exercice 1
> a) **Nature et polarité des liaisons** :
>    - **$\text{HBr}$** : $\Delta X = 2.8 - 2.1 = 0.7 \implies$ **liaison covalente polaire**.
>    - **$\text{Al}$** : métal pur $\implies$ **liaison métallique**.
>    - **$\text{KF}$** : $\Delta X = 4.0 - 0.8 = 3.2 \implies$ **liaison ionique** très marquée.
>    - **$\text{C}-\text{C}$ dans $\text{CH}_3\text{CH}_2\text{CH}_3$** : $\Delta X = 0$ et environnement symétrique $\implies$ **liaison covalente apolaire (non polaire)**.
>    - **$\text{BaCl}_2$** : $\Delta X = 3.0 - 0.9 = 2.1 \implies$ **liaison ionique**.
>    - **$\text{CO}$** : $\Delta X = 3.5 - 2.5 = 1.0 \implies$ **liaison covalente polaire**.
>    - **$\text{O}_2$** : deux atomes identiques ($\Delta X = 0$) $\implies$ **liaison covalente apolaire** ($\text{O}=\text{O}$).
>    - **$\text{Cl}^-_{(aq)}$** : l'anion $\text{Cl}^-$ chargé négativement attire les pôles $\delta+$ ($\text{H}$) des molécules d'eau polaires $\implies$ **interaction intermoléculaire ion – dipôle permanent**.
>
> b) **Hybridation du carbone** :
>    - **Éthylène ($\text{H}_2\text{C}=\text{CH}_2$)** : chaque $\text{C}$ est lié à $3$ atomes ($2\,\text{H} + 1\,\text{C}$) $\implies$ **$sp^2$** (plan trigonal, $120^\circ$).
>    - **Méthane ($\text{CH}_4$)** : le $\text{C}$ est lié à $4$ atomes $\text{H}$ $\implies$ **$sp^3$** (tétraédrique 3D, $109.5^\circ$).
>    - **Benzène ($\text{C}_6\text{H}_6$)** : chaque $\text{C}$ du cycle est lié à $3$ voisins ($2\,\text{C} + 1\,\text{H}$) $\implies$ **$sp^2$** (cycle plan avec 6 électrons $\pi$ délocalisés).
>    - **Éthyne / Acétylène ($\text{HC}\equiv\text{CH}$)** : chaque $\text{C}$ est lié à $2$ voisins ($1\,\text{C} + 1\,\text{H}$) $\implies$ **$sp$** (molécule linéaire, $180^\circ$).
>
> ![[mse101_sc1_hybridation_carbone.png|540]]
>
> c) **Diamant vs Graphite & Conduction des métaux** :
>    - **Diamant ($sp^3$)** : réseau covalent 3D où chaque $\text{C}$ engage ses **4 électrons de valence** dans 4 liaisons fortes localisées tétraédriques $\implies$ aucun électron libre, **isolant électrique** (et très dur).
>    - **Graphite ($sp^2$)** : feuillets plans hexagonaux (graphène) où chaque $\text{C}$ engage **3 électrons** dans des liaisons covalentes planes à $120^\circ$, tandis que le **$4^{\text{e}}$ électron** est libre de se déplacer parallèlement aux feuillets $\implies$ **conducteur électrique dans le plan des feuillets** (feuillets liés entre eux par Van der Waals faible $\implies$ clivage facile, lubrifiant).
>    - **Métaux** : leur bande de valence (orbitales de plus grand $n$) est **incomplètement remplie** ; dans le solide, les orbitales atomiques se recouvrent et les électrons de valence sont **délocalisés** dans tout le cristal, se déplaçant immédiatement sous l'effet d'un champ électrique.
>
> ![[mse101_sc1_diamant_graphite.png|520]]

> [!abstract]- Théorie brute (Rappel de cours) — Polarité, Hybridation Orbitalaire & Bandes de Conduction
> - **Critère d'électronégativité de Pauling ($\Delta X = |X_A - X_B|$)** :
>   - $\Delta X = 0$ (entre non-métaux identiques) : **covalente apolaire** ;
>   - $0 < \Delta X \lesssim 1.7$ (entre non-métaux différents) : **covalente polaire** (dipôle permanent $\delta+ / \delta-$) ;
>   - $\Delta X \gtrsim 1.7$ (métal + non-métal) : **ionique** (transfert d'électrons, réseau d'ions) ;
>   - Atomes métalliques ($\bar{X}$ faible) : **métallique** (électrons délocalisés, bande de valence non saturée).
> - **Règle rapide d'hybridation du Carbone ($4$ électrons de valence)** :
>   - **$sp^3$** ($1$ orbitale $s + 3$ orbitales $p \to 4$ hybrides équivalentes) : $4$ liaisons simples $\sigma$, géométrie **tétraédrique 3D à $109.5^\circ$** (méthane, polyéthylène, diamant).
>   - **$sp^2$** ($1s + 2p \to 3$ hybrides planes + $1$ orbitale $p_z$ non hybridée pour la liaison $\pi$) : $3$ voisins, géométrie **trigonale plane à $120^\circ$** (éthylène, benzène, graphite/graphène).
>   - **$sp$** ($1s + 1p \to 2$ hybrides + $2$ orbitales $p$ pour deux liaisons $\pi$) : $2$ voisins, géométrie **linéaire à $180^\circ$** (acétylène $\text{HC}\equiv\text{CH}$, $\text{O}=\text{C}=\text{O}$).

---

### Exercice 2 — Énergie et Force interatomique de Lennard-Jones `[Série 3 Ex 4]`
- [ ] L'énergie potentielle d'interaction entre deux atomes séparés d'une distance $r$ est décrite par le potentiel de Lennard-Jones :
  $$E(r) = \varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^6\right]$$

![[mse101_sc1_lennard_jones_enonce.png|340]]

  a) Calculer l'énergie $E(r_0)$ à l'équilibre $r = r_0$ et vérifier la cohérence avec le graphique.
  b) Calculer la force interatomique $F(r) = -\dfrac{dE}{dr}$ exercée par un atome sur l'autre.
  c) En déduire la force extérieure $F_{\text{ext}}(r)$ qu'un opérateur doit exercer pour maintenir les deux atomes à la distance $r$, tracer son allure en fonction de $r$ et identifier les zones de **compression** et de **traction**.
  d) Déterminer l'expression analytique de la distance $r_{\max}$ (en fonction de $r_0$) où la force de traction à appliquer est maximale (rupture de la liaison).
  e) Calculer numériquement cette force maximale $F_{\max}$ pour $\varepsilon_0 = 1\text{ eV}$ et $r_0 = 2\text{ Å}$ ($1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$).

> [!tip]- Indice
> Par action-réaction à l'équilibre statique à distance $r$, la force extérieure à appliquer vaut $F_{\text{ext}}(r) = -F(r) = +\dfrac{dE}{dr}$. La force maximale de traction correspond à $\dfrac{dF_{\text{ext}}}{dr}(r_{\max}) = \dfrac{d^2 E}{dr^2}(r_{\max}) = 0$ (point d'inflexion de $E(r)$).

> [!success]- Correction détaillée — Exercice 2
> a) **Énergie en $r = r_0$** : $E(r_0) = \varepsilon_0(1 - 2) = \mathbf{-\varepsilon_0}$ (minimum du puits de potentiel sur le graphique ; $\varepsilon_0 > 0$ est l'énergie de liaison).
>
> b) **Force interatomique $F(r) = -\dfrac{dE}{dr}$** :
>    $$F(r) = -\varepsilon_0\left[-12\,\frac{r_0^{12}}{r^{13}} + 12\,\frac{r_0^6}{r^7}\right] = \mathbf{12\varepsilon_0\left(\frac{r_0^{12}}{r^{13}} - \frac{r_0^6}{r^7}\right)}$$
>
> c) **Force extérieure à appliquer $F_{\text{ext}}(r) = -F(r) = +\dfrac{dE}{dr}$** :
>    $$F_{\text{ext}}(r) = \mathbf{12\varepsilon_0\left(\frac{r_0^6}{r^7} - \frac{r_0^{12}}{r^{13}}\right)}$$
>    - Pour **$r < r_0$** : $F_{\text{ext}}(r) < 0$ (**compression** pour vaincre la répulsion électronique en $r^{-12}$).
>    - Pour **$r = r_0$** : $F_{\text{ext}}(r_0) = 0$ (position d'équilibre libre).
>    - Pour **$r > r_0$** : $F_{\text{ext}}(r) > 0$ (**traction** pour écarter les atomes qui s'attirent).
>
> ![[mse101_sc1_lennard_jones_force.png|360]]
>
> d) **Distance critique de force maximale $r_{\max}$** :
>    $$\frac{dF_{\text{ext}}}{dr} = 12\varepsilon_0\left(-7\,\frac{r_0^6}{r^8} + 13\,\frac{r_0^{12}}{r^{14}}\right) = \frac{12\varepsilon_0}{r_0^2}\left(\frac{r_0}{r}\right)^8\left[13\left(\frac{r_0}{r}\right)^6 - 7\right] = 0 \implies \mathbf{r_{\max} = \left(\frac{13}{7}\right)^{1/6} r_0 \approx 1.109\,r_0}$$
>
> e) **Valeur numérique de la force maximale $F_{\max}$** ($\varepsilon_0 = 1.602 \times 10^{-19}\text{ J}$, $r_0 = 2 \times 10^{-10}\text{ m}$, $1\text{ J/m} = 1\text{ N}$) :
>    $$F_{\max} = F_{\text{ext}}(r_{\max}) = \frac{12\varepsilon_0}{r_0}\left[\left(\frac{7}{13}\right)^{7/6} - \left(\frac{7}{13}\right)^{13/6}\right] = \frac{\varepsilon_0}{r_0}\cdot\frac{72}{13}\left(\frac{7}{13}\right)^{7/6} = \frac{504\,(7/13)^{1/6}}{169}\,\frac{\varepsilon_0}{r_0} \approx \mathbf{2.15 \times 10^{-9}\text{ N}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Potentiel Interatomique $E(r)$ $\longrightarrow$ Propriétés Macroscopiques
> - **Décomposition physique** : $E(r) = E_{\text{répulsif}}(r) + E_{\text{attractif}}(r)$ (dans Lennard-Jones : répulsion de Pauli $\propto r^{-12}$ à courte portée + attraction de Van der Waals/liaison $\propto -r^{-6}$ à plus longue portée).
> - **Relations fondamentales Force – Potentiel** :
>   - Force interne entre atomes : $F_{\text{inter}}(r) = -\dfrac{dE}{dr}$ ; Force extérieure à exercer par l'opérateur : $F_{\text{ext}}(r) = +\dfrac{dE}{dr}$.
>   - Équilibre libre $r_0$ : $\left.\dfrac{dE}{dr}\right|_{r_0} = 0 \iff F(r_0) = 0$, énergie de cohésion $|E(r_0)| = \varepsilon_0$ ($\nearrow \varepsilon_0 \implies \nearrow T_{\text{fus}}$).
>   - Raideur atomique à l'équilibre : $S_0 = \left.\dfrac{dF_{\text{ext}}}{dr}\right|_{r_0} = \left.\dfrac{d^2 E}{dr^2}\right|_{r_0} > 0 \implies$ module de Young **$E_{\text{Young}} \propto \dfrac{S_0}{r_0}$**.
>   - Rupture théorique de la liaison : point d'inflexion $\left.\dfrac{d^2 E}{dr^2}\right|_{r_{\max}} = 0 \iff \left.\dfrac{dF_{\text{ext}}}{dr}\right|_{r_{\max}} = 0$.
>   - Dilatation thermique $\alpha$ : due à l'**asymétrie** du puits de potentiel (pente répulsive $r < r_0$ beaucoup plus raide que la pente attractive $r > r_0$).

---

### Exercice 3 — Vrai / Faux sélectionnés des Séries 1, 2 et 3 `[Séries 1, 2 & 3 Ex 1]`
- [ ] Indiquer si chaque affirmation est **Vraie** ou **Fausse** et justifier brièvement :
  1. L'acier est un matériau organique puisqu'il contient du carbone, tandis que les verres à base de silice sont inorganiques. `[S1]`
  2. Le polyéthylène (PE) est constitué de carbone et d'azote, et les plastiques sont globalement plus recyclés dans le monde que les métaux. `[S1]`
  3. Les niveaux d'énergie de l'hydrogène variant en $-13.6/n^2\text{ eV}$, l'écart entre $n=1$ et $n=2$ vaut $13.6\text{ eV}$. `[S2]`
  4. Les orbitales $4s$ se remplissent avant les orbitales $3d$, et une orbitale comprend au plus $2$ électrons. `[S2]`
  5. Des atomes appartenant à la même **période** ont tendance à former des ions de même charge. `[S2]`
  6. Si on divise $m = 12\text{ g}$ de carbone $^{12}\text{C}$ par la **masse molaire** du $^{12}\text{C}$, on obtient le nombre d'Avogadro $N_A$. `[S2]`
  7. Les alcalins possèdent les plus faibles énergies de première ionisation du tableau périodique. `[S3]`
  8. À l'intérieur d'une période, l'électronégativité décroît de gauche à droite, et le rayon atomique varie dans le même sens que l'affinité électronique. `[S3]`
  9. Dans le diamant, le carbone forme 4 liaisons $sp^3$ toutes situées dans le même plan. `[S3]`
  10. Dans une liaison covalente, un atome cède un ou plusieurs électrons qui restent localisés sur l'autre atome. `[S3]`

> [!tip]- Indice
> Attention aux pièges de vocabulaire d'examen : *période* (ligne) vs *groupe* (colonne), *masse molaire* ($12\text{ g/mol}$) vs *masse d'un atome* ($12\text{ g}/N_A$), et *partage* covalent vs *cession* ionique !

> [!success]- Correction détaillée — Exercice 3
> 1. **Acier organique : FAUX** (c'est un alliage **métallique** à base de Fer où $\text{C} < 2\text{ wt\%}$ est un élément d'alliage interstitiel, sans liaisons $\text{C}-\text{H}$) ; **Verres de silice inorganiques : VRAI** (sous-classe amorphe des céramiques $\text{SiO}_2$).
> 2. **FAUX aux deux.** Le polyéthylène $(-\text{CH}_2-\text{CH}_2-)_n$ n'est fait que de **carbone et d'hydrogène** (sans azote), et les métaux sont beaucoup plus recyclés mondialement que les plastiques.
> 3. **FAUX.** $\Delta E = E_2 - E_1 = -13.6\left(\frac{1}{4} - 1\right) = \mathbf{10.2\text{ eV}}$ (et non $13.6\text{ eV}$).
> 4. **VRAI.** Règle de Klechkowski ($n+\ell = 4+0 = 4$ pour $4s$ contre $3+2 = 5$ pour $3d$) et principe d'exclusion de Pauli ($\le 2\,e^-$ de spins opposés par orbitale).
> 5. **FAUX.** Ce sont les atomes d'un même **groupe (colonne)** — et non d'une même période (ligne) — qui ont le même nombre d'électrons de valence et forment des ions de même charge !
> 6. **FAUX.** $\dfrac{12\text{ g}}{12\text{ g/mol}} = \mathbf{1\text{ mol}}$ ! Pour obtenir $N_A = 6.022 \times 10^{23}$, il faut diviser $12\text{ g}$ par la **masse d'un seul atome** de $^{12}\text{C}$ ($1.993 \times 10^{-23}\text{ g}$).
> 7. **VRAI.** Les alcalins (colonne I, configuration $ns^1$) cèdent très facilement leur unique électron externe pour acquérir la configuration stable du gaz noble précédent.
> 8. **FAUX aux deux.** De gauche à droite sur une période, la charge nucléaire effective augmente : l'**électronégativité et l'affinité électronique augmentent**, tandis que le **rayon atomique diminue** (ils varient en sens opposé !).
> 9. **FAUX.** L'hybridation $sp^3$ du diamant forme un **tétraèdre régulier tridimensionnel** ($109.5^\circ$), et non une géométrie plane ($sp^2$ dans le graphite).
> 10. **FAUX.** Céder des électrons définit la liaison **ionique** ; la liaison **covalente** repose sur la **mise en commun (partage)** de paires d'électrons entre les deux atomes.

> [!abstract]- Théorie brute (Rappel de cours) — Grandes Familles de Matériaux & Tendances Périodiques
> - **Les 3 grandes classes chimiques de matériaux (+ composites)** :
>   - *Métaux & alliages* (inorganiques, liaison métallique : $\text{Fe-C}$, $\text{Al}$, $\text{Cu}$, $\text{Ti}$) ;
>   - *Céramiques & verres* (inorganiques, liaisons iono-covalentes : oxydes $\text{SiO}_2, \text{Al}_2\text{O}_3$, carbures $\text{SiC}$, nitrures) ;
>   - *Polymères* (organiques à squelette carboné $\text{C}-\text{H}$ avec $\text{O, N, Cl, F}\dots$, ex. PE, PET, PA/Nylon, époxy).
> - **Tendances dans le Tableau Périodique** :
>   - *De gauche à droite sur une période* : $Z_{\text{eff}} \nearrow \implies$ **Rayon atomique $\searrow$**, **Énergie de 1ʳᵉ ionisation $\nearrow$**, **Affinité électronique $\nearrow$**, **Électronégativité $\nearrow$**.
>   - *De haut en bas dans un groupe (colonne)* : $n \nearrow \implies$ **Rayon atomique $\nearrow$**, **Énergie d'ionisation $\searrow$**, **Électronégativité $\searrow$**.
