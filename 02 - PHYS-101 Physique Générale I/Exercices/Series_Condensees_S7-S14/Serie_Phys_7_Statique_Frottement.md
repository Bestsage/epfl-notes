---
title: "Module 7 — Statique, travaux virtuels & frottement sec"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "13-14"
planning: "2027-01-04"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_6_Lagrange|← Module 6]] · [[Serie_Phys_8_Chocs_Gyroscopes|Module 8 →]]

# Module 7 — Statique, travaux virtuels & frottement sec

**Au planning :** lun. 4 janv. · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch13_Frottement]], [[Ch14_Statique]], modules 5 et 6

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Échelle contre un mur lisse | Rapide |
| 2 | Glisser ou basculer ? | À fond |
| 3 | Barre sur équerre : travaux virtuels | À fond |
| 4 | Barre sur deux roues contre-rotatives | À fond |
| 5 | Boule de bowling : glisse puis roule | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!warning] Le réflexe
> Frottement **statique** : $F$ est une inconnue, on vérifie $|F|\le\mu_sN$ à la fin. Frottement **cinétique** : $F=\mu_cN$, opposé à la vitesse **de glissement au contact** (pas à celle de $G$).

> [!info] Sources
> « Maison » = écrit pour cette série, sans corrigé officiel. Compléter avec le [[Test_Blanc_Decembre_2026|test blanc de décembre]] si tu ne l'as pas encore fait.

---

### Exercice 1 — Échelle contre un mur lisse `[Maison]`
- [ ] Échelle homogène ($m$, $L$), angle $\alpha$ avec le sol. Mur sans frottement, sol $\mu_s$.
  a) Condition sur $\alpha$. b) Une personne de masse $M$ se tient à la distance $x$ du bas : nouvelle condition.

> [!tip]- Indice
> Moments par rapport au pied : le sol disparaît.

> [!success]- Correction détaillée — Exercice 1
> a) $N=mg$, $F=H$. Moments au pied : $HL\sin\alpha=mg\frac L2\cos\alpha\Rightarrow H=\frac{mg}{2\tan\alpha}$. Condition $\mathbf{\tan\alpha\ge\frac1{2\mu_s}}$.
>
> b) $H=\frac{g}{\tan\alpha}\left(\frac m2+M\frac xL\right)\le\mu_s(m+M)g$ : $\tan\alpha\ge\dfrac{\frac m2+M\frac xL}{\mu_s(m+M)}$. Plus on monte, pire c'est (le terme $Mx/L$ croît).

---

### Exercice 2 — Glisser ou basculer ? Maison, thème [[PG1_collection_avant_2018.pdf#page=49|Collection P44]]
- [ ] Un bloc homogène de base $a$ et de hauteur $h$ est posé sur une pente dont on augmente l'angle $\alpha$.
  a) Angle de glissement. b) Angle de basculement. c) Que se passe-t-il en premier ?
  d) Sur sol horizontal, on tire horizontalement au sommet avec une force $F$ : même question.

> [!tip]- Indice
> Au moment de basculer, $\vec N$ est appliquée exactement à l'arête.

> [!success]- Correction détaillée — Exercice 2
> a) $\tan\alpha_g=\mu_s$. b) La verticale de $G$ passe par l'arête : $\tan\alpha_b=\frac ah$.
>
> c) Il **glisse** d'abord si $\mu_s<\frac ah$, il **bascule** d'abord si $\mu_s>\frac ah$.
>
> d) Glisse si $F>\mu_smg$. Bascule si $Fh>mg\frac a2$, soit $F>\frac{mga}{2h}$. Glisse d'abord si $\mu_s<\frac a{2h}$.

---

### Exercice 3 — Barre sur équerre : travaux virtuels `[Cadre roulant sur équerre (Müllhaupt)]`
- [ ] Une barre $AB$ homogène de longueur $l$ a ses extrémités guidées sans frottement sur les deux côtés d'une équerre (angle droit en $O$). Le côté portant $B$ a une longueur $b$ et le sommet est à la hauteur $h$, donc $\cos\alpha=\frac hb$ ($\alpha$ : angle entre ce côté et la verticale).

![[phys101_sc7_barre_equerre.png|400]]

  Trouver $OB=d$ à l'équilibre par les travaux virtuels, et dire si l'équilibre est stable.

