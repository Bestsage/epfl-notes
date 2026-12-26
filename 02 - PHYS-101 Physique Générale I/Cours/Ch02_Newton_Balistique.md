---
title: "Ch. II — Lois de Newton et balistique"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch01_Vecteurs_Cinematique|Précédent : Ch. I]] · [[Ch03_Oscillateur_I|Suivant : Ch. III]]
> Source : slides « Leçon 2 » (`Newton_Complet.pdf`)

# II. Newton et balistique

## 1. Les trois lois
1. **Persévérance** : sans force, mouvement rectiligne uniforme dans un référentiel galiléen (au repos ou en translation uniforme).
2. **Force** : $\vec F=\dfrac{d\vec p}{dt}$, avec $\vec p=m\vec v$. Masse constante : $\vec F=m\vec a$.
3. **Action-réaction** : $\vec F_{i\to j}=-\vec F_{j\to i}$.

Les forces sur un même point s'additionnent vectoriellement : $m_1\dot{\vec v}_1=\vec F_1^{ext}+\vec F_{2\to1}+\vec F_{3\to1}$.

## 2. Moments
$$\vec M_O=\sum_\alpha\vec{OP}_\alpha\wedge\vec F_\alpha\qquad\vec L_O=\sum_\alpha\vec{OP}_\alpha\wedge m_\alpha\vec v_\alpha\qquad\frac{d\vec L_O}{dt}=\vec M_O$$
- $\vec M_O$ : tendance à faire tourner autour de $O$.
- $\vec L_O$ : capacité à résister à la mise en rotation autour de $O$.

> [!abstract] Démonstration (un point)
> $\dfrac{d}{dt}(\vec{OP}\wedge m\vec v)=\underbrace{\vec v\wedge m\vec v}_{=0}+\vec{OP}\wedge\vec F=\vec M_O$

## 3. Centre de masse
$$\vec{OG}=\frac1M\sum_\alpha m_\alpha\vec{OP}_\alpha\qquad M=\sum_\alpha m_\alpha$$
Exemple : $m_1=1$ kg, $m_2=3$ kg distantes de 30 cm : $G$ est à 22,5 cm de $m_1$.

**Théorèmes**
- $G$ ne dépend pas de l'origine $O$ choisie.
- $\sum_\alpha m_\alpha\vec{GP}_\alpha=\vec0$, donc la quantité de mouvement totale dans le référentiel du centre de masse est nulle.
- $\vec p=M\vec v_G$
- **Théorème du centre de masse** : $M\dot{\vec v}_G=\sum\vec F^{ext}$ (les forces intérieures s'annulent par la 3ᵉ loi).

## 4. Méthode en 7 étapes
1. Référentiel et repère
2. Coordonnées et liaisons
3. Forces en présence, modèle de force
4. Lois de Newton
5. Équations du mouvement
6. Résoudre et/ou déterminer les constantes du mouvement
7. Répondre aux questions

## 5. Balistique sans frottement
Poids $m\vec g$, $\vec g=-g\hat z$ :
$$\ddot x=0,\quad\ddot y=0,\quad\ddot z=-g$$
$$x(t)=\dot x_0t+x_0\qquad y(t)=\dot y_0t+y_0\qquad z(t)=-\tfrac12gt^2+\dot z_0t+z_0$$
Les constantes d'intégration (autant que l'ordre total) sont fixées par les conditions initiales.

## 6. Balistique avec frottement
$\vec F_f=-b\vec v$, donc $m\vec a=m\vec g-b\vec v$ :
$$\ddot x=-\frac bm\dot x\qquad\ddot y=-\frac bm\dot y\qquad\ddot z=-g-\frac bm\dot z$$
Résolution : voir [[Ch05_Oscillateur_II]] et l'exercice d'assimilation.

> [!tip] Signes
> En notation vectorielle, tous les termes s'écrivent avec $+$. L'orientation n'apparaît qu'à la projection sur le repère.

## 7. Problème à deux corps
$$\vec r_G=\frac{m_1\vec r_1+m_2\vec r_2}{m_1+m_2}\qquad\vec r=\vec r_2-\vec r_1\qquad M=m_1+m_2\qquad\mu=\frac{m_1m_2}{m_1+m_2}$$
$$M\ddot{\vec r}_G=\vec F_1^{ext}+\vec F_2^{ext}\qquad\mu\ddot{\vec r}=\vec F_{1\to2}+\frac{\mu}{m_2}\vec F_2^{ext}-\frac{\mu}{m_1}\vec F_1^{ext}$$
Si les forces extérieures sont proportionnelles aux masses (gravité), elles disparaissent de l'équation relative.
