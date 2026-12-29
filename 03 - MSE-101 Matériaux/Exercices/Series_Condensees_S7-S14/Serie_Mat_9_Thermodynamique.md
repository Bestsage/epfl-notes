---
title: "Module 9 — Thermodynamique & équilibre chimique"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "8-10"
planning: "2027-01-08"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_8_Acide_Base|← Module 8]] · [[Serie_Mat_10_Thermique|Module 10 →]]

# Module 9 — Thermodynamique & équilibre chimique

**Au planning :** ven. 8 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch08_Fatigue_Dimensionnement_Thermo]], [[Ch09_Thermodynamique_Equilibre]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Décomposition du calcaire | À fond |
| 2 | Synthèse de l'acide nitrique | À fond |
| 3 | Ammoniac : K, température, pression | À fond |
| 4 | Tableau d'avancement | À fond |
| 5 | Combustion du glucose | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!warning] Les deux erreurs d'unités
> $\Delta S$ est en **J** et $\Delta H$ en **kJ**. Et $T$ est en **kelvins**, toujours.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_gal_thermo.png|760]]

**1.** $\Delta_rH<0$ : la réaction dégage ou absorbe de la chaleur ?

> [!success]- Réponse 1
> Elle en **dégage** : exothermique.
>
> *Rappel.* $\Delta_rH^0=\sum\nu\Delta H_f^0(\text{produits})-\sum\nu\Delta H_f^0(\text{réactifs})$, avec les coefficients.

**2.** Que valent $\Delta H_f^0$ et $S^0$ pour $O_2(g)$ ?

> [!success]- Réponse 2
> $\Delta H_f^0=0$, mais $S^0\neq0$.
>
> *Rappel.* $\Delta H_f^0$ est nul pour un corps simple dans son état standard. L'entropie, elle, n'est nulle qu'à 0 K pour un cristal parfait.

**3.** $\Delta H=-100$ kJ/mol et $\Delta S=-200$ J/K/mol. Spontané à 300 K ? Jusqu'à quelle température ?

> [!success]- Réponse 3
> $\Delta G=-100+300\cdot0.200=\mathbf{-40\ kJ/mol}$ : oui. Limite : $T=\frac{100}{0.200}=\mathbf{500\ K}$.
>
> *Rappel.* $\Delta G=\Delta H-T\Delta S$, spontané si $\Delta G<0$. Mets $\Delta H$ et $\Delta S$ dans la même unité, et $T$ en kelvins.

**4.** Expression de $K$ pour $C(s)+CO_2(g)\rightleftharpoons2CO(g)$ ?

> [!success]- Réponse 4
> $K=\frac{P_{CO}^2}{P_{CO_2}}$ (pressions rapportées à 1 bar) : le carbone solide n'apparaît pas.
>
> *Rappel.* Produits sur réactifs, coefficients en exposant. Solides et liquides purs ont une activité de 1. Lien avec $\Delta G$ : $\Delta_rG^0=-RT\ln K$.

**5.** Si $Q>K$, dans quel sens évolue la réaction ?

> [!success]- Réponse 5
> Vers les **réactifs**.
>
> *Rappel.* $Q$ a la même formule que $K$, avec les valeurs du moment. Le système évolue toujours pour ramener $Q$ vers $K$.

---

### Exercice 1 — Décomposition du calcaire `[Examen 2022 Q4]`
- [ ] $CaCO_3(s)\rightleftharpoons CO_2(g)+CaO(s)$.

| | $\Delta H_f^0$ [kJ/mol] | $S^0$ [J/K/mol] |
| :-- | :-: | :-: |
| $CaCO_3$ | −1206.9 | 92.9 |
| $CO_2$ | −393.5 | 213.7 |
| $CaO$ | −635.1 | 39.8 |

  a) $\Delta_rH^0$, endo ou exo ? b) $\Delta_rS^0$, signe attendu ? c) Spontanée à 25 °C ?
  d) À partir de quelle température ? e) Effet de : baisser $T$ ; augmenter le volume ; ajouter du $CaCO_3$ ; augmenter $P(CO_2)$.

> [!tip]- Indice
> d) $\Delta_rG=0$. e) Un solide n'apparaît pas dans $K$.

> [!success]- Correction détaillée — Exercice 1
> a) $\Delta_rH^0=-393.5-635.1+1206.9=\mathbf{+178.3\ kJ/mol}$, endothermique.
>
> b) $\Delta_rS^0=39.8+213.7-92.9=\mathbf{+160.6\ J/K/mol}$, positif : un gaz se forme.
>
> c) $\Delta_rG^0=178.3-298\cdot0.1606=\mathbf{+130.4\ kJ/mol}$ : non.
>
> d) $T=\frac{178300}{160.6}=\mathbf{1110\ K}$.
>
> e) Gauche ; droite ; rien ; gauche.

> [!abstract]- Théorie brute (Rappel de cours) — Thermodynamique chimique
> $\Delta_rX^0=\sum\nu X^0(\text{produits})-\sum\nu X^0(\text{réactifs})$, avec $\Delta H_f^0=0$ pour un corps simple (mais $S^0\neq0$ !).
> $\Delta G=\Delta H-T\Delta S$, spontané si $\Delta G<0$. $\Delta_rG^0=-RT\ln K$. $Q<K$ : vers les produits ; $Q>K$ : vers les réactifs.
> Le Châtelier : $P\uparrow$ va vers **moins de moles de gaz** ; $T\uparrow$ va dans le sens **endothermique**.