> [!tip]- Indice
> $\overrightarrow{OG}=\frac12(x_A,y_B)$, $\vec g=g(\sin\alpha,\cos\alpha)$ et la liaison $x_A^2+y_B^2=l^2$ donne $x_A\delta x_A+y_B\delta y_B=0$.

> [!success]- Correction détaillée — Exercice 3
> $\delta W=\frac{mg}2(\sin\alpha\,\delta x_A+\cos\alpha\,\delta y_B)=0$ pour tout déplacement compatible. Avec $\delta x_A=-\frac{y_B}{x_A}\delta y_B$ : $x_A\cos\alpha=y_B\sin\alpha$, donc $x_A=y_B\tan\alpha$.
>
> Dans la liaison : $\frac{y_B^2}{\cos^2\alpha}=l^2$, d'où $\mathbf{d=y_B=l\cos\alpha=\frac{lh}b}$ (résultat du cours).
>
> Stabilité (ajout) : en posant $x_A=l\sin\beta$, $y_B=l\cos\beta$, $V=-\frac{mgl}2\cos(\beta-\alpha)$, minimal en $\beta=\alpha$ : **stable**.

> [!abstract]- Théorie brute (Rappel de cours) — Travaux virtuels
> À l'équilibre, liaisons parfaites : $\delta W=\sum\vec F_{app}\cdot\delta\vec r=0$ pour tout déplacement compatible avec les liaisons. Si tout est conservatif : $\frac{\partial V}{\partial q_i}=0$, stable si $V$ est minimal.

---

### Exercice 4 — Barre sur deux roues contre-rotatives `[Exercice en classe, 9 déc. 2026]`
- [ ] Une barre ($m$) est posée sur deux roues distantes de $d$, qui tournent vite en sens opposés (vers l'intérieur). Frottement $\mu_c$. $x$ : écart de $G$ au milieu.

![[phys101_sc7_barre_deux_roues.png|440]]

  a) $N_A$ et $N_B$ en fonction de $x$. b) Équation du mouvement et solution pour $x(0)=x_0$, $\dot x(0)=0$.

> [!tip]- Indice
> La barre ne tourne pas : $\vec M_G=0$. Chaque roue pousse vers l'intérieur.

> [!success]- Correction détaillée — Exercice 4
> a) $N_A+N_B=mg$ et $N_A\left(\frac d2+x\right)=N_B\left(\frac d2-x\right)$ :
> $$N_A=\frac{mg}d\left(\frac d2-x\right),\qquad N_B=\frac{mg}d\left(\frac d2+x\right)$$
> b) $m\ddot x=\mu_c(N_A-N_B)=-\frac{2\mu_cmg}dx$ : oscillateur harmonique, $\mathbf{\omega=\sqrt{\frac{2\mu_cg}d}}$, $x=x_0\cos\omega t$.
>
> À retenir : c'est aussi une façon de **mesurer** $\mu_c$. Si les roues tournaient vers l'extérieur, l'équilibre serait instable.

---

### Exercice 5 — Boule de bowling : glisse puis roule `[Maison]`
- [ ] Un cylindre plein ($m$, $R$) est lancé sur un sol horizontal avec la vitesse $v_0$, sans rotation. Frottement $\mu_c$.
  a) $v(t)$ et $\omega(t)$. b) Instant $t^*$ où le roulement sans glissement commence, vitesse finale. c) Énergie perdue. d) Vitesse finale en une ligne.

> [!tip]- Indice
> d) Moment cinétique par rapport à un point **du sol**.

> [!success]- Correction détaillée — Exercice 5
> a) $\dot v=-\mu_cg$ ; $\frac12mR^2\dot\omega=\mu_cmgR$ : $v=v_0-\mu_cgt$, $R\omega=2\mu_cgt$.
>
> b) $v=R\omega$ : $\mathbf{t^*=\frac{v_0}{3\mu_cg}}$, $\mathbf{v_f=\frac23v_0}$ (indépendant de $\mu_c$).
>
> c) $E_f=\frac34mv_f^2=\frac13mv_0^2$ : perte $\frac16mv_0^2$, un tiers de l'énergie initiale.
>
> d) Le frottement a un moment nul par rapport à un point du sol : $mv_0R=mv_fR+\frac12mR^2\frac{v_f}R=\frac32mv_fR$.
