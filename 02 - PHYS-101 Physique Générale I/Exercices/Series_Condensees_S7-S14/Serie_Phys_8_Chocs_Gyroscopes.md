---
title: "Module 8 — Chocs & gyroscopes"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "8-9"
planning: "2027-01-05"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_7_Statique_Frottement|← Module 7]] · [[Serie_Phys_9_Kepler_Coriolis|Module 9 →]]

# Module 8 — Chocs & gyroscopes

**Au planning :** mar. 5 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch09_Chocs]], [[Ch08_Gyroscopes_Mouvement_Relatif]], module 5

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Choc frontal | Rapide |
| 2 | Balle plantée dans une barre | À fond |
| 3 | Centre de percussion | À fond |
| 4 | Toupie rapide et roue de vélo | À fond |
| 5 | Angles d'Euler : lire ω | Bonus |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!warning] Qu'est-ce qui se conserve ?
> Pendant un choc, une force de liaison (pivot) peut donner une percussion : $\vec p$ n'est alors **pas** conservé, mais $\vec L_O$ l'est au pivot. L'énergie n'est conservée que si le choc est dit **élastique**.

> [!info] Sources
> « Maison » = écrit pour cette série, sans corrigé officiel.

---

### Exercice 1 — Choc frontal `[Exercice en classe, 11 nov. 2026 (élargi)]`
- [ ] $m$ à la vitesse $v$ percute $M$ au repos, sur une droite.
  a) Vitesses après un choc élastique. b) Même question avec un coefficient de restitution $e$. c) Cas $M=m$, $M\to\infty$, $e=0$.

> [!tip]- Indice
> Remplace l'énergie par la relation linéaire $v_2'-v_1'=e\,v$.

> [!success]- Correction détaillée — Exercice 1
> a) $v_1'=\dfrac{m-M}{m+M}v$, $v_2'=\dfrac{2m}{m+M}v$.
>
> b) $v_1'=\dfrac{m-eM}{m+M}v$, $v_2'=\dfrac{(1+e)m}{m+M}v$.
>
> c) $M=m$, $e=1$ : échange des vitesses. $M\to\infty$ : $v_1'=-ev$. $e=0$ : vitesse commune $\frac{mv}{m+M}$.

> [!abstract]- Théorie brute (Rappel de cours) — Chocs
> Percussion $\vec J=\int\vec Fdt$ : $\Delta\vec p=\sum\vec J$, $\Delta\vec L_A=\sum\overrightarrow{AP}\wedge\vec J$ ($A$ fixe ou $G$). Les forces finies (poids, ressort) sont négligées pendant le choc. Restitution : vitesse relative normale après $=-e\times$ avant.

---

### Exercice 2 — Balle plantée dans une barre `[Maison]`
- [ ] Une barre ($M$, $L$) pend, articulée en haut en $O$. Une balle ($m$, $v$ horizontale) se plante à son extrémité basse.
  a) Vitesse angulaire juste après. b) Fraction d'énergie conservée. c) Angle maximal atteint.

> [!tip]- Indice
> $\vec p$ n'est pas conservé (percussion du pivot). $L_O$ l'est.

> [!success]- Correction détaillée — Exercice 2
> a) $mvL=\left(\frac13M+m\right)L^2\omega\Rightarrow\mathbf{\omega=\frac{3mv}{(M+3m)L}}$.
>
> b) $\dfrac{E'}{E}=\dfrac{\frac12\left(\frac13M+m\right)L^2\omega^2}{\frac12mv^2}=\mathbf{\dfrac{3m}{M+3m}}$.
>
> c) Après le choc l'énergie est conservée : $\frac12\left(\frac M3+m\right)L^2\omega^2=\left(\frac M2+m\right)gL(1-\cos\theta_{max})$, soit
> $$1-\cos\theta_{max}=\frac{3m^2v^2}{(M+3m)(M+2m)gL}$$

---

### Exercice 3 — Centre de percussion `[Maison]`
- [ ] La même barre au repos reçoit une percussion horizontale $J$ à la distance $s$ de $O$.
  a) $\omega$ après. b) Percussion $J_O$ du pivot. c) Où frapper pour que le pivot ne ressente rien ? d) Lien avec une raquette.

