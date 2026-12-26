---
title: "Module 1 — Atomes & Réactions"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-3"
planning: "fait"
type: "exercices"
status: "fait"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Serie_Mat_2_Liaisons|Module 2 →]]

# Module 1 — Atomes & Réactions

**Au planning :** fait · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** rien, c'est le point de départ.

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Mécanique quantique de l'atome : De Broglie & Incertitude de Heisenberg | Rapide |
| 2 | Construction des atomes : Nombres quantiques, Klechkowski, Pauli/Hund & Isotopes | À fond |
| 3 | Formation du $\text{CO}_2$ & Calcul d'une énergie de liaison par thermochimie | À fond |
| 4 | Coût énergétique & bilan carbone de l'Aluminium : Primaire vs Recyclage | Bonus |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Mécanique quantique de l'atome : De Broglie & Incertitude de Heisenberg `[Série 2 Ex 2 & Ex 3]`
- [x] *Constantes : $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$, $\hbar = \frac{h}{2\pi}$, $m_e = 9.109 \times 10^{-31}\text{ kg}$, $c = 3.0 \times 10^8\text{ m/s}$.*
  a) **Dualité onde-particule** `[Série 2 Ex 2]` : calculer et comparer la longueur d'onde de De Broglie :
     1. d'un électron se déplaçant à $v = c / 1000$ ;
     2. d'une balle de tennis de masse $57\text{ g}$ servie à $250\text{ km/h}$. Que conclure ?
  b) **Principe d'incertitude de Heisenberg** `[Série 2 Ex 3]` :
     1. Estimer l'incertitude minimale $\Delta x$ sur la position d'une bille macroscopique de $1.0\text{ g}$ dont la vitesse est connue à $\pm 1\text{ mm/s}$ près (soit une plage totale $\Delta v = 2\text{ mm/s}$).
     2. Estimer l'incertitude minimale $\Delta v$ sur la vitesse d'un électron confiné dans un atome de diamètre $\Delta x = 200\text{ pm}$.

> [!tip]- Indice
> Passe systématiquement toutes les masses en **$\text{kg}$** et toutes les vitesses en **$\text{m/s}$** ($\div 3.6$ pour les $\text{km/h}$) afin d'être cohérent avec $1\text{ J} = 1\text{ kg}\cdot\text{m}^2\cdot\text{s}^{-2}$ ! Pour Heisenberg, utilise $\Delta x \cdot (m\,\Delta v) \ge \frac{1}{2}\hbar = \frac{h}{4\pi}$.