---

### Exercice 2 — Synthèse de l'acide nitrique `[Examen 2023 Q4]`
- [ ] (1) $NH_3+\frac54O_2\to NO+\frac32H_2O$, −226.5 kJ/mol ; (2) $NO+\frac12O_2\to NO_2$, −57.3 ; (3) $NO_2+\frac13H_2O\to\frac23HNO_3+\frac13NO$, −45.9.
  a) Équation globale en entiers. b) Degrés d'oxydation de N dans $NH_3$, $HNO_3$, $NO$ et nombre d'électrons échangés.
  c) $\Delta_rH^0$ par mole de $HNO_3$. d) $\Delta_rS^0$ et $\Delta_rG^0$ de (2) à 298 K ($S^0$ : $NO_2$ 240.4, NO 210.7, $O_2$ 205.0).

> [!tip]- Indice
> a) Additionne, simplifie, puis multiplie par 12. c) Combien de $HNO_3$ dans ton équation ?

> [!success]- Correction détaillée — Exercice 2
> a) $\mathbf{12NH_3+21O_2\to8HNO_3+4NO+14H_2O}$.
>
> b) −III, +V, +II. N : $8\cdot8+4\cdot5=84$ e⁻ ; O : $42\cdot2=\mathbf{84}$ e⁻. Ça colle.
>
> c) $\frac{12}8(-226.5-57.3-45.9)=\frac32(-329.7)=\mathbf{-494.6\ kJ/mol}$, exothermique. (Le corrigé écrit « 3/4 » dans une étape : c'est 3/2.)
>
> d) $\Delta_rS^0=240.4-210.7-102.5=\mathbf{-72.8\ J/K/mol}$ (1.5 mol de gaz → 1). $\Delta_rG^0=-57.3+298\cdot0.0728=\mathbf{-35.6\ kJ/mol}$ : spontanée.

---

### Exercice 3 — Ammoniac : K, température, pression `[Série 10 Ex 2]`
- [ ] Formation d'**une** mole de $NH_3$ : $K=782.9$ à 25 °C. $S^0$ : $NH_3$ 192.5, $N_2$ 191.6, $H_2$ 130.7 J/K/mol.
  a) $\Delta_rG^0$. b) $K$ et $\Delta_rG^0$ pour l'équation écrite avec 2 $NH_3$. c) $\Delta_rS^0$, $\Delta_rH^0$. d) Conditions favorables de $T$ et $P$ ?

> [!tip]- Indice
> b) Doubler l'équation double $\Delta G$ et met $K$ au carré.

> [!success]- Correction détaillée — Exercice 3
> a) $-8.31\cdot298\cdot\ln782.9=\mathbf{-16.5\ kJ/mol}$. b) $K^2\approx6.1\cdot10^5$, $\mathbf{-33\ kJ/mol}$.
>
> c) $\Delta_rS^0=192.5-95.8-196.05=\mathbf{-99.4\ J/K/mol}$ ; $\Delta_rH^0=-16.5-298\cdot0.0994=\mathbf{-46.1\ kJ/mol}$.
>
> d) Exothermique : **basse température** pour l'équilibre. 4 moles de gaz → 2 : **haute pression**. En pratique 400–500 °C pour la vitesse, et 200 à 1000 atm.

---

### Exercice 4 — Tableau d'avancement `[Série 10 Ex 3]`
- [ ] $PCl_5\rightleftharpoons PCl_3+Cl_2$ (gaz), $K=0.042$ mol/L à 250 °C. Récipient de 5 L, au départ 1 mol de $PCl_5$ et 0.5 mol de $Cl_2$.
  a) Quantité de $PCl_5$ à l'équilibre. b) Effet d'une baisse de la pression totale.

> [!tip]- Indice
> Divise bien par le volume : il ne se simplifie pas.

> [!success]- Correction détaillée — Exercice 4
> a) $\frac{x(0.5+x)}{5(1-x)}=0.042\Rightarrow x^2+0.71x-0.21=0\Rightarrow x=0.225$. Il reste $\mathbf{0.775\ mol}$.
>
> b) Vers plus de moles de gaz : à droite.

---

### Exercice 5 — Combustion du glucose `[Série 9 Ex 3]`
- [ ] $C_6H_{12}O_6(s)+6O_2\to6CO_2+6H_2O$. $\Delta H_f^0$ : glucose −1273.3, $CO_2$ −393.5, $H_2O(l)$ −285.8, $H_2O(g)$ −241.8.
  a) $\Delta_rH$ avec eau liquide, puis vapeur. b) Avec $\Delta_rG=-2828$ kJ/mol, masse de glucose pour 25 W pendant 1 h.

> [!tip]- Indice
> b) L'énergie utile est donnée par $\Delta G$, pas par $\Delta H$.

> [!success]- Correction détaillée — Exercice 5
> a) Liquide : $6(-393.5-285.8)+1273.3=\mathbf{-2802.5\ kJ/mol}$. Vapeur : $\mathbf{-2538.5\ kJ/mol}$ (la différence : 6 vaporisations).
>
> b) $E=90$ kJ, $n=\frac{90}{2828}=0.032$ mol, $m\approx\mathbf{5.7\ g}$.
