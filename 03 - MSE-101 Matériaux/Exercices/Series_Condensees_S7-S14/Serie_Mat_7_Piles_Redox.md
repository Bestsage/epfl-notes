---
title: "Module 7 — Piles, redox & électrolyse"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "11-12"
planning: "2027-01-02"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_6_Diagrammes_Phases|← Module 6]] · [[Serie_Mat_8_Acide_Base|Module 8 →]]

# Module 7 — Piles, redox & électrolyse

**Au planning :** sam. 2 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch11_Redox_Electrochimie_Corrosion]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Pile Fe / H⁺ et pH | À fond |
| 2 | Pile rechargeable Ag–Cd | À fond |
| 3 | Équilibrer une réaction redox | À fond |
| 4 | Possible ou pas ? | Rapide |
| 5 | Dépôt de nickel par électrolyse | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Une question à chaque examen (6 à 10 points)
> Le scénario ne change pas : sens spontané, équation équilibrée, anode/cathode, f.e.m. standard, Nernst.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_gal_pile.png|760]]
>
> ![[mse101_gal_corrosion.png|760]]

**1.** Un oxydant gagne ou perd des électrons ? Et que se passe-t-il à l'anode ?

> [!success]- Réponse 1
> L'oxydant **gagne** des électrons (il est réduit). À l'anode a lieu l'**oxydation**.
>
> *Rappel.* Oxydation = perte d'électrons, réduction = gain. Anode/oxydation (voyelles), cathode/réduction (consonnes).

**2.** Degré d'oxydation du soufre dans $H_2SO_4$ ?

> [!success]- Réponse 2
> $2\cdot(+1)+x+4\cdot(-2)=0$, donc $x=\mathbf{+VI}$.
>
> *Rappel.* En général H vaut $+$I et O vaut $-$II. La somme est égale à la charge totale ; un corps simple vaut 0.

**3.** $E^0(Cu^{2+}/Cu)=+0.34$ V et $E^0(Zn^{2+}/Zn)=-0.76$ V. Réaction spontanée et f.e.m. standard ?

> [!success]- Réponse 3
> $Zn+Cu^{2+}\to Zn^{2+}+Cu$, $\Delta E^0=0.34-(-0.76)=\mathbf{1.10\ V}$.
>
> *Rappel.* Le couple au plus grand $E^0$ prend les électrons (cathode). $\Delta E^0=E^0_{cath}-E^0_{an}$, positif si c'est spontané.

**4.** Quand la pile débite, $Q$ augmente. Que devient la f.e.m. ?

> [!success]- Réponse 4
> Elle **baisse**, jusqu'à 0 quand $Q=K$.
>
> *Rappel.* Nernst : $\Delta E=\Delta E^0-\frac{RT}{nF}\ln Q$, avec $n$ le nombre d'électrons échangés. Solides et solvant ne figurent pas dans $Q$.

**5.** Un courant de 2 A pendant 10 min : combien de moles de $Cu$ déposées à partir de $Cu^{2+}$ ?

> [!success]- Réponse 5
> $q=1200$ C, soit $\frac{1200}{96485}=0.0124$ mol d'électrons, donc $\mathbf{6.2\cdot10^{-3}}$ mol de Cu.
>
> *Rappel.* Faraday : $n=\frac{It}{zF}$, temps en **secondes**, $z$ = électrons par ion.

---

### Exercice 1 — Pile Fe / H⁺ et pH `[Examen 2023 Q5]`
- [ ] Couples $Fe^{2+}/Fe$ ($E^0=-0.45$ V) et $H^+/H_2$. Compartiment 1 : $[Fe^{2+}]=10^{-3}$ M. Compartiment 2 : $H_2$ à 1 bar, électrode de Pt, acide faible. 25 °C.
  a) Réaction spontanée et équation. b) f.e.m. standard. c) Anode, cathode.
  d) On mesure 0.33 V : trouver $Q$, puis $[H^+]$ et le pH.

> [!tip]- Indice
> d) Nernst à l'envers. Les solides et le gaz à 1 bar ont une activité de 1.

> [!success]- Correction détaillée — Exercice 1
> a) $E^0(H^+/H_2)=0>-0.45$ : $H^+$ oxyde le fer. $Fe+2H^+\to Fe^{2+}+H_2$, $n=2$ (Fe : 0 → +II ; H : +I → 0).
>
> b) $\Delta E^0=0-(-0.45)=\mathbf{0.45\ V}$.
>
> c) **Anode** : Fe (oxydation). **Cathode** : Pt (réduction de $H^+$).
>
> d) $\ln Q=\frac{nF(\Delta E^0-\Delta E)}{RT}=\frac{2\cdot96485\cdot0.12}{8.315\cdot298}=9.35$, $Q\approx1.15\cdot10^4$.
> $Q=\frac{[Fe^{2+}]}{[H^+]^2}\Rightarrow[H^+]=\sqrt{\frac{10^{-3}}{1.15\cdot10^4}}=2.95\cdot10^{-4}$ M, $\mathbf{pH=3.53}$.

> [!abstract]- Théorie brute (Rappel de cours) — Piles
> - Sens spontané : l'oxydant du couple au plus **grand** $E^0$ réagit avec le réducteur du plus petit.
> - **An**ode = **ox**ydation, **cat**hode = **réd**uction (voyelles ensemble, consonnes ensemble). $\Delta E^0=E^0_{cath}-E^0_{an}$.
> - Nernst : $\Delta E=\Delta E^0-\frac{RT}{nF}\ln Q$ ; $\Delta G=-nF\Delta E$. À l'équilibre $\Delta E=0$ et $Q=K$.
> - On ne multiplie **jamais** $E^0$ par un coefficient, mais $\Delta G$ oui.