> [!success]- Correction détaillée — Exercice 1
> a) **Longueurs d'onde de De Broglie ($\lambda = \dfrac{h}{mv}$)** :
>    1. *Électron* ($v = 3.0 \times 10^5\text{ m/s}$) :
>       $$\lambda_e = \frac{6.626 \times 10^{-34}}{9.1 \times 10^{-31} \times 3.0 \times 10^5} \approx \mathbf{2.43 \times 10^{-9}\text{ m} = 2.43\text{ nm}}$$
>    2. *Balle de tennis* ($m = 0.057\text{ kg}$, $v = \frac{250}{3.6} \approx 69.44\text{ m/s}$) :
>       $$\lambda_{\text{balle}} = \frac{6.626 \times 10^{-34}}{0.057 \times 69.44} \approx \mathbf{1.67 \times 10^{-34}\text{ m}}$$
>    *Conclusion* : $\lambda_{\text{balle}}$ est totalement indécelable à l'échelle macroscopique ($10^{24}$ fois plus petit qu'un atome !), tandis que $\lambda_e \sim\text{nm}$ est comparable aux distances interatomiques — le caractère ondulatoire régit donc le comportement des électrons dans la matière (orbitales, diffraction électronique).
>
> b) **Incertitude de Heisenberg ($\Delta x\,\Delta p \ge \dfrac{h}{4\pi}$ avec $\Delta p = m\,\Delta v$)** :
>    1. *Bille de $1.0\text{ g} = 1.0 \times 10^{-3}\text{ kg}$* ($\Delta v = 2 \times 10^{-3}\text{ m/s}$) :
>       $$\Delta x \ge \frac{h}{4\pi m\,\Delta v} = \frac{6.626 \times 10^{-34}}{4\pi \times 10^{-3} \times 2 \times 10^{-3}} \approx \mathbf{2.64 \times 10^{-29}\text{ m}} \quad (\text{totalement négligeable !})$$
>    2. *Électron confiné dans un atome* ($\Delta x = 200\text{ pm} = 2.00 \times 10^{-10}\text{ m}$) :
>       $$\Delta v \ge \frac{h}{4\pi m_e\,\Delta x} = \frac{6.626 \times 10^{-34}}{4\pi \times 9.109 \times 10^{-31} \times 2.00 \times 10^{-10}} \approx \mathbf{2.90\text{ à }2.93 \times 10^5\text{ m/s}}$$
>       *(L'incertitude sur la vitesse d'un électron atomique est immense, $\sim 300\text{ km/s}$ : on ne peut pas lui attribuer une trajectoire classique type planète, mais seulement une densité de probabilité $|\psi|^2$, l'**orbitale atomique** !)*

> [!abstract]- Théorie brute (Rappel de cours) — Fondements Quantiques de l'Atome
> - **Relation de De Broglie (dualité onde-corpuscule)** : à toute particule de quantité de mouvement $p = mv$ est associée une longueur d'onde $\lambda = \dfrac{h}{p} = \dfrac{h}{mv}$ ($h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$).
> - **Principe d'incertitude de Heisenberg** : il est impossible de connaître simultanément avec une précision arbitraire la position $x$ et l'impulsion $p_x = mv_x$ d'une particule :
>   $$\Delta x \cdot \Delta p_x \ge \frac{\hbar}{2} = \frac{h}{4\pi}$$
> - **Niveaux d'énergie quantifiés de l'atome d'hydrogène (modèle de Bohr / Schrödinger)** :
>   $$E_n = -\frac{13.6\text{ eV}}{n^2} \quad (n \in \mathbb{N}^*) \implies \Delta E_{n_1 \to n_2} = E_{n_2} - E_{n_1} = 13.6\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\text{ eV}$$
>   *(Attention au piège : entre $n=1$ et $n=2$, $\Delta E = 13.6(1 - 1/4) = \mathbf{10.2\text{ eV}}$, et non $13.6\text{ eV}$ qui correspond à l'ionisation complète $n=1 \to \infty$ !)*

---

### Exercice 2 — Construction des atomes : Nombres quantiques, Klechkowski, Pauli/Hund & Isotopes `[Série 2 Ex 4 & Ex 5]`
- [x] a) Parmi les sous-couches suivantes, lesquelles **ne peuvent pas exister** dans un atome (et pourquoi) : **$2d$**, **$4d$**, **$4g$**, **$6f$** ? Donner les valeurs de $(n, \ell, m_\ell)$ associées aux orbitales **$3s$** et **$4d$**.
- [x] b) Écrire la configuration électronique complète à l'état fondamental du **Sodium** ($\text{Na}, Z = 11$), du **Silicium** ($\text{Si}, Z = 14$), du **Nickel** ($\text{Ni}, Z = 28$) et du **Chrome** ($\text{Cr}, Z = 24$, en expliquant son exception à la règle de Klechkowski).
- [x] c) En appliquant le principe d'exclusion de Pauli et la règle de Hund, déterminer laquelle (ou lesquelles) des 4 configurations en cases quantiques ci-dessous représente un atome neutre à l'**état fondamental** :

![[mse101_sc1_cases_quantiques.png|460]]

