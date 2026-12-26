---
title: "Ch. V — Oscillateur amorti, forcé, résonance, battements"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch04_Energie_Travail_Puissance|Précédent]] · [[Ch06_Rotations|Suivant : Ch. VI]]
> Source : slides « Leçon 5 » (`HarmoII.pdf`)

# V. Oscillateur harmonique II

## 1. Oscillateur amorti
Frottement visqueux $\vec F_f=-b\vec v$ :
$$m\ddot x+b\dot x+kx=0\iff\boxed{\ddot x+2\gamma\dot x+\omega_0^2x=0}\qquad\gamma=\frac{b}{2m},\ \ \omega_0=\sqrt{\frac km}$$
On pose $x=e^{\lambda t}$ : $\lambda^2+2\gamma\lambda+\omega_0^2=0$, $\lambda_{1,2}=-\gamma\pm\sqrt{\gamma^2-\omega_0^2}$.

| Régime | Solution $x_h(t)$ |
|---|---|
| $\gamma>\omega_0$ (fort) | $C_1e^{-(\gamma+\sqrt{\gamma^2-\omega_0^2})t}+C_2e^{-(\gamma-\sqrt{\gamma^2-\omega_0^2})t}$ |
| $\gamma=\omega_0$ (critique) | $(C_1+C_2t)e^{-\gamma t}$ |
| $\gamma<\omega_0$ (faible) | $e^{-\gamma t}\big(C_1\cos\sqrt{\omega_0^2-\gamma^2}\,t+C_2\sin\sqrt{\omega_0^2-\gamma^2}\,t\big)$ |

## 2. Amorti et forcé
$$\ddot x+2\gamma\dot x+\omega_0^2x=A\sin\omega t$$
($A$ est une **accélération**.) $x=x_h+x_p$ : $x_h$ est le transitoire (s'éteint), $x_p$ le régime permanent, à la pulsation $\omega$.

On pose $x_p=\alpha_0\sin\omega t+\alpha_1\cos\omega t$ et on identifie les termes en $\sin$ et $\cos$ :
$$\begin{pmatrix}\omega_0^2-\omega^2&-2\gamma\omega\\2\gamma\omega&\omega_0^2-\omega^2\end{pmatrix}\begin{pmatrix}\alpha_0\\\alpha_1\end{pmatrix}=\begin{pmatrix}A\\0\end{pmatrix}$$
$$\boxed{x_p=\frac{A\big[(\omega_0^2-\omega^2)\sin\omega t-2\gamma\omega\cos\omega t\big]}{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}}=A_m\sin(\omega t+\phi)$$
$$A_m=\frac{A}{\sqrt{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}}\qquad\tan\phi=-\frac{2\gamma\omega}{\omega_0^2-\omega^2}$$

**Méthode complexe** : écrire $A\sin\omega t=A\frac{e^{i\omega t}-e^{-i\omega t}}{2i}$ et résoudre pour $C_\pm e^{\pm i\omega t}$ : $C_+=\dfrac{A}{2i}\dfrac{1}{\omega_0^2-\omega^2+2i\gamma\omega}$.

## 3. Résonance
On minimise $(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2$ en posant $\nu=\omega^2$ : $2\nu+4\gamma^2-2\omega_0^2=0$.
$$\boxed{\omega_r=\sqrt{\omega_0^2-2\gamma^2}=\sqrt{\frac km-\frac{b^2}{2m^2}}}$$
Avec frottement, l'amplitude reste finie. (Le maximum en $\omega>0$ exige $\omega_0^2>2\gamma^2$.)

## 4. Battements (sans amortissement)
$\ddot x+\omega_0^2x=A\sin\omega t$, $\omega\neq\omega_0$ :
$$x(t)=C_1\cos\omega_0t+C_2\sin\omega_0t+\frac{A}{\omega_0^2-\omega^2}\sin\omega t$$
$$C_1=x_0\qquad C_2=\frac1{\omega_0}\left(\dot x_0-\frac{A\omega}{\omega_0^2-\omega^2}\right)$$
Pour $x(t)=\tilde B(\tilde A\sin\omega t+\sin\omega_0t)$ :
$$x=\tilde B(1-\tilde A)\sin\Big(\tfrac{\omega_0-\omega}{2}t\Big)\cos\Big(\tfrac{\omega_0+\omega}{2}t\Big)+\tilde B(1+\tilde A)\cos\Big(\tfrac{\omega_0-\omega}{2}t\Big)\sin\Big(\tfrac{\omega_0+\omega}{2}t\Big)$$
Si $\omega\approx\omega_0$ : une enveloppe lente module une oscillation rapide.

## 5. Énergie
Puissance moyenne en régime forcé, $\langle P\rangle=\frac1T\int_0^TFv\,dt$ :
$$\langle P\rangle=\frac12mA^2\frac{2\gamma\omega^2}{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}$$

**Facteur de qualité** (régime libre) :
$$Q=2\pi\frac{\text{énergie stockée}}{\text{énergie dissipée par cycle}}=\sqrt{\omega_0^2-\gamma^2}\;\tau\qquad E(t)\propto e^{-t/\tau},\ \ \tau=\frac1{2\gamma}$$
