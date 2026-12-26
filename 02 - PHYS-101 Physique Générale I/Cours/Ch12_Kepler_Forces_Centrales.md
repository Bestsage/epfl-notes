---
title: "Ch. XII — Kepler et forces centrales"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours, theme/kepler]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch11_Lagrange_II|Précédent]] · [[Ch13_Frottement|Suivant : Ch. XIII]]
> Source : slides « Leçon 12 » (`Kepler_complet.pdf`)

# XII. Kepler

## 1. Coniques
Lieu des points dont le rapport des distances au foyer $O$ et à la directrice $\Delta$ (à distance $d$ de $O$) est constant :
$$e=\frac{\rho}{d-\rho\cos\phi}$$
$e=0$ cercle, $0<e<1$ ellipse, $e=1$ parabole, $e>1$ hyperbole, $e=\infty$ droite.

$$p=ed\qquad\frac p\rho=1+e\cos\phi\quad\text{(branche entourant le foyer)}$$
$$\frac p\rho=-1+e\cos\phi\quad\text{(autre branche de l'hyperbole)}$$
$$a=\frac{p}{|1-e^2|}\qquad b=\frac{p}{\sqrt{|1-e^2|}}\qquad p=\frac{b^2}{a}\qquad e^2=1\pm\frac{b^2}{a^2}$$
($-$ pour l'ellipse, $+$ pour l'hyperbole.)

## 2. Mouvement central
L'accélération passe toujours par $O$.
- $\vec r\wedge\vec v=$ cte (car $\frac{d}{dt}(\vec r\wedge\vec v)=\vec r\wedge\vec a$), donc $\vec L_O=m\,\vec r\wedge\vec v$ constant et mouvement plan.
- **Vitesse aréolaire** $\dot A_0=\frac12\|\vec r\wedge\vec v\|$
- **Constante des aires** : $\boxed{\rho^2\dot\phi=C}$
- **Loi des aires** : des aires égales en des temps égaux ; si périodique, $|C|=2\dot A_0=2S/T$.

## 3. Formule de Binet
Avec $\dot\rho=-C\dfrac{d}{d\phi}\dfrac1\rho$ et $\ddot\rho=-\dfrac{C^2}{\rho^2}\dfrac{d^2}{d\phi^2}\dfrac1\rho$ :
$$\boxed{a_\rho=\ddot\rho-\rho\dot\phi^2=-\frac{C^2}{\rho^2}\left(\frac{d^2}{d\phi^2}\frac1\rho+\frac1\rho\right)}$$

## 4. Force en $1/\rho^2$
$\vec a=-\chi\dfrac{\vec r}{\|\vec r\|^3}$, avec $\chi=GM$ (gravité) ou $\chi=-\dfrac{qQ}{4\pi\varepsilon_0m}$ (électrostatique).

**Conique ⇒ $1/\rho^2$** : mettre $p/\rho=1+e\cos\phi$ dans Binet donne $a_\rho=-\dfrac{C^2}{p\rho^2}$, donc $\chi=\dfrac{C^2}{p}=C^2\dfrac{a}{b^2}$. Pour l'autre branche d'hyperbole, $\chi$ change de signe.

**Réciproque** : Binet donne $\dfrac{d^2x}{d\phi^2}=-x$ avec $x=\frac1\rho-\frac{\chi}{C^2}$, d'où
$$\frac1\rho=\frac{\chi}{C^2}+A\cos\phi\qquad p=\frac{C^2}{|\chi|}\qquad e=\frac{|A|C^2}{|\chi|}$$
$O$ est un **foyer** de la conique (les slides écrivent « centre »). $A$ est fixé par les conditions initiales.

## 5. Énergie
**Lemme** : si $\ddot x=f(x)$, alors $\frac12\dot x^2-\int f$ est constant.
$$\boxed{K=\tfrac12v^2-\frac\chi\rho}\qquad E=mK$$
$K>0$ hyperbole, $K=0$ parabole, $K<0$ ellipse.
Preuve : $\ddot\rho=-\frac\chi{\rho^2}+\frac{C^2}{\rho^3}$, d'où $\frac12\dot\rho^2+\frac{C^2}{2\rho^2}-\frac\chi\rho=K$, et $v^2=\dot\rho^2+\rho^2\dot\phi^2$.

## 6. Période (ellipse)
$|C|=2\pi ab/T$ et $\chi=C^2a/b^2$ donnent
$$\boxed{T=2\pi\sqrt{a^3/\chi}}$$

## 7. Problème à deux corps
$M=m_1+m_2$, $\mu=\dfrac{m_1m_2}{m_1+m_2}$, $\vec r_G=\dfrac{m_1\vec r_1+m_2\vec r_2}{M}$, $\vec r=\vec r_2-\vec r_1$
$$M\ddot{\vec r}_G=0\qquad\mu\ddot{\vec r}=\vec F_{1\to2}=F(r)\,\hat r$$
$$T=\tfrac12Mv_G^2+\tfrac12\mu v^2\qquad E=E_G+E_r\qquad\vec L_O=\vec r_G\wedge M\vec v_G+\vec r\wedge\mu\vec v$$

## 8. Dynamique terrestre
$\dot{\vec\omega}=0$, $A$ sur le sol en mouvement circulaire uniforme :
$$\vec a_r=\vec g+\frac{\vec F}{m}-2\,\vec\omega\wedge\vec v_r$$
($\vec g$ inclut la correction centrifuge $-\vec\omega\wedge(\vec\omega\wedge\vec{OP})$.)

Repère local : $x$ Sud, $y$ Est, $z$ vertical ; latitude $\phi$ ; $\vec\omega=(-\omega\cos\phi,\ 0,\ \omega\sin\phi)$. Sans force :
$$\ddot x=2\omega\dot y\sin\phi\qquad\ddot y=-2\omega(\dot z\cos\phi+\dot x\sin\phi)\qquad\ddot z=2\omega\dot y\cos\phi-g$$

### Cas $\dot z\approx0$ (pendule long)
Au premier ordre en $\omega$, à partir de l'origine :
$$x=\omega\sin\phi\,\dot y_0t^2+\dot x_0t\qquad y=-\omega\sin\phi\,\dot x_0t^2+\dot y_0t$$
Déflexion $s=\omega\sin\phi\,v_0t^2$.

### Pendule de Foucault
$$\Delta\phi=\frac{s}{v_0t}=\omega t\sin\phi$$
Après 10 min : $7\cdot10^{-5}\times600\,\sin\phi=0{,}042\sin\phi$ rad $\approx2{,}4°\sin\phi$.
