---
title: "Module 10 — Thermique & contraintes thermiques"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "13-14"
planning: "2027-01-11"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_9_Thermodynamique|← Module 9]] · [[Serie_Mat_11_Mecanique_Examen|Module 11 →]]

# Module 10 — Thermique & contraintes thermiques

**Au planning :** lun. 11 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch13_Diffusion_Proprietes_Thermiques]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Pourquoi l'alu paraît froid | À fond |
| 2 | Résine dans un moule | À fond |
| 3 | Fatigue thermique dans l'espace | À fond |
| 4 | Vrai / Faux | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Le même problème de température d'interface revient chaque année
> 2022, 2023, 2024, 2025, 2026 : deux corps en contact, trouver $T^*$. Une formule, un dessin, 4 à 6 points.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_gal_thermique.png|760]]

**1.** Un mur d'épaisseur $L$ et de conductivité $k$ a un écart de température $\Delta T$. Flux de chaleur par m² ?

> [!success]- Réponse 1
> $q=k\frac{\Delta T}{L}$ [W/m²], du chaud vers le froid.
>
> *Rappel.* C'est la loi de Fourier en régime stationnaire, quand les températures ne changent plus dans le temps.

**2.** Quelle est la différence entre conductivité $k$ et diffusivité $a$ ?

> [!success]- Réponse 2
> $k$ : quelle quantité de chaleur passe. $a=\frac{k}{\rho c_p}$ : à quelle **vitesse** la température se propage.
>
> *Rappel.* En un temps $t$, le changement de température pénètre sur environ $L_c=\sqrt{at}$.

**3.** À quoi sert l'effusivité $e=\sqrt{k\rho c_p}$ ?

> [!success]- Réponse 3
> À trouver la température d'interface de deux corps en contact : $T^*=\frac{e_1T_1+e_2T_2}{e_1+e_2}$.
>
> *Rappel.* C'est une moyenne pondérée : $T^*$ est plus proche de la température du corps à la plus grande effusivité.

**4.** Une barre d'acier de 1 m chauffe de 100 K ($\alpha=11\cdot10^{-6}$ K⁻¹). Allongement ?

> [!success]- Réponse 4
> $\Delta L=\alpha L\Delta T=\mathbf{1.1\ mm}$.
>
> *Rappel.* La déformation thermique vaut $\varepsilon=\alpha\Delta T$. Si la barre est libre, il n'y a **aucune** contrainte.

**5.** La même barre ($E=200$ GPa) est bloquée aux deux bouts et chauffe de 50 K. Contrainte ?

> [!success]- Réponse 5
> $\sigma=-E\alpha\Delta T=\mathbf{-110\ MPa}$ : compression.
>
> *Rappel.* Bloquée veut dire $\varepsilon_{totale}=0=\alpha\Delta T+\frac\sigma E$. La contrainte vient de la dilatation empêchée.

---

### Exercice 1 — Pourquoi l'alu paraît froid `[Examen 2022 Q11]`
- [ ] Main à 35 °C (assimilée à de l'eau), objet à 0 °C. $k$ [W/m/K] et $\rho c_p$ [J/m³/K] : plastique 0.22 et $1.7\cdot10^6$ ; alu 237 et $2.42\cdot10^6$ ; main 0.56 et $4.18\cdot10^6$.
  a) Dessiner le profil de température, les flux et les longueurs caractéristiques.
  b) Démontrer $T^*=\frac{e_1T_1+e_2T_2}{e_1+e_2}$. c) $T^*$ dans les deux cas.

> [!tip]- Indice
> Flux égaux : $k_1\frac{T^*-T_1}{L_1}=k_2\frac{T_2-T^*}{L_2}$ avec $L_i=\sqrt{a_it}$. Le temps se simplifie.

> [!success]- Correction détaillée — Exercice 1
> a) Profil : $T_2$ loin dans la main, $T^*$ à l'interface, $T_1$ loin dans l'objet. À la distance $L_i=\sqrt{a_it}$, la température vaut $\frac{T_i+T^*}2$. Flux de la main vers l'objet.
>
> b) $\frac{k_i}{L_i}=\frac{k_i}{\sqrt{k_it/\rho_ic_i}}=\frac{\sqrt{k_i\rho_ic_i}}{\sqrt t}=\frac{e_i}{\sqrt t}$. L'égalité des flux donne $e_1(T^*-T_1)=e_2(T_2-T^*)$, d'où la formule.
>
> c) $e$ : plastique 611, alu 23 949, main 1530. Plastique : $\frac{1530\cdot35}{2141}=\mathbf{25\ °C}$. Alu : $\frac{1530\cdot35}{25479}=\mathbf{2\ °C}$.