---

### Exercice 2 — Pile rechargeable Ag–Cd `[Examen 2022 Q5]`
- [ ] $E^0(Ag^+/Ag)=+0.800$ V, $E^0(Cd^{2+}/Cd)=-0.403$ V, 25 °C, 100 mL par compartiment.
  a) Réaction, f.e.m. standard, anode et cathode.
  b) La pile est entièrement déchargée ($[Ag^+]=0$, $[Cd^{2+}]=4\cdot10^{-2}$ M). On recharge avec 0.5 A pendant 15 min. Moles formées et consommées, nouvelles concentrations, $Q$ et f.e.m.

> [!tip]- Indice
> Faraday : $n=\frac{It}{zF}$, avec $z=1$ pour l'argent et $z=2$ pour le cadmium.

> [!success]- Correction détaillée — Exercice 2
> a) $Cd+2Ag^+\to Cd^{2+}+2Ag$, $\Delta E^0=\mathbf{1.203\ V}$. Anode Cd, cathode Ag.
>
> b) $n_{Ag^+}=\frac{0.5\cdot900}{96485}=4.66\cdot10^{-3}$ mol, soit $[Ag^+]\approx0.046$ M.
> $n_{Cd^{2+}}=2.33\cdot10^{-3}$ mol consommées, $[Cd^{2+}]=0.040-0.023=0.017$ M.
> $Q=\frac{0.017}{0.046^2}\approx8.0$, $\Delta E=1.203-\frac{8.31\cdot298}{2\cdot96485}\ln8.0\approx\mathbf{1.18\ V}$ (le corrigé arrondit à 1.17).

---

### Exercice 3 — Équilibrer une réaction redox `[Séries 11 et 12]`
- [ ]   a) $MnO_4^-+Fe^{2+}+H^+\to Mn^{2+}+Fe^{3+}+H_2O$
  b) $NH_3+O_2\to NO+H_2O$
  c) $WO_3+H_2\to W+H_2O$

> [!tip]- Indice
> Demi-réactions : équilibre l'atome qui change, puis O avec $H_2O$, puis H avec $H^+$, puis la charge avec $e^-$.

> [!success]- Correction détaillée — Exercice 3
> a) $MnO_4^-+8H^++5e^-\to Mn^{2+}+4H_2O$ et $Fe^{2+}\to Fe^{3+}+e^-$ (×5) :
> $$\mathbf{MnO_4^-+5Fe^{2+}+8H^+\to Mn^{2+}+5Fe^{3+}+4H_2O}$$
> Contrôle des charges : $-1+10+8=+17$ et $2+15=+17$. Avec un seul $Fe^{2+}$, les atomes sont équilibrés mais pas les charges : c'est le piège.
>
> b) N : −III → +II (5 e⁻), O : 0 → −II (4 e⁻ par $O_2$) : $\mathbf{4NH_3+5O_2\to4NO+6H_2O}$.
>
> c) W : +VI → 0, H : 0 → +I : $\mathbf{WO_3+3H_2\to W+3H_2O}$.

---

### Exercice 4 — Possible ou pas ? `[Série 11 Ex 1 et 5]`
- [ ] Aux conditions standard :
  a) $Ca+Ni^{2+}\to Ca^{2+}+Ni$ ; b) $Sn^{2+}+2I^-\to I_2+Sn$ ; c) $Cu^++Fe^{3+}\to Fe^{2+}+Cu$.
  d) Degré d'oxydation de Ru dans $CaRuO_3$. e) V/F : une pile qui débite a $\Delta_rG>0$.
  f) V/F : on galvanise l'acier parce que le zinc est plus noble.
  Données : Ca −2.76, Ni −0.23, Sn −0.14, $I_2/I^-$ +0.54 V.

> [!tip]- Indice
> c) Compte les électrons avant de regarder les potentiels.

> [!success]- Correction détaillée — Exercice 4
> a) $\Delta E^0=-0.23+2.76=+2.53$ V : **oui**. b) $-0.14-0.54=-0.68$ V : **non**. c) **Impossible** : deux réductions, personne ne donne d'électron. d) $+2+x-6=0$ : **+IV**. e) **F** : $\Delta_rG<0$ et $\Delta E>0$. f) **F** : le zinc est **moins** noble, il s'oxyde à la place de l'acier (anode sacrificielle).

---

### Exercice 5 — Dépôt de nickel par électrolyse `[Série 12 Ex 3]`
- [ ] 15.0 A pendant 1 h dans une solution de $NiSO_4$. Rendement 60 % pour Ni, 40 % pour $H_2$. $M_{Ni}=58.7$, $\rho=8.9$ g/cm³, cathode de 32 cm².
  a) Masse de Ni. b) Volume de $H_2$ à 25 °C. c) Épaisseur du dépôt.

> [!tip]- Indice
> $q=It=54\,000$ C, et $z=2$ dans les deux cas.

> [!success]- Correction détaillée — Exercice 5
> a) $n=0.6\cdot\frac{54000}{2\cdot96485}=0.168$ mol, $m=\mathbf{9.86\ g}$.
>
> b) $n=0.4\cdot\frac{54000}{2\cdot96485}=0.112$ mol, $V=0.112\cdot22.4\cdot\frac{298}{273}=\mathbf{2.74\ L}$.
>
> c) $V=\frac{9.86}{8.9}=1.11$ cm³, $e=\frac{1.11}{32}=0.0346$ cm $\approx\mathbf{345\ \mu m}$.
