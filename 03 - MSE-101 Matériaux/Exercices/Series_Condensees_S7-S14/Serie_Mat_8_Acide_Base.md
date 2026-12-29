---
title: "Module 8 — Acides, bases & pH"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "10-11"
planning: "2027-01-05"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC]] · [[Formulaire_Examen_MSE|Formulaire]] · [[Serie_Mat_7_Piles_Redox|← Module 7]] · [[Serie_Mat_9_Thermodynamique|Module 9 →]]

# Module 8 — Acides, bases & pH

**Au planning :** mar. 5 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch10_Acides_Bases]]

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Ammoniac et acide chlorhydrique | À fond |
| 2 | Acide acétique, soude, aspirine | À fond |
| 3 | Solution tampon | À fond |
| 4 | Vrai / Faux | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Une question à chaque examen (8 à 14 points)
> L'arbre de décision : **fort ou faible ? → concentré ou très dilué ? → mélange ?** Choisir la bonne formule fait l'essentiel des points.

---

## Test de 5 min

> [!question] Avant de commencer
> Réponds de tête ou au brouillon, puis ouvre la réponse. **Juste** : tu passes. **Faux** : lis le rappel juste en dessous. Tout juste : va directement aux exercices.

> [!abstract]- Le schéma de la théorie (il donne une partie des réponses : essaie d'abord sans)
> ![[mse101_gal_acide_base.png|760]]

**1.** Quelle est la différence entre un acide fort et un acide **concentré** ?

> [!success]- Réponse 1
> Fort : il se dissocie totalement dans l'eau. Concentré : il y en a beaucoup par litre. Ce sont deux choses indépendantes.
>
> *Rappel.* Un acide faible ne se dissocie que partiellement, mesuré par $K_a=\frac{[A^-][H_3O^+]}{[HA]}$. Plus $pK_a$ est petit, plus l'acide est fort.

**2.** pH d'une solution de $NaOH$ à $10^{-2}$ M, à 25 °C ?

> [!success]- Réponse 2
> $pOH=2$, donc $pH=\mathbf{12}$.
>
> *Rappel.* $pH=-\log[H_3O^+]$ et, à 25 °C, $pH+pOH=14$. Pour une base forte, $[OH^-]=c$.

**3.** $pK_a(HF)=3.2$. Quelle est la base conjuguée, et son $pK_b$ ?

> [!success]- Réponse 3
> $F^-$, $pK_b=14-3.2=\mathbf{10.8}$.
>
> *Rappel.* Acide et base conjugués diffèrent d'un seul $H^+$. À 25 °C, $pK_a+pK_b=14$.

**4.** De quoi est fait un tampon, et à quoi sert-il ?

> [!success]- Réponse 4
> D'un acide faible **et** de sa base conjuguée, en quantités comparables. Il limite les variations de pH.
>
> *Rappel.* L'acide ajouté est absorbé par $A^-$, la base ajoutée par $HA$. $pH=pK_a+\log\frac{[A^-]}{[HA]}$.

**5.** On mélange 20 mL d'acide fort à 0.10 M et 10 mL de base forte à 0.10 M. Que reste-t-il ?

> [!success]- Réponse 5
> 2 mmol d'acide contre 1 mmol de base : il reste 1 mmol d'acide dans 30 mL, soit $0.033$ M et $pH\approx\mathbf{1.5}$.
>
> *Rappel.* Mélange : toujours compter en **moles**, faire réagir jusqu'au bout, puis diviser par le volume **total**.

---

### Exercice 1 — Ammoniac et acide chlorhydrique `[Examen 2022 Q10]`
- [ ]   a) Ammoniac 0.1 M, $pK_b=4.78$ : équation avec l'eau, expression de $K_b$, pH.
  b) Une solution de HCl a un pH de 1.5 : concentration ?
  c) On la dilue à $5\cdot10^{-7}$ M : pH ?
  d) On mélange 15.5 mL de l'ammoniac et 50 mL du HCl de b) : réaction, couples, pH ?
  e) « HF est plus fort que HCl car sa liaison est plus forte. » Vrai ?

> [!tip]- Indice
> c) L'eau apporte aussi des $H_3O^+$ : $x=\frac{c+\sqrt{c^2+4K_e}}2$. d) Compte les moles, puis demande-toi **ce qui reste** dans le bécher.