- [x] d) Un élément possède la configuration $1s^2\,2s^2\,2p^6\,3s^2$. Identifier son numéro atomique $Z$, estimer sa masse molaire si son isotope principal a autant de neutrons que de protons, puis calculer sa masse molaire exacte sachant que ses trois isotopes naturels sont à $12$ neutrons ($79\%$), $13$ neutrons ($10\%$) et $14$ neutrons ($11\%$) ($m_{\text{nucléon}} \approx 1.66 \times 10^{-24}\text{ g}$). Calculer aussi la masse d'un seul atome de Néodyme ($M_{\text{Nd}} = 144.24\text{ g/mol}$).

> [!tip]- Indice
> Rappelle-toi la condition stricte $0 \le \ell \le n - 1$ ($\ell = 0,1,2,3,4 \leftrightarrow s,p,d,f,g$). Pour le Chrome ($Z = 24$), une sous-couche $3d^5$ exactement à moitié remplie abaisse l'énergie totale !

> [!success]- Correction détaillée — Exercice 2
> a) **Existence des sous-couches ($0 \le \ell \le n - 1$) & nombres quantiques** :
>    - **$2d$ ($n=2, \ell=2$)** : **IMPOSSIBLE** car $\ell < n$ impose $\ell \le 1$ (le bloc $d$ ne commence qu'à $n = 3$).
>    - **$4d$ ($n=4, \ell=2$)** : **EXISTE** ($\ell = 2 \le 3$, remplie de $\text{Y}$ à $\text{Cd}$ sur la période 5).
>    - **$4g$ ($n=4, \ell=4$)** : **IMPOSSIBLE** car $\ell = n$ est interdit (il faudrait $n \ge 5$).
>    - **$6f$ ($n=6, \ell=3$)** : **autorisée mathématiquement** ($\ell = 3 \le 5$), bien qu'aucun élément connu à l'état fondamental ne la remplisse (le tableau s'arrête après $5f/6d/7p$).
>    - *Orbitale $3s$* : **$n = 3,\; \ell = 0,\; m_\ell = 0$**.
>    - *Sous-couche $4d$* : **$n = 4,\; \ell = 2,\; m_\ell \in \{-2, -1, 0, +1, +2\}$** ($5$ orbitales).
>
> b) **Configurations électroniques fondamentales** :
>    - **$\text{Na}$ ($Z = 11$)** : $\mathbf{1s^2\,2s^2\,2p^6\,3s^1}$.
>    - **$\text{Si}$ ($Z = 14$)** : $\mathbf{1s^2\,2s^2\,2p^6\,3s^2\,3p^2}$.
>    - **$\text{Ni}$ ($Z = 28$)** : $\mathbf{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^8}$ ($2$ électrons célibataires dans $3d^8$ d'après Hund).
>    - **$\text{Cr}$ ($Z = 24$)** : Klechkowski prédit $[\text{Ar}]\,4s^2\,3d^4$, mais les niveaux $4s$ et $3d$ étant très proches, le transfert d'un électron stabilise la sous-couche $3d$ exactement à demi-remplie : **$\mathbf{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^1\,3d^5}$** *(même phénomène pour $\text{Cu}, Z=29 : [\text{Ar}]\,4s^1\,3d^{10}$)*.
>
> c) **Analyse des 4 diagrammes en cases quantiques** :
>    - **a) PERMISE (état fondamental de l'Azote $\text{N}$, $Z = 7$)** : $1s^2\,2s^2\,2p^3$ avec les 3 électrons $2p$ dans 3 cases séparées et de spins parallèles (respecte Aufbau, Pauli et Hund).
>    - **b) NON PERMISE** : viole la **règle de Hund**. La sous-couche $3p$ contient $3$ électrons, qui devraient occuper les $3$ cases avec des spins parallèles ; ici on a $\uparrow\downarrow$, $\uparrow$ et une case vide.
>    - **c) NON PERMISE (interdite absolument)** : la case centrale de $2p$ contient **deux électrons de même spin $\uparrow\uparrow$**, ce qui viole le **principe d'exclusion de Pauli** !
>    - **d) NON PERMISE à l'état fondamental** : l'orbitale $2s$ ne contient qu'un seul électron alors que $2p$ (plus haute en énergie) en contient $5$ ($1s^2\,2s^1\,2p^5$ : 8 électrons, donc un **état excité** de l'Oxygène, dont l'état fondamental est $1s^2\,2s^2\,2p^4$).
>
> d) **Magnésium isotopique & atome de Néodyme** :
>    - Somme des exposants : $Z = 2 + 2 + 6 + 2 = \mathbf{12}$ (**Magnésium $\text{Mg}$**). Avec $12$ protons $+ 12$ neutrons $= 24$ nucléons : $M \approx 24 \times 1.66 \times 10^{-24} \times 6.022 \times 10^{23} \approx \mathbf{23.99\text{ g/mol}}$.
>    - En pondérant par les 3 isotopes naturels ($24$, $25$ et $26$ nucléons) :
>      $$\bar{A} = 12 + (0.79 \times 12 + 0.10 \times 13 + 0.11 \times 14) = 12 + 12.32 = 24.32 \implies M_{\text{Mg}} \approx \mathbf{24.31\text{ g/mol}}$$
>    - Masse d'un seul atome de Néodyme : $m_{\text{Nd}} = \dfrac{M_{\text{Nd}}}{N_A} = \dfrac{144.24}{6.022 \times 10^{23}} \approx \mathbf{2.395 \times 10^{-22}\text{ g}}$.

