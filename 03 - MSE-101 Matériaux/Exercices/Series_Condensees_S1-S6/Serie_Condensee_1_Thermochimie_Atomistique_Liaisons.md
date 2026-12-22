---
title: "Série Condensée 1 — Thermochimie, Atomistique & Liaisons Interatomiques"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-2"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
  - theme/thermodynamique
  - theme/liaisons-atomiques
  - theme/lennard-jones
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Condensee_2_Cristallographie_Defauts_Miller_Diffraction|Série Condensée 2 →]]

# Série Condensée 1 — Thermochimie, Atomistique & Liaisons Interatomiques

> [!info] Couverture & Sélection (Séries 1, 2 et 3)
> - **Inclus (7 exercices complets)** : `Série 1` Ex 1, 2, 3 · `Série 2` Ex 1, 2+4 (fusionnés), 3 · `Série 3` Ex 1, 2, 3 (associé à `S1 Ex 3`), 4.
> - **Skippés (redondants ou culture ouverte)** :
>   - `Série 1` Ex 4 (chauffage d'un bloc d'Al par combustion de $\text{CH}_4$ : simple règle de trois calorimétrique $Q = m c_p \Delta T$ déjà intégralement couverte et approfondie avec changement de phase dans l'Exercice 1).
>   - `Série 2` Ex 5 (question ouverte de culture générale sur les métaux d'un smartphone).

---

### Exercice 1 — Réaction aluminothermique (« Thermite ») & Soudure des rails `[Série 1 Ex 2]`
- [ ] Pour souder des rails de chemin de fer sur le terrain, on utilise la réaction aluminothermique entre l'oxyde de fer(III) et l'aluminium en poudre :
  $$\text{Fe}_2\text{O}_3(s) + 2\,\text{Al}(s) \longrightarrow \text{Al}_2\text{O}_3(s) + 2\,\text{Fe}(s)$$
  *Données à $25^\circ\text{C}$ ($298\text{ K}$) et $1\text{ atm}$ :*
  - Enthalpies standard de formation : $\Delta_f H^\circ(\text{Al}_2\text{O}_3) = -1675.7\text{ kJ/mol}$, $\Delta_f H^\circ(\text{Fe}_2\text{O}_3) = -824.2\text{ kJ/mol}$.
  - Masses molaires : $M(\text{Al}) = 27.0\text{ g/mol}$, $M(\text{Fe}) = 55.8\text{ g/mol}$, $M(\text{O}) = 16.0\text{ g/mol}$.
  - Capacités calorifiques molaires moyennes : $C_p(\text{Fe}) = 46\text{ J/(K}\cdot\text{mol)}$, $C_p(\text{Al}_2\text{O}_3) = 217\text{ J/(K}\cdot\text{mol)}$.
  - Fusion du fer : $T_{\text{fus}}(\text{Fe}) = 1535^\circ\text{C}$, $\Delta H_{\text{fus}}(\text{Fe}) = 14\text{ kJ/mol}$ *(et $T_{\text{fus}}(\text{Al}_2\text{O}_3) = 2054^\circ\text{C}$)*.
  a) Calculer l'enthalpie standard $\Delta_r H^\circ$ de cette réaction. Est-elle endothermique ou exothermique ?
  b) Quelle masse minimale d'aluminium faut-il faire réagir pour produire $15\text{ g}$ de fer ?
  c) En supposant la réaction **adiabatique** (toute la chaleur dégagée sert uniquement à chauffer les produits) et en prenant en compte la chaleur latente de fusion du fer, calculer la température finale $T_f$ atteinte par les produits. Le fer obtenu est-il bien liquide pour couler dans le joint de soudure ?

> [!tip]- Indice
> Les corps purs simples dans leur état standard de référence ($\text{Al}(s)$ et $\text{Fe}(s)$ à $25^\circ\text{C}$) ont une enthalpie standard de formation **nulle** ($\Delta_f H^\circ = 0$). Pour la question c), raisonne sur $1\text{ mol}$ d'avancement ($1\text{ mol}$ de $\text{Al}_2\text{O}_3$ et $2\text{ mol}$ de $\text{Fe}$ formées) et n'oublie pas de convertir $\Delta_r H^\circ$ et $\Delta H_{\text{fus}}$ en **Joules** !

