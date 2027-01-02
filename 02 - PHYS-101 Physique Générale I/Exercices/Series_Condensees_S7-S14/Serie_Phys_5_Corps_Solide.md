---
title: "Module 5 — Corps solide : inertie, Steiner, roulement"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "7-8"
planning: "2026-12-30"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_4_Reperes_Tournants|← Module 4]] · [[Serie_Phys_6_Lagrange|Module 6 →]]

# Module 5 — Corps solide : inertie, Steiner, roulement

**Au planning :** mer. 30 déc. (Ex 1 à 3), jeu. 31 déc. (Ex 4 et 5) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch07_Corps_Solide]], module 4 (repères)

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Inerties de base et pendule pesant | Rapide |
| 2 | Cylindre + ressort sur une pente | À fond |
| 3 | Poulie massive à deux masses | À fond |
| 4 | Cube qui glisse contre disque qui roule | Rapide |
| 5 | Barre qui bascule et réaction au pivot | À fond |
| 6 | Et si tu veux vérifier que c'est acquis | Bonus |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!important] Module central
> Solides et Lagrange sont ce qu'il ne faut **jamais** sacrifier. Méthode constante : 1) cinématique et liaison (RSG), 2) $M\vec a_G=\sum\vec F$, 3) $\dot{\vec L}_G=\vec M_G$, 4) éliminer les forces de liaison, 5) vérifier la condition de contact.

> [!info] Sources
> Les exercices marqués « maison » ont été écrits pour cette série (pas de corrigé officiel). Les autres viennent du cours ou de la [[Annales_PG1|collection d'examens]].

---

### Exercice 1 — Inerties de base et pendule pesant `[Maison]`
- [ ] Barre homogène de masse $M$, longueur $L$.
  a) Calculer $I_G$ par intégration, puis $I_O$ à une extrémité (Steiner).
  b) La barre est suspendue par son extrémité $O$ (pivot fixe, sans frottement) et peut tourner dans un plan vertical. On l'écarte d'un petit angle $\theta$ de la verticale et on la lâche. Trouver la pulsation des petites oscillations.

  <div>
  <svg viewBox="0 0 320 270" width="320" height="270" role="img" aria-label="Barre suspendue au pivot O, écartée d'un angle theta, poids Mg en G">
  <line x1="110" y1="30" x2="110" y2="250" stroke="currentColor" stroke-dasharray="5 5" opacity="0.5"/>
  <line x1="110" y1="30" x2="200" y2="218" stroke="#4a90d9" stroke-width="10" stroke-linecap="round"/>
  <path d="M110 80 A50 50 0 0 0 131.6 75.1" fill="none" stroke="currentColor" stroke-width="1.5"/>
  <line x1="155" y1="124" x2="155" y2="180" stroke="#d9534f" stroke-width="3"/>
  <path d="M149 176 L161 176 L155 189 Z" fill="#d9534f"/>
  <circle cx="110" cy="30" r="6" fill="currentColor"/>
  <circle cx="155" cy="124" r="5" fill="currentColor"/>
  <g fill="currentColor" font-size="14">
  <text x="30" y="24">O (pivot)</text>
  <text x="115" y="98">θ</text>
  <text x="168" y="122">G (à L/2 de O)</text>
  <text x="163" y="180">Mg</text>
  <text x="210" y="232">bout libre</text>
  </g>
  </svg>
  </div>

  c) On soude à l'autre bout un disque plein (masse $m$, rayon $R$, dans le plan d'oscillation, centre à la distance $L$ de $O$). Nouveau $I_O$ ?

> [!tip]- Indice
> Une masse soudée **ne se met pas** en point matériel : il faut ajouter son propre $I_G$.

> [!success]- Correction détaillée — Exercice 1
> a) $I_G=\int_{-L/2}^{L/2}\frac ML x^2dx=\mathbf{\frac1{12}ML^2}$, $I_O=\frac1{12}ML^2+M\frac{L^2}4=\mathbf{\frac13ML^2}$.
>
> b) $\frac13ML^2\ddot\theta=-Mg\frac L2\sin\theta\Rightarrow\omega=\mathbf{\sqrt{\frac{3g}{2L}}}$.
>
> c) $I_O=\frac13ML^2+\frac12mR^2+mL^2$.

