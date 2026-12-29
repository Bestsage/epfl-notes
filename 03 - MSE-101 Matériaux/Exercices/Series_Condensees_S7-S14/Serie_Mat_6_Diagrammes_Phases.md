---
title: "Module 6 — Diagrammes de phases"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "12"
planning: "2026-12-28"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_5_Plasticite_Durcissement|← Module 5]] · [[Serie_Mat_7_Piles_Redox|Module 7 →]]

# Module 6 — Diagrammes de phases

**Au planning :** lun. 28 déc. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch12_Diagrammes_Phases]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Nommer un invariant en 5 secondes | Rapide |
| 2 | Fer–tungstène | À fond |
| 3 | Lithium–étain | À fond |
| 4 | Vrai / Faux | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Une question à chaque examen (9 à 13 points)
> Toujours les mêmes gestes : lire une température, nommer un invariant, donner une formule, convertir at% ↔ %pds, appliquer les leviers. C'est le thème le plus mécanique du cours : on commence par lui.

> [!info] Annales réservées
> Les modules 6 à 11 utilisent les examens **2022 et 2023**. Les sujets **2024, 2025 et 2026** restent intacts pour la dernière semaine : ne les ouvre pas avant.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_sc6_theorie_lecture.png|760]]
>
> - **À gauche.** Au-dessus du liquidus, tout est liquide ; sous le solidus, tout est solide. Entre les deux, on trace l'horizontale à la température $T$ : elle touche le solidus en $x_S$ (composition du solide) et le liquidus en $x_L$ (composition du liquide).
> - **À droite.** Pour savoir ce que contient une zone blanche, regarde les deux zones colorées qu'on touche en partant à l'horizontale, à gauche et à droite.

**1.** Sur un diagramme binaire, que veulent dire *liquidus* et *solidus* ?

> [!success]- Réponse 1
> Au-dessus du liquidus : tout est liquide. En dessous du solidus : tout est solide. Entre les deux : liquide + solide.
>
> *Rappel.* Un corps pur fond à une seule température ; un alliage fond en général sur un intervalle, d'où les deux courbes.

**2.** Tu es dans une zone à deux phases, à une température donnée. Comment trouver la composition de chaque phase ?

> [!success]- Réponse 2
> On trace l'horizontale à cette température : ses deux extrémités, sur les bords de la zone, donnent les deux compositions.
>
> *Rappel.* La composition globale $x_0$ ne donne pas la composition des phases. Elle sert seulement à calculer leurs proportions.

**3.** Alliage $x_0=0.30$, avec un solide à $x_S=0.20$ et un liquide à $x_L=0.60$. Fraction de liquide ?

> [!success]- Réponse 3
> $f_{liq}=\frac{0.30-0.20}{0.60-0.20}=\mathbf{25\ \%}$.
>
> *Rappel.* Règle des leviers : le bras **opposé** divisé par la longueur totale. Contrôle : $x_0$ est proche du solide, donc il y a surtout du solide.

**4.** Alliage à 50 at% de B, avec $M_A=50$ et $M_B=150$ g/mol. Pourcentage en poids de B ?

> [!success]- Réponse 4
> $\frac{0.5\cdot150}{0.5\cdot150+0.5\cdot50}=\mathbf{75\ \%pds}$.
>
> *Rappel.* Imagine une mole d'alliage : convertis chaque part en grammes, puis divise par la masse totale.

**5.** À quoi reconnaît-on un invariant sur le dessin, et combien de phases y coexistent ?

> [!success]- Réponse 5
> Une ligne **horizontale**, où **3 phases** coexistent.
>
> *Rappel.* À pression fixée, $V=1+N_C-N_P$. Avec 2 constituants et 3 phases, $V=0$ : température et compositions sont imposées.

---

### Exercice 1 — Nommer un invariant en 5 secondes `[Méthode]`
- [ ] Pour chaque transformation **au refroidissement**, donner le nom : a) $L\to\alpha+\beta$, b) $\gamma\to\alpha+\beta$, c) $L+\alpha\to\beta$, d) $\alpha+\beta\to\gamma$.

> [!tip]- Indice
> « -ique » : il y a du liquide. « -oïde » : que du solide. « Eutec- » : une phase se sépare en deux. « Péritec- » : deux phases en font une.

> [!success]- Correction détaillée — Exercice 1
> a) **Eutectique.** b) **Eutectoïde.** c) **Péritectique.** d) **Péritectoïde.**
>
> Sur le dessin : au-dessus de la ligne horizontale, un « V » qui pointe **vers le bas** sur la ligne = eutec-. Une phase qui **s'arrête** sous la ligne (pointe vers le haut) = péritec-.

