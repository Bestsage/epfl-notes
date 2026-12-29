---
title: "Module 11 — Mécanique façon examen : traction, rupture, fatigue"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "5-8"
planning: "2027-01-19"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_10_Thermique|← Module 10]] · [[Index_Examens_Complements|Examens →]]

# Module 11 — Mécanique façon examen : traction, rupture, fatigue

**Au planning :** mar. 19 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch05_Elasticite]], [[Ch06_Plasticite_Durete_Usure]], [[Ch07_Tenacite_Fatigue]], modules 4 et 5

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Lire une courbe de traction | À fond |
| 2 | Tiges en alu | À fond |
| 3 | Tube sous pression et Goodman | À fond |
| 4 | Courbe de Wöhler et Miner | À fond |
| 5 | Barre comprimée sur quatre faces | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!tip] Raccourci
> Ce module remplace les exercices longs des modules 4 et 5 si tu manques de temps : ce sont exactement les questions posées.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_courbe_traction_ecrouissage.png|760]]
>
> ![[mse101_gal_rupture_fatigue.png|760]]

**1.** Une force de 1000 N sur une section de 10 mm². Contrainte ? Et déformation élastique si $E=200$ GPa ?

> [!success]- Réponse 1
> $\sigma=\mathbf{100\ MPa}$, $\varepsilon=\frac{100}{200\,000}=\mathbf{0.05\ \%}$.
>
> *Rappel.* $\sigma=\frac FS$, $\varepsilon=\frac{\Delta l}{l}=\frac\sigma E$. Pratique : 1 N/mm² = 1 MPa.

**2.** Différence entre limite d'élasticité $\sigma_e$ et résistance maximale $\sigma_m$ ?

> [!success]- Réponse 2
> Au-delà de $\sigma_e$, la déformation devient permanente. $\sigma_m$ est la contrainte maximale supportée.
>
> *Rappel.* $\sigma_{0.2}$ est la limite d'élasticité mesurée à 0.2 % de déformation permanente.

**3.** On tire une barre dans sa longueur. Que devient sa largeur ?

> [!success]- Réponse 3
> Elle **diminue** : $\varepsilon_{lat}=-\nu\varepsilon$.
>
> *Rappel.* $\nu$ est le coefficient de Poisson, environ 0.3 pour un métal. Avec plusieurs contraintes, on additionne les effets.

**4.** Fissure de surface de 1 mm sous 100 MPa. Valeur de $K$ ?

> [!success]- Réponse 4
> $K=100\sqrt{\pi\cdot10^{-3}}=\mathbf{5.6\ MPa\sqrt m}$.
>
> *Rappel.* $K=\sigma\sqrt{\pi l}$ avec $l$ en **mètres**. Rupture brutale si $K\ge K_{1c}$, la ténacité du matériau.

**5.** Une contrainte varie entre 20 et 100 MPa. Moyenne et amplitude ?

> [!success]- Réponse 5
> $\sigma_{moy}=\mathbf{60}$ MPa, $\sigma_a=\mathbf{40}$ MPa.
>
> *Rappel.* L'amplitude est la **moitié** de l'écart. En fatigue, on peut casser sous $\sigma_e$ ; la courbe de Wöhler donne le nombre de cycles à rupture.

---

### Exercice 1 — Lire une courbe de traction `[Examen 2022 Q7]`
- [ ] ![[mse101_sc11_traction_pp.png|430]]

Polypropylène. a) $E$, limite d'élasticité, résistance maximale, ductilité. b) Énergie dissipée après une charge à 20 MPa. c) Déformation résiduelle après une charge à 35 MPa. d) À 50 °C, se déforme-t-il plus ou moins ?

> [!tip]- Indice
> La décharge est **toujours** parallèle à la partie élastique.

> [!success]- Correction détaillée — Exercice 1
> a) $E\approx\mathbf{700\ MPa}$, $\sigma_{0.5}\approx\mathbf{25\ MPa}$, $\sigma_m\approx\mathbf{41\ MPa}$, $\varepsilon_R\approx\mathbf{28\ \%}$ (on retire la partie élastique).
>
> b) **0** : on reste élastique. c) $\varepsilon-\frac\sigma E$ : environ **18 à 20 %** selon la lecture (corrigé : 18). d) Plus : $E$ et $\sigma_e$ d'un polymère baissent avec $T$.

> [!abstract]- Théorie brute (Rappel de cours) — Traction
> Élastique : $\sigma=E\varepsilon$, énergie restituée $w=\frac{\sigma^2}{2E}$ [J/m³], $W=wV$. Résiduelle : $\varepsilon_{res}=\varepsilon-\frac\sigma E$. $1\text{ MPa}\cdot\text{mm}^2=1$ N.

---

### Exercice 2 — Tiges en alu `[Examen 2023 Q6]`
- [ ] Une plateforme de 100 kg pend à 4 tiges de 1 m, section $1\times1$ mm. Alliage « peak-aged » : $E=70$ GPa, $\sigma_{0.2}=390$ MPa, $\sigma_m=440$ MPa.
  a) Contrainte dans une tige ($g=10$). b) Section minimale pour rester à 350 MPa, et allongement. c) Énergie restituée en relâchant une tige depuis 300 MPa.
  d) Fissure de surface de 500 µm, $K_{1c}=27$ MPa·√m : contrainte critique ? e) Pourquoi le traitement thermique change-t-il les propriétés ?

