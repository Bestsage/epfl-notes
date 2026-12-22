---
title: "Exercices Corrigés — MSE-101 Parties II & III (Mécanique, Rupture, Fatigue & Thermo)"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "5-8"
type: "exercices"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
  - theme/proprietes-mecaniques
  - theme/rupture-fatigue
  - theme/thermodynamique
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo]] · [[Exos_Partie_I_Structure_Cristallo_Polymeres|Exos Partie I]]

# Exercices Corrigés — MSE-101 Parties II & III (Semaines 5 à 8)

> [!info] Réflexe Unités
> Vérifie systématiquement : $1\text{ MPa} = 1\text{ N/mm}^2$, $a$ en **mètres** dans $K_{Ic} = Y\sigma\sqrt{\pi a}$, et $H_{\text{[MPa]}} \approx 10\cdot HV$.

---

### Exercice 1 — Essai de traction : Nominal vs Vrai & Critère de Considère (S5–S6) `[Niveau 2 : Série / Examen]`
- [ ] Une éprouvette cylindrique d'acier ($d_0 = 10\text{ mm}$, $l_0 = 50.0\text{ mm}$, $E = 210\text{ GPa}$) subit un effort de traction $F = 35\text{ kN}$ avant l'apparition de la striction ; sa longueur atteint alors $l = 58.0\text{ mm}$.
1. Calculer la contrainte nominale $\sigma_n$, la déformation nominale $\varepsilon_n$, la contrainte vraie $\sigma_v$ et la déformation vraie $\varepsilon_v$.
2. Quelle est la déformation plastique permanente $\varepsilon_{pl}$ qui subsisterait si l'on déchargeait l'éprouvette à partir de cet état ?
3. La courbe d'écrouissage de cet acier suit la loi de Hollomon $\sigma_v = K\,\varepsilon_v^n$ avec $K = 900\text{ MPa}$ et $n = 0.22$. À quelle déformation nominale débute la striction, et quelle est la résistance maximale à la traction $R_m$ ($\sigma_m$ nominale) ?

> [!tip]- Indice
> Par le critère de Considère, la striction débute exactement lorsque $\varepsilon_v = n$. Convertis ensuite $\sigma_v$ en $\sigma_m = \frac{\sigma_v}{1+\varepsilon_n} = \sigma_v e^{-\varepsilon_v}$ !

> [!success]- Correction détaillée — Exercice 1
> 1. **Nominal vs Vrai** :
>    - Section initiale : $A_0 = \dfrac{\pi d_0^2}{4} = \pi (5\text{ mm})^2 = \mathbf{78.54\text{ mm}^2}$.
>    - $\sigma_n = \dfrac{F}{A_0} = \dfrac{35\,000\text{ N}}{78.54\text{ mm}^2} \approx \mathbf{445.6\text{ MPa}}$.
>    - $\varepsilon_n = \dfrac{58.0 - 50.0}{50.0} = \mathbf{0.160}$ ($16.0\%$).
>    - Avant striction (volume constant) :
>      $$\sigma_v = \sigma_n(1 + \varepsilon_n) = 445.6 \times 1.160 \approx \mathbf{516.9\text{ MPa}}, \qquad \varepsilon_v = \ln(1 + \varepsilon_n) = \ln(1.160) \approx \mathbf{0.1484}$$
> 2. **Déformation plastique après décharge** :
>    La recouvrance élastique vaut $\varepsilon_{el} = \dfrac{\sigma_n}{E} = \dfrac{445.6}{210\,000} \approx 0.00212$ ($0.21\%$), donc :
>    $$\varepsilon_{pl} = \varepsilon_n - \varepsilon_{el} = 0.160 - 0.00212 \approx \mathbf{0.1579} \;\; (15.79\%)$$
> 3. **Striction & $R_m$ (Critère de Considère)** :
>    - Début de striction : $\varepsilon_v = n = 0.22 \implies \varepsilon_n = e^{0.22} - 1 \approx \mathbf{24.6\%}$.
>    - Contrainte vraie à la striction : $\sigma_{v,s} = 900 \times (0.22)^{0.22} \approx 645.0\text{ MPa}$.
>    - Résistance nominale maximale : $R_m = \sigma_{v,s}\,e^{-0.22} = 645.0 \times 0.8025 \approx \mathbf{517.6\text{ MPa}}$.

