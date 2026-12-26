---
title: "Ch. VII — Corps solide"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch06_Rotations|Précédent]] · [[Ch08_Gyroscopes_Mouvement_Relatif|Suivant : Ch. VIII]]
> Source : slides « Leçon 7 » (`CorpsSolide_Complet.pdf`)

# VII. Corps solide

## 1. Cinématique
- Tout déplacement avec un point fixe est une rotation unique ; en général translation + rotation (mouvement « en tire-bouchon »).
- Il existe un seul $\vec\omega$ pour tout le solide :
$$\boxed{\vec v(P)=\vec v(A)+\vec\omega\wedge\vec{AP}}$$
(Preuve : les composantes de $\vec{AP}$ dans le repère lié au solide sont constantes, puis Poisson.)
- **Roulement sans glissement** : $\vec v_A=\vec v_B$ au point de contact.
- 6 coordonnées : 3 de translation, 3 angles (Euler).

## 2. Point fixe $O$
$$\vec M_O=\sum\vec{OP}_\alpha\wedge\vec F_\alpha\qquad\vec L_O=\sum\vec{OP}_\alpha\wedge m_\alpha\vec v_\alpha\qquad\dot{\vec L}_O=\vec M_O$$

## 3. Inertie
**2D** (rotation autour de l'axe normal) : $\vec L_O=I_O\vec\omega$ avec $I_O=\sum m_\alpha\|\vec{OP}_\alpha\|^2=\int\rho^2\,dm$ [kg·m²].

**3D** : $\vec L_O=\mathsf I_O\,\vec\omega$, pas forcément aligné avec $\vec\omega$. Avec le produit triple :
$$\mathsf I_O=\sum m_\alpha\begin{pmatrix}y^2+z^2&-xy&-xz\\-xy&x^2+z^2&-yz\\-xz&-yz&x^2+y^2\end{pmatrix}_\alpha$$
(repère lié au solide ; pour un corps continu, $\sum m_\alpha\to\int dm$.)
- Diagonale : carré de la distance à l'axe correspondant.
- **Axes principaux** (vecteurs propres, orthogonaux) : tenseur diagonal ; souvent les axes de symétrie. Cône : $I_1=I_2>I_3$.

## 4. Steiner
Axes parallèles, $\vec{AG}=(\gamma_x,\gamma_y,\gamma_z)$ :
$$\mathsf I_A=\mathsf I_G+M\begin{pmatrix}\gamma_y^2+\gamma_z^2&-\gamma_x\gamma_y&-\gamma_x\gamma_z\\-\gamma_x\gamma_y&\gamma_x^2+\gamma_z^2&-\gamma_y\gamma_z\\-\gamma_x\gamma_z&-\gamma_y\gamma_z&\gamma_x^2+\gamma_y^2\end{pmatrix}$$
Cas plan : $I_A=I_G+M\|\vec{AG}\|^2$. L'inertie est minimale en $G$.

## 5. Corps continus
$\mu=m/L$, $m/A$ ou $m/V$. $dm=\mu\,dx\,dy\,dz=\mu\,\rho\,d\rho\,d\phi\,dz=\mu\,r^2\sin\theta\,dr\,d\theta\,d\phi$.

| Corps | Inertie |
|---|---|
| Barre fine $L$ (centre) | $\frac1{12}mL^2$ |
| Anneau | $mR^2$ |
| Cylindre | $I_{axe}=\frac12mR^2$, $I_\perp=\frac14mR^2+\frac1{12}mL^2$ |
| Parallélépipède | $I_1=\frac1{12}m(b^2+c^2)$, etc. |
| Sphère creuse | $\frac23mR^2$ |
| Boule pleine | $\frac25mR^2$ |

> [!example] Barre fine
> $I=\int_{-L/2}^{L/2}x^2\frac mL\,dx=\frac1{12}mL^2$

> [!example] Triangle uniforme ($-L\le x\le0$, $0\le y\le L+x$)
> $\mu=2m/L^2$, $I_y=\mu\int_{-L}^0x^2(L+x)\,dx=\frac16mL^2$

> [!example] Boule pleine
> $x^2+y^2=r^2\sin^2\theta$, donc $I_z=\mu\int_0^R r^4dr\int_0^{2\pi}d\phi\int_0^\pi\sin^3\theta\,d\theta=\frac25mR^2$.
> $\int\sin^3\theta\,d\theta=-\frac34\cos\theta+\frac1{12}\cos3\theta$ (fournie à l'examen).

## 6. Énergie cinétique
$$T=\tfrac12Mv_G^2+\tfrac12\vec\omega\cdot\mathsf I_G\vec\omega$$
$$T=\tfrac12Mv_A^2+M\vec v_A\cdot(\vec\omega\wedge\vec{AG})+\tfrac12\vec\omega\cdot\mathsf I_A\vec\omega\quad(A\text{ quelconque du solide})$$

## 7. Exemple : cylindre sur plan incliné (angle $\alpha$, roulement sans glissement)
$O$ = point de contact, $I_O=\frac12mR^2+mR^2=\frac32mR^2$. Seul le poids a un moment : $mgR\sin\alpha$. Donc
$$\tfrac32mR^2\,\ddot\theta=mgR\sin\alpha\Rightarrow\boxed{\ddot\theta=\frac{2g\sin\alpha}{3R}}$$

## 8. Dynamique au centre de masse
$$M\dot{\vec v}_G=\sum\vec F^{ext}\qquad\dot{\vec L}_G=\vec M_G^{ext}\qquad\vec L_G=\mathsf I_G\vec\omega$$
$\dot{\vec L}_G=\vec M_G$ est vrai même si $G$ accélère (car $\sum m_\alpha\vec{GP}_\alpha=0$, donc $\vec L_O=M\vec{OG}\wedge\vec v_G+\vec L_G$).

## 9. Transferts (point $A$ quelconque)
$$\vec L_A=\vec L_O+\vec{AO}\wedge M\vec v_G\qquad\vec M_A=\vec M_O+\vec{AO}\wedge\sum\vec F$$
$$\dot{\vec L}_A=\vec M_A^{ext}-\vec v_A\wedge M\vec v_G\qquad\vec L_A=\vec{AG}\wedge M\vec v_A+\mathsf I_A\vec\omega$$
