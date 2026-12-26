---
title: "Ch. IV — Travail, énergie, puissance, stabilité"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch03_Oscillateur_I|Précédent]] · [[Ch05_Oscillateur_II|Suivant : Ch. V]]
> Source : slides « Leçon 4 » (`Energie.pdf`)

# IV. Travail, énergie, puissance

## 1. Travail et puissance
$$W=\vec F\cdot\vec{AB}\quad\text{(force constante)}\qquad W_{AB}=\int_A^B\vec F\cdot d\vec r\quad[\text J]$$
$$P=\frac{dW}{dt}=\vec F\cdot\vec v\quad[\text W]\qquad W_{12}=\int_{t_1}^{t_2}\vec F\cdot\vec v\,dt$$
La composante de $\vec F$ normale à la trajectoire ne travaille pas.

## 2. Potentiel
La force dérive d'un potentiel si le travail ne dépend pas du chemin, soit $\oint_C\vec F\cdot d\vec r=0$ pour tout cycle $C$.
$$V(P)=-\int_O^P\vec F\cdot d\vec r\qquad\vec F=-\vec\nabla V$$
- Gravité : $V=mgh$
- Ressort : $V=\frac12k(l-l_0)^2$

**Critère** (domaine simplement connexe) : $\vec F=-\vec\nabla V\iff\dfrac{\partial F_i}{\partial x_j}=\dfrac{\partial F_j}{\partial x_i}\ \forall i\neq j$.

> [!example] Exemples
> - $\vec F=(2x_1x_2x_3,\;x_1^2+x_2^2,\;x_3^2)$ : $\partial_2F_1=2x_1x_3\neq\partial_1F_2=2x_1$, non conservative.
> - $\vec F=(6x_1x_2,\;3x_1^2+x_3^2\cos x_2,\;2x_3\sin x_2)$ : conservative. Les slides écrivent $V=3x_1^2x_2+x_3^2\sin x_2$ ; avec la convention $\vec F=-\vec\nabla V$, c'est l'**opposé**.

## 3. Énergie cinétique et conservation
$$T=\tfrac12m\,\vec v\cdot\vec v\qquad T_2-T_1=W_{12}\quad\text{(théorème de l'énergie cinétique)}$$
Si la force est conservative, $E=T+V$ est constante.
- Preuve 1 : $\dot E=\dot V+\vec v\cdot\vec F=\dot V-\vec v\cdot\vec\nabla V=0$.
- Preuve 2 : $W_{12}=T_2-T_1=V_1-V_2$.

Unités : N = kg·m/s², J = kg·m²/s², W = kg·m²/s³.

## 4. Forces de liaison parfaites
Elles ne travaillent pas pour un déplacement compatible avec la contrainte : $\vec T\cdot d\vec r=0$ (réaction normale au plan incliné, tension alignée avec le fil).

## 5. Équilibre et stabilité
Équilibre : $\vec v=\vec 0$, $\vec a=\vec 0$, soit $\vec\nabla V(\bar{\vec r})=\vec0$.

> [!important] Critère de stabilité locale
> 1. $V$ a un minimum (strict) à l'équilibre ;
> 2. $\dot E\le0$.

- Masse-ressort : $E=\frac12m\dot x^2+\frac12kx^2$, $\dot E=0$, $\bar x=0$ stable.
- Pendule : $E=\frac12ml^2\dot\varphi^2+mgl(1-\cos\varphi)$, $\bar\varphi=0$ stable.
- Les courbes à $E$ constante sont les trajectoires dans le plan de phase : $\dot\varphi=\pm\sqrt{\frac{2}{ml^2}\big(E-mgl(1-\cos\varphi)\big)}$ (les slides écrivent $1+\cos\varphi$, coquille).

**Un degré de liberté** : équilibres où $\dfrac{dV}{d\varphi}=0$ ; stable si $\left.\dfrac{d^2V}{d\varphi^2}\right|_{\bar\varphi}>0$ (si $=0$, examiner les dérivées supérieures).
