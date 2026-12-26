---
title: "Module 6 — Lagrange & forces généralisées"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "10-13"
planning: "2027-01-02"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_5_Corps_Solide|← Module 5]] · [[Serie_Phys_7_Statique_Frottement|Module 7 →]]

# Module 6 — Lagrange & forces généralisées

**Au planning :** sam. 2 janv. (Ex 1 à 4), lun. 4 janv. (Ex 5) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** [[Ch10_Lagrange_I]], [[Ch11_Lagrange_II]], [[Ch13_Frottement]], module 5

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | La poulie du module 5, par Lagrange | Rapide |
| 2 | Pendule élastique | À fond |
| 3 | Deux masses reliées à travers un trou : variable cyclique | À fond |
| 4 | Cylindre qui roule sur un coin mobile | À fond |
| 5 | Forces non conservatives : force généralisée | À fond |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

> [!abstract] La recette, à réciter avant chaque exercice
> 1. Liaisons holonomes ? 2. Nombre $n$ de degrés de liberté. 3. Choisir $q_1..q_n$. 4. **Positions** dans un repère fixe, puis dériver. 5. $T$ (points + solides). 6. $V$. 7. $L=T-V$. 8. $\frac d{dt}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}=Q_i$. 9. Tester un cas limite.

> [!info] Sources
> « Maison » = écrit pour cette série, sans corrigé officiel. L'examen blanc 2021 (dim. 3 janv.) sert de test juste après.

---

### Exercice 1 — La poulie du module 5, par Lagrange `[Exercice en classe, 18 nov. 2026]`
- [ ] Reprendre l'exercice 3 du [[Serie_Phys_5_Corps_Solide|module 5]] avec $q=\theta$ : $T$, $V$, $L$, équation. Comparer la longueur des deux solutions.

> [!tip]- Indice
> $y_{m_2}=R\theta-y_0$, hauteur de $m_1$ : $-d\sin\theta$.

> [!success]- Correction détaillée — Exercice 1
> $T=\frac12\left(m_2R^2+\frac12MR^2+m_1d^2\right)\dot\theta^2$, $V=m_2gR\theta-m_1gd\sin\theta+\text{cste}$.
> $$\left(m_2R^2+\tfrac12MR^2+m_1d^2\right)\ddot\theta+m_2gR-m_1gd\cos\theta=0$$
> Même équation qu'au module 5, mais la tension n'apparaît jamais.

---

### Exercice 2 — Pendule élastique `[Maison]`
- [ ] Une masse $m$ pend au bout d'un ressort ($k$, $l_0$) fixé en $O$, dans un plan vertical. Coordonnées $r$, $\theta$ ($\theta$ depuis la verticale descendante).
  a) $L$ et les deux équations. b) Équilibre stable. c) Pulsations des petites oscillations en $r$ et en $\theta$.

> [!tip]- Indice
> Polaires : $v^2=\dot r^2+r^2\dot\theta^2$. N'oublie pas que $\frac d{dt}(r^2\dot\theta)$ donne deux termes.

> [!success]- Correction détaillée — Exercice 2
> a) $L=\frac12m(\dot r^2+r^2\dot\theta^2)+mgr\cos\theta-\frac12k(r-l_0)^2$
> $$r:\ m\ddot r-mr\dot\theta^2-mg\cos\theta+k(r-l_0)=0\qquad\theta:\ r\ddot\theta+2\dot r\dot\theta+g\sin\theta=0$$
> b) $\theta=0$, $r_0=l_0+\frac{mg}k$.
>
> c) Au premier ordre les deux se découplent : $\omega_r=\sqrt{\frac km}$, $\omega_\theta=\sqrt{\frac g{r_0}}$.

---

### Exercice 3 — Deux masses reliées à travers un trou : variable cyclique `[Maison]`
- [ ] $m$ glisse sans frottement sur une table horizontale, reliée par un fil (longueur constante) passant par un trou $O$ à une masse $M$ qui pend verticalement. Coordonnées polaires $(r,\varphi)$ de $m$.
  a) $L$, variable cyclique et grandeur conservée $\ell$. b) Équation en $r$ seule. c) Rayon $r_0$ du mouvement circulaire. d) Pulsation des petites oscillations radiales autour de $r_0$.

> [!tip]- Indice
> Quand $r$ augmente, $M$ **monte** : $V=Mgr+\text{cste}$. Remplace $\dot\varphi$ par $\ell$ dans l'**équation**, jamais dans $L$.

