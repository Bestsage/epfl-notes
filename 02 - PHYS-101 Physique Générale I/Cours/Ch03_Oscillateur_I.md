---
title: "Ch. III — Oscillateur harmonique I"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch02_Newton_Balistique|Précédent]] · [[Ch04_Energie_Travail_Puissance|Suivant : Ch. IV]]
> Source : slides « Leçon 3 » (`HarmoI_Complet.pdf`)

# III. Oscillateur harmonique I

## 1. Loi de Hooke
Force de $A$ (cause) sur $B$ (point d'application), longueur à vide $l_0$ :
$$\vec F_{A\to B}=-k\left(\vec{AB}-l_0\,\widehat{AB}\right)=-\vec F_{B\to A}$$
Valable en traction comme en compression.

## 2. Masse-ressort 1D
$$m\ddot x=-k(x-l_0)$$
Changement de variable $e=x-l_0$ : $\boxed{\ddot e=-\dfrac km e}$

> [!note] Oscillateur harmonique
> Tout système équivalent à un point sur une droite, soumis à une force de rappel proportionnelle à la distance à un point fixe.

$$e(t)=e(0)\cos\left(\sqrt{\tfrac km}\,t\right)+\sqrt{\tfrac mk}\,\dot e(0)\sin\left(\sqrt{\tfrac km}\,t\right)$$
$$\omega=\sqrt{\frac km}\qquad f=\frac{\omega}{2\pi}\qquad T=\frac1f=2\pi\sqrt{\frac mk}$$

## 3. Pendule simple
$x$ vers le bas, $O$ au centre de rotation.

### Méthode 1 : repère fixe
Liaison $x^2+y^2=l^2$, à dériver deux fois : $x\ddot x+y\ddot y+\dot x^2+\dot y^2=0$. Avec la tension : système différentiel algébrique (4 équations, 4 inconnues). Il est plus simple de poser $x=l\cos\theta$, $y=l\sin\theta$, $(T_x,T_y)=T(\cos\theta,\sin\theta)$ puis de faire (1)·$\sin\theta$ − (2)·$\cos\theta$.

### Méthode 2 : repère mobile $(\vec e_r,\vec e_\theta)$
$$\vec e_r=\hat x\cos\theta+\hat y\sin\theta\quad\vec e_\theta=-\hat x\sin\theta+\hat y\cos\theta\quad\dot{\vec e}_r=\dot\theta\vec e_\theta\quad\dot{\vec e}_\theta=-\dot\theta\vec e_r$$
$$\vec v=l\dot\theta\,\vec e_\theta\qquad\vec a=l\ddot\theta\,\vec e_\theta-l\dot\theta^2\vec e_r$$
Projection :
$$\ddot\theta=-\frac gl\sin\theta\qquad T=-ml\dot\theta^2-mg\cos\theta$$
($T$ est la composante selon $+\vec e_r$, d'où le signe négatif.)

### Méthode 3 : moments
$$\vec M_O=-mgl\sin\theta\,\hat z\qquad\vec L_O=ml^2\dot\theta\,\hat z\qquad\dot{\vec L}_O=\vec M_O\Rightarrow\ddot\theta=-\frac gl\sin\theta$$
Ne permet **pas** de calculer la tension.

### Petits angles
$\sin\theta\approx\theta$, analogie $k\to g$, $m\to l$ :
$$\theta(t)=\theta(0)\cos\left(\sqrt{\tfrac gl}t\right)+\sqrt{\tfrac lg}\,\dot\theta(0)\sin\left(\sqrt{\tfrac gl}t\right)\qquad T=2\pi\sqrt{\frac lg}$$

## 4. Résolution par les complexes
Poser $x=Ce^{st}$ dans $\ddot x+\frac km x=0$ : $s=\pm i\sqrt{k/m}$. Par superposition $x=\tilde C_1e^{i\omega t}+\tilde C_2e^{-i\omega t}$ avec $\tilde C_{1,2}=\frac{a\pm ib}{2}$, soit
$$x(t)=a\cos\omega t-b\sin\omega t\qquad a=x(0),\quad b=-\dot x(0)/\omega$$
