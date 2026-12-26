---
title: "Ch. VI — Rotations, Poisson, cylindriques et sphériques"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch05_Oscillateur_II|Précédent]] · [[Ch07_Corps_Solide|Suivant : Ch. VII]]
> Source : slides « Leçon 6 » (`Rotations.pdf`)

# VI. Rotations

## 1. Moment de force et moment cinétique
- Leviers : $F_1d_1=F_2d_2$.
- Rotation plane : $\delta W=\vec F\cdot d\vec r=M\,d\theta$ avec $M=xF_y-yF_x$ (car $dx=-y\,d\theta$, $dy=x\,d\theta$).
$$\vec M_A=\sum_\alpha\vec{AP}_\alpha\wedge\vec F_\alpha\qquad\vec L_A=\sum_\alpha\vec{AP}_\alpha\wedge m_\alpha\vec v_\alpha\qquad\dot{\vec L}_O=\vec M_O\qquad\dot{\vec L}_G=\vec M_G$$
Sans moment extérieur, $\vec L$ (en $O$ fixe ou en $G$) est conservé.

## 2. Rotations planes
| Le point tourne, repère fixe | Le repère tourne, point fixe |
|---|---|
| $\begin{pmatrix}\alpha'\\\beta'\end{pmatrix}=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}\begin{pmatrix}\alpha\\\beta\end{pmatrix}$ | $\begin{pmatrix}\alpha'\\\beta'\end{pmatrix}=\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}\begin{pmatrix}\alpha\\\beta\end{pmatrix}$ |

## 3. Rotation 3D d'axe $\hat n$ et d'angle $\theta$ ($P\to Q$)
$C$ = projection de $P$ sur l'axe : $\vec{OC}=(\vec{OP}\cdot\hat n)\hat n$ et $\vec{CQ}=\cos\theta\,\vec{CP}+\sin\theta\,\hat n\wedge\vec{CP}$. D'où
$$\vec{OQ}=\cos\theta\,\vec{OP}+(1-\cos\theta)(\vec{OP}\cdot\hat n)\hat n+\sin\theta\,\hat n\wedge\vec{OP}$$
$$\boxed{R_{\theta,n}=\cos\theta\,I+(1-\cos\theta)\hat n\hat n^T+\sin\theta\,[\hat n\wedge]}\qquad[\hat n\wedge]=\begin{pmatrix}0&-n_3&n_2\\n_3&0&-n_1\\-n_2&n_1&0\end{pmatrix}$$
Quand c'est le repère qui tourne : utiliser $R_{\theta,n}^{-1}$.

## 4. Formule de Poisson
$$\boxed{\dot{\vec r}=\vec\omega\wedge\vec r}\qquad\vec\omega=\dot\theta\,\hat n\qquad(\|\vec r\|=\text{cte})$$
Preuve : $\dot{\vec r}=\dfrac{R(d\theta)-R(-d\theta)}{2\,dt}\vec r=\dfrac{d\theta}{dt}[\hat n\wedge]\vec r$ (les termes en $\cos$ s'annulent). Autres preuves : Taylor, ou dérivée de $R$ en $\theta=0$.

> [!important] Composition
> Les rotations finies **ne commutent pas**. Les rotations infinitésimales d'axes concourants commutent et s'additionnent : $\vec\omega=\vec\omega_1+\vec\omega_2$.

## 5. Coordonnées cylindriques $(\rho,\phi,z)$
$x_1=\rho\cos\phi$, $x_2=\rho\sin\phi$, $x_3=z$ ; rotation du repère d'angle $\phi$ autour de l'axe 3, $\vec\omega=\dot\phi\,\vec e_z$.
$$\dot{\vec e}_\rho=\dot\phi\,\vec e_\phi\qquad\dot{\vec e}_\phi=-\dot\phi\,\vec e_\rho$$
$$\vec v=\dot\rho\,\vec e_\rho+\rho\dot\phi\,\vec e_\phi+\dot z\,\vec e_z$$
$$\vec a=(\ddot\rho-\rho\dot\phi^2)\vec e_\rho+(\rho\ddot\phi+2\dot\rho\dot\phi)\vec e_\phi+\ddot z\,\vec e_z$$

## 6. Coordonnées sphériques $(r,\theta,\phi)$
Deux rotations du repère : axe 3 d'angle $\phi$, puis axe 2' d'angle $\theta$.
$$\vec\omega=-\dot\phi\sin\theta\,\vec e_\theta+\dot\theta\,\vec e_\phi+\dot\phi\cos\theta\,\vec e_r\qquad\dot{\vec e}_r=\dot\theta\,\vec e_\theta+\dot\phi\sin\theta\,\vec e_\phi$$
$$\vec v=\dot r\,\vec e_r+r\dot\theta\,\vec e_\theta+r\dot\phi\sin\theta\,\vec e_\phi$$
$$\begin{aligned}\vec a={}&(\ddot r-r\dot\theta^2-r\dot\phi^2\sin^2\theta)\,\vec e_r\\&+(r\ddot\theta+2\dot r\dot\theta-r\dot\phi^2\sin\theta\cos\theta)\,\vec e_\theta\\&+(r\ddot\phi\sin\theta+2r\dot\phi\dot\theta\cos\theta+2\dot r\dot\phi\sin\theta)\,\vec e_\phi\end{aligned}$$