> [!abstract]- Théorie brute (Rappel de cours) — Les 4 Nombres Quantiques, Aufbau, Pauli, Hund & Tableau Périodique
> - **Les 4 nombres quantiques caractérisant un état électronique** :
>   - **$n \in \{1, 2, 3, \dots\}$** (principal : couche / numéro de la période des électrons de valence) ;
>   - **$\ell \in \{0, \dots, n-1\}$** (azimutal : sous-couche $0=s,\; 1=p,\; 2=d,\; 3=f$) ;
>   - **$m_\ell \in \{-\ell, \dots, +\ell\}$** (magnétique : $2\ell + 1$ cases quantiques par sous-couche, soit $1, 3, 5, 7$ cases) ;
>   - **$m_s \in \{-\frac{1}{2}, +\frac{1}{2}\}$** (spin $\uparrow$ ou $\downarrow$).
> - **Les 3 règles de l'état fondamental** :
>   1. **Aufbau / Klechkowski** : remplir par $(n + \ell)$ croissant, puis $n$ croissant ($1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, \dots$), avec exceptions de stabilité $d^5$ ($\text{Cr}$) et $d^{10}$ ($\text{Cu}$).
>   2. **Exclusion de Pauli** : jamais deux électrons avec les 4 mêmes nombres quantiques ($\le 2\,e^-$ par case, spins opposés $\uparrow\downarrow$).
>   3. **Multiplicité maximale de Hund** : dans une même sous-couche dégénérée ($p, d, f$), occuper d'abord le maximum d'orbitales distinctes avec des **spins parallèles** avant d'apparier.
> - **Période (ligne) vs Groupe (colonne)** : les éléments d'un même **groupe (colonne)** ont le même nombre d'électrons de valence $\implies$ propriétés chimiques semblables et **ions de même charge** (alcalins col. I $\to +1$, alcalino-terreux col. II $\to +2$, halogènes col. VII $\to -1$, gaz nobles col. VIII saturés).

---

### Exercice 3 — Formation du $\text{CO}_2$ & Calcul d'une énergie de liaison par thermochimie `[Série 3 Ex 3]`
- [x] L'oxydation naturelle du monoxyde de carbone en dioxyde de carbone dans l'atmosphère s'écrit :
  $$2\,\text{CO}(g) + \text{O}_2(g) \longrightarrow 2\,\text{CO}_2(g), \qquad \Delta H = -566\text{ kJ}$$
  On donne les énergies de dissociation de liaison $E(\text{O}=\text{O}) = 498\text{ kJ/mol}$ dans $\text{O}_2$ et $E(\text{C}\equiv\text{O}) = 1079\text{ kJ/mol}$ dans $\text{CO}$.
  Estimer à partir de ces données l'énergie d'une liaison double $E(\text{C}=\text{O})$ dans la molécule $\text{CO}_2$.

