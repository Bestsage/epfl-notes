---
title: "Série Condensée 1 — Énergie, Atomistique Quantique & Liaisons Interatomiques"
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

# Série Condensée 1 — Énergie, Atomistique Quantique & Liaisons Interatomiques

> [!info] Couverture & Sélection (Séries 1, 2 et 3 officielles)
> - **Inclus (7 exercices complets)** : `Série 1` Ex 1 (sélection), Ex 2 · `Série 2` Ex 1 (sélection), Ex 2+3 (fusionnés), Ex 4+5 (fusionnés) · `Série 3` Ex 1 (sélection), Ex 2, Ex 3, Ex 4.
> - **Skippés (culture ouverte ou révisions facultatives de lycée)** :
>   - `Série 1` Ex 3 & `Série 2` Ex 5a (questions ouvertes de recherche internet sur les tailles de cheveux/flocons et la liste des métaux d'un smartphone — les sous-questions quantitatives 5b, 5c, 5d sur $\text{Ni}$, $\text{Mg}$ et $\text{Nd}$ sont conservées dans l'Exercice 3 !).
>   - `Série 2` Ex 6 facultatif (équilibrage élémentaire de réactions acide-base et $PV=nRT$).

---

### Exercice 1 — Coût énergétique & bilan carbone de l'Aluminium : Primaire vs Recyclage `[Série 1 Ex 2]`
- [ ] L'aluminium métallique est produit industriellement à partir de l'alumine ($\text{Al}_2\text{O}_3$), dont la réaction naturelle de formation s'écrit :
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

> [!success]- Correction détaillée — Exercice 1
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

---

### Exercice 2 — Mécanique quantique de l'atome : De Broglie & Incertitude de Heisenberg `[Série 2 Ex 2 & Ex 3]`
- [ ] *Constantes : $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$, $\hbar = \frac{h}{2\pi}$, $m_e = 9.109 \times 10^{-31}\text{ kg}$, $c = 3.0 \times 10^8\text{ m/s}$.*
  a) **Dualité onde-particule** `[Série 2 Ex 2]` : calculer et comparer la longueur d'onde de De Broglie :
     1. d'un électron se déplaçant à $v = c / 1000$ ;
     2. d'une balle de tennis de masse $57\text{ g}$ servie à $250\text{ km/h}$. Que conclure ?
  b) **Principe d'incertitude de Heisenberg** `[Série 2 Ex 3]` :
     1. Estimer l'incertitude minimale $\Delta x$ sur la position d'une bille macroscopique de $1.0\text{ g}$ dont la vitesse est connue à $\pm 1\text{ mm/s}$ près (soit une plage totale $\Delta v = 2\text{ mm/s}$).
     2. Estimer l'incertitude minimale $\Delta v$ sur la vitesse d'un électron confiné dans un atome de diamètre $\Delta x = 200\text{ pm}$.

> [!tip]- Indice
> Passe systématiquement toutes les masses en **$\text{kg}$** et toutes les vitesses en **$\text{m/s}$** ($\div 3.6$ pour les $\text{km/h}$) afin d'être cohérent avec $1\text{ J} = 1\text{ kg}\cdot\text{m}^2\cdot\text{s}^{-2}$ ! Pour Heisenberg, utilise $\Delta x \cdot (m\,\Delta v) \ge \frac{1}{2}\hbar = \frac{h}{4\pi}$.

> [!success]- Correction détaillée — Exercice 2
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

### Exercice 3 — Construction des atomes : Nombres quantiques, Klechkowski, Pauli/Hund & Isotopes `[Série 2 Ex 4 & Ex 5]`
- [ ] a) Parmi les sous-couches suivantes, lesquelles **ne peuvent pas exister** dans un atome (et pourquoi) : **$2d$**, **$4d$**, **$4g$**, **$6f$** ? Donner les valeurs de $(n, \ell, m_\ell)$ associées aux orbitales **$3s$** et **$4d$**.
- [ ] b) Écrire la configuration électronique complète à l'état fondamental du **Sodium** ($\text{Na}, Z = 11$), du **Silicium** ($\text{Si}, Z = 14$), du **Nickel** ($\text{Ni}, Z = 28$) et du **Chrome** ($\text{Cr}, Z = 24$, en expliquant son exception à la règle de Klechkowski).
- [ ] c) En appliquant le principe d'exclusion de Pauli et la règle de Hund, déterminer laquelle (ou lesquelles) des 4 configurations en cases quantiques ci-dessous représente un atome neutre à l'**état fondamental** :

![[mse101_sc1_cases_quantiques.png|460]]

- [ ] d) Un élément possède la configuration $1s^2\,2s^2\,2p^6\,3s^2$. Identifier son numéro atomique $Z$, estimer sa masse molaire si son isotope principal a autant de neutrons que de protons, puis calculer sa masse molaire exacte sachant que ses trois isotopes naturels sont à $12$ neutrons ($79\%$), $13$ neutrons ($10\%$) et $14$ neutrons ($11\%$) ($m_{\text{nucléon}} \approx 1.66 \times 10^{-24}\text{ g}$). Calculer aussi la masse d'un seul atome de Néodyme ($M_{\text{Nd}} = 144.24\text{ g/mol}$).

