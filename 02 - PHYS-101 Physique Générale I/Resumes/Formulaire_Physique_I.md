---
title: "Formulaire Complet — PHYS-101 Physique Générale I (S1–S12)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-12"
type: "formulaire"
status: "reference"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/formulaire
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|Guide S1–S8]] · [[Ch10_Lagrange_I|Lagrange I]] · [[Ch11_Lagrange_II|Lagrange II]] · [[Ch12_Kepler_Forces_Centrales|Kepler]] · [[Exos_S1-S8_Mecanique_Solide_Euler|Exos S1–S8]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exos Ch. X–XII]]

# Formulaire Complet — PHYS-101 Physique Générale I (S1–S12)

---

## 1. Outils Vectoriels & Cinématique Curviligne (S1, S6, S8)

* **Double produit vectoriel** : $\vec{a} \wedge (\vec{b} \wedge \vec{c}) = (\vec{a} \cdot \vec{c})\vec{b} - (\vec{a} \cdot \vec{b})\vec{c}$.
* **Formule de Poisson** (repère tournant à $\vec{\omega}$) : $\dfrac{d\hat{e}_i}{dt} = \vec{\omega} \wedge \hat{e}_i$.
* **Cylindriques $(\rho, \varphi, z)$** ($\vec{\omega} = \dot{\varphi}\vec{e}_z$) :
  $$\vec{v} = \dot{\rho}\vec{e}_\rho + \rho\dot{\varphi}\vec{e}_\varphi + \dot{z}\vec{e}_z, \qquad \vec{a} = (\ddot{\rho} - \rho\dot{\varphi}^2)\vec{e}_\rho + (\rho\ddot{\varphi} + 2\dot{\rho}\dot{\varphi})\vec{e}_\varphi + \ddot{z}\vec{e}_z$$
* **Sphériques $(r, \theta, \varphi)$** ($\vec{\omega} = \dot{\varphi}\cos\theta\vec{e}_r - \dot{\varphi}\sin\theta\vec{e}_\theta + \dot{\theta}\vec{e}_\varphi$) :
  $$\vec{v} = \dot{r}\vec{e}_r + r\dot{\theta}\vec{e}_\theta + r\sin\theta\dot{\varphi}\vec{e}_\varphi$$
  $$\vec{a} = (\ddot{r} - r\dot{\theta}^2 - r\sin^2\theta\dot{\varphi}^2)\vec{e}_r + (r\ddot{\theta} + 2\dot{r}\dot{\theta} - r\sin\theta\cos\theta\dot{\varphi}^2)\vec{e}_\theta + (r\sin\theta\ddot{\varphi} + 2\dot{r}\dot{\varphi}\sin\theta + 2r\dot{\theta}\dot{\varphi}\cos\theta)\vec{e}_\varphi$$