> [!success]- Correction détaillée — Exercice 1
> a) $NH_3+H_2O\rightleftharpoons NH_4^++OH^-$, $K_b=\frac{[NH_4^+][OH^-]}{[NH_3]}=1.66\cdot10^{-5}$ : base faible. $0.1>100K_b$, donc $pH=\frac12(14+pK_a+\log c)=\frac12(14+9.22-1)=\mathbf{11.11}$.
>
> b) Acide fort : $c=10^{-1.5}=\mathbf{0.031\ M}$ (0.0316).
>
> c) $x=5.2\cdot10^{-7}$, $\mathbf{pH=6.28}$ (et surtout pas $>7$ ni 6.30 sans l'eau).
>
> d) $NH_3+HCl\to NH_4^++Cl^-$, couples $HCl/Cl^-$ et $NH_4^+/NH_3$. $1.55\cdot10^{-3}$ mol de chaque : neutralisation complète.
>
> e) **Faux** : une liaison plus forte se dissocie moins, l'acide est plus faible.
>
> > [!warning] Le corrigé officiel de d) dit « pH neutre »
> > C'est une approximation grossière. Il reste $NH_4^+$, un acide faible, à $\frac{1.55}{65.5}\approx0.024$ M : $pH=\frac12(9.22+1.63)\approx\mathbf{5.4}$. À l'examen, écris « neutralisation, équivalence », puis cette nuance en une ligne.

> [!abstract]- Théorie brute (Rappel de cours) — pH
> - Acide fort : $pH=-\log c$ (si $c>10^{-6}$ M).
> - Acide faible, $c>100K_a$ : $pH=\frac12(pK_a-\log c)$ ; sinon $K_a=\frac{x^2}{c-x}$.
> - Base faible, $c>100K_b$ : $pH=\frac12(14+pK_a+\log c)$ avec le $pK_a$ de l'acide **conjugué**.
> - Tampon : $pH=pK_a+\log\frac{[A^-]}{[HA]}$. À 25 °C : $pK_a+pK_b=14$.

---

### Exercice 2 — Acide acétique, soude, aspirine `[Examen 2023 Q10]`
- [ ]   a) Acide acétique 0.1 M, $pK_a=4.75$ : pH ? b) Dilué à $10^{-7}$ M : pH ?
  c) Soude à pH 11 : concentration ?
  d) 1 g d'aspirine ($C_9H_8O_4$) dans 0.300 L d'eau, pH mesuré 2.62 : $K_a$ ?
  e) Aspirine = acide salicylique + acide acétique : quel est l'autre produit ?

> [!tip]- Indice
> d) Tu connais $x=10^{-pH}$ : pas besoin de formule approchée, écris $K_a=\frac{x^2}{c-x}$.

> [!success]- Correction détaillée — Exercice 2
> a) $pH=\frac12(4.75+1)=\mathbf{2.875}$.
>
> b) À cette dilution, le corrigé officiel trouve $x\approx9.9\cdot10^{-8}$ et $pH\approx7$.
>
> c) $pOH=3$ : $\mathbf{10^{-3}\ M}$.
>
> d) $M=180$ g/mol, $c=\frac{1}{180\cdot0.3}=0.0185$ M, $x=2.40\cdot10^{-3}$ M. $K_a=\frac{x^2}{c-x}=\mathbf{3.6\cdot10^{-4}}$, $pK_a\approx3.45$.
>
> e) De l'**eau** (estérification).
>
> > [!warning] Question b) : le corrigé officiel est incohérent
> > Il annonce qu'on ne peut pas négliger l'eau, puis utilise une formule qui la néglige. À $10^{-7}$ M l'acide est presque entièrement dissocié, et avec l'eau : $x=\frac{10^{-7}+\sqrt{10^{-14}+4\cdot10^{-14}}}2=1.6\cdot10^{-7}$, donc $\mathbf{pH\approx6.8}$. Un acide dilué reste toujours un peu en dessous de 7.

---

### Exercice 3 — Solution tampon `[Série 11 Ex 2]`
- [ ] Tampon acétate, $C_a=C_b=0.1$ M, $pK_a=4.75$.
  a) pH ? b) On ajoute 20 cm³ de HCl 2 M à 1 L : nouveau pH ? c) Même ajout dans 1 L d'eau pure : comparer.

> [!tip]- Indice
> HCl transforme $CH_3COO^-$ en $CH_3COOH$, mole pour mole.

> [!success]- Correction détaillée — Exercice 3
> a) $pH=pK_a=\mathbf{4.75}$.
>
> b) 0.04 mol ajoutées : $pH=4.75+\log\frac{0.1-0.04}{0.1+0.04}=\mathbf{4.38}$.
>
> c) $[H_3O^+]\approx0.039$ M, $pH\approx\mathbf{1.4}$ : de 7 à 1.4, contre $-0.37$ pour le tampon.

---

### Exercice 4 — Vrai / Faux `[Série 11 Ex 1 et compléments]`
- [ ]   1. Pour un acide fort à $10^{-3}$ M, $pH=-\log c$. 2. Un tampon change beaucoup de pH si on ajoute un peu d'acide.
  3. $pH+pOH=14$ à toute température. 4. La base conjuguée d'un acide fort est une base négligeable.

> [!tip]- Indice
> 3. $K_e$ dépend de $T$.

> [!success]- Correction détaillée — Exercice 4
> 1. **V**, $pH=3$. 2. **F**, c'est l'inverse. 3. **F** : seulement à 25 °C. 4. **V**, par exemple $Cl^-$.