> [!abstract]- Théorie brute (Rappel de cours) — Transitoire
> Diffusivité $a=\frac k{\rho c_p}$, longueur $L_c=\sqrt{at}$, effusivité $e=\sqrt{k\rho c_p}$. $T^*$ est imposée par le matériau de plus **grande effusivité**. Valable tant que $L_c$ reste petit devant l'épaisseur.

---

### Exercice 2 — Résine dans un moule `[Examen 2023 Q8]`
- [ ] Résine à 250 °C coulée dans un moule à 25 °C. Elle doit rester au-dessus de 100 °C. Résine : $k=0.17$, $\rho=1165$, $c_p=1.2$ ; acier : 32, 7850, 0.46 ; alu : 226, 2700, 0.9 ; mousse : 0.029, 60, 1.39 (**$c_p$ en kJ/kg/K**).
  a) $T^*$ avec l'acier. b) Meilleur moule ? c) Avec l'acier, à quelle distance a-t-on $\frac{T^*+250}2$ après 1 s ?

> [!tip]- Indice
> Pour $T^*$ l'erreur d'unité sur $c_p$ se simplifie. Pour c), elle ne se simplifie **pas**.

> [!success]- Correction détaillée — Exercice 2
> a) $e$ (en J) : résine 487, acier 10 750. $T^*=\frac{487\cdot250+10750\cdot25}{11237}\approx\mathbf{35\ °C}$ : trop froid, la couche externe ne polymérise pas.
>
> b) Alu ($e=23\,400$) : 30 °C, pire. Mousse ($e=49$) : **230 °C**, parfait.
>
> c) $a=\frac{0.17}{1165\cdot1200}=1.2\cdot10^{-7}$ m²/s, $L=\sqrt{at}=\mathbf{0.35\ mm}$.
>
> > [!warning] Erreur dans l'énoncé et le corrigé officiels
> > Ils notent $c_p$ en J/kg/K au lieu de **kJ**/kg/K. $T^*$ reste juste, mais le corrigé trouve $L=1.1$ cm à la question c), soit $\sqrt{1000}\approx32$ fois trop. Dans un examen, vérifie l'ordre de grandeur : $c_p$ d'un solide est entre 400 et 2000 J/kg/K.

---

### Exercice 3 — Fatigue thermique dans l'espace `[Série 14 Ex 2]`
- [ ] Pièce en alu soudée à 25 °C dans un cadre en acier très rigide. $T$ alterne entre +120 et −170 °C. $\alpha_{acier}=11\cdot10^{-6}$, $\alpha_{alu}=25\cdot10^{-6}$ K⁻¹, $E_{alu}=70$ GPa, $\sigma_e=250$ MPa.
  a) Contrainte dans l'alu au soleil et à l'ombre (signe !). b) Reste-t-on élastique ? c) Contrainte moyenne et amplitude du cycle.

> [!tip]- Indice
> $\varepsilon_{totale}=\alpha_{acier}\Delta T=\alpha_{alu}\Delta T+\frac\sigma E$.

> [!success]- Correction détaillée — Exercice 3
> a) $\sigma=E(\alpha_{acier}-\alpha_{alu})\Delta T$. Soleil ($\Delta T=95$) : $\mathbf{-93\ MPa}$ (compression). Ombre ($\Delta T=-195$) : $\mathbf{+191\ MPa}$ (traction).
>
> b) Oui, $191<250$ MPa.
>
> c) $\sigma_{moy}=\frac{191-93}2=\mathbf{49\ MPa}$, $\sigma_a=\frac{191+93}2=\mathbf{142\ MPa}$. Ensuite : Goodman.

---

### Exercice 4 — Vrai / Faux `[Série 14 Ex 1]`
- [ ]   1. Plus un matériau est rigide, plus il se dilate. 2. Hors exceptions comme le diamant, céramiques et polymères conduisent moins bien la chaleur que les métaux.
  3. La diffusivité est le rapport entre conductivité et chaleur latente. 4. $E$ et $\sigma_e$ augmentent avec $T$.
  5. La conductivité électrique des métaux augmente avec $T$. 6. Grand champ coercitif = aimant dur.

> [!tip]- Indice
> Puits de potentiel profond = rigide **et** peu dilatable.

> [!success]- Correction détaillée — Exercice 4
> 1. **F**, plutôt l'inverse. 2. **V**. 3. **F** : $a=\frac k{\rho c_p}$. 4. **F**. 5. **F** : l'agitation thermique gêne les électrons. 6. **V**.