* **Composition des vitesses et accélérations** (repère mobile d'origine $A$, rotation $\vec{\omega}$) :
  $$\vec{v}_{\text{abs}}(P) = \vec{v}(A) + \vec{\omega} \wedge \vec{AP} + \vec{v}_{\text{rel}}$$
  $$\vec{a}_{\text{abs}}(P) = \vec{a}(A) + \vec{a}_{\text{rel}} + \underbrace{2\vec{\omega} \wedge \vec{v}_{\text{rel}}}_{\text{Coriolis}} + \dot{\vec{\omega}} \wedge \vec{AP} + \underbrace{\vec{\omega} \wedge (\vec{\omega} \wedge \vec{AP})}_{\text{Centripète}}$$

---

## 2. Dynamique du Point, Énergie & Oscillateurs (S2–S5)

* **Ressort 3D** : $\vec{F}_{1 \to 2} = -k\left(1 - \frac{l_0}{\|\vec{P_1P_2}\|}\right)\vec{P_1P_2}$, potentiel $V_{\text{el}} = \frac{1}{2}k(l - l_0)^2$.
* **Frottement sec** : Statique $\|\vec{F}_f\| \le \mu_s \|\vec{N}\|$ ; Cinétique $\vec{F}_f = -\mu_c \|\vec{N}\| \hat{v}_{\text{gliss.}}$.
* **Force conservative** : $\vec{F} = -\vec{\nabla}V \iff \vec{\nabla} \wedge \vec{F} = \vec{0}$.
* **Équilibre & Stabilité (1 ddl $q$)** : $V'(q_0) = 0$ ; stable si $V''(q_0) > 0$, instable si $V''(q_0) < 0$.
  * Pulsation des petites oscillations : $\omega = \sqrt{\dfrac{V''(q_0)}{m}}$ (translation) ou $\omega = \sqrt{\dfrac{V''(\theta_0)}{I}}$ (rotation).
* **Oscillateur amorti libre** : $\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = 0$ ($\gamma = \frac{b}{2m}$, $\omega_0 = \sqrt{\frac{k}{m}}$) :
  * Sous-critique ($\gamma < \omega_0$) : $x_h(t) = e^{-\gamma t}(A\cos\Omega t + B\sin\Omega t)$, $\Omega = \sqrt{\omega_0^2 - \gamma^2}$, $\tau = \frac{1}{2\gamma}$, $Q = \Omega\tau$.
* **Oscillateur amorti forcé** : $\ddot{x} + \frac{b}{m}\dot{x} + \frac{k}{m}x = F_0\sin(\omega t) + F_1\cos(\omega t)$ :
  $$x_p(t) = \alpha_0\sin(\omega t) + \alpha_1\cos(\omega t), \qquad \begin{pmatrix} \frac{k}{m} - \omega^2 & -\frac{b}{m}\omega \\ \frac{b}{m}\omega & \frac{k}{m} - \omega^2 \end{pmatrix} \begin{pmatrix} \alpha_0 \\ \alpha_1 \end{pmatrix} = \begin{pmatrix} F_0 \\ F_1 \end{pmatrix}$$
  $$\hat{\alpha}(\omega) = \frac{\sqrt{F_0^2 + F_1^2}}{\sqrt{(\omega_0^2 - \omega^2)^2 + (2\gamma\omega)^2}}, \qquad \omega_r = \sqrt{\omega_0^2 - 2\gamma^2}$$

---

## 3. Corps Solide, Inertie & Angles d'Euler (S7–S8)

* **Cinématique solide & RSG** : $\vec{v}_B = \vec{v}_A + \vec{\omega} \wedge \vec{AB}$ ; RSG au contact $C$ : $\vec{v}_{C \in \mathcal{S}_1} = \vec{v}_{C \in \mathcal{S}_2}$.
* **Transferts & Théorèmes** :
  $$\vec{M}_B = \vec{M}_A + \vec{BA} \wedge \vec{F}_{\text{tot}}, \qquad \vec{L}_A = \vec{L}_G + \vec{AG} \wedge M\vec{v}_G, \qquad M\vec{a}_G = \sum \vec{F}_{\text{ext}}, \qquad \frac{d\vec{L}_G}{dt} = \vec{M}_G$$
* **Steiner & Rotation du tenseur** : $I_O = I_G + Md^2$ ; $\mathbf{I}'_G = R^T \mathbf{I}_G R$.
* **Moments d'inertie classiques (en $G$)** :

| Solide homogène (masse $M$) | Axe | Moment d'inertie $I_G$ |
| :--- | :--- | :---: |
| Anneau / cylindre creux (rayon $R$) | Axe de révolution | $M R^2$ |
| Disque / cylindre plein (rayon $R$, long. $L$) | Axe de révolution / $\perp$ | $\frac{1}{2} M R^2$ / $\frac{1}{12} M (L^2 + 3R^2)$ |
| Sphère pleine / creuse (rayon $R$) | Diamètre | $\frac{2}{5} M R^2$ / $\frac{2}{3} M R^2$ |
| Barre fine (longueur $L$) | $\perp$ au milieu (en $G$) / extrémité (en $O$) | $\frac{1}{12} M L^2$ / $\frac{1}{3} M L^2$ |

* **Angles d'Euler ($3 - 1 - 3$ : $\psi, \theta, \varphi$)** :
  $$\vec{\omega}_{\text{solide}} = \begin{pmatrix} \dot{\theta} \\ \dot{\psi}\sin\theta \\ \dot{\psi}\cos\theta + \dot{\varphi} \end{pmatrix}_{\hat{x}''_i}, \qquad \left.\frac{d\vec{L}_G}{dt}\right|_{\text{mobile}} + \vec{\omega}_{\text{repère}} \wedge \vec{L}_G = \vec{M}_G$$
  *(Dans $\hat{x}''_i$ pour un solide de révolution : $\vec{\omega}_{\text{repère}} = (\dot{\theta}, \dot{\psi}\sin\theta, \dot{\psi}\cos\theta)^T$ sans $\dot{\varphi}$ !)*

---

## 4. Formalisme de Lagrange & d'Alembert (Ch. X–XI)

* **Énergie cinétique d'un solide** :
  $$T = \frac{1}{2}M\vec{v}_G^2 + \frac{1}{2}\vec{\omega} \cdot (\mathbf{I}_G\vec{\omega}) \quad ; \quad \text{si point fixe } O : \; T = \frac{1}{2}\vec{\omega} \cdot (\mathbf{I}_O\vec{\omega})$$
* **Principe de d'Alembert** (liaisons parfaites $\vec{T} \cdot \delta\vec{r} = 0$) : $(m\vec{a} - \vec{F}) \cdot \delta\vec{r} = 0$.
* **Lagrangien & Équations d'Euler-Lagrange** :
  $$L(q, \dot{q}) = T - V \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0 \qquad (i = 1, \dots, n)$$
* **Constantes du mouvement** :
  * **Variable cyclique** : $\dfrac{\partial L}{\partial q_k} = 0 \implies p_k = \dfrac{\partial L}{\partial \dot{q}_k} = \text{cste}$.
  * **Énergie mécanique** (liaisons scléronomes, forces conservatives) : $E = T + V = \text{cste}$.

---

## 5. Kepler, Problème à 2 Corps & Dynamique Terrestre (Ch. XII)

* **Coniques** : $\dfrac{p}{\rho} = \pm 1 + e\cos\phi$, $a = \dfrac{p}{|1-e^2|}$, $b = \dfrac{p}{\sqrt{|1-e^2|}}$, $p = \dfrac{b^2}{a}$, aire ellipse $S = \pi ab$.
  * $e = 0$ cercle ; $0 < e < 1$ ellipse ; $e = 1$ parabole ; $e > 1$ hyperbole.
* **Mouvement central** : $\vec{L}_O = m(\vec{r} \wedge \vec{v}) = \text{cste}$ (plan), constante des aires $C = \rho^2\dot{\phi} = \text{cste}$, $|C| = 2\dot{A}_O = \dfrac{2S}{T}$.
* **Formule de Binet** :
  $$a_\rho = -\frac{C^2}{\rho^2}\left[\frac{d^2}{d\phi^2}\left(\frac{1}{\rho}\right) + \frac{1}{\rho}\right]$$
* **Champ en $1/\rho^2$** ($\vec{a} = -\chi\frac{\vec{r}}{\|\vec{r}\|^3}$, gravité $\chi = GM$) :
  $$p = \frac{C^2}{|\chi|}, \qquad K = \frac{1}{2}v^2 - \frac{\chi}{\rho} = \text{cste} \quad (\text{Ellipse } K<0,\; \text{Parabole } K=0,\; \text{Hyperbole } K>0)$$
  $$T = 2\pi\sqrt{\frac{a^3}{\chi}} \iff \frac{T^2}{a^3} = \frac{4\pi^2}{\chi}$$
* **Problème à 2 corps isolés** : $M = m_1 + m_2$, $\mu = \dfrac{m_1 m_2}{m_1 + m_2}$, $\vec{r}_G = \dfrac{m_1\vec{r}_1 + m_2\vec{r}_2}{M}$, $\vec{r} = \vec{r}_2 - \vec{r}_1$ :
  $$M\ddot{\vec{r}}_G = \vec{0}, \qquad \mu\ddot{\vec{r}} = \vec{F}_{1 \to 2}, \qquad T = \frac{1}{2}M\vec{v}_G^2 + \frac{1}{2}\mu\vec{v}^2$$
* **Dynamique terrestre** (repère local $x$ Sud, $y$ Est, $z$ Zénith, latitude $\phi$, $\omega \approx 7.29 \times 10^{-5}\text{ rad/s}$) :
  $$\vec{a}_r = \vec{g} + \frac{\vec{F}}{m} - 2\vec{\omega} \wedge \vec{v}_r, \qquad \begin{cases} \ddot{x} = 2\dot{y}\omega\sin\phi \\ \ddot{y} = -2\dot{z}\omega\cos\phi - 2\dot{x}\omega\sin\phi \\ \ddot{z} = 2\dot{y}\omega\cos\phi - g \end{cases} \quad (\vec{F}=\vec{0})$$
  * **Pendule de Foucault** : $\Delta\phi = \omega t \sin\phi$.