---

### Exercice 2 — Élasticité linéaire : Constantes $E, G, K, \nu$ et Énergie élastique (S5) `[Niveau 1 : Fondamental]`
- [ ] Un barreau en alliage d'aluminium isotrope ($E = 70\text{ GPa}$, $\nu = 0.33$) est soumis à une traction uniaxiale $\sigma_z = 210\text{ MPa}$ (dans le domaine élastique).
1. Calculer le module de cisaillement $G$ et le module de compressibilité volumique $K$.
2. Calculer l'allongement relatif $\varepsilon_z$, la contraction transversale $\varepsilon_x$, la variation relative de volume $\dfrac{\Delta V}{V_0}$ et la densité d'énergie élastique $w_{el}$ (en $\text{kJ/m}^3$).

> [!success]- Correction détaillée — Exercice 2
> 1. **Constantes élastiques** :
>    $$G = \frac{E}{2(1 + \nu)} = \frac{70}{2 \times 1.33} \approx \mathbf{26.32\text{ GPa}}, \qquad K = \frac{E}{3(1 - 2\nu)} = \frac{70}{3 \times 0.34} \approx \mathbf{68.63\text{ GPa}}$$
> 2. **Déformations & Énergie** :
>    - $\varepsilon_z = \dfrac{\sigma_z}{E} = \dfrac{210}{70\,000} = \mathbf{0.0030}$ ($0.300\%$).
>    - $\varepsilon_x = -\nu\varepsilon_z = -0.33 \times 0.0030 = \mathbf{-0.00099}$ ($-0.099\%$).
>    - $\dfrac{\Delta V}{V_0} = \varepsilon_z(1 - 2\nu) = 0.0030 \times 0.34 = \mathbf{+0.00102}$ ($+0.102\%$, légère augmentation de volume).
>    - $w_{el} = \dfrac{1}{2}\sigma_z\varepsilon_z = \dfrac{1}{2}(210 \times 10^6\text{ Pa})(0.0030) = 315\,000\text{ J/m}^3 = \mathbf{315\text{ kJ/m}^3}$.

---

### Exercice 3 — Plasticité monocristalline : Loi de Schmid (S6) `[Niveau 1 : Fondamental]`
- [ ] Un monocristal de cuivre pur ($\tau_c = 0.65\text{ MPa}$) est tiré selon un axe faisant un angle $\phi = 35^\circ$ avec la normale au plan de glissement et $\lambda = 60^\circ$ avec la direction de glissement.
1. Calculer le facteur de Schmid $m$ et la contrainte de traction $\sigma_e$ déclenchant le glissement.
2. Comparer cette valeur à la limite d'élasticité estimée d'un cuivre polycristallin pur ($\sigma_e \approx 3\tau_c$). Pourquoi le polycristal est-il plus résistant ?

> [!success]- Correction détaillée — Exercice 3
> 1. **Monocristal** :
>    $$m = \cos 35^\circ \cos 60^\circ = 0.8192 \times 0.500 = \mathbf{0.4096}$$
>    $$\sigma_{e,\text{mono}} = \frac{\tau_c}{m} = \frac{0.65}{0.4096} \approx \mathbf{1.59\text{ MPa}}$$
> 2. **Polycristal** : $\sigma_{e,\text{poly}} \approx 3\tau_c = 3 \times 0.65 = \mathbf{1.95\text{ MPa}}$.
>    Dans un polycristal, les grains ont des orientations variées (facteur de Schmid moyen plus faible) et doivent déformer de façon compatible à travers les **joints de grains**, qui bloquent les dislocations.

---