> [!abstract]- Théorie brute (Rappel de cours) — Inertie
> $I_\Delta=\int d^2\,dm$. Steiner : $I_A=I_G+Md^2$, **toujours depuis $G$**.
> Disque / cylindre plein $\frac12MR^2$ ; anneau $MR^2$ ; sphère pleine $\frac25MR^2$ ; barre $\frac1{12}ML^2$ en $G$, $\frac13ML^2$ au bout.
> Énergie : $T=\frac12Mv_G^2+\frac12I_G\omega^2$, ou $T=\frac12I_C\omega^2$ si $C$ est instantanément au repos.
>
> **Le cours complet** (idée, tenseur, Steiner, intégrales, pièges, test) :
>
> ![[Ch07_Corps_Solide#3. Inertie]]
>
> ![[Ch07_Corps_Solide#4. Steiner]]
>
> ![[Ch07_Corps_Solide#5. Corps continus]]

---

### Exercice 2 — Cylindre + ressort sur une pente `[Maison, d'après Assimilation 13 Ex 1]`
- [ ] Un cylindre plein ($m$, $R$) roule **sans glisser** sur une pente $\alpha$. Son axe est attaché à un ressort ($k$, $l_0$) parallèle à la pente et fixé en haut. $x$ est la longueur du ressort.
  a) Équation du mouvement. b) Position d'équilibre et pulsation. c) Force de frottement $F$ en fonction de l'écart $u=x-x_{eq}$ et amplitude maximale sans glissement ($\mu_s$).

> [!tip]- Indice
> $F$ est une inconnue : $m\ddot x=mg\sin\alpha-k(x-l_0)-F$, et la rotation donne $FR=\frac12mR^2\ddot\theta$ avec $\ddot x=R\ddot\theta$.

> [!success]- Correction détaillée — Exercice 2
> a) $F=\frac12m\ddot x$, donc $\mathbf{\frac32m\ddot x+k(x-l_0)=mg\sin\alpha}$.
>
> b) $x_{eq}=l_0+\frac{mg\sin\alpha}k$, $\mathbf{\omega=\sqrt{\frac{2k}{3m}}}$ (et non $\sqrt{k/m}$ : la rotation ajoute de l'inertie).
>
> c) $\ddot u=-\frac{2k}{3m}u$, donc $F=-\frac k3u$. Avec $N=mg\cos\alpha$, il faut $\frac k3|u|\le\mu_smg\cos\alpha$ :
> $$A_{max}=\frac{3\mu_smg\cos\alpha}k$$

---

### Exercice 3 — Poulie massive à deux masses `[Exercice en classe, 18 nov. 2026]`
- [ ] Un disque ($M$, $R$) tourne sans frottement autour de $O$. Une masse $m_1$ est fixée au disque par une tige légère, à la distance $d$ de $O$. Un fil enroulé porte la masse $m_2$. $\theta$ est l'angle entre la tige et l'horizontale ($m_1$ descend quand $\theta$ augmente).

![[phys101_sc5_poulie_deux_masses.png|330]]

  a) Par Newton + moment cinétique, trouver l'équation du mouvement en $\theta$ (éliminer $T$).
  b) Positions d'équilibre et condition d'existence. Lesquelles sont stables ?
  c) Pulsation des petites oscillations.

> [!tip]- Indice
> Deux systèmes, une liaison $\ddot y=R\ddot\theta$. Le moment de $m_1$ par rapport à $O$ est $m_1gd\cos\theta$.

> [!success]- Correction détaillée — Exercice 3
> a) $m_2$ : $m_2R\ddot\theta=T-m_2g$. Disque + $m_1$ : $\left(\frac12MR^2+m_1d^2\right)\ddot\theta=m_1gd\cos\theta-TR$. On élimine $T$ :
> $$\boxed{\left(m_2R^2+\tfrac12MR^2+m_1d^2\right)\ddot\theta=m_1gd\cos\theta-m_2gR}$$
> b) $\cos\theta_0=\dfrac{m_2R}{m_1d}$, possible si $m_2R<m_1d$. Deux solutions $\pm\theta_0$. En posant $f(\theta)$ le membre de droite, $f'(\theta_0)=-m_1gd\sin\theta_0$ : **stable pour $\theta_0>0$** ($m_1$ sous l'horizontale), instable pour $-\theta_0$.
>
> c) On pose $I=m_2R^2+\frac12MR^2+m_1d^2$ et $\theta=\theta_0+\varepsilon$ avec $\varepsilon$ petit. Comme $\theta_0$ est constant, $\ddot\theta=\ddot\varepsilon$ :
> $$I\ddot\varepsilon=m_1gd\cos(\theta_0+\varepsilon)-m_2gR$$
> Formule d'addition, puis $\cos\varepsilon\approx1$ et $\sin\varepsilon\approx\varepsilon$ (**c'est de là que vient le sinus**) :
> $$\cos(\theta_0+\varepsilon)=\cos\theta_0\cos\varepsilon-\sin\theta_0\sin\varepsilon\approx\cos\theta_0-\varepsilon\sin\theta_0$$
> On remplace :
> $$I\ddot\varepsilon=\underbrace{m_1gd\cos\theta_0-m_2gR}_{=\,0\text{ (équilibre, voir b)}}-m_1gd\sin\theta_0\,\varepsilon$$
> On reconnaît l'oscillateur harmonique $\ddot\varepsilon+\omega^2\varepsilon=0$ :
> $$\ddot\varepsilon+\frac{m_1gd\sin\theta_0}{I}\,\varepsilon=0$$
> d'où, avec $\sin\theta_0>0$ (équilibre stable) :
> $$\omega=\sqrt{\frac{m_1gd\sin\theta_0}{m_2R^2+\frac12MR^2+m_1d^2}}$$
>
> *Raccourci (Taylor à l'ordre 1) :* $f(\theta_0+\varepsilon)\approx f(\theta_0)+f'(\theta_0)\,\varepsilon$ avec $f(\theta_0)=0$, donc $\omega^2=-f'(\theta_0)/I$.
>
> *Dans les notes manuscrites, la dernière page échange $m_1$ et $m_2$ dans le dénominateur : garde la version ci-dessus.*

---

### Exercice 4 — Cube qui glisse contre disque qui roule [[PG1_collection_avant_2018.pdf#page=52|Collection P46]]
- [ ] Un solide part du repos en haut d'une pente et descend d'une hauteur $\Delta h$. Vitesse de $G$ en bas : a) cube sans frottement, b) disque plein qui roule sans glisser, c) anneau, d) sphère pleine. Classer.