> [!tip]- Indice
> d) $K=\sigma\sqrt{\pi l}$, avec $l$ en **mètres**.

> [!success]- Correction détaillée — Exercice 2
> a) $\frac{250}{1}=\mathbf{250\ MPa}$. b) $S=\frac{250}{350}=\mathbf{0.71\ mm^2}$, $\Delta l=\frac{350}{70000}\cdot1=\mathbf{5\ mm}$.
>
> c) $w=\frac{300^2}{2\cdot70000}=0.64$ MJ/m³, $W=0.64\cdot10^6\cdot10^{-6}=\mathbf{0.64\ J}$ (le corrigé lit 0.5 % sur le graphe et trouve 0.75 J).
>
> d) $\sigma_c=\frac{27}{\sqrt{\pi\cdot5\cdot10^{-4}}}=\mathbf{681\ MPa}$, au-dessus de $\sigma_m$ : la fissure n'est pas le danger ici.
>
> e) Mise en solution : plus d'atomes en solution, moins de précipités, donc mou et ductile. Vieillissement : des **précipités** se forment et bloquent les dislocations, $\sigma_e$ monte et la ductilité baisse.

---

### Exercice 3 — Tube sous pression et Goodman `[Examen 2022 Q6]`
- [ ] Tube de rayon $R$, paroi $t\ll R$, surpression $\Delta P$.
  a) Montrer $\sigma=\Delta P\frac Rt$. b) $\sigma=20$ MPa, fissure de 300 µm, $K_{1c}=4$ MPa·√m : faut-il changer le tube ?
  c) $\sigma$ varie entre 0 et 20 MPa. À moyenne nulle, l'amplitude à rupture est de 40 MPa (1 cycle), 20 MPa ($10^5$ cycles) et 16 MPa (endurance). Corriger ces trois valeurs. Risque de fatigue ?

> [!tip]- Indice
> a) Équilibre d'un petit secteur d'angle $2\theta$ : $\Delta P\cdot2R\theta L=2F\sin\theta$.

> [!success]- Correction détaillée — Exercice 3
> a) $F=\Delta P\,LR$ et $\sigma=\frac F{Lt}=\Delta P\frac Rt$.
>
> b) $K=20\sqrt{\pi\cdot3\cdot10^{-4}}=\mathbf{0.61}<4$ : **non**.
>
> c) $\sigma_{moy}=\sigma_a=10$ MPa. Goodman : facteur $1-\frac{10}{40}=0.75$, donc **30, 15 et 12 MPa**. L'amplitude réelle (10) est sous l'endurance (12) : pas de risque.

> [!abstract]- Théorie brute (Rappel de cours) — Rupture et fatigue
> $K_1=\sigma\sqrt{\pi l}$, rupture si $K_1\ge K_{1c}$. Goodman : $\sigma_a(\sigma_{moy})=\sigma_a(0)\left(1-\frac{\sigma_{moy}}{\sigma_m}\right)$. Miner : $\sum\frac{n_i}{N_i}=1$. Cycle : $\sigma_{moy}=\frac{\sigma_{max}+\sigma_{min}}2$, $\sigma_a=\frac{\sigma_{max}-\sigma_{min}}2$.

---

### Exercice 4 — Courbe de Wöhler et Miner `[Examen 2023 Q7]`
- [ ] ![[mse101_sc11_courbe_fatigue.png|460]]

  a) Endurance et résistance maximale. b) $10^5$ cycles à 40 MPa : endommagement ? c) Combien de cycles ensuite à 60 MPa ? d) Amplitude admissible pour $10^6$ cycles avec $\sigma_{moy}=50$ MPa ?

> [!tip]- Indice
> La résistance maximale se lit à 1 cycle.

> [!success]- Correction détaillée — Exercice 4
> a) $\sigma_{end}\approx\mathbf{35\ MPa}$ (vers $10^7$ cycles), $\sigma_m\approx\mathbf{110\ MPa}$.
>
> b) $N(40)\approx10^6$ : $\mathbf{10\ \%}$. c) $N(60)\approx10^3$ : $\frac n{10^3}+0.1=1$, $\mathbf{n=900}$.
>
> d) $40\left(1-\frac{50}{110}\right)=\mathbf{21.8\ MPa}$.

---

### Exercice 5 — Barre comprimée sur quatre faces `[Examen 2022 Q8]`
- [ ] Barre $a\times a\times L$, comprimée par $-\sigma$ sur ses quatre faces latérales ($x$ et $y$). Nouvelles dimensions au premier ordre ($E$, $\nu$) ?

> [!tip]- Indice
> Additionne les effets de chaque contrainte.

> [!success]- Correction détaillée — Exercice 5
> $\varepsilon_x=\varepsilon_y=-\frac\sigma E+\nu\frac\sigma E$, $\varepsilon_z=+2\nu\frac\sigma E$ :
> $$a'=a\left(1-(1-\nu)\frac\sigma E\right),\qquad L'=L\left(1+2\nu\frac\sigma E\right)$$
> La barre s'allonge et s'amincit. Contrôle : $\nu=\frac12$ donne un volume constant.