> [!tip]- Indice
> Briser une liaison est **endothermique** ($+E_L > 0$) et former une liaison est **exothermique** ($-E_L < 0$). Attention à la formule développée $\text{O}=\text{C}=\text{O}$ : chaque molécule de $\text{CO}_2$ possède **2** liaisons $\text{C}=\text{O}$ !

> [!success]- Correction détaillée — Exercice 3
> Lors de la réaction $2\,\text{C}\equiv\text{O}(g) + \text{O}=\text{O}(g) \longrightarrow 2\,(\text{O}=\text{C}=\text{O})(g)$ :
> - **Bris des liaisons des réactifs** ($\Delta H_{\text{bris}} > 0$) : $2$ liaisons triples $\text{C}\equiv\text{O}$ et $1$ liaison double $\text{O}=\text{O}$, soit $+2\,E(\text{C}\equiv\text{O}) + E(\text{O}=\text{O})$.
> - **Formation des liaisons des produits** ($\Delta H_{\text{form}} < 0$) : $2$ molécules de $\text{CO}_2$ comportant chacune $2$ liaisons $\text{C}=\text{O}$, soit **$4$ liaisons $\text{C}=\text{O}$** formées ($-4\,E(\text{C}=\text{O})$).
>
> D'après la loi de Hess :
> $$\Delta H_{\text{réaction}} = 2\,E(\text{C}\equiv\text{O}) + E(\text{O}=\text{O}) - 4\,E(\text{C}=\text{O})$$
> $$-566 = 2(1079) + 498 - 4\,E(\text{C}=\text{O}) = 2656 - 4\,E(\text{C}=\text{O}) \implies E(\text{C}=\text{O}) = \frac{2656 + 566}{4} = \mathbf{805.5\text{ kJ/mol}} \quad (\approx 805\text{ kJ/mol})$$
> *(Valeur expérimentale des tables : $799\text{ kJ/mol}$, excellent accord !)*

> [!abstract]- Théorie brute (Rappel de cours) — Enthalpie de Réaction & Énergies de Liaison (Loi de Hess)
> - **Signe de l'énergie de liaison $E_L(A-B)$** : par convention, $E_L > 0$ désigne toujours l'énergie à **fournir** pour dissocier $1\text{ mol}$ de liaisons à l'état gazeux ($A-B(g) \to A(g) + B(g)$, $\Delta_{\text{diss}}H^\circ = +E_L > 0$). Inversement, la formation de la liaison à partir des atomes isolés libère $\Delta_{\text{form. liaison}}H^\circ = -E_L < 0$.
> - **Deux formules de bilan enthalpique à ne jamais mélanger** :
>   $$\Delta_r H^\circ = \sum \nu_{\text{prod}}\,\Delta_f H^\circ(\textbf{Produits}) - \sum \nu_{\text{réact}}\,\Delta_f H^\circ(\textbf{Réactifs}) \qquad \text{(via enthalpies de formation)}$$
>   $$\Delta_r H^\circ \approx \sum E_L(\textbf{Liaisons rompues — Réactifs}) - \sum E_L(\textbf{Liaisons formées — Produits}) \qquad \text{(via énergies de liaison)}$$

---

