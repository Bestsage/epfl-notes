---
title: "Test blanc — 26 octobre 2026"
course: "PHYS-101"
type: "examen-blanc"
tags: [epfl/ba1, epfl/phys-101, type/examen]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · PDF : [[MullhauptPG1_TestBlanc2026_oct.pdf|énoncé]], [[MullhauptPG1_TestBlanc2026_oct_corrige.pdf|corrigé officiel]]

Fais-le sans ouvrir les corrigés. Les figures des QCM sont dans le PDF.

## Problème : paire de perles précieuses (10 points)
Deux perles identiques de masse $m$ (points matériels) coulissent sans frottement sur un long rail rectiligne horizontal de masse nulle, qui glisse lui-même sans frottement sur une table à coussin d'air. Elles sont reliées par un ressort ($k$, longueur à vide $D_0$).

- **a)** Quel est le mouvement le plus général possible du centre de masse ? Justifier.
- **b)** On les écarte à $D_{init}>D_0$ et on les lâche à $t=0$ sans vitesse. Trouver et résoudre l'équation de $D(t)$. Nature du mouvement ?
- **c)** Autres conditions initiales : à $t=0$ le ressort est comprimé de moitié, l'énergie cinétique est minimale mais non nulle ($T_0$), le centre de masse est en 0. Trouver l'instant et les positions des perles quand : (1) l'énergie potentielle redevient maximale ; (2) l'énergie cinétique est maximale pour la première fois.
- **d)** (facultatif) Le rail tourne à $\Omega$ constant autour de l'axe vertical passant par le centre de masse, avec $D=D_1$ constant. Calculer $D_1$.

> [!success]- Corrigé
> **a)** Poids et soutien du rail se compensent : $\sum\vec F^{ext}=0$, le centre de masse a un mouvement rectiligne uniforme.
>
> **b)** $m\ddot x_1=k(D-D_0)$, $m\ddot x_2=-k(D-D_0)$, avec $D=x_2-x_1$ :
> $$\ddot D+\frac{2k}{m}(D-D_0)=0\qquad D(t)=D_0+(D_{init}-D_0)\cos\Big(\sqrt{\tfrac{2k}{m}}\,t\Big)$$
> Oscillateur harmonique, $\omega=\sqrt{2k/m}$.
>
> **c)** $D(t)=D_0-\frac{D_0}{2}\cos\omega t$. À $t=0$, $\dot D=0$ et $T_0=mv_G^2$, donc $v_G=\pm\sqrt{T_0/m}$. $x_{1,2}=v_Gt\mp D/2$.
> 1. $t_1=\pi/\omega=\pi\sqrt{m/2k}$, $D=\frac32D_0$, $x_{1,2}=v_Gt_1\mp\frac34D_0$
> 2. $D=D_0$ à $t_2=\pi/2\omega$, $x_{1,2}=v_Gt_2\mp D_0/2$
>
> **d)** Référentiel tournant (Coriolis nulle) : $k(D_1-D_0)=m\Omega^2D_1/2$, donc $D_1=\dfrac{2kD_0}{2k-m\Omega^2}$, valable pour $\Omega<\sqrt{2k/m}$.

## QCM 1 : machine d'Atwood
Poulie et fil de masse négligeable, fil sans glissement, on observe $\ddot z_1>0$. On remplace la poulie par une poulie homogène de masse $M$. La nouvelle accélération $\ddot z_1'$ :
- [ ] est plus grande
- [ ] est plus petite
- [ ] ne change pas
- [ ] dépend des conditions initiales
- [ ] augmente avec le temps
- [ ] diminue avec le temps

> [!success]- Corrigé
> **Plus petite.** $\ddot z_1=\dfrac{(\dots)g}{m_1+m_2+I/R^2}$ : la poulie ajoute une masse équivalente $I/R^2$.

## QCM 2 : ressort sur plan incliné
Point de masse $m$ attaché à un ressort fixé, sans frottement sur un plan incliné d'angle $\alpha>0$.
- [ ] Il n'existe pas de point d'équilibre
- [ ] L'équilibre est au minimum de l'énergie potentielle de pesanteur
- [ ] L'équilibre est au minimum de la somme des énergies potentielles élastique et de pesanteur
- [ ] Il y a deux points d'équilibre (un par potentiel)
- [ ] L'équilibre est au minimum de l'énergie cinétique
- [ ] L'équilibre est au minimum de l'énergie potentielle élastique

> [!success]- Corrigé
> **Minimum de la somme** $V_{élast}+V_{pes}$.