### Exercice 4 — Durcissement par affinement des grains (Hall-Petch) & Dureté Vickers (S6) `[Niveau 2 : Série / Examen]`
- [ ] Deux échantillons d'un même acier doux ont les limites d'élasticité suivantes :
- Taille de grain $d_1 = 100\;\mu\text{m} \implies \sigma_{e1} = 220\text{ MPa}$,
- Taille de grain $d_2 = 25\;\mu\text{m} \implies \sigma_{e2} = 300\text{ MPa}$.
1. Déterminer les constantes de Hall-Petch $\sigma_0$ (en $\text{MPa}$) et $k_y$ (en $\text{MPa}\cdot\text{m}^{1/2}$).
2. Quelle taille de grain $d_3$ faut-il viser pour atteindre $\sigma_{e3} = 460\text{ MPa}$ ?
3. Estimer la dureté Vickers $HV$ (en $\text{kgf/mm}^2$) attendue pour cet acier à $460\text{ MPa}$. Quel est l'avantage unique de ce durcissement par rapport à l'écrouissage ?

> [!tip]- Indice
> Passe $d_1 = 10^{-4}\text{ m}$ et $d_2 = 2.5 \times 10^{-5}\text{ m}$ : leurs inverses de racines carrées sont des nombres ronds ($100$ et $200\text{ m}^{-1/2}$) !

> [!success]- Correction détaillée — Exercice 4
> 1. **Paramètres Hall-Petch** ($\sigma_e = \sigma_0 + k_y d^{-1/2}$) :
>    - $d_1^{-1/2} = (10^{-4})^{-1/2} = 100\text{ m}^{-1/2}$ ; $d_2^{-1/2} = (2.5 \times 10^{-5})^{-1/2} = 200\text{ m}^{-1/2}$.
>    - Pente : $k_y = \dfrac{300 - 220}{200 - 100} = \mathbf{0.80\text{ MPa}\cdot\text{m}^{1/2}}$.
>    - Ordonnée à l'origine : $\sigma_0 = 220 - 0.80 \times 100 = \mathbf{140\text{ MPa}}$.
> 2. **Grain cible $d_3$** :
>    $$d_3^{-1/2} = \frac{460 - 140}{0.80} = 400\text{ m}^{-1/2} \implies d_3 = \frac{1}{400^2} = 6.25 \times 10^{-6}\text{ m} = \mathbf{6.25\;\mu\text{m}}$$
> 3. **Dureté Vickers & Avantage** :
>    $$H_{\text{[MPa]}} \approx 3\sigma_e = 1380\text{ MPa} \implies HV \approx \frac{1380}{10} \approx \mathbf{138\text{ HV}}$$
>    L'affinement des grains est l'**unique mécanisme de durcissement** qui augmente simultanément la limite d'élasticité $\sigma_e$ **ET** la ténacité $K_{Ic}$ !

---

### Exercice 5 — Mécanique de la Rupture : $K_{Ic}$, $G_c$ et Zone Plastique (S7.1) `[Niveau 2 : Série / Examen]`
- [ ] Une plaque en alliage de titane ($K_{Ic} = 60\text{ MPa}\cdot\text{m}^{1/2}$, $\sigma_e = 900\text{ MPa}$, $E = 115\text{ GPa}$) est soumise en service à une contrainte nominale $\sigma = 450\text{ MPa}$.
1. Quelle est la longueur critique $a_c$ (en $\text{mm}$) d'une **fissure débouchante de surface** ($Y = 1.12$) provoquant la rupture brutale ?
2. Calculer le taux critique de restitution d'énergie $G_c$ (en $\text{kJ/m}^2$). Est-il dominé par l'énergie de surface $2\gamma_s \approx 4\text{ J/m}^2$ ou par le travail plastique $G_p$ ?
3. Calculer le rayon de la zone plastique $r_{p,c}$ en fond de fissure à la rupture.

> [!tip]- Indice
> Pour $G_c = \frac{K_{Ic}^2}{E}$, convertis $K_{Ic} = 60 \times 10^6\text{ Pa}\cdot\text{m}^{1/2}$ et $E = 115 \times 10^9\text{ Pa}$ !