> [!abstract]- Théorie brute (Rappel de cours) — Lecture d'un diagramme binaire
> ![[mse101_sc6_theorie_invariants.png|760]]
>
> - Variance à pression fixée : $V=1+N_C-N_P$. Invariant : 3 phases, $V=0$.
> - Leviers en composition $x$ : $f_{sol}=\dfrac{x_L-x_0}{x_L-x_S}$, $f_{liq}=\dfrac{x_0-x_S}{x_L-x_S}$ : le bras **opposé** sur la longueur totale.
> - Conversion : $C_B=\dfrac{x_BM_B}{x_BM_B+(1-x_B)M_A}$ et $x_B=\dfrac{C_B/M_B}{C_B/M_B+(1-C_B)/M_A}$.
> - Les leviers donnent une fraction **molaire** sur un axe at%, **massique** sur un axe %pds.

---

### Exercice 2 — Fer–tungstène `[Examen 2022 Q9]`
- [ ] ![[mse101_sc6_diagramme_fe_w.png|560]]

  a) Localiser et nommer les invariants. b) Quelles sont les zones biphasées $(L+\mu)$ et $(La+\delta)$ ?
  c) $x_W(La)=0.33$ : formule ? d) Composition massique d'un alliage à 50 at% W ($M_{Fe}=56$, $M_W=184$).
  e) Fraction de liquide d'un alliage à 60 at% W à 2500 K.

> [!tip]- Indice
> Il n'y a pas forcément un invariant de chaque type. Pour e), trace l'horizontale à 2500 K et lis les deux extrémités.

> [!success]- Correction détaillée — Exercice 2
> a) De haut en bas : $\approx1910$ K **péritectique** ($L+W\to\mu$) ; $\approx1820$ K **péritectique** ($L+\mu\to\delta$) ; $\approx1340$ K **péritectoïde** ($\delta+\mu\to La$) ; $\approx380$ K **eutectoïde** ($La\to Fe+\mu$). **Aucun eutectique.**
>
> b) $(L+\mu)$ : la bande étroite entre 1820 et 1910 K, de $x\approx0.11$–$0.15$ à $\mu$. $(La+\delta)$ : sous 1340 K, entre la phase cc du fer et la ligne $x=0.33$.
>
> c) $x_W=\frac13$ : $\mathbf{Fe_2W}$.
>
> d) $C_W=\frac{0.5\cdot184}{0.5\cdot184+0.5\cdot56}=\mathbf{76.7\ \%pds}$.
>
> e) Lecture : $x_L\approx0.30$, $x_S\approx0.95$. $f_{liq}=\frac{0.95-0.60}{0.95-0.30}=\mathbf{54\ \%}$.

---

### Exercice 3 — Lithium–étain `[Examen 2023 Q9]`
- [ ] ![[mse101_sc6_diagramme_li_sn.png|600]]

  a) Li est cubique centré, $a=3.5$ Å, $M=6.94$ g/mol : volume de maille et masse volumique.
  b) Nature des invariants à 749, 514, 320 et 203 °C.
  c) %pds d'étain dans l'alliage à 50 at% ($M_{Sn}=118.71$).
  d) Fraction de liquide à 70 at% Sn et 400 °C.

> [!tip]- Indice
> b) Pour chaque ligne, demande-toi ce qu'il y a **au-dessus** : un seul liquide, ou liquide + solide ?

> [!success]- Correction détaillée — Exercice 3
> a) $V=a^3=4.29\cdot10^{-29}$ m³, 2 atomes par maille : $\rho=\frac{2\cdot6.94\cdot10^{-3}}{6.022\cdot10^{23}\cdot4.29\cdot10^{-29}}=\mathbf{537\ kg/m^3}$ (table : 534).
>
> b) 749 °C **eutectique** ; 514 °C **péritectique** ; 320 °C **péritectique** ; 203 °C **eutectique**.
>
> c) $\frac{0.5\cdot118.71}{0.5\cdot118.71+0.5\cdot6.94}=\mathbf{94.5\ \%pds}$ (le corrigé tronque à 94.4).
>
> d) Lecture à 400 °C : solide LiSn $x_S=0.50$, liquide $x_L\approx0.76$. $f_{liq}=\frac{0.70-0.50}{0.76-0.50}=\mathbf{77\ \%}$.

---

### Exercice 4 — Vrai / Faux `[Série 12 Ex 1]`
- [ ]   1. Quel que soit le nombre de constituants, la solidification se fait à une seule température.
  2. Eau + sel à température ambiante : toujours une seule phase liquide.
  3. À l'équilibre, le potentiel chimique d'un constituant est le même dans toutes les phases.
  4. Deux constituants totalement miscibles solidifient entre les deux températures de fusion des corps purs.

> [!tip]- Indice
> Règle de Gibbs pour 1.

> [!success]- Correction détaillée — Exercice 4
> 1. **F** : binaire en zone $L+S$, $V=1+2-2=1$, donc un intervalle. 2. **F** : au-delà de la limite de solubilité il reste du sel solide. 3. **V** : c'est la condition d'équilibre. 4. **V**.