> [!success]- Correction détaillée — Exercice 1
> a) **Enthalpie standard de réaction** :
>    Avec $\Delta_f H^\circ(\text{Al}(s)) = \Delta_f H^\circ(\text{Fe}(s)) = 0$ :
>    $$\Delta_r H^\circ = \sum \nu_i\Delta_f H^\circ(\text{produits}) - \sum \nu_j\Delta_f H^\circ(\text{réactifs}) = (-1675.7 + 0) - (-824.2 + 0) = \mathbf{-851.5\text{ kJ/mol}}$$
>    Comme $\Delta_r H^\circ < 0$, la réaction cède de la chaleur à l'extérieur : elle est fortement **exothermique**.
>
> b) **Masse d'aluminium nécessaire pour $15\text{ g}$ de fer** :
>    $n_{\text{Fe}} = \dfrac{m_{\text{Fe}}}{M(\text{Fe})} = \dfrac{15}{55.8} \approx 0.2688\text{ mol}$. D'après les coefficients stœchiométriques ($2\,\text{Al}$ pour $2\,\text{Fe}$), il faut $n_{\text{Al}} = n_{\text{Fe}}$ :
>    $$m_{\text{Al}} = n_{\text{Al}}\cdot M(\text{Al}) = \frac{15}{55.8} \times 27.0 \approx \mathbf{7.26\text{ g}} \quad (\approx 7.3\text{ g})$$
>
> c) **Température finale adiabatique $T_f$** :
>    Pour $1\text{ mol}$ de réaction en système adiabatique à pression constante ($\Delta H_{\text{global}} = 0$), la chaleur libérée $|\Delta_r H^\circ| = 851.5\text{ kJ}$ chauffe $1\text{ mol}$ de $\text{Al}_2\text{O}_3$ et $2\text{ mol}$ de $\text{Fe}$ depuis $T_i = 298\text{ K}$ jusqu'à $T_f$ et fait fondre les $2\text{ mol}$ de $\text{Fe}$ :
>    $$|\Delta_r H^\circ| = \big(2\,C_p(\text{Fe}) + C_p(\text{Al}_2\text{O}_3)\big)(T_f - T_i) + 2\,\Delta H_{\text{fus}}(\text{Fe})$$
>    Avec $2(46) + 217 = 309\text{ J/(K}\cdot\text{mol)}$ et $2\,\Delta H_{\text{fus}}(\text{Fe}) = 28\,000\text{ J}$ :
>    $$T_f = 298 + \frac{851\,500 - 28\,000}{309} = 298 + 2665 \approx \mathbf{2963\text{ K} \approx 2690^\circ\text{C}}$$
>    Comme $T_f \approx 2690^\circ\text{C} \gg T_{\text{fus}}(\text{Fe}) = 1535^\circ\text{C}$, **le fer est entièrement liquide** (en pratique l'alumine fond également au-delà de $2054^\circ\text{C}$ et surnage en laitier au-dessus du fer liquide qui soude les rails).

> [!abstract]- Théorie brute (Rappel de cours) — Premier Principe, Enthalpie, Capacités Thermiques & Transformations Adiabatiques
> - **Premier principe & Enthalpie $H = U + PV$** :
>   À pression constante $P = \text{cste}$ (sans travail autre que celui des forces de pression), la chaleur échangée avec l'extérieur est égale à la variation d'enthalpie : **$Q_P = \Delta H$**.
>   - **Convention du signe égoïste** : $\Delta H < 0 \iff$ réaction **exothermique** (libère de l'énergie) ; $\Delta H > 0 \iff$ réaction **endothermique** (absorbe de l'énergie).
> - **Enthalpie standard de formation $\Delta_f H^\circ$ & Loi de Hess** :
>   $\Delta_f H^\circ$ d'un composé est l'enthalpie de la réaction formant $1\text{ mol}$ de ce composé à partir de ses éléments simples pris dans leur **état standard de référence** le plus stable à $P^\circ = 1\text{ bar}$ (ou $1\text{ atm}$) et $T$ donnée (ex. $\text{O}_2(g), \text{Al}(s), \text{Fe}(s), \text{C}_{\text{graphite}}(s)$ ont par définition **$\Delta_f H^\circ = 0$** !).
>   $$\Delta_r H^\circ = \sum_{\text{produits}} \nu_i\,\Delta_f H^\circ(i) - \sum_{\text{réactifs}} \nu_j\,\Delta_f H^\circ(j)$$
> - **Échauffement isobare & Changement d'état** :
>   Pour échauffer $n$ moles (ou une masse $m$) de $T_i$ à $T_f$ en franchissant une transition de phase (fusion, vaporisation) de chaleur latente molaire $\Delta H_{\text{trans}} > 0$ :
>   $$\Delta H = \int_{T_i}^{T_f} n C_p(T)\,dT + n\,\Delta H_{\text{trans}} \approx n C_p(T_f - T_i) + n\,\Delta H_{\text{trans}}$$
>   Dans une **enceinte adiabatique** ($Q_{\text{ext}} = 0 \implies \Delta H_{\text{total}} = 0$), toute la chaleur cédée par la réaction exothermique est absorbée par les produits présents en fin de réaction : $-\xi\,\Delta_r H^\circ = \sum n_{\text{prod}}\,C_{p,\text{prod}}(T_f - T_i) + \sum n_k\Delta H_{\text{fus},k}$.

---

### Exercice 2 — Loi de Hess vs Énergies de liaison (les deux méthodes thermochimiques) `[Série 1 Ex 3 & Série 3 Ex 3]`
- [ ] **Partie A — Par la Loi de Hess** `[Série 1 Ex 3]` :
  Calculer l'enthalpie standard de formation $\Delta_f H^\circ(\text{C}_6\text{H}_6(l))$ d'une mole de benzène liquide à $25^\circ\text{C}$ à partir du carbone graphite $\text{C}(s)$ et du dihydrogène $\text{H}_2(g)$, sachant que :
  - l'enthalpie standard de combustion complète d'une mole de $\text{C}_6\text{H}_6(l)$ en $\text{CO}_2(g)$ et $\text{H}_2\text{O}(l)$ vaut $\Delta_c H^\circ = -3268\text{ kJ/mol}$ ;
  - $\Delta_f H^\circ(\text{CO}_2(g)) = -393.5\text{ kJ/mol}$ et $\Delta_f H^\circ(\text{H}_2\text{O}(l)) = -285.8\text{ kJ/mol}$.
- [ ] **Partie B — Par les énergies de liaison** `[Série 3 Ex 3]` :
  L'oxydation du monoxyde de carbone dans l'atmosphère s'écrit :
  $$2\,\text{CO}(g) + \text{O}_2(g) \longrightarrow 2\,\text{CO}_2(g), \qquad \Delta_r H^\circ = -566\text{ kJ/mol}$$
  Sachant que l'énergie de liaison (énergie positive à fournir pour rompre $1\text{ mol}$ de liaisons à l'état gazeux) vaut $E(\text{O}=\text{O}) = 498\text{ kJ/mol}$ dans $\text{O}_2$ et $E(\text{C}\equiv\text{O}) = 1079\text{ kJ/mol}$ dans $\text{CO}$, déterminer l'énergie d'une double liaison $E(\text{C}=\text{O})$ dans la molécule $\text{O}=\text{C}=\text{O}$.

> [!tip]- Indice
> **Attention au sens de soustraction opposé !** Avec les $\Delta_f H^\circ$, on fait $\textbf{Produits} - \textbf{Réactifs}$. Avec les énergies de dissociation de liaison $E_L > 0$, briser coûte de l'énergie ($+$) et former libère de l'énergie ($-$), donc $\Delta_r H^\circ \approx \sum E_L(\textbf{rompues, réactifs}) - \sum E_L(\textbf{formées, produits})$ ! Et n'oublie pas qu'une molécule de $\text{CO}_2$ contient **2** doubles liaisons $\text{C}=\text{O}$ !

> [!success]- Correction détaillée — Exercice 2
> **Partie A (Cycle de Hess pour le benzène) :**
> On cherche $\Delta_f H^\circ$ de la réaction cible : $6\,\text{C}(s) + 3\,\text{H}_2(g) \longrightarrow \text{C}_6\text{H}_6(l)$.
> Écrivons l'équation équilibrée de combustion d'une mole de benzène :
> $$\text{C}_6\text{H}_6(l) + \frac{15}{2}\,\text{O}_2(g) \longrightarrow 6\,\text{CO}_2(g) + 3\,\text{H}_2\text{O}(l), \qquad \Delta_c H^\circ = -3268\text{ kJ/mol}$$
> Par la loi de Hess (avec $\Delta_f H^\circ(\text{O}_2(g)) = 0$) :
> $$\Delta_c H^\circ = \Big[6\,\Delta_f H^\circ(\text{CO}_2(g)) + 3\,\Delta_f H^\circ(\text{H}_2\text{O}(l))\Big] - \Delta_f H^\circ(\text{C}_6\text{H}_6(l))$$
> D'où :
> $$\Delta_f H^\circ(\text{C}_6\text{H}_6(l)) = 6(-393.5) + 3(-285.8) - (-3268) = -2361.0 - 857.4 + 3268 = \mathbf{+49.6\text{ kJ/mol}} \quad (\approx +49\text{ kJ/mol})$$
> *(La formation du benzène à partir de ses éléments est endothermique.)*
>
> **Partie B (Énergie de la liaison $\text{C}=\text{O}$ dans $\text{CO}_2$) :**
> Dans $2\,\text{CO}(g) + \text{O}_2(g) \longrightarrow 2\,\text{O}=\text{C}=\text{O}(g)$ :
> - *Liaisons rompues (coût $> 0$)* : $2$ liaisons $\text{C}\equiv\text{O}$ et $1$ liaison $\text{O}=\text{O}$.
> - *Liaisons formées (gain $< 0$)* : $2 \times 2 = \mathbf{4}$ doubles liaisons $\text{C}=\text{O}$ (car chaque molécule $\text{CO}_2$ est $\text{O}=\text{C}=\text{O}$ !).
>
> Le bilan enthalpique s'écrit donc :
> $$\Delta_r H^\circ = \Big[2\,E(\text{C}\equiv\text{O}) + E(\text{O}=\text{O})\Big] - 4\,E(\text{C}=\text{O})$$
> $$-566 = \big[2(1079) + 498\big] - 4\,E(\text{C}=\text{O}) = 2656 - 4\,E(\text{C}=\text{O}) \implies E(\text{C}=\text{O}) = \frac{2656 + 566}{4} = \frac{3222}{4} = \mathbf{805.5\text{ kJ/mol}}$$

