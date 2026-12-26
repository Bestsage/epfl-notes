---
title: "Module 9 — Kepler & Coriolis"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "12"
planning: "2027-01-06"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_8_Chocs_Gyroscopes|← Module 8]] · [[Annales_PG1|Annales →]]

# Module 9 — Kepler & Coriolis

**Au planning :** mer. 6 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch12_Kepler_Forces_Centrales]], module 4 (repères tournants)

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Quelle orbite après le lancement ? | À fond |
| 2 | Transfert entre deux orbites circulaires | À fond |
| 3 | Bille lâchée sur un manège | À fond |
| 4 | Coriolis sur la Terre | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!info] Sources et place dans le plan
> Exercices « maison », sans corrigé officiel. Ils préparent l'examen STI 2022 (ven. 8 janv.). Si tu prends du retard, ce module saute **avant** les solides et Lagrange.

Notation du cours : $\chi=GM$, $\frac p\rho=1+e\cos\phi$, $C=\rho^2\dot\phi$, $p=\frac{C^2}\chi$.

---

### Exercice 1 — Quelle orbite après le lancement ? `[Maison]`
- [ ] Un satellite est lâché à la distance $r_0$ avec une vitesse $v_0$ **perpendiculaire** au rayon. On pose $\lambda=\frac{r_0v_0^2}\chi$.
  a) Exprimer $p$ et $e$ avec $\lambda$. b) Nature de l'orbite selon $\lambda$. c) Autre distance extrême $r_1$ pour $\lambda<2$. d) Période.

> [!tip]- Indice
> $v_0\perp$ rayon : le point de départ est un apside. Prends l'énergie pour la nature, le moment cinétique pour $p$.

> [!success]- Correction détaillée — Exercice 1
> a) $C=r_0v_0$, $p=\frac{r_0^2v_0^2}\chi=\lambda r_0$. En un apside $\frac p{r_0}=1\pm e$, donc $e=|\lambda-1|$.
>
> b) $\lambda=1$ cercle ; $0<\lambda<2$ ellipse (départ au périgée si $\lambda>1$, à l'apogée si $\lambda<1$) ; $\lambda=2$ parabole (libération, $v_0=\sqrt{2\chi/r_0}$) ; $\lambda>2$ hyperbole.
>
> c) $r_1=\dfrac{\lambda}{2-\lambda}r_0$.
>
> d) $2a=r_0+r_1=\frac{2r_0}{2-\lambda}$, $T=2\pi\sqrt{\frac{a^3}\chi}$ avec $a=\frac{r_0}{2-\lambda}$.

> [!abstract]- Théorie brute (Rappel de cours) — Kepler
> $K=\frac12v^2-\frac\chi\rho=-\frac\chi{2a}$ (ellipse). Apsides : $\rho_{min}=\frac p{1+e}$, $\rho_{max}=\frac p{1-e}$, $a=\frac p{1-e^2}$. $C=\rho_{min}v_{max}=\rho_{max}v_{min}$.

---

### Exercice 2 — Transfert entre deux orbites circulaires `[Maison]`
- [ ] Un satellite passe d'une orbite circulaire de rayon $r_1$ à une autre de rayon $r_2>r_1$ par une demi-ellipse tangente aux deux.
  a) Vitesse à donner au départ. b) Durée du transfert. c) À l'arrivée, faut-il accélérer ou freiner ? d) Application sans calculatrice : $r_2=7r_1$, donner les vitesses en fonction de $v_1=\sqrt{\chi/r_1}$.

> [!tip]- Indice
> $2a=r_1+r_2$ et $v^2=\chi\left(\frac2\rho-\frac1a\right)$.

> [!success]- Correction détaillée — Exercice 2
> a) $v_p=\sqrt{\dfrac{2\chi r_2}{r_1(r_1+r_2)}}$, à comparer à $v_1=\sqrt{\frac\chi{r_1}}$.
>
> b) Une demi-période : $\pi\sqrt{\dfrac{(r_1+r_2)^3}{8\chi}}$.
>
> c) $v_a=\frac{r_1}{r_2}v_p=\sqrt{\frac{2\chi r_1}{r_2(r_1+r_2)}}<\sqrt{\frac\chi{r_2}}$ : il faut encore **accélérer**.
>
> d) $v_p=\sqrt{\frac{14}8}v_1=\frac{\sqrt7}2v_1$, $v_a=\frac{\sqrt7}{14}v_1$, vitesse finale $\frac{v_1}{\sqrt7}=\frac{2\sqrt7}{14}v_1$ : exactement le double de $v_a$.

---

### Exercice 3 — Bille lâchée sur un manège `[Maison]`
- [ ] Un plateau horizontal tourne à $\omega\hat z$ constant. Une bille est posée à la distance $r_0$ du centre, immobile **par rapport au plateau**, puis lâchée sans frottement.
  a) Mouvement vu du sol. b) Équations dans le repère du plateau. c) Trajectoire vue du plateau. d) Sens de la déviation.

> [!tip]- Indice
> c) Ne résous pas b) : fais tourner la solution de a).

> [!success]- Correction détaillée — Exercice 3
> a) Aucune force horizontale : ligne droite. $X=r_0$, $Y=\omega r_0t$, donc $\rho=r_0\sqrt{1+\omega^2t^2}$.
>
> b) $\vec a_r=-\vec\omega\wedge(\vec\omega\wedge\vec r)-2\vec\omega\wedge\vec v_r$ :
> $$\ddot x=\omega^2x+2\omega\dot y,\qquad\ddot y=\omega^2y-2\omega\dot x$$
> c) $x=X\cos\omega t+Y\sin\omega t=r_0(\cos\omega t+\omega t\sin\omega t)$, $y=-X\sin\omega t+Y\cos\omega t=r_0(\omega t\cos\omega t-\sin\omega t)$.
>
> d) Aux temps courts $x\approx r_0\left(1+\frac{\omega^2t^2}2\right)$ (centrifuge) et $y\approx-\frac{r_0\omega^3t^3}3<0$ (Coriolis) : déviation **vers la droite** pour $\omega>0$.

> [!abstract]- Théorie brute (Rappel de cours) — Référentiel tournant
> $m\vec a_r=\vec F-m\vec a_A-m\dot{\vec\omega}\wedge\vec r-m\vec\omega\wedge(\vec\omega\wedge\vec r)-2m\vec\omega\wedge\vec v_r$.

---

### Exercice 4 — Coriolis sur la Terre `[Maison]`
- [ ] Un train de masse $m$ roule vers le nord à la vitesse $v$, à la latitude $\lambda$ (hémisphère nord).
  a) Composantes de $\vec\omega$ dans (Est, Nord, Zénith). b) Force de Coriolis. c) Sur quel rail appuie-t-il ? d) Pente de la surface d'un fleuve qui coule vers le nord.

> [!tip]- Indice
> $\vec\omega=\omega(0,\cos\lambda,\sin\lambda)$ dans (E, N, Z), base directe.

> [!success]- Correction détaillée — Exercice 4
> b) $\vec F_C=-2m\vec\omega\wedge v\hat N=-2mv\omega\sin\lambda\,(\hat Z\wedge\hat N)=+2mv\omega\sin\lambda\,\hat E$ (car $\hat Z\wedge\hat N=-\hat E$).
>
> c) Sur le rail **est**, donc à droite.
>
> d) La surface est perpendiculaire à la pesanteur apparente : $\tan\beta=\frac{2\omega v\sin\lambda}g$, plus haute à l'est.
>
> Suite logique : [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|déviation vers l'est et Foucault]] (Ex 7).