> [!success]- Correction détaillée — Exercice 5
> 1. **Taille critique de fissure de surface** :
>    $$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2 = \frac{1}{\pi}\left(\frac{60}{1.12 \times 450}\right)^2 = \frac{1}{\pi}(0.1190)^2 \approx 0.00451\text{ m} = \mathbf{4.51\text{ mm}}$$
> 2. **Énergie critique de rupture $G_c$** :
>    $$G_c = \frac{K_{Ic}^2}{E} = \frac{(60 \times 10^6)^2}{115 \times 10^9} \approx 31\,304\text{ J/m}^2 = \mathbf{31.3\text{ kJ/m}^2}$$
>    $G_c \gg 2\gamma_s$ ($\sim 4\text{ J/m}^2$) : presque $100\%$ de l'énergie est dissipée par la **déformation plastique locale** $G_p$ en fond de fissure !
> 3. **Rayon de la zone plastique** :
>    $$r_{p,c} \approx \frac{1}{2\pi}\left(\frac{K_{Ic}}{\sigma_e}\right)^2 = \frac{1}{2\pi}\left(\frac{60}{900}\right)^2 \approx 7.07 \times 10^{-4}\text{ m} = \mathbf{0.71\text{ mm}}$$

---

### Exercice 6 — Fatigue : Goodman, Palmgren-Miner & Loi de Paris (S7.2) `[Niveau 3 : Défi EPFL]`
- [ ] 1. **Goodman** : Un acier a $R_m = 800\text{ MPa}$ et une limite d'endurance (en alterné symétrique $\sigma_{\text{moy}} = 0$) de $\sigma_D = 360\text{ MPa}$. Une pièce subit un chargement cyclique entre $\sigma_{\min} = 100\text{ MPa}$ et $\sigma_{\max} = 500\text{ MPa}$. Calculer $\sigma_{\text{moy}}$, $\sigma_a$ et $R$. D'après le critère de Goodman, la durée de vie est-elle infinie ?
2. **Palmgren-Miner** : Une autre pièce subit successivement $3 \times 10^5$ cycles à un niveau où $N_{f1} = 10^6$ cycles, puis $4 \times 10^5$ cycles à un niveau où $N_{f2} = 8 \times 10^5$ cycles. Combien de cycles $n_3$ peut-elle encore supporter à un niveau où $N_{f3} = 2 \times 10^5$ cycles ?
3. **Loi de Paris (avec piège $\sigma_{\min} < 0$)** : Une pièce ($K_{Ic} = 70\text{ MPa}\cdot\text{m}^{1/2}$, $A = 10^{-11}\text{ m}\cdot\text{cycle}^{-1}\cdot(\text{MPa}\cdot\text{m}^{1/2})^{-3}$, $m = 3$) présente une fissure de surface initiale $a_0 = 1.0\text{ mm}$ ($Y = 1.12$) et est soumise à un cycle de contrainte entre $\sigma_{\min} = -50\text{ MPa}$ et $\sigma_{\max} = +250\text{ MPa}$. Calculer $a_c$ et le nombre de cycles à rupture $N_f$.

> [!tip]- Indice
> Attention au piège de la question 3 : $\sigma_{\min} = -50\text{ MPa} < 0$ (compression) referme la fissure ! On utilise $\Delta\sigma_{\text{eff}} = \sigma_{\max} = 250\text{ MPa}$, et non $300\text{ MPa}$ !

> [!success]- Correction détaillée — Exercice 6
> 1. **Goodman** :
>    - $\sigma_{\text{moy}} = \dfrac{500 + 100}{2} = \mathbf{300\text{ MPa}}$, $\sigma_a = \dfrac{500 - 100}{2} = \mathbf{200\text{ MPa}}$, $R = \dfrac{100}{500} = \mathbf{0.2}$.
>    - Amplitude admissible selon Goodman :
>      $$\sigma_{a,\text{adm}} = \sigma_D\left(1 - \frac{\sigma_{\text{moy}}}{R_m}\right) = 360\left(1 - \frac{300}{800}\right) = 360 \times 0.625 = \mathbf{225\text{ MPa}}$$
>    - Comme $\sigma_a = 200\text{ MPa} < 225\text{ MPa}$, la pièce a une **durée de vie théoriquement infinie** !
> 2. **Palmgren-Miner** :
>    $$\frac{3\times 10^5}{10^6} + \frac{4\times 10^5}{8\times 10^5} + \frac{n_3}{2\times 10^5} = 1 \implies 0.3 + 0.5 + \frac{n_3}{2\times 10^5} = 1 \implies n_3 = 0.2 \times 2\times 10^5 = \mathbf{40\,000\text{ cycles}}$$
> 3. **Loi de Paris** :
>    - Taille critique : $a_c = \dfrac{1}{\pi}\left(\dfrac{70}{1.12 \times 250}\right)^2 \approx 0.01989\text{ m} = \mathbf{19.89\text{ mm}}$.
>    - Comme $\sigma_{\min} < 0$, $\Delta\sigma_{\text{eff}} = \sigma_{\max} = 250\text{ MPa}$. Avec $m = 3$ ($1 - m/2 = -0.5$ et $m/2 - 1 = 0.5$) :
>      $$N_f = \frac{a_0^{-1/2} - a_c^{-1/2}}{0.5 \cdot A \cdot (Y \Delta\sigma_{\text{eff}}\sqrt{\pi})^3} = \frac{(0.001)^{-1/2} - (0.01989)^{-1/2}}{0.5 \times 10^{-11} \times (1.12 \times 250 \times \sqrt{\pi})^3}$$
>      $$N_f = \frac{31.623 - 7.090}{0.5 \times 10^{-11} \times (496.3)^3} = \frac{24.533}{6.112 \times 10^{-4}} \approx \mathbf{40\,140\text{ cycles}}$$