> [!abstract]- Théorie brute (Rappel de cours) — Loi de Hess & Estimation de $\Delta_r H^\circ$ par Énergies de Liaison
> - **Loi de Hess (fonction d'état)** : l'enthalpie $H$ étant une **fonction d'état**, $\Delta_r H^\circ$ ne dépend que de l'état initial et de l'état final, jamais du chemin réactionnel intermédiaire. Si une réaction globale est combinaison linéaire de réactions élémentaires $\mathcal{R} = \sum \alpha_k \mathcal{R}_k$ (inverser une réaction change le signe de $\Delta H$), alors $\Delta H = \sum \alpha_k \Delta H_k$.
> - **Comparaison des DEUX formules fondamentales (piège de signe n°1 aux examens !)** :
>   1. **Avec les enthalpies standard de formation $\Delta_f H^\circ$** (valable en toute phase $s, l, g$, exact) :
>      $$\Delta_r H^\circ = \sum \nu_{\text{prod}}\,\Delta_f H^\circ(\textbf{Produits}) - \sum \nu_{\text{réact}}\,\Delta_f H^\circ(\textbf{Réactifs})$$
>   2. **Avec les énergies de dissociation de liaison $E_L > 0$** (espèces à l'état **gazeux**) :
>      Par convention, l'énergie de liaison $E_L(A-B) > 0$ est l'énergie à **fournir** pour casser la liaison $A-B(g) \to A(g) + B(g)$ (donc former la liaison $A + B \to A-B$ a une enthalpie $-E_L < 0$). En passant par l'état atomisé gazeux :
>      $$\Delta_r H^\circ \approx \sum E_L(\textbf{Liaisons rompues — Réactifs}) - \sum E_L(\textbf{Liaisons formées — Produits})$$

---

### Exercice 3 — Abondance isotopique & Structure électronique des atomes `[Série 2 Ex 2 & Ex 4]`
- [ ] **Partie A — Isotopes du Bore** `[Série 2 Ex 2]` :
  Le bore naturel ($Z = 5$, masse molaire moyenne tabulée $M(\text{B}) = 10.811\text{ g/mol}$) possède deux isotopes stables : $^{10}\text{B}$ ($M_{10} = 10.0129\text{ g/mol}$) et $^{11}\text{B}$ ($M_{11} = 11.0093\text{ g/mol}$). Calculer l'abondance naturelle (en $\%$) de chacun des deux isotopes.
- [ ] **Partie B — Configurations électroniques, valence & cases quantiques** `[Série 2 Ex 4]` :
  1. Donner la configuration électronique complète (puis abrégée avec le gaz noble précédent) et le nombre d'électrons de valence des éléments suivants : **Calcium** ($\text{Ca}, Z = 20$), **Fer** ($\text{Fe}, Z = 26$), **Brome** ($\text{Br}, Z = 35$) et **Uranium** ($\text{U}, Z = 92$).
  2. Représenter le remplissage des cases quantiques des sous-couches externes du **Fer** ($Z = 26$) en justifiant par le principe de Pauli et la règle de Hund. Combien d'électrons célibataires possède l'atome $\text{Fe}$ (origine de son magnétisme) ?

> [!tip]- Indice
> Pour le Bore, pose $x$ la fraction molaire de $^{10}\text{B}$ et $(1 - x)$ celle de $^{11}\text{B}$. Pour les configurations électroniques, suis la règle de Klechkowski ($1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, \dots$) et souviens-toi que pour le cours MSE-101, les électrons de valence au repos sont définis comme ceux de la couche de **nombre quantique principal $n$ le plus élevé** (sauf mention des états d'oxydation $d/f$).

> [!success]- Correction détaillée — Exercice 3
> **Partie A (Abondances isotopiques du Bore) :**
> Soit $x \in [0,1]$ la fraction de $^{10}\text{B}$ et $1 - x$ celle de $^{11}\text{B}$ :
> $$x\,M_{10} + (1 - x)M_{11} = M(\text{B}) \iff 10.0129\,x + 11.0093(1 - x) = 10.811$$
> $$x = \frac{11.0093 - 10.811}{11.0093 - 10.0129} = \frac{0.1983}{0.9964} \approx 0.1990 \quad (\approx \mathbf{19.9\%\text{ de }{}^{10}\text{B}} \text{ et } \mathbf{80.1\%\text{ de }{}^{11}\text{B}})$$
> *(Remarque : en utilisant les nombres de masse arrondis $10$ et $11$ pour une estimation rapide, $10x + 11(1-x) = 10.811$ donne $19\%$ et $81\%$ ; la valeur exacte avec masses isotopiques tabulées est $19.9\%$ et $80.1\%$.)*
>
> **Partie B (Configurations électroniques & cases quantiques) :**
> 1. Suivant l'ordre de remplissage de Klechkowski :
>    - **$\text{Ca}$ ($Z = 20$)** : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2 = \mathbf{[\text{Ar}]\,4s^2}$ $\longrightarrow$ **$2$ électrons de valence** ($n = 4$, alcalino-terreux $\to \text{Ca}^{2+}$).
>    - **$\text{Fe}$ ($Z = 26$)** : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^6\,4s^2 = \mathbf{[\text{Ar}]\,3d^6\,4s^2}$ $\longrightarrow$ **$2$ électrons sur la couche externe $n = 4$** *(mais la sous-couche $3d^6$ incomplète participe à la chimie, d'où les ions $\text{Fe}^{2+}$ et $\text{Fe}^{3+}$)*.
>    - **$\text{Br}$ ($Z = 35$)** : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^5 = \mathbf{[\text{Ar}]\,3d^{10}\,4s^2\,4p^5}$ $\longrightarrow$ **$7$ électrons de valence** ($4s^2\,4p^5$, halogène $\to \text{Br}^-$).
>    - **$\text{U}$ ($Z = 92$)** : $\mathbf{[\text{Rn}]\,5f^3\,6d^1\,7s^2}$ *(règle de Klechkowski théorique : $[\text{Rn}]\,5f^4\,7s^2$ ; exception expérimentale $5f^3\,6d^1\,7s^2$)*.
>
> 2. **Cases quantiques de $\text{Fe}$ ($[\text{Ar}]\,4s^2\,3d^6$)** :
>    - La sous-couche $4s$ ($1$ case) est saturée par $2$ électrons de spins opposés $\uparrow\downarrow$ (**principe d'exclusion de Pauli**).
>    - La sous-couche $3d$ possède $2\ell + 1 = 5$ orbitales dégénérées : d'après la **règle de Hund**, on place d'abord $5$ électrons de **spins parallèles** ($\uparrow$) dans chacune des $5$ cases, puis le $6^{\text{e}}$ électron s'apparie ($\downarrow$) dans la première case. Il reste donc **$4$ électrons célibataires** (moment magnétique permanent du fer !).
>
> ![[mse101_sc1_cases_quantiques_fe.png|500]]

> [!abstract]- Théorie brute (Rappel de cours) — Nombres Quantiques, Règles de Remplissage & Isotopes
> - **Masse atomique moyenne d'un élément** : moyenne pondérée par les fractions molaires naturelles $x_i$ ($\sum x_i = 1$) de ses isotopes (même nombre de protons $Z$, nombres de neutrons $N$ différents) : $M = \sum_i x_i M_i$, avec $1\text{ u (uma)} = \frac{1}{12}m({}^{12}\text{C}) \implies 1\text{ u} \leftrightarrow 1\text{ g/mol}$ via $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$.
> - **Les 4 nombres quantiques d'un électron** :
>   1. **Principal $n \in \{1, 2, 3, \dots\}$** : couche électronique ($K, L, M, N$), fixe l'essentiel de l'énergie et la taille de l'orbitale.
>   2. **Azimutal (secondaire) $\ell \in \{0, 1, \dots, n-1\}$** : forme de la sous-couche ($\ell = 0 \leftrightarrow s$, $\ell = 1 \leftrightarrow p$, $\ell = 2 \leftrightarrow d$, $\ell = 3 \leftrightarrow f$).
>   3. **Magnétique $m_\ell \in \{-\ell, \dots, +\ell\}$** : orientation spatiale $\implies 2\ell + 1$ cases quantiques par sous-couche ($s:1$, $p:3$, $d:5$, $f:7$, soit capacité maximale $2(2\ell+1) = 2, 6, 10, 14$ électrons).
>   4. **Spin $m_s \in \{-\frac{1}{2}, +\frac{1}{2}\}$** ($\uparrow$ ou $\downarrow$).
> - **Les 3 lois de remplissage à l'état fondamental** :
>   1. **Klechkowski (Aufbau)** : remplissage par valeurs croissantes de $(n + \ell)$, et à $(n + \ell)$ égal par $n$ croissant :
>      $$1s \to 2s \to 2p \to 3s \to 3p \to 4s \to 3d \to 4p \to 5s \to 4d \to 5p \to 6s \to 4f \to 5d \to 6p \to 7s \to 5f \to 6d$$
>      *(Exceptions classiques de demi-remplissage / remplissage complet $d$ : $\text{Cr } [\text{Ar}]\,3d^5\,4s^1$ et $\text{Cu } [\text{Ar}]\,3d^{10}\,4s^1$.)*
>   2. **Principe d'exclusion de Pauli** : deux électrons d'un même atome ne peuvent jamais avoir leurs 4 nombres quantiques identiques ($\le 2$ électrons par case, obligatoirement de spins opposés $\uparrow\downarrow$).
>   3. **Règle de Hund** : dans une sous-couche dégénérée ($p, d, f$), les électrons occupent le **maximum de cases différentes avec des spins parallèles** avant de s'apparier.

---

### Exercice 4 — Électronégativité de Pauling & Triangle des liaisons fortes `[Série 2 Ex 3]`
- [ ] *Électronégativités de Pauling données : $X_{\text{Cs}} = 0.79$, $X_{\text{Ca}} = 1.00$, $X_{\text{Zn}} = 1.65$, $X_{\text{Cd}} = 1.69$, $X_{\text{Ga}} = 1.81$, $X_{\text{Cu}} = 1.90$, $X_{\text{Si}} = 1.90$, $X_{\text{Te}} = 2.10$, $X_{\text{As}} = 2.18$, $X_{\text{C}} = 2.55$, $X_{\text{Cl}} = 3.16$, $X_{\text{F}} = 3.98$.*
  a) À l'aide de la formule empirique de Pauling donnant la fraction de caractère ionique d'une liaison $A-B$ :
     $$\%_{\text{ionique}} = \left[1 - \exp\!\left(-\frac{1}{4}(X_A - X_B)^2\right)\right] \times 100$$
     calculer le pourcentage d'ionicité et de covalence de **$\text{CsCl}$**, **$\text{SiC}$** et **$\text{CdTe}$**.
  b) En analysant à la fois la **différence d'électronégativité** $\Delta X = |X_A - X_B|$ et l'**électronégativité moyenne** $\bar{X} = \frac{1}{2}(X_A + X_B)$, prédire le type de liaison prédominant et la classe de matériau pour :
     1. l'alliage cuivre-zinc **$\text{CuZn}$** (laiton) ;
     2. l'arséniure de gallium **$\text{GaAs}$** ;
     3. la fluorine **$\text{CaF}_2$**.

> [!tip]- Indice
> Un faible $\Delta X$ ne signifie **pas toujours** covalent ! Il faut regarder $\bar{X}$ : si $\Delta X$ est faible avec $\bar{X}$ **élevée** (éléments à droite du tableau périodique) $\implies$ liaison **covalente** ; si $\Delta X$ est faible avec $\bar{X}$ **basse/moyenne** (éléments électropositifs) $\implies$ liaison **métallique** !

> [!success]- Correction détaillée — Exercice 4
> a) **Pourcentages d'ionicité et de covalence ($\%_{\text{covalent}} = 100 - \%_{\text{ionique}}$)** :
>    - **$\text{CsCl}$** ($\Delta X = |0.79 - 3.16| = 2.37$) :
>      $$\%_{\text{ionique}} = \left(1 - e^{-\frac{1}{4}(2.37)^2}\right)\times 100 = \left(1 - e^{-1.404}\right)\times 100 \approx \mathbf{75.4\%\text{ ionique}} \text{ et } \mathbf{24.6\%\text{ covalent}}$$
>      *(Note : avec les valeurs arrondies $X_{\text{Cs}} = 0.7$ et $X_{\text{Cl}} = 3.2$, $\Delta X = 2.5$ donne $79.0\%$ à $80.2\%$ ionique — liaison majoritairement **ionique**.)*
>    - **$\text{SiC}$** ($\Delta X = |1.90 - 2.55| = 0.65$) :
>      $$\%_{\text{ionique}} = \left(1 - e^{-\frac{1}{4}(0.65)^2}\right)\times 100 \approx \mathbf{10.0\%\text{ ionique}} \text{ et } \mathbf{90.0\%\text{ covalent}}$$
>      *(Avec valeurs tabulées arrondies $1.8$ et $2.5$, $\Delta X = 0.7 \implies 11.5\%$ ionique — céramique technique très fortement **covalente**.)*
>    - **$\text{CdTe}$** ($\Delta X = |1.69 - 2.10| = 0.41$) :
>      $$\%_{\text{ionique}} = \left(1 - e^{-\frac{1}{4}(0.41)^2}\right)\times 100 \approx \mathbf{4.1\%\text{ ionique}} \text{ et } \mathbf{95.9\%\text{ covalent}}$$
>      *(Semi-conducteur II–VI essentiellement **covalent**.)*
>
> b) **Identification du type de liaison via $(\Delta X,\; \bar{X})$** :
>    1. **$\text{CuZn}$ (laiton)** : $\Delta X = |1.90 - 1.65| = 0.25$ (très faible) **et** les deux éléments sont des métaux de transition d'électronégativité modérée ($\bar{X} \approx 1.78$, peu d'électrons de valence délocalisables) $\implies$ **liaison métallique** (alliage métallique conducteur et ductile).
>    2. **$\text{GaAs}$** : $\Delta X = |2.18 - 1.81| = 0.37$ (faible, $\approx 3.4\%$ ionique) avec des éléments des colonnes III et V mettant en commun $3 + 5 = 8$ électrons de valence ($sp^3$, $\bar{X} \approx 2.0$) $\implies$ **liaison covalente** légèrement polarisée (semi-conducteur III–V).
>    3. **$\text{CaF}_2$** : $\Delta X = |3.98 - 1.00| = 2.98$ (très élevé, $\%_{\text{ionique}} \approx 89\%$) $\implies$ **liaison ionique** entre $\text{Ca}^{2+}$ et $2\,\text{F}^-$ (céramique ionique isolante).