> [!success]- Correction détaillée — Exercice 3
> a) $L=\frac12(m+M)\dot r^2+\frac12mr^2\dot\varphi^2-Mgr$. $\varphi$ n'apparaît pas : $\ell=mr^2\dot\varphi=$ cste.
>
> b) $(m+M)\ddot r=mr\dot\varphi^2-Mg=\dfrac{\ell^2}{mr^3}-Mg$.
>
> c) $r_0^3=\dfrac{\ell^2}{mMg}$.
>
> d) $r=r_0+\varepsilon$ : $(m+M)\ddot\varepsilon=-\frac{3\ell^2}{mr_0^4}\varepsilon=-\frac{3Mg}{r_0}\varepsilon$, donc $\mathbf{\omega=\sqrt{\frac{3Mg}{(m+M)r_0}}}$. L'orbite circulaire est stable.

> [!abstract]- Théorie brute (Rappel de cours) — Coordonnée cyclique
> Si $\frac{\partial L}{\partial q_k}=0$, alors $p_k=\frac{\partial L}{\partial\dot q_k}$ est constant. C'est la version Lagrange de la conservation de la quantité de mouvement ou du moment cinétique.

---

### Exercice 4 — Cylindre qui roule sur un coin mobile `[Maison]`
- [ ] Un coin de masse $M$ et d'angle $\alpha$ glisse sans frottement sur le sol. Un cylindre plein ($m$, $R$) roule sans glisser dessus. $X$ : position du coin ; $s$ : distance parcourue par le cylindre le long de la pente (vers le bas, dans le sens des $X$ croissants).
  a) $T$, $V$, $L$. b) Grandeur conservée. c) $\ddot s$ et $\ddot X$. d) Vérifier la limite $M\to\infty$.

> [!tip]- Indice
> $\vec v_G=(\dot X+\dot s\cos\alpha,\,-\dot s\sin\alpha)$ et $\omega=\dot s/R$ : le RSG se fait **par rapport au coin**.

> [!success]- Correction détaillée — Exercice 4
> a) $T=\frac12M\dot X^2+\frac12m(\dot X^2+\dot s^2+2\dot X\dot s\cos\alpha)+\frac14m\dot s^2$, $V=-mgs\sin\alpha$.
>
> b) $X$ cyclique : $(M+m)\dot X+m\dot s\cos\alpha=$ cste (quantité de mouvement horizontale).
>
> c) Équation en $s$ : $\frac32m\ddot s+m\ddot X\cos\alpha=mg\sin\alpha$, avec $\ddot X=-\frac{m\cos\alpha}{M+m}\ddot s$ :
> $$\ddot s=\frac{2(M+m)g\sin\alpha}{3(M+m)-2m\cos^2\alpha},\qquad\ddot X=-\frac{2mg\sin\alpha\cos\alpha}{3(M+m)-2m\cos^2\alpha}$$
> d) $M\to\infty$ : $\ddot s\to\frac23g\sin\alpha$, le résultat du cylindre sur pente fixe, et $\ddot X\to0$.

---

### Exercice 5 — Forces non conservatives : force généralisée `[Maison, méthode de l'Assimilation 13]`
- [ ] Un pendule ($m$, $l$) subit une force horizontale constante $F\hat x$ et un frottement visqueux $-b\vec v$.
  a) Calculer $Q_\theta$ avec $Q=\sum\vec F\cdot\frac{\partial\vec r}{\partial\theta}$. b) Équation du mouvement. c) Angle d'équilibre et pulsation propre (sans amortissement) autour de cet équilibre.
  d) Puis refaire [[SerieAssimilation_13.pdf|Assimilation 13]], question 2 (cylindre qui roule en glissant).

> [!tip]- Indice
> $\vec r=l(\sin\theta,-\cos\theta)$ donc $\frac{\partial\vec r}{\partial\theta}=l(\cos\theta,\sin\theta)=l\hat e_\theta$, et $\vec v=l\dot\theta\hat e_\theta$.

> [!success]- Correction détaillée — Exercice 5
> a) $Q_\theta=Fl\cos\theta-bl^2\dot\theta$ (le poids est dans $V$, ne pas le compter deux fois).
>
> b) $ml^2\ddot\theta+bl^2\dot\theta+mgl\sin\theta=Fl\cos\theta$.
>
> c) $\tan\theta_0=\frac F{mg}$. En linéarisant : $\omega_0^2=\frac{g\cos\theta_0+\frac Fm\sin\theta_0}{l}=\frac{\sqrt{g^2+(F/m)^2}}l$ : un pendule dans une pesanteur apparente inclinée.
>
> d) Avec $s=\operatorname{sign}(\dot x+R\dot\theta)$ : $Q_x=-\mu_cmg\cos\alpha\,s$, $Q_\theta=R\,Q_x$. Détail dans [[Exos_Assimilation_Theorie|Assimilation]], §13.

> [!abstract]- Théorie brute (Rappel de cours) — Force généralisée
> $Q_i=\sum_k\vec F_k\cdot\frac{\partial\vec r_k}{\partial q_i}$, pour les forces **non** comprises dans $V$. Les liaisons parfaites donnent $Q_i=0$. Le frottement statique en RSG aussi (point de contact au repos).