---

### Exercice 7 — Étude de cas : Choix d'un matériau pour réservoir sous pression (Critère LBB, S8.1) `[Niveau 3 : Défi EPFL]`
- [ ] On conçoit un réservoir cylindrique à paroi mince de rayon $R = 0.5\text{ m}$ soumis à une pression interne $p = 10\text{ MPa}$, dimensionné à la limite d'élasticité ($e = \dfrac{pR}{\sigma_e}$). On compare $3$ candidats :

| Matériau | $\sigma_e$ (MPa) | $K_{Ic}$ ($\text{MPa}\cdot\text{m}^{1/2}$) | $\rho$ ($\text{g/cm}^3$) |
| :--- | :---: | :---: | :---: |
| **A : Acier très dur** | $1400$ | $45$ | $7.8$ |
| **B : Acier tenace** | $700$ | $120$ | $7.8$ |
| **C : Alliage de Titane** | $850$ | $90$ | $4.5$ |

1. Pour chaque matériau, calculer l'épaisseur minimale $e$, la longueur critique $a_c$ d'une fissure traversante ($Y = 1$) à $\sigma = \sigma_e$, l'indice LBB ($K_{Ic}^2 / \sigma_e$) et la résistance spécifique ($\sigma_e / \rho$).
2. Quel matériau minimise la masse ? Lequel (ou lesquels) vérifie(nt) la condition de sécurité **Fuite avant Rupture** ($a_c \ge e$) ? Conclure !

> [!success]- Correction détaillée — Exercice 7
> 1. **Tableau comparatif** ($pR = 10 \times 0.5 = 5\text{ MPa}\cdot\text{m}$, $a_c = \frac{1}{\pi}(K_{Ic}/\sigma_e)^2$) :
>
> | Matériau | $e = \frac{pR}{\sigma_e}$ (mm) | $a_c$ (mm) | LBB ($a_c \ge e$) ? | Indice LBB $\frac{K_{Ic}^2}{\sigma_e}$ | $\frac{\sigma_e}{\rho}$ |
> | :--- | :---: | :---: | :---: | :---: | :---: |
> | **A : Acier très dur** | $3.57$ | $0.33$ | **NON** (explose !) | $1.45$ | $179.5$ |
> | **B : Acier tenace** | $7.14$ | $9.35$ | **OUI** | **$20.57$** | $89.7$ |
> | **C : Alliage de Ti** | $5.88$ | $3.57$ | **NON** | $9.53$ | **$188.9$** |
>
> 2. **Conclusion d'ingénieur** :
>    - L'**alliage de titane C** minimise la masse (plus grand $\sigma_e / \rho = 188.9$), mais à la limite d'élasticité il **échoue au critère LBB** ($a_c = 3.57\text{ mm} < e = 5.88\text{ mm}$).
>    - L'**acier très dur A** est extrêmement dangereux ($a_c = 0.33\text{ mm} \ll e$) : une micro-rayure le fait exploser !
>    - Seul l'**acier tenace B** vérifie **Fuite avant Rupture** ($a_c = 9.35\text{ mm} > e = 7.14\text{ mm}$), car il maximise l'indice $K_{Ic}^2 / \sigma_e$. *(Pour utiliser le titane C en toute sécurité LBB, il faudrait imposer un coefficient de sécurité $S > 1$ pour diminuer $\sigma$ en service.)*