> [!abstract]- Théorie brute (Rappel de cours) — Électronégativité, Triangle de Ketelaar & Les Liaisons Chimiques
> - **Électronégativité $X$ (échelle de Pauling, de $0.7$ pour $\text{Fr/Cs}$ à $4.0$ pour $\text{F}$)** : capacité d'un atome engagé dans une liaison à attirer vers lui les électrons partagés. Elle **augmente de gauche à droite** sur une période et **diminue de haut en bas** dans une colonne.
> - **Critère complet du Triangle des Liaisons Fortes (Van Arkel – Ketelaar)** :
>   La seule différence $\Delta X = |X_A - X_B|$ ne distingue qu'entre liaison localisée symétrique et transfert ionique ; il faut la croiser avec l'électronégativité moyenne $\bar{X} = \frac{X_A + X_B}{2}$ :
>   - **Grand $\Delta X$ ($\gtrsim 1.7$)** : transfert d'électrons cation/anion $\implies$ **Liaison Ionique** (non directionnelle, ex. $\text{NaCl}, \text{CaF}_2, \text{MgO}$).
>   - **Faible $\Delta X$ ET grand $\bar{X}$ ($\gtrsim 2.0$, non-métaux)** : mise en commun localisée de paires d'électrons $\implies$ **Liaison Covalente** (très **directionnelle**, ex. Diamant, $\text{Si}$, $\text{SiC}$, $\text{GaAs}$).
>   - **Faible $\Delta X$ ET faible $\bar{X}$ ($\lesssim 1.8$, métaux électropositifs)** : électrons de valence délocalisés en « mer d'électrons » autour des cœurs ioniques $\implies$ **Liaison Métallique** (**non directionnelle**, conductrice, ductile).
> - **Formule de Pauling (transition continue covalent $\leftrightarrow$ ionique)** :
>   $$f_{\text{ionique}} = 1 - \exp\!\left[-\frac{1}{4}(X_A - X_B)^2\right] \quad (\Delta X \approx 1.7 \iff f_{\text{ionique}} \approx 50\%)$$