### Exercice 4 — Coût énergétique & bilan carbone de l'Aluminium : Primaire vs Recyclage `[Série 1 Ex 2]`
- [x] L'aluminium métallique est produit industriellement à partir de l'alumine ($\text{Al}_2\text{O}_3$), dont la réaction naturelle de formation s'écrit :
  $$2\,\text{Al} + \frac{3}{2}\,\text{O}_2 \longrightarrow \text{Al}_2\text{O}_3, \qquad \Delta H_f(\text{Al}_2\text{O}_3) = -16\,196\text{ J/g}$$
  *Données : $M_{\text{Al}} = 27\text{ g/mol}$, $M_{\text{O}} = 16\text{ g/mol}$, $M_{\text{C}} = 12\text{ g/mol}$.*
  a) Calculer l'énergie minimale nécessaire pour produire **$1\text{ kg}$ d'$\text{Al}$** à partir d'$\text{Al}_2\text{O}_3$ (en $\text{MJ}$ puis en $\text{kWh}$, avec $1\text{ J} = 1\text{ W}\cdot\text{s}$).
  b) La production mondiale annuelle d'aluminium primaire a atteint $72$ millions de tonnes ($72 \times 10^9\text{ kg}$). Quelle énergie électrique (en $\text{GWh}$) cette séparation représente-t-elle ? *(Comparer aux $\sim 2000\text{ GWh/an}$ produits par le barrage de la Grande Dixence.)*
  c) Sachant qu'il suffit de $905\text{ kJ/kg}$ pour refondre (recycler) $1\text{ kg}$ d'aluminium existant, quel pourcentage de l'énergie de production primaire représente le recyclage ?
  d) Dans le procédé d'électrolyse Hall-Héroult, les anodes en carbone réduisent l'alumine selon :
     $$2\,\text{Al}_2\text{O}_3(\text{sol}) + 3\,\text{C}(s) \longrightarrow 4\,\text{Al}(l) + 3\,\text{CO}_2(g)$$
     Calculer la quantité de $\text{CO}_2$ émise (en moles puis en tonnes) par **tonne d'aluminium** produite, ainsi que les émissions mondiales annuelles directes pour les $72\text{ Mt}$ d'$\text{Al}$ (et expliquer pourquoi nombre d'alumineries ont fermé lors de la flambée du prix de l'électricité en 2022).

> [!tip]- Indice
> Convertis d'abord $\Delta H_f$ de $[\text{J/g}]$ en $[\text{kJ/mol}]$ via $M(\text{Al}_2\text{O}_3) = 2(27) + 3(16) = 102\text{ g/mol}$, puis compte combien de moles d'$\text{Al}_2\text{O}_3$ sont nécessaires pour obtenir $1000\text{ g}$ d'$\text{Al}$ ($1\text{ mol }\text{Al}_2\text{O}_3 \to 2\text{ mol }\text{Al}$) !

