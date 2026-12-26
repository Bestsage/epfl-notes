---
title: "Ch. XI — Lagrange II"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours, theme/lagrange]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch10_Lagrange_I|Précédent]] · [[Ch12_Kepler_Forces_Centrales|Suivant : Ch. XII]]
> Source : slides « Leçon 11 » (`LagrangeII_complet.pdf`)

# XI. Lagrange II

## 1. Liaisons parfaites
Contrainte dont les forces ne travaillent pas lors d'un déplacement compatible : fil, surface plane, glissière en rotation uniforme, bille sur sphère. Elle s'écrit $C(x,y,z,t)=0$ :

| Système | Contrainte |
|---|---|
| Plan passant par $O$ | $c_1x+c_2y+c_3z=0$ |
| Sphère | $x^2+y^2+z^2-R^2=0$ |
| Pendule simple | $x^2+y^2-L^2=0$ |
| Glissière hémisphérique tournante | $x^2+y^2+z^2=R^2$ et $x\sin\Omega t=y\cos\Omega t$ |

## 2. Principe de d'Alembert
**Déplacement virtuel** $\delta\vec r$ : infinitésimal, à **temps figé**, compatible avec la contrainte :
$$\frac{\partial C}{\partial x}\delta x+\frac{\partial C}{\partial y}\delta y+\frac{\partial C}{\partial z}\delta z=0$$
**Travail virtuel** : $\delta W=\vec F\cdot\delta\vec r$.
$$\boxed{\vec T\cdot\delta\vec r=0}\quad\text{(les forces de liaison parfaite ne travaillent pas)}$$

## 3. Pendule simple revisité
$m\ddot x=mg+T_x$, $m\ddot y=T_y$, avec $x=l\cos\theta$, $y=l\sin\theta$ : $\delta x=-l\sin\theta\,\delta\theta$, $\delta y=l\cos\theta\,\delta\theta$.

D'Alembert élimine $\vec T$ : $m\ddot x\,\delta x+m\ddot y\,\delta y=mg\,\delta x$, d'où $ml^2\ddot\theta\,\delta\theta=-mgl\sin\theta\,\delta\theta$ et
$$\ddot\theta=-\frac gl\sin\theta$$
Aucune hypothèse sur la direction de $\vec T$ n'est nécessaire.

## 4. D'où viennent les équations de Lagrange
1. Écrire le travail virtuel des forces inertielles et potentielles ; la liaison ne contribue pas.
2. Leibniz à l'envers, par exemple :
$$m\ddot x\frac{\partial x}{\partial\theta}=\frac{d}{dt}\frac{\partial}{\partial\dot\theta}\left(\tfrac12m\dot x^2\right)-\frac{\partial}{\partial\theta}\left(\tfrac12m\dot x^2\right)$$
3. En sommant : $\left[\dfrac{d}{dt}\dfrac{\partial T}{\partial\dot\theta}-\dfrac{\partial T}{\partial\theta}\right]\delta\theta$
4. Côté droit : $mg\,\delta x=-\dfrac{\partial V}{\partial\theta}\delta\theta$ avec $V=-mgl\cos\theta+$ cte
5. $\delta\theta$ arbitraire, on pose $L=T-V$ :
$$\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}-\frac{\partial L}{\partial\theta}=0$$
Avec des forces non conservatives, il faudrait une force généralisée $Q_\theta$ à droite.

## 5. Exemple : glissière hémisphérique tournante
Coordonnées sphériques avec $z=r\cos\theta$ ($\theta$ mesuré depuis le haut), $r=$ cte, $\dot\phi=\Omega$ :
$$a_r=-r\dot\theta^2-r\Omega^2\sin^2\theta\quad a_\theta=r\ddot\theta-r\Omega^2\sin\theta\cos\theta\quad a_\phi=2r\Omega\dot\theta\cos\theta$$
Dynamique : $ma_r=T_r-mg\cos\theta$, $ma_\theta=T_\theta+mg\sin\theta$, $ma_\phi=T_\phi$.

Déplacement virtuel : $\delta r=0$, $\delta\phi=0$, $\delta\theta$ quelconque, donc $T_\theta=0$ :
$$\boxed{r\ddot\theta-r\Omega^2\sin\theta\cos\theta-g\sin\theta=0}$$