---

### Exercice 5 — Allotropes du Carbone (Diamant vs Graphite) & Hiérarchie des points de fusion `[Série 3 Ex 2]`
- [ ] a) Le **diamant** et le **graphite** sont tous deux constitués exclusivement de carbone pur ($\text{C}$, $Z = 6$, $1s^2\,2s^2\,2p^2$), mais leurs propriétés sont radicalement opposées : le diamant est le matériau naturel le plus dur et un isolant électrique, tandis que le graphite est mou (lubrifiant solide / mine de crayon) et bon conducteur électrique dans le plan de ses feuillets. Expliquer ces différences à partir de la nature et de la géométrie de leurs liaisons atomiques.
- [ ] b) Associer et classer par ordre croissant les températures de fusion $T_{\text{fus}}$ des 5 substances suivantes en justifiant par le type et l'énergie de leurs liaisons : **Eau ($\text{H}_2\text{O}$)**, **Aluminium ($\text{Al}$)**, **Diamant ($\text{C}$)**, **Sel ($\text{NaCl}$)** et **Hélium ($\text{He}$)**.

> [!tip]- Indice
> Compare les 4 électrons de valence du carbone dans l'hybridation tétraédrique 3D ($sp^3$, 4 liaisons $\sigma$) du diamant avec l'hybridation trigonale plane ($sp^2$, 3 liaisons $\sigma$ + 1 électron délocalisé + forces de Van der Waals entre feuillets) du graphite !