> [!tip]- Indice
> Rappelle-toi la condition stricte $0 \le \ell \le n - 1$ ($\ell = 0,1,2,3,4 \leftrightarrow s,p,d,f,g$). Pour le Chrome ($Z = 24$), une sous-couche $3d^5$ exactement à moitié remplie abaisse l'énergie totale !

> [!success]- Correction détaillée — Exercice 3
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
>    - **b) NON PERMISE** : viole la **règle de Hund** dans $3p$ (ou $2p/3p$ : dans $2p$ la case centrale a un spin inversé? Non : regarde b) $3p$ non, en b) $1s^2 2s^2 2p^6 3s^2 3p^3$? Non, il y a $\uparrow\downarrow$ puis $\uparrow$ dans $3p$ au lieu de 3 électrons non appariés dans les 3 cases $3p$ ! Viole Hund !).
>    - **c) NON PERMISE (interdite absolument)** : la case centrale de $2p$ contient **deux électrons de même spin $\uparrow\uparrow$**, ce qui viole le **principe d'exclusion de Pauli** !
>    - **d) NON PERMISE à l'état fondamental** : l'orbitale $2s$ ne contient qu'un seul électron alors que $2p$ (plus haute en énergie) en contient $5$ (ce serait un **état excité** du Carbone/Azote/Oxygène, pas l'état fondamental).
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

### Exercice 4 — Polarité des liaisons, Hybridation du Carbone ($sp^3, sp^2, sp$) & Diamant vs Graphite `[Série 3 Ex 2]`
- [ ] a) Qualifier la nature et la polarité des liaisons dans chacun des systèmes suivants : **$\text{HBr}$**, **$\text{Al}$**, **$\text{KF}$**, la liaison $\text{C}-\text{C}$ dans le propane **$\text{CH}_3\text{CH}_2\text{CH}_3$**, **$\text{BaCl}_2$**, **$\text{CO}$**, **$\text{O}_2$**, et l'ion **$\text{Cl}^-_{(aq)}$** dissous dans l'eau. *(Électronégativités : $\text{K }0.8$, $\text{Ba }0.9$, $\text{H }2.1$, $\text{C }2.5$, $\text{Br }2.8$, $\text{Cl }3.0$, $\text{O }3.5$, $\text{F }4.0$.)*
- [ ] b) Déterminer le type d'hybridation ($sp^3$, $sp^2$ ou $sp$) des atomes de carbone dans : l'**éthylène** ($\text{C}_2\text{H}_4$), le **méthane** ($\text{CH}_4$), le **benzène** ($\text{C}_6\text{H}_6$) et l'**acétylène** ($\text{C}_2\text{H}_2$).
- [ ] c) Comparer la structure, l'hybridation et la conductivité électrique du **diamant** et du **graphite**, puis expliquer pourquoi les **métaux** conduisent l'électricité.

> [!tip]- Indice
> Pour l'hybridation d'un carbone (4 électrons de valence, aucun doublet non liant), compte simplement le **nombre d'atomes voisins** auxquels il est directement lié : $4\text{ voisins} \to sp^3$, $3\text{ voisins} \to sp^2$, $2\text{ voisins} \to sp$ !

> [!success]- Correction détaillée — Exercice 4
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

### Exercice 5 — Formation du $\text{CO}_2$ & Calcul d'une énergie de liaison par thermochimie `[Série 3 Ex 3]`
- [ ] L'oxydation naturelle du monoxyde de carbone en dioxyde de carbone dans l'atmosphère s'écrit :
  $$2\,\text{CO}(g) + \text{O}_2(g) \longrightarrow 2\,\text{CO}_2(g), \qquad \Delta H = -566\text{ kJ}$$
  On donne les énergies de dissociation de liaison $E(\text{O}=\text{O}) = 498\text{ kJ/mol}$ dans $\text{O}_2$ et $E(\text{C}\equiv\text{O}) = 1079\text{ kJ/mol}$ dans $\text{CO}$.
  Estimer à partir de ces données l'énergie d'une liaison double $E(\text{C}=\text{O})$ dans la molécule $\text{CO}_2$.

> [!tip]- Indice
> Briser une liaison est **endothermique** ($+E_L > 0$) et former une liaison est **exothermique** ($-E_L < 0$). Attention à la formule développée $\text{O}=\text{C}=\text{O}$ : chaque molécule de $\text{CO}_2$ possède **2** liaisons $\text{C}=\text{O}$ !

> [!success]- Correction détaillée — Exercice 5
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

### Exercice 6 — Énergie et Force interatomique de Lennard-Jones `[Série 3 Ex 4]`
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

> [!success]- Correction détaillée — Exercice 6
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

### Exercice 7 — Vrai / Faux sélectionnés des Séries 1, 2 et 3 `[Séries 1, 2 & 3 Ex 1]`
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

> [!success]- Correction détaillée — Exercice 7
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