---

### Exercice 8 — Thermodynamique : 1ᵉʳ Principe, Loi de Hess & Énergies de liaison (S8.2) `[Niveau 2 : Série / Examen]`
- [ ] On considère la combustion complète d'$1\text{ mol}$ de méthane gazeux à $298\text{ K}$ et $1\text{ bar}$ :
$$\text{CH}_{4(g)} + 2\,\text{O}_{2(g)} \longrightarrow \text{CO}_{2(g)} + 2\,\text{H}_2\text{O}_{(g)}$$
Données :
- Enthalpies standard de formation $\Delta_f H^\circ$ ($\text{kJ/mol}$) : $\text{CH}_{4(g)} = -74.8$ ; $\text{CO}_{2(g)} = -393.5$ ; $\text{H}_2\text{O}_{(g)} = -241.8$ ; $\text{H}_2\text{O}_{(l)} = -285.8$.
- Énergies moyennes de liaison $E_L$ ($\text{kJ/mol}$) : $\text{C}-\text{H} = 413$ ; $\text{O}=\text{O} = 498$ ; $\text{C}=\text{O} = 799$ ; $\text{O}-\text{H} = 463$.

1. Calculer l'enthalpie standard de réaction $\Delta_r H^\circ$ (eau gazeuse) par la **Loi de Hess**. La réaction est-elle exothermique ou endothermique ?
2. Estimer cette même enthalpie $\Delta_r H^\circ$ uniquement à partir des **énergies de liaison $E_L$** et comparer au résultat exact.
3. Que devient $\Delta_r H^\circ$ si l'eau produite est **liquide** ($\text{H}_2\text{O}_{(l)}$) ? Expliquer physiquement la différence.

> [!tip]- Indice
> Attention aux deux pièges classiques : $\Delta_f H^\circ(\text{O}_{2(g)}) = 0$, et l'ordre de soustraction s'inverse entre Hess ($\text{Produits} - \text{Réactifs}$) et les énergies de liaison ($\text{Liaisons rompues} - \text{Liaisons formées}$) !

> [!success]- Correction détaillée — Exercice 8
> 1. **Loi de Hess (eau gazeuse)** ($\Delta_f H^\circ(\text{O}_{2(g)}) = 0$) :
>    $$\Delta_r H^\circ = \big[-393.5 + 2(-241.8)\big] - \big[-74.8 + 2(0)\big] = -877.1 + 74.8 = \mathbf{-802.3\text{ kJ/mol}}$$
>    Comme $\Delta_r H^\circ < 0$, la réaction est fortement **exothermique** (elle libère $802.3\text{ kJ}$ par mole de méthane brûlé à pression constante).
> 2. **Estimation par énergies de liaison** :
>    - Liaisons **rompues** (réactifs : $4$ liaisons $\text{C}-\text{H}$ + $2$ liaisons $\text{O}=\text{O}$) :
>      $$4(413) + 2(498) = 1652 + 996 = 2648\text{ kJ/mol}$$
>    - Liaisons **formées** (produits : $2$ liaisons $\text{C}=\text{O}$ dans $\text{CO}_2$ + $4$ liaisons $\text{O}-\text{H}$ dans $2\text{ H}_2\text{O}$) :
>      $$2(799) + 4(463) = 1598 + 1852 = 3450\text{ kJ/mol}$$
>    - Bilan : $\Delta_r H^\circ \approx 2648 - 3450 = \mathbf{-802\text{ kJ/mol}}$ (remarquablement proche de $-802.3\text{ kJ/mol}$ !).
> 3. **Eau liquide** :
>    $$\Delta_r H^\circ_{(l)} = \big[-393.5 + 2(-285.8)\big] - (-74.8) = \mathbf{-890.3\text{ kJ/mol}}$$
>    La réaction libère $88.0\text{ kJ/mol}$ de chaleur supplémentaire, qui correspond exactement à l'enthalpie de **condensation** (formation des ponts hydrogène entre molécules d'eau liquide : $2 \times 44.0\text{ kJ/mol}$) !