> [!success]- Correction détaillée — Exercice 5
> ![[mse101_sc1_diamant_graphite.png|520]]
>
> a) **Relation Liaisons $\longrightarrow$ Structure $\longrightarrow$ Propriétés (Diamant vs Graphite)** :
>    - **Diamant (réseau covalent 3D, hybridation $sp^3$)** : chaque atome de carbone engage ses **4 électrons de valence** dans 4 liaisons covalentes simples très fortes ($\sim 350\text{–}700\text{ kJ/mol}$) et directionnelles à $109.5^\circ$ (tétraèdre régulier) dans les 3 dimensions de l'espace :
>      - *Mécanique* : tout cisaillement exige de briser des liaisons covalentes fortes $\implies$ **dureté et module $E$ exceptionnels** ($\sim 1000\text{ GPa}$).
>      - *Électrique* : tous les électrons de valence sont localisés dans les liaisons $\sigma$ (large bande interdite $\sim 5.5\text{ eV}$) $\implies$ **isolant électrique**.
>    - **Graphite (structure lamellaire 2D + Van der Waals, hybridation $sp^2$)** : chaque atome engage **3 électrons** dans des liaisons covalentes planes très fortes à $120^\circ$ (feuillets hexagonaux de graphène). Le **$4^{\text{e}}$ électron** ($p_z / \pi$) est délocalisé le long du feuillet, tandis que les feuillets parallèles ne sont liés entre eux que par des **liaisons secondaires de Van der Waals très faibles** ($\sim 5\text{–}10\text{ kJ/mol}$) :
>      - *Mécanique* : les feuillets glissent et se clivent très facilement les uns sur les autres $\implies$ **matériau mou et excellent lubrifiant solide**.
>      - *Électrique* : le $4^{\text{e}}$ électron délocalisé circule librement dans le plan des feuillets $\implies$ **bon conducteur électrique** (fortement anisotrope : conducteur parallèlement aux feuillets, mauvais conducteur perpendiculairement).
>
> b) **Classement croissant des températures de fusion $T_{\text{fus}}$** (plus le puits de potentiel $E_L$ des liaisons à rompre pour liquéfier le solide est profond, plus $T_{\text{fus}}$ est élevée) :
>    1. **$\text{He}$** ($T_{\text{fus}} \approx -272^\circ\text{C} \approx 1\text{ K}$ sous pression) : gaz rare monoatomique à couche saturée $1s^2$, uniquement lié par **dipôles induits fluctuants (forces de London)** ultra-faibles ($\sim 0.1\text{–}1\text{ kJ/mol}$).
>    2. **$\text{H}_2\text{O}$** ($T_{\text{fus}} = 0^\circ\text{C} = 273\text{ K}$) : cristal moléculaire maintenu par **liaisons hydrogène (ponts H)** entre molécules polaires ($\sim 20\text{–}40\text{ kJ/mol}$ ; on ne casse pas les liaisons covalentes $\text{O}-\text{H}$ lors de la fusion !).
>    3. **$\text{Al}$** ($T_{\text{fus}} = 660^\circ\text{C} = 933\text{ K}$) : **liaison métallique** primaire d'énergie intermédiaire ($\sim 300\text{ kJ/mol}$).
>    4. **$\text{NaCl}$** ($T_{\text{fus}} = 801^\circ\text{C} = 1074\text{ K}$) : **liaison ionique** coulombienne forte ($\sim 600\text{–}800\text{ kJ/mol}$).
>    5. **Diamant ($\text{C}$)** ($T_{\text{fus/subl}} > 3550^\circ\text{C} \approx 3800\text{ K}$) : réseau **covalent 3D** intégral à très haute énergie de cohésion ($\sim 715\text{ kJ/mol}$).
>    $$\mathbf{T_{\text{fus}}(\text{He}) \ll T_{\text{fus}}(\text{H}_2\text{O}) \ll T_{\text{fus}}(\text{Al}) < T_{\text{fus}}(\text{NaCl}) \ll T_{\text{fus}}(\text{Diamant})}$$

> [!abstract]- Théorie brute (Rappel de cours) — Hiérarchie Énergétique des Liaisons Primaires & Secondaires
> | Type de liaison | Mécanisme physique | Directionnelle ? | Énergie typique | Exemples & $T_{\text{fus}}$ associée |
> | :--- | :--- | :---: | :---: | :--- |
> | **Covalente** *(primaire)* | Partage localisé de paires d'$e^-$ (recouvrement d'orbitales $sp^3, sp^2$) | **OUI** (angles fixes) | $200\text{–}800\text{ kJ/mol}$ ($2\text{–}8\text{ eV}$) | Diamant, $\text{Si}, \text{SiC}$ ($T_{\text{fus}}$ très haute, dur, fragile) |
> | **Ionique** *(primaire)* | Attraction électrostatique $\propto \frac{q_1 q_2}{4\pi\varepsilon_0 r}$ cations/anions | **NON** (isotrope) | $600\text{–}1500\text{ kJ/mol}$ | $\text{NaCl}, \text{MgO}, \text{Al}_2\text{O}_3$ ($T_{\text{fus}}$ haute, isolant solide) |
> | **Métallique** *(primaire)* | Cations baignant dans un gaz d'$e^-$ délocalisés | **NON** (empilement dense) | $70\text{–}850\text{ kJ/mol}$ | $\text{Hg}$ ($-39^\circ\text{C}$), $\text{Al}$ ($660^\circ\text{C}$), $\text{W}$ ($3422^\circ\text{C}$), ductile |
> | **Pont Hydrogène** *(secondaire)* | Dipôle permanent fort $\text{X}^{\delta-}\!\!-\!\text{H}^{\delta+} \cdots \text{Y}^{\delta-}$ ($\text{X,Y} \in \{\text{F, O, N}\}$) | **OUI** | $10\text{–}50\text{ kJ/mol}$ | Glace $\text{H}_2\text{O}$ (structure ouverte $\implies \rho_{\text{glace}} < \rho_{\text{eau}}$ !), PA/Nylon, ADN |
> | **Van der Waals — Keesom / Debye** | Dipôle permanent – dipôle permanent (ex. $\text{HCl}$) ou induit | Non | $2\text{–}10\text{ kJ/mol}$ | PVC, molécules polaires |
> | **Van der Waals — London** | Dipôles instantanés induits par fluctuations électroniques | Non | $0.1\text{–}5\text{ kJ/mol}$ | Gaz rares ($\text{He}, \text{Ar}$), PE, entre feuillets du graphite |
>
> *Piège fondamental sur les cristaux moléculaires et les polymères thermoplastiques* : lors de la fusion de la glace ou du polyéthylène, ce sont uniquement les **liaisons secondaires inter-moléculaires** qui se rompent (et non les liaisons covalentes intra-moléculaires), d'où leur bas point de fusion !

---

### Exercice 6 — Potentiel & Force interatomique de Lennard-Jones `[Série 3 Ex 4]`
- [ ] L'énergie potentielle d'interaction entre deux atomes distants de $r$ est décrite par le potentiel de Lennard-Jones :
  $$E(r) = \varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12} - 2\left(\frac{r_0}{r}\right)^6\right]$$

![[mse101_sc1_lennard_jones_enonce.png|340]]

  a) Calculer la valeur de l'énergie $E(r_0)$ à la distance d'équilibre $r = r_0$ et interpréter physiquement $\varepsilon_0$.
  b) Exprimer la force interatomique $F(r) = -\dfrac{dE}{dr}$ qu'un atome exerce sur l'autre, puis la force extérieure $F_{\text{ext}}(r)$ qu'un opérateur doit appliquer pour maintenir les deux atomes à la distance $r$. Identifier les domaines $r < r_0$ et $r > r_0$ (traction vs compression).
  c) Déterminer analytiquement la distance critique $r_{\max}$ (en fonction de $r_0$) à laquelle la force de traction à exercer est maximale (rupture théorique de la liaison).
  d) Calculer numériquement cette force maximale de rupture $F_{\max}$ pour $\varepsilon_0 = 1\text{ eV}$ et $r_0 = 2\text{ Å}$ ($1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$).