> [!tip]- Indice
> Moment cinétique en $O$ pour $\omega$, puis quantité de mouvement de $G$ pour $J_O$.

> [!success]- Correction détaillée — Exercice 3
> a) $\frac13ML^2\omega=Js\Rightarrow\omega=\frac{3Js}{ML^2}$.
>
> b) $M\frac L2\omega=J+J_O\Rightarrow J_O=J\left(\frac{3s}{2L}-1\right)$.
>
> c) $\mathbf{s=\frac23L}$. Pour $s<\frac23L$, $J_O<0$ : le pivot retient la barre (il agit contre $J$). Pour $s>\frac23L$, $J_O>0$ : il agit dans le même sens que $J$.
>
> d) Frapper au « sweet spot » évite le choc dans le poignet.

---

### Exercice 4 — Toupie rapide et roue de vélo Maison, voir aussi [[PG1_collection_avant_2018.pdf#page=51|Collection P45]]
- [ ] Une roue (moment axial $I_3$, masse $M$) tourne très vite à $\omega_s$ autour de son axe horizontal, dont une extrémité est posée sur un pivot $O$ à la distance $l$ de $G$.
  a) Expliquer pourquoi elle ne tombe pas et trouver $\Omega$. b) Que devient $\Omega$ si on double $\omega_s$ ? si on ralentit ? c) Pour un axe incliné de $\theta$ par rapport à la verticale, montrer que $\Omega$ ne dépend pas de $\theta$ (rotation rapide).

> [!tip]- Indice
> $\dot{\vec L}=\vec M_O$ est horizontal et perpendiculaire à $\vec L$ : $\vec L$ tourne sans changer de norme.

> [!success]- Correction détaillée — Exercice 4
> a) $\vec L\approx I_3\omega_s\hat e$, $\|\vec M_O\|=Mgl$. $\|\dot{\vec L}\|=\Omega I_3\omega_s$, donc $\mathbf{\Omega=\frac{Mgl}{I_3\omega_s}}$. Le poids change la **direction** de $\vec L$, pas sa norme.
>
> b) Double $\omega_s$ : $\Omega$ divisé par 2. En ralentissant, la précession accélère, puis l'approximation $\Omega\ll\omega_s$ devient fausse et la roue tombe.
>
> c) $\|\vec M_O\|=Mgl\sin\theta$ et la composante horizontale de $\vec L$ vaut $I_3\omega_s\sin\theta$ : les $\sin\theta$ se simplifient.
>
> Version exacte avec les angles d'Euler : [[Exos_S1-S8_Mecanique_Solide_Euler|Exos S1–S8]], Ex 7.

> [!abstract]- Théorie brute (Rappel de cours) — Gyroscope
> $\dot{\vec L}_O=\vec M_O$. Rotation rapide : $\vec M_O=\vec\Omega\wedge\vec L$. Équations d'Euler dans le repère principal : $I_1\dot\omega_1=(I_2-I_3)\omega_2\omega_3+M_1$ et permutations.

---

### Exercice 5 — Angles d'Euler : lire ω `[Assimilation 8 Ex 1]`
- [ ] Faire la question 1 de [[SerieAssimilation_8.pdf|l'assimilation 8]] : $\vec\omega=30\,\hat x_2'''$ avec $\psi=\frac\pi4$, $\theta=\frac\pi6$, $\phi=\pi$. Trouver $\dot\psi,\dot\theta,\dot\phi$.

> [!tip]- Indice
> $\omega_1=\dot\psi\sin\theta\sin\phi+\dot\theta\cos\phi$, $\omega_2=\dot\psi\sin\theta\cos\phi-\dot\theta\sin\phi$, $\omega_3=\dot\psi\cos\theta+\dot\phi$.

> [!success]- Correction détaillée — Exercice 5
> $\sin\phi=0$, $\cos\phi=-1$ : $\omega_1=-\dot\theta=0$ ; $\omega_2=-\frac12\dot\psi=30\Rightarrow\mathbf{\dot\psi=-60}$ ; $\omega_3=0\Rightarrow\dot\phi=60\cdot\frac{\sqrt3}2=\mathbf{30\sqrt3}$ ; $\mathbf{\dot\theta=0}$.