> [!success]- Correction détaillée — Exercice 4
> a) **Énergie de production d'$1\text{ kg}$ d'aluminium primaire** :
>    - Quantité de matière dans $1\text{ kg}$ d'$\text{Al}$ : $n_{\text{Al}} = \dfrac{1000}{27} \approx 37.04\text{ mol}$. Comme $1\text{ mol}$ d'$\text{Al}_2\text{O}_3$ donne $2\text{ mol}$ d'$\text{Al}$, il faut dissocier $n_{\text{Al}_2\text{O}_3} = \frac{1}{2}n_{\text{Al}} \approx 18.52\text{ mol}$ d'alumine.
>    - Masse molaire de l'alumine : $M_{\text{Al}_2\text{O}_3} = 2(27) + 3(16) = 102\text{ g/mol}$, d'où :
>      $$\Delta H_{f,m} = -16\,196\text{ J/g} \times 102\text{ g/mol} \approx -1652\text{ kJ/mol}$$
>    - La réaction inverse (endothermique, $\Delta H > 0$) requiert donc :
>      $$\Delta H = 1652\text{ kJ/mol} \times 18.5\text{ mol} \approx 30\,562\text{ kJ} \approx \mathbf{30.6\text{ MJ/kg}}$$
>    - En kilowattheures ($1\text{ kWh} = 3600\text{ kJ}$) : $\Delta H = \dfrac{30\,562}{3600} \approx \mathbf{8.49\text{ kWh/kg}}$.
>
> b) **Énergie annuelle mondiale ($72 \times 10^9\text{ kg}$)** :
>    $$E_{\text{an}} = 8.49\text{ kWh/kg} \times 72 \times 10^9\text{ kg} \approx 6.113 \times 10^{11}\text{ kWh} = \mathbf{611\,280\text{ GWh}}$$
>    *(Soit plus de **300 fois** la production annuelle du barrage de la Grande Dixence !)*
>
> c) **Gain énergétique du recyclage** :
>    $$\frac{E_{\text{recyclage}}}{E_{\text{primaire}}} = \frac{905\text{ kJ}}{30\,562\text{ kJ}} \times 100 \approx \mathbf{2.96\% \approx 3\%}$$
>    *(Recycler l'aluminium économise environ **$97\%$** de l'énergie thermodynamique de réduction !)*
>
> d) **Émissions directes de $\text{CO}_2$ & économie industrielle** :
>    - $1\text{ tonne} = 10^6\text{ g}$ d'$\text{Al}$ correspond à $n_{\text{Al}} = \frac{10^6}{27} \approx 37\,037\text{ mol}$ ($\approx 37\,000\text{ mol}$).
>    - D'après $2\,\text{Al}_2\text{O}_3 + 3\,\text{C} \to 4\,\text{Al} + 3\,\text{CO}_2$, on émet $\frac{3}{4}$ mole de $\text{CO}_2$ par mole d'$\text{Al}$ :
>      $$n_{\text{CO}_2} = \frac{3}{4} \times 37\,000 \approx \mathbf{27\,750\text{ mol de CO}_2}$$
>    - Avec $M_{\text{CO}_2} = 12 + 2(16) = 44\text{ g/mol}$ : $m_{\text{CO}_2} = 27\,750 \times 44 \approx 1.22 \times 10^6\text{ g} \approx \mathbf{1.22\text{ tonne de CO}_2/\text{tonne d'Al}}$.
>    - Sur $72\text{ Mt/an}$ : $1.22 \times 72\text{ Mt} \approx \mathbf{86.4\text{ à }88\text{ millions de tonnes de CO}_2/\text{an}}$ (sans compter l'électricité si elle n'est pas hydraulique !). L'électricité représentant $\sim 40\%$ du coût de revient de l'aluminium primaire, une hausse brutale du prix du $\text{MWh}$ rend la production primaire déficitaire et favorise le recyclage ainsi que l'implantation près des barrages hydroélectriques.

> [!abstract]- Théorie brute (Rappel de cours) — Stœchiométrie, Enthalpie de Formation & Conversions Énergétiques
> - **Quantité de matière & Bilan stœchiométrique** : pour toute réaction $\nu_A A + \nu_B B \to \nu_C C + \nu_D D$, les quantités consommées/formées vérifient $\dfrac{|dn_A|}{\nu_A} = \dfrac{|dn_B|}{\nu_B} = \dfrac{|dn_C|}{\nu_C} = \dfrac{|dn_D|}{\nu_D}$, avec $n = \dfrac{m}{M}$ et $N = n \cdot N_A$ ($N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$).
> - **Enthalpie de réaction & Inversion d'une réaction (Loi de Lavoisier-Laplace)** :
>   - $\Delta H < 0$ : réaction **exothermique** (dégage de l'énergie, oxydation spontanée d'un métal en oxyde/minerai).
>   - $\Delta H_{\text{inverse}} = -\Delta H_{\text{directe}} > 0$ : réduire un oxyde très stable ($\text{Al}_2\text{O}_3, \text{TiO}_2, \text{MgO}$) en métal pur est fortement **endothermique** ; à l'inverse, refondre un métal déjà réduit ne demande que $m c_p \Delta T + m \Delta h_{\text{fus}}$ ($\sim 3\text{–}5\%$ de l'énergie primaire).
> - **Conversions d'énergie indispensables** :
>   $$1\text{ J} = 1\text{ W}\cdot\text{s}, \qquad 1\text{ Wh} = 3600\text{ J} = 3.6\text{ kJ}, \qquad 1\text{ kWh} = 3.6\text{ MJ}, \qquad 1\text{ GWh} = 10^6\text{ kWh} = 3.6 \times 10^{12}\text{ J}$$
