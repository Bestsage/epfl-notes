---
title: "Ch. VIII — Gyroscopes et mouvements relatifs"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch07_Corps_Solide|Précédent]] · [[Ch09_Chocs|Suivant : Ch. IX]]
> Source : slides « Leçon 8 » (`Gyroscopes_complet.pdf`)

# VIII. Gyroscopes et mouvements relatifs

## 1. Référentiels accélérés
$\vec{OP}=\vec{OA}+\vec{AP}$, repère mobile $(\hat y_i)$ avec $\dot{\hat y}_i=\vec\omega\wedge\hat y_i$, $\vec v_r=\sum\dot y_i\hat y_i$.
$$\vec v_a(P)=\vec v_a(A)+\vec v_r(P)+\vec\omega\wedge\vec{AP}$$
$$\vec a_a(P)=\vec a_a(A)+\vec a_r(P)+\underbrace{2\,\vec\omega\wedge\vec v_r}_{\text{Coriolis}}+\dot{\vec\omega}\wedge\vec{AP}+\underbrace{\vec\omega\wedge(\vec\omega\wedge\vec{AP})}_{\text{centripète}}$$

## 2. Angles d'Euler 3-1-3
1. $\psi$ autour de $x_3$ (précession)
2. $\theta$ autour de $x_1'$ (nutation)
3. $\phi$ autour de $x_3''$ (rotation propre)

Axes conservés : $\hat x_3=\hat x_3'$, $\hat x_1'=\hat x_1''$, $\hat x_3''=\hat x_3'''$.
$$R_\psi=\begin{pmatrix}c\psi&s\psi&0\\-s\psi&c\psi&0\\0&0&1\end{pmatrix}\quad R_\theta=\begin{pmatrix}1&0&0\\0&c\theta&s\theta\\0&-s\theta&c\theta\end{pmatrix}\quad R_\phi=\begin{pmatrix}c\phi&s\phi&0\\-s\phi&c\phi&0\\0&0&1\end{pmatrix}$$

## 3. Vitesse angulaire
$\vec\omega=\dot\psi\,\hat x_3+\dot\theta\,\hat x_1'+\dot\phi\,\hat x_3''$. Dans le repère lié au solide :
$$\begin{pmatrix}\omega_1\\\omega_2\\\omega_3\end{pmatrix}=\begin{pmatrix}\dot\psi\sin\theta\sin\phi+\dot\theta\cos\phi\\\dot\psi\sin\theta\cos\phi-\dot\theta\sin\phi\\\dot\psi\cos\theta+\dot\phi\end{pmatrix}$$

## 4. Équations d'Euler
Repère principal lié au solide, en $G$ :
$$\begin{aligned}I_1\dot\omega_1&=(I_2-I_3)\,\omega_2\omega_3+M_{G1}^{ext}\\I_2\dot\omega_2&=(I_3-I_1)\,\omega_1\omega_3+M_{G2}^{ext}\\I_3\dot\omega_3&=(I_1-I_2)\,\omega_1\omega_2+M_{G3}^{ext}\end{aligned}$$
Preuve : dériver $\vec L_G=\sum I_i\omega_i\hat y_i$ avec $\dot{\hat y}_i=\vec\omega\wedge\hat y_i$, puis $\dot{\vec L}_G=\vec M_G$.

## 5. Mouvement sans moment extérieur
- Énergie : $2E=I_1\omega_1^2+I_2\omega_2^2+I_3\omega_3^2=$ cte.
- Norme : $\|\vec L_G\|^2=I_1^2\omega_1^2+I_2^2\omega_2^2+I_3^2\omega_3^2=$ cte.
- $\vec L_G$ est constant dans le référentiel galiléen ; dans le repère embarqué ses composantes varient mais pas sa norme.
- $\vec\omega$ reste à l'intersection de **deux ellipsoïdes** : la rotation autour de l'**axe intermédiaire** est instable.