> [!tip]- Indice
> Distingue bien $F_{\text{inter}}(r) = -\frac{dE}{dr}$ (négative = attractive quand $r > r_0$) et la force **extérieure** $F_{\text{ext}}(r) = -F_{\text{inter}}(r) = +\frac{dE}{dr}$ (positive = traction pour écarter les atomes quand $r > r_0$). L'extremum de la force se trouve en annulant sa dérivée $\frac{dF_{\text{ext}}}{dr}(r_{\max}) = \frac{d^2 E}{dr^2}(r_{\max}) = 0$ (point d'inflexion du potentiel) !

> [!success]- Correction détaillée — Exercice 6
> a) **Énergie à l'équilibre ($r = r_0$)** :
>    $$E(r_0) = \varepsilon_0\big(1^{12} - 2 \cdot 1^6\big) = \mathbf{-\varepsilon_0}$$
>    $\varepsilon_0 = |E(r_0)| > 0$ représente la **profondeur du puits de potentiel**, c'est-à-dire l'**énergie de liaison** (travail nécessaire pour séparer les deux atomes depuis $r = r_0$ jusqu'à $r \to \infty$ où $E(\infty) = 0$).
>
> b) **Force interatomique $F(r)$ vs Force extérieure appliquée $F_{\text{ext}}(r)$** :
>    En dérivant $r^{-12}$ ($\to -12 r^{-13}$) et $r^{-6}$ ($\to -6 r^{-7}$) :
>    $$F(r) = -\frac{dE}{dr} = 12\,\frac{\varepsilon_0}{r_0}\left[\left(\frac{r_0}{r}\right)^{13} - \left(\frac{r_0}{r}\right)^7\right]$$
>    Par le principe d'action-réaction à l'équilibre statique à distance $r$, l'opérateur extérieur doit appliquer la force opposée :
>    $$F_{\text{ext}}(r) = -F(r) = +\frac{dE}{dr} = \mathbf{12\,\frac{\varepsilon_0}{r_0}\left[\left(\frac{r_0}{r}\right)^7 - \left(\frac{r_0}{r}\right)^{13}\right]}$$
>    - Pour **$r = r_0$** : $F(r_0) = F_{\text{ext}}(r_0) = 0$ (équilibre libre).
>    - Pour **$r < r_0$** : $(r_0/r)^{13} > (r_0/r)^7 \implies$ les nuages électroniques se repoussent fortement ($F > 0$) ; il faut exercer une **compression** ($F_{\text{ext}} < 0$) pour les rapprocher.
>    - Pour **$r > r_0$** : $(r_0/r)^7 > (r_0/r)^{13} \implies$ les atomes s'attirent ($F < 0$) ; il faut exercer une **traction** ($F_{\text{ext}} > 0$) pour les écarter.
>
> ![[mse101_sc1_lennard_jones_force.png|560]]
>
> c) **Distance de force de traction maximale $r_{\max}$** :
>    On annule $\dfrac{dF_{\text{ext}}}{dr}(r_{\max}) = 0$ :
>    $$12\varepsilon_0\left(-7\,\frac{r_0^6}{r_{\max}^8} + 13\,\frac{r_0^{12}}{r_{\max}^{14}}\right) = 0 \iff 13\,\frac{r_0^{12}}{r_{\max}^{14}} = 7\,\frac{r_0^6}{r_{\max}^8} \iff \left(\frac{r_{\max}}{r_0}\right)^6 = \frac{13}{7}$$
>    $$\mathbf{r_{\max} = \left(\frac{13}{7}\right)^{1/6} r_0 \approx 1.1087\,r_0} \quad (\text{soit } \approx 11\% \text{ d'allongement avant rupture théorique !})$$
>
> d) **Force maximale de rupture $F_{\max}$** ($\varepsilon_0 = 1.602 \times 10^{-19}\text{ J}$, $r_0 = 2 \times 10^{-10}\text{ m}$, avec $(r_0/r_{\max})^6 = 7/13$) :
>    $$F_{\max} = F_{\text{ext}}(r_{\max}) = 12\,\frac{\varepsilon_0}{r_0}\left(\frac{7}{13}\right)^{7/6}\left(1 - \frac{7}{13}\right) = 12\,\frac{\varepsilon_0}{r_0}\,\frac{6}{13}\left(\frac{7}{13}\right)^{7/6}$$
>    $$F_{\max} = 12 \times \frac{1.602 \times 10^{-19}}{2 \times 10^{-10}} \times \frac{6}{13} \times \left(\frac{7}{13}\right)^{7/6} \approx \mathbf{2.15 \times 10^{-9}\text{ N}} \; (2.15\text{ nN})$$

> [!abstract]- Théorie brute (Rappel de cours) — Courbe de Potentiel Interatomique $U(r)$ & Lien avec les Propriétés Macroscopiques
> Tout potentiel interatomique (Lennard-Jones, Mie $U(r) = -\frac{A}{r^m} + \frac{B}{r^n}$ avec $n > m$) résulte de la somme d'un terme **attractif à longue portée** ($U_{\text{att}} < 0$) et d'un terme **répulsif à très courte portée** ($U_{\text{rép}} > 0$, principe d'exclusion de Pauli lorsque les cortèges électroniques se recouvrent) :
> - **Distance d'équilibre $r_0$** : minimum du puits de potentiel $\implies \left.\dfrac{dU}{dr}\right|_{r_0} = 0$, force nulle $F(r_0) = 0$.
> - **Énergie de liaison $E_L = |U(r_0)|$** (profondeur du puits) $\longrightarrow$ gouverne la **température de fusion $T_{\text{fus}}$** (plus le puits est profond, plus $T_{\text{fus}}$ est élevée).
> - **Raideur de la liaison $S_0 = \left.\dfrac{d^2 U}{dr^2}\right|_{r_0} = \left.\dfrac{dF_{\text{ext}}}{dr}\right|_{r_0}$** (courbure au fond du puits) $\longrightarrow$ gouverne directement le **module de Young $E \propto \dfrac{S_0}{r_0}$** (puits étroit et courbé $\implies$ grand $E$).
> - **Asymétrie (anharmonicité) du puits** (répulsion en $r^{-12}$ beaucoup plus raide que l'attraction en $r^{-6}$) $\longrightarrow$ gouverne le **coefficient de dilatation thermique linéaire $\alpha$** : quand $T$ augmente, la distance moyenne $\langle r \rangle(T)$ augmente avec l'énergie thermique $k_B T$ (un puits parfaitement parabolique symétrique aurait $\alpha = 0$ ! ; un puits très profond et peu asymétrique comme les céramiques covalentes a $\alpha$ très faible).
> - **Point d'inflexion $U''(r_{\max}) = 0$** $\longrightarrow$ maximum de la force d'attraction interatomique $F_{\max}$ (résistance théorique maximale à la décohésion d'un cristal parfait sans défauts).

---

### Exercice 7 — Vrai / Faux de synthèse : Thermochimie, Atomistique & Liaisons `[Séries 1, 2 & 3 Ex 1]`
- [ ] Indiquer si chaque affirmation est **Vraie** ou **Fausse** et justifier en une phrase :
  1. Un objet en verre de $10\text{ g}$ ($c_p = 750\text{ J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$) a une capacité thermique plus élevée que $1\text{ g}$ d'eau ($c_p = 4184\text{ J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$).
  2. La chaleur massique $c_p$ d'un corps ne dépend pas de sa masse, mais sa capacité thermique $C = m c_p$ en dépend.
  3. L'énergie interne $U$ d'un gaz parfait ne dépend que de sa température $T$.
  4. Un échantillon de $12\text{ g}$ de carbone contient le même nombre d'atomes que $16\text{ g}$ d'oxygène atomique $\text{O}$ (ou la moitié du nombre d'atomes contenus dans $16\text{ g}$? Attention : comparer $12\text{ g}$ de $\text{C}$ et $12\text{ g}$ de $\text{O}$ !).
  5. Les sous-couches $s, p, d, f$ correspondent aux différentes valeurs du nombre quantique secondaire (azimutal) $\ell$.
  6. L'énergie de première ionisation est l'énergie requise pour arracher un électron des couches **internes** de l'atome.
  7. La liaison métallique est une liaison non-directionnelle, tout comme la liaison ionique.
  8. L'argon solide est maintenu par des liaisons dipolaires fluctuantes (London), tandis que $\text{HCl}$ met en jeu des dipôles permanents.
  9. La densité de la glace est inférieure à celle de l'eau liquide à cause de la directionalité des liaisons hydrogène.
  10. Les polymères thermoplastiques sont formés de chaînes à squelette covalent reliées entre elles par des liaisons secondaires faibles (Van der Waals ou ponts H).

> [!tip]- Indice
> Vérifie soigneusement la différence entre grandeur extensive ($C$ en $\text{J/K}$) et intensive ($c_p$ en $\text{J/(kg}\cdot\text{K)}$), et rappelle-toi que seules les liaisons **covalentes** (et ponts H) sont directionnelles !

> [!success]- Correction détaillée — Exercice 7
> 1. **VRAI.** $C_{\text{verre}} = 0.010 \times 750 = 7.5\text{ J/K} > C_{\text{eau}} = 0.001 \times 4184 = 4.184\text{ J/K}$.
> 2. **VRAI.** $c_p$ $[\text{J}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}]$ est une propriété **intensive** du matériau, tandis que $C = m c_p$ $[\text{J}\cdot\text{K}^{-1}]$ est **extensive** (proportionnelle à la masse de l'objet).
> 3. **VRAI.** Première loi de Joule des gaz parfaits ($U = n C_{V,m} T$, absence d'énergie potentielle d'interaction intermoléculaire).
> 4. **$12\text{ g}$ de $\text{C}$ vs $12\text{ g}$ de $\text{O}$ : FAUX** ($n_{\text{C}} = \frac{12}{12} = 1\text{ mol} = N_A$ atomes, alors que $12\text{ g}$ d'oxygène de masse molaire $16\text{ g/mol}$ ne contient que $\frac{12}{16} = 0.75\,N_A$ atomes d'oxygène ; il faut $16\text{ g}$ d'oxygène pour avoir $N_A$ atomes).
> 5. **VRAI.** $\ell = 0 \leftrightarrow s$, $\ell = 1 \leftrightarrow p$, $\ell = 2 \leftrightarrow d$, $\ell = 3 \leftrightarrow f$.
> 6. **FAUX.** L'énergie de première ionisation correspond à l'arrachement de l'électron le **moins lié**, donc de la **couche externe (de valence)** ($A(g) \to A^+(g) + e^-$).
> 7. **VRAI.** La liaison métallique (mer d'électrons isotrope) et la liaison ionique (potentiel coulombien sphérique en $1/r$) sont toutes deux **non-directionnelles**, contrairement à la liaison covalente qui est fortement directionnelle !
> 8. **VRAI.** $\text{Ar}$ est un atome sphérique apolaire (uniquement forces de dispersion de London), alors que $\text{H}^{\delta+}\!\!-\!\text{Cl}^{\delta-}$ possède un moment dipolaire permanent ($\Delta X \neq 0$, Keesom).
> 9. **VRAI.** Les liaisons hydrogène directionnelles imposent à la glace un réseau tétraédrique très ouvert comportant du vide, qui s'effondre partiellement à la fusion ($\rho_{\text{glace}} \approx 0.92 < \rho_{\text{eau}} = 1.00\text{ g/cm}^3$).
> 10. **VRAI.** Liaisons covalentes fortes le long de la chaîne carbonée principale, liaisons secondaires faibles entre chaînes voisines.

> [!abstract]- Théorie brute (Rappel de cours) — Grandeurs Intensives/Extensives, Énergie d'Ionisation & Liaisons Directionnelles
> - **Capacité thermique massique $c_p$ vs capacité thermique totale $C$** : $\delta Q_P = C\,dT = m c_p\,dT = n C_{p,m}\,dT$.
> - **Nombre d'Avogadro & quantité de matière** : $N_{\text{entités}} = n \cdot N_A = \dfrac{m}{M} N_A$, avec $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$.
> - **Énergie de première ionisation $E_i$** : énergie minimale à fournir à un atome isolé gazeux pour lui arracher son électron de valence le plus externe. Elle **augmente de gauche à droite** sur une ligne (charge nucléaire effective croissante, maximum pour les gaz nobles à couche pleine, très basse pour les alcalins $ns^1$ qui forment aisément des cations) et **diminue de haut en bas** dans une colonne.
> - **Directionalité des liaisons & Compacité des solides** :
>   - Liaisons **non-directionnelles** (métallique, ionique, Van der Waals/London) $\longrightarrow$ tendent à maximiser le nombre de proches voisins (empilements compacts CFC/HC à $74\%$ pour les métaux ; empilements limités par le rapport des rayons $r_C/r_A$ et la neutralité électrique pour les céramiques ioniques).
>   - Liaisons **directionnelles** (covalente, pont hydrogène) $\longrightarrow$ angles imposés par les orbitales hybrides ($109.5^\circ$ pour $sp^3$) $\longrightarrow$ structures beaucoup plus ouvertes et moins denses (compacité du diamant ou du silicium $= 34\%$ seulement !).