> [!tip]- Indice
> Énergie. En RSG le frottement ne travaille pas, car $\vec v_C=0$.

> [!success]- Correction détaillée — Exercice 4
> Avec $I_G=\beta mR^2$ : $mg\Delta h=\frac12mv^2(1+\beta)$, donc $v=\sqrt{\dfrac{2g\Delta h}{1+\beta}}$.
>
> a) $\beta=0$ : $\sqrt{2g\Delta h}$. b) $\beta=\frac12$ : $\sqrt{\frac43g\Delta h}$. c) $\beta=1$ : $\sqrt{g\Delta h}$. d) $\beta=\frac25$ : $\sqrt{\frac{10}7g\Delta h}$.
>
> Classement : cube, sphère, disque, anneau. Ni $m$ ni $R$ n'interviennent.

---

### Exercice 5 — Barre qui bascule et réaction au pivot `[Maison]`
- [ ] Une barre ($M$, $L$) articulée en $O$ (sans frottement) est lâchée depuis la verticale **vers le haut**, vitesse initiale négligeable. $\theta$ est l'angle depuis cette verticale.
  a) $\dot\theta^2$ et $\ddot\theta$ en fonction de $\theta$. b) Réaction en $O$, composantes radiale et tangentielle. c) Pour quel angle la composante radiale change-t-elle de signe ?

> [!tip]- Indice
> L'énergie donne $\dot\theta^2$. Puis $M\vec a_G=\vec R+M\vec g$ avec $\vec a_G=-\frac L2\dot\theta^2\hat e_r+\frac L2\ddot\theta\hat e_\theta$.

> [!success]- Correction détaillée — Exercice 5
> a) $\frac12\cdot\frac13ML^2\dot\theta^2=Mg\frac L2(1-\cos\theta)$ :
> $$\dot\theta^2=\frac{3g}L(1-\cos\theta),\qquad\ddot\theta=\frac{3g}{2L}\sin\theta$$
> b) Radial : $R_r-Mg\cos\theta=-M\frac L2\dot\theta^2\Rightarrow\mathbf{R_r=\frac{Mg}2(5\cos\theta-3)}$.
> Tangentiel : $R_\theta+Mg\sin\theta=M\frac L2\ddot\theta\Rightarrow\mathbf{R_\theta=-\frac{Mg}4\sin\theta}$.
>
> c) $\cos\theta=\frac35$, $\theta\approx53^\circ$ : la barre passe de « pousse sur le pivot » à « tire dessus ».
>
> Contrôle en $\theta=0$ : $R_r=Mg$. Correct.

---

### Exercice 6 — Et si tu veux vérifier que c'est acquis `[Renvois]`
- [ ] Sans indice, au choix : [[Exos_S1-S8_Mecanique_Solide_Euler|cylindre en RSG par deux méthodes]] (Ex 6), [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|cylindre dans un berceau]] (Ex 2), [[Test_Blanc_Decembre_2026|cylindre « demi-lune »]].

> [!tip]- Indice
> Si tu bloques sur la mise en équation et pas sur le calcul, note-le dans le Suivi : c'est l'information utile.
