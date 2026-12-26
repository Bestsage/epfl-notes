# Formulaire d'examen — Physique I (version à annoter)

Retranscription de `formulaireMeca_EXAMEN.pdf` (9 pages). Sous chaque bloc : coche quand tu maîtrises, puis écris ton commentaire.
Les encadrés « À vérifier » sont mes remarques : ils ne figurent pas dans le formulaire officiel.

---

# 1. Point matériel

## 1.1 Coordonnées cylindriques

![[formulaire_cylindriques.png|350]]

$\hat{\boldsymbol\rho}=\boldsymbol e_\rho \qquad \hat{\boldsymbol\phi}=\boldsymbol e_\phi$

$$\boldsymbol r=\rho\,\boldsymbol e_\rho+z\,\hat{\boldsymbol z}$$
$$\boldsymbol v=\dot\rho\,\boldsymbol e_\rho+\rho\dot\phi\,\boldsymbol e_\phi+\dot z\,\hat{\boldsymbol z}$$
$$\boldsymbol a=\left(\ddot\rho-\rho\dot\phi^2\right)\boldsymbol e_\rho+\left(\rho\ddot\phi+2\dot\rho\dot\phi\right)\boldsymbol e_\phi+\ddot z\,\hat{\boldsymbol z}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 1.2 Coordonnées sphériques

![[formulaire_spheriques.png|350]]

$\hat{\boldsymbol r}=\boldsymbol e_r \qquad \hat{\boldsymbol\theta}=\boldsymbol e_\theta \qquad \hat{\boldsymbol\phi}=\boldsymbol e_\phi$

$$\boldsymbol r=r\,\boldsymbol e_r$$
$$\boldsymbol v=\dot r\,\boldsymbol e_r+r\dot\theta\,\boldsymbol e_\theta+r\dot\phi\sin\theta\,\boldsymbol e_\phi$$
$$\begin{aligned}\boldsymbol a={}&\left(\ddot r-r\dot\theta^2-r\dot\phi^2\sin^2\theta\right)\boldsymbol e_r\\&+\left(r\ddot\theta+2\dot r\dot\theta-r\dot\phi^2\sin\theta\cos\theta\right)\boldsymbol e_\theta\\&+\left(r\ddot\phi\sin\theta+2\dot r\dot\phi\sin\theta+2r\dot\theta\dot\phi\cos\theta\right)\boldsymbol e_\phi\end{aligned}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 1.3 Mouvement relatif, changement de référentiel

Vitesse :
$$\boldsymbol v_a(P)=\boldsymbol v_a(A)+\boldsymbol v_r(P)+\boldsymbol\Omega\wedge\boldsymbol{AP}$$
$$\left.\frac{d}{dt}\right|_{\mathcal R}\boldsymbol{OP}=\left.\frac{d}{dt}\right|_{\mathcal R}\boldsymbol{OO'}+\left.\frac{d}{dt}\right|_{\mathcal R'}\boldsymbol{O'P}+\boldsymbol\Omega\wedge\boldsymbol{O'P}$$

Accélération :
$$\boldsymbol a_a(P)=\boldsymbol a_a(A)+\boldsymbol a_r(P)+\boldsymbol\Omega\wedge(\boldsymbol\Omega\wedge\boldsymbol{AP})+2\,\boldsymbol\Omega\wedge\boldsymbol v_r(P)+\dot{\boldsymbol\Omega}\wedge\boldsymbol{AP}$$
$$\left.\frac{d^2}{dt^2}\right|_{\mathcal R}\boldsymbol{OP}=\left.\frac{d^2}{dt^2}\right|_{\mathcal R}\boldsymbol{OO'}+\left.\frac{d^2}{dt^2}\right|_{\mathcal R'}\boldsymbol{O'P}+\boldsymbol\Omega\wedge(\boldsymbol\Omega\wedge\boldsymbol{O'O})+2\boldsymbol\Omega\wedge\left.\frac{d}{dt}\right|_{\mathcal R'}\boldsymbol{O'P}+\dot{\boldsymbol\Omega}\wedge\boldsymbol{O'P}$$

> [!warning] À vérifier
> Dans la dernière formule, le formulaire écrit $\boldsymbol\Omega\wedge(\boldsymbol\Omega\wedge\boldsymbol{O'O})$. Ce devrait être $\boldsymbol\Omega\wedge(\boldsymbol\Omega\wedge\boldsymbol{O'P})$, comme à la ligne du dessus avec $\boldsymbol{AP}$.

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 1.4 Formules de Poisson

$$\dot{\hat{\boldsymbol u}}=\boldsymbol\Omega\wedge\hat{\boldsymbol u}\qquad\text{où }\hat{\boldsymbol u}\text{ est un vecteur unitaire quelconque}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 2. Solide indéformable

## 2.1 Cinématique

$$\boldsymbol V_Q=\boldsymbol V_P+\boldsymbol\Omega\wedge\boldsymbol{PQ}$$
$$\boldsymbol A_Q=\boldsymbol A_P+\boldsymbol\Omega\wedge(\boldsymbol\Omega\wedge\boldsymbol{PQ})+\dot{\boldsymbol\Omega}\wedge\boldsymbol{PQ}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.2 Théorèmes de transfert

Moment de force :
$$\boldsymbol M_B=\boldsymbol M_A+\boldsymbol{BA}\wedge\boldsymbol R$$

Moment cinétique :
$$\boldsymbol L_B=\boldsymbol L_A+\boldsymbol{BA}\wedge M\boldsymbol v_G$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.3 Théorème du moment cinétique

$$\sum\boldsymbol M_O^{ext}=\dot{\boldsymbol L}_O\ ,\quad\sum\boldsymbol M_G^{ext}=\dot{\boldsymbol L}_G\ ,\quad\sum\boldsymbol M_C^{ext}=\dot{\boldsymbol L}_C\ ,\quad\sum\boldsymbol M_P^{ext}=\dot{\boldsymbol L}_P+\boldsymbol V_P\wedge M\boldsymbol V_G$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.4 Moment cinétique et moments d'inertie

Si diagonal :
$$\boldsymbol L_G=\mathsf I_G\,\boldsymbol\Omega=\sum_{i=1}^3 I_{G,i}\,\Omega_i\,\hat{\boldsymbol e}_i=I_{G,1}\Omega_1\hat{\boldsymbol e}_1+I_{G,2}\Omega_2\hat{\boldsymbol e}_2+I_{G,3}\Omega_3\hat{\boldsymbol e}_3\quad\text{où}\quad I_{G,i}=\sum_\alpha m_\alpha r_{\alpha,i}^2$$

Si non diagonal :
$$\boldsymbol L_G=\left[\sum m_\alpha\begin{pmatrix}y_i^2+z_i^2&-x_iy_i&-x_iz_i\\-x_iy_i&x_i^2+z_i^2&-y_iz_i\\-x_iz_i&-y_iz_i&x_i^2+y_i^2\end{pmatrix}\right]\begin{pmatrix}\Omega_x\\\Omega_y\\\Omega_z\end{pmatrix}$$

Point $A$ quelconque :
$$\boldsymbol L_A=\mathsf I_A\,\omega+\boldsymbol{AG}\wedge M\boldsymbol V_A$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.5 Théorème de Huygens-Steiner

$$I_{A,i}=I_{G,i}+Md^2$$
$$\mathsf I_A=\mathsf I_G+M\left[(\mathbf{AG})^T(\mathbf{AG})\,\mathbf I-(\mathbf{AG})(\mathbf{AG})^T\right]=\mathsf I_G+M\begin{pmatrix}\gamma_y^2+\gamma_z^2&-\gamma_x\gamma_y&-\gamma_x\gamma_z\\-\gamma_x\gamma_y&\gamma_x^2+\gamma_z^2&-\gamma_y\gamma_z\\-\gamma_x\gamma_z&-\gamma_y\gamma_z&\gamma_x^2+\gamma_y^2\end{pmatrix}$$

avec $\boldsymbol{AG}=\gamma_x\hat x'''+\gamma_y\hat y'''+\gamma_z\hat z'''$ exprimé dans le repère lié au solide.

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.6 Quantité de mouvement et énergie cinétique

$$\boldsymbol p=M\boldsymbol V_G\ ,\qquad T=\tfrac12 M\boldsymbol V_G^2+\tfrac12\left(I_{G,1}\Omega_1^2+I_{G,2}\Omega_2^2+I_{G,3}\Omega_3^2\right)$$

$$\begin{aligned}T&=\tfrac12 M\boldsymbol V_G\bullet\boldsymbol V_G+\tfrac12\boldsymbol\Omega\bullet\mathsf I_G\boldsymbol\Omega\\&=\tfrac12 M\boldsymbol V_A\bullet\boldsymbol V_A+M\boldsymbol V_A\bullet(\boldsymbol\Omega\wedge\boldsymbol{AG})+\tfrac12\boldsymbol\Omega\bullet\mathsf I_A\boldsymbol\Omega\\&=\tfrac12\boldsymbol\Omega\bullet\mathsf I_O\boldsymbol\Omega\end{aligned}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.7 Théorème de l'énergie cinétique

$$\Delta T_{1\to2}=\sum_\alpha W_{1\to2}\left(\boldsymbol F_\alpha^{ext}\right)=\sum_\alpha\int_{\mathcal C_{1\to2}}\boldsymbol F_\alpha^{ext}\cdot d\boldsymbol r_\alpha$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.8 Inerties des corps simples

**Parallélépipède** (largeur en $x$ : $a$, profondeur en $y$ : $b$, hauteur en $z$ : $c$)
$$I_{xx}=\tfrac1{12}m(b^2+c^2)\quad I_{yy}=\tfrac1{12}m(a^2+c^2)\quad I_{zz}=\tfrac1{12}m(a^2+b^2)$$

**Cylindre** (rayon $R$, longueur $L$)
$$I_\parallel=\tfrac12 mR^2\qquad I_\perp=\tfrac14 mR^2+\tfrac1{12}mL^2$$

**Sphère creuse** : $I=\tfrac23 mR^2$

**Boule pleine** : $I=\tfrac25 mR^2$

**Cône plein** (axes fixés au sommet, hauteur $h$, rayon de la base $R$)
$$z_G=\frac{3h}{4}\qquad I_\parallel=\tfrac3{10}mR^2\qquad I_\perp=\tfrac35 m\left(\frac{R^2}{4}+h^2\right)$$

**Cône creux** (axes fixés au sommet, hauteur $h$, rayon de la base $R$)
$$z_G=\frac{2h}{3}\qquad I_\parallel=\tfrac12 mR^2\qquad I_\perp=\tfrac14 mR^2+\tfrac12 mh^2$$

**Tige mince** de longueur $L$ (axes sur le centre de masse, au milieu) : $\tfrac1{12}mL^2$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 2.9 Éléments de volume

- cartésiennes : $dm=\mu\,dx\,dy\,dz$
- cylindriques : $dm=\mu\,\rho\,d\rho\,d\phi\,dz$
- sphériques : $dm=\mu\,r^2\sin\theta\,d\phi\,dr\,d\theta$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 3. Rotations

## 3.1 Matrices de rotation 2D

| Le point tourne, le repère reste fixe | Le repère tourne, le point reste fixe |
|:---:|:---:|
| $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ | $\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix}$ |

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 3.2 Formule générale (le point tourne, le repère reste fixe), angle θ, axe n̂

$$R(\theta)=\cos\theta\,I+(1-\cos\theta)\,\hat n\,\hat n^T+\sin\theta\,[\hat n\wedge]\qquad[\hat n\wedge]=\begin{pmatrix}0&-n_3&n_2\\n_3&0&-n_1\\-n_2&n_1&0\end{pmatrix}$$

Cas particuliers :

| $\hat n=(1\,0\,0)^T$ | $\hat n=(0\,1\,0)^T$ | $\hat n=(0\,0\,1)^T$ |
|:---:|:---:|:---:|
| $\begin{pmatrix}1&0&0\\0&\cos\theta&-\sin\theta\\0&\sin\theta&\cos\theta\end{pmatrix}$ | $\begin{pmatrix}\cos\theta&0&\sin\theta\\0&1&0\\-\sin\theta&0&\cos\theta\end{pmatrix}$ | $\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}$ |

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 3.3 Angles d'Euler 3-1-3

**1. Précession** : angle $\psi$, axe $x_3$
$$\boldsymbol{GP}=x_1\hat x_1+x_2\hat x_2+x_3\hat x_3=x_1'\hat x_1'+x_2'\hat x_2'+x_3'\hat x_3'$$
$$\begin{pmatrix}x_1'\\x_2'\\x_3'\end{pmatrix}=\begin{pmatrix}\cos\psi&\sin\psi&0\\-\sin\psi&\cos\psi&0\\0&0&1\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}$$

**2. Nutation** : angle $\theta$, axe $x_1'$
$$\boldsymbol{GP}=x_1'\hat x_1'+x_2'\hat x_2'+x_3'\hat x_3'=x_1''\hat x_1''+x_2''\hat x_2''+x_3''\hat x_3''$$
$$\begin{pmatrix}x_1''\\x_2''\\x_3''\end{pmatrix}=\begin{pmatrix}1&0&0\\0&\cos\theta&\sin\theta\\0&-\sin\theta&\cos\theta\end{pmatrix}\begin{pmatrix}x_1'\\x_2'\\x_3'\end{pmatrix}$$

**3. Rotation propre** : angle $\phi$, axe $x_3''$
$$\boldsymbol{GP}=x_1''\hat x_1''+x_2''\hat x_2''+x_3''\hat x_3''=x_1'''\hat x_1'''+x_2'''\hat x_2'''+x_3'''\hat x_3'''$$
$$\begin{pmatrix}x_1'''\\x_2'''\\x_3'''\end{pmatrix}=\begin{pmatrix}\cos\phi&\sin\phi&0\\-\sin\phi&\cos\phi&0\\0&0&1\end{pmatrix}\begin{pmatrix}x_1''\\x_2''\\x_3''\end{pmatrix}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 3.4 ω en fonction des angles d'Euler

$$\begin{pmatrix}\omega_1\\\omega_2\\\omega_3\end{pmatrix}=\begin{pmatrix}\dot\psi\sin\theta\sin\phi+\dot\theta\cos\phi\\\dot\psi\sin\theta\cos\phi-\dot\theta\sin\phi\\\dot\psi\cos\theta+\dot\phi\end{pmatrix}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 3.5 Équations d'Euler

$$\begin{aligned}I_1\dot\omega_1&=(I_2-I_3)\,\omega_2\omega_3+M_{G,1}^{ext}\\I_2\dot\omega_2&=(I_3-I_1)\,\omega_1\omega_3+M_{G,2}^{ext}\\I_3\dot\omega_3&=(I_1-I_2)\,\omega_1\omega_2+M_{G,3}^{ext}\end{aligned}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 4. Oscillations

## 4.1 Oscillateur masse-ressort amorti

$$\ddot x+\frac bm\dot x+\frac km x=0$$

- Pulsation à vide ($b=0$) : $\omega_0=\sqrt{k/m}$
- Facteur d'amortissement : $\gamma=\dfrac{b}{2m}$
- Pulsation de la solution homogène : $\omega=\sqrt{\dfrac km-\dfrac{b^2}{4m^2}}=\sqrt{\omega_0^2-\gamma^2}$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 4.2 Solution homogène

1. $\gamma>\omega_0$ : $x_h=C_1e^{-\left(\gamma+\sqrt{\gamma^2-\omega_0^2}\right)t}+C_2e^{-\left(\gamma-\sqrt{\gamma^2-\omega_0^2}\right)t}$
2. $\gamma=\omega_0$ : $x_h=(C_1+C_2t)\,e^{-\gamma t}$
3. $\gamma<\omega_0$ : $x_h=e^{-\gamma t}\left(A\cos\left(\sqrt{\omega_0^2-\gamma^2}\,t\right)+B\sin\left(\sqrt{\omega_0^2-\gamma^2}\,t\right)\right)$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 4.3 Oscillateur forcé et amorti, résonance

$$\ddot x+\frac bm\dot x+\frac km x=A\sin(\omega t)$$

Solution particulière :
$$x_p=\frac{A}{(\omega_0^2-\omega^2)^2+4\gamma^2\omega^2}\left((\omega_0^2-\omega^2)\sin(\omega t)-2\gamma\omega\cos(\omega t)\right)$$

Résonance :
$$\omega_r=\sqrt{\frac km-\frac{b^2}{2m^2}}=\sqrt{\omega_0^2-2\gamma^2}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 4.4 Battements

$$\begin{aligned}x(t)&=B\left(A\sin(\omega_1t)+\sin(\omega_2t)\right)\\&=B(1-A)\sin\left(\tfrac{\omega_1-\omega_2}{2}t\right)\cos\left(\tfrac{\omega_1+\omega_2}{2}t\right)+B(1+A)\cos\left(\tfrac{\omega_1-\omega_2}{2}t\right)\sin\left(\tfrac{\omega_1+\omega_2}{2}t\right)\end{aligned}$$

> [!warning] À vérifier
> En développant la première ligne, je trouve $B(A-1)$ devant le premier terme, et non $B(1-A)$. Test : avec $A=0$, on doit retrouver $B\sin(\omega_2 t)$.
> Les slides de la leçon 5 sont justes : elles utilisent $\omega_0-\omega$ (soit $\omega_2-\omega_1$), voir [[Ch05_Oscillateur_II]].

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 5. Forces centrales et frottements

## 5.1 Loi des aires et Binet

$$C=r^2\dot\theta=\text{constante}$$
$$a_r=-\frac{C^2}{r^2}\left[\frac{d^2}{d\theta^2}\left(\frac1r\right)+\frac1r\right]$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 5.2 Conique paramétrique

$$\frac pr=1+e\cos\theta$$

avec $p\triangleq d$. Pour le cercle $e=0$, $d=+\infty$ et $p=r$ : l'équation paramétrique dégénère. Pour tous les autres cas (ellipse, parabole, hyperbole), Binet et l'équation paramétrique peuvent être utilisés.

> [!warning] À vérifier
> Si $d$ est la distance du foyer à la directrice, la relation usuelle est $p=e\,d$ (ce qui colle avec le cas du cercle) et non $p\triangleq d$. Compare avec la définition de $d$ dans ton cours.

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 5.3 Gravitation et lois de Kepler

$$\chi=GM=C^2\frac{a}{b^2}$$

$a$ : demi grand axe, $b$ : demi petit axe de l'ellipse.

Loi de Kepler (conséquence de la loi des aires) :
$$C=\frac{2S}{T}=\frac{2\pi ab}{T}$$

Troisième loi de Kepler :
$$\frac{T^2}{a^3}=\frac{4\pi^2}{GM}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 5.4 Électrostatique, accélération radiale

$$\chi=\frac{qQ}{m}\,\frac{1}{4\pi\epsilon_0}$$

Accélération radiale (ellipse, hyperbole, parabole) :
$$a_r=\pm\chi\frac{1}{r^2}\qquad\qquad p=\frac{C^2}{|\chi|}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 5.5 Potentiel de gravitation et potentiel effectif

$$V=-\frac{GMm}{r}\qquad V_{eff}=\frac12 m\frac{C^2}{r^2}-GmM\frac1r$$

- $V_{eff}>0\Rightarrow$ hyperbole
- $V_{eff}=0\Rightarrow$ parabole
- $0>V_{eff}>-\dfrac{G^2mM^2}{2C^2}\Rightarrow$ ellipse

Cercle : $r=\dfrac{C^2}{GM}$

> [!warning] À vérifier
> Le classement des trajectoires se fait normalement avec l'**énergie totale** $E=\tfrac12 m\dot r^2+V_{eff}$, pas avec $V_{eff}$ (qui varie avec $r$). La valeur $E=-\dfrac{G^2mM^2}{2C^2}$ correspond au cercle.

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 5.6 Frottements

- Visqueux, basse vitesse : $\boldsymbol F_{fr}=-k\eta\,\boldsymbol v$
- Visqueux, haute vitesse : $\boldsymbol F_{fr}=-C_x\,\eta\,\tfrac12 S\,\|v\|^2\,\hat v$
- Statique sec : $\|\boldsymbol F_{fr}\|\le\mu_s\|\boldsymbol N\|$
- Cinétique sec : $\boldsymbol F_{fr}=-\mu_c\|\boldsymbol N\|\,\hat v$

> [!warning] À vérifier
> À haute vitesse, $\eta$ doit jouer le rôle de la masse volumique du fluide (souvent notée $\rho$), pas de la viscosité comme à basse vitesse. La leçon 13 le confirme ($\rho_{fl}$), voir [[Ch13_Frottement]].

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 6. Lagrange

## 6.1 Équations

$$\mathcal L=T-V$$

Conservateur :
$$\frac{d}{dt}\left(\frac{\partial\mathcal L}{\partial\dot q_i}\right)-\frac{\partial\mathcal L}{\partial q_i}=0\qquad i=1,\dots,n$$

Non conservateur :
$$\frac{d}{dt}\left(\frac{\partial\mathcal L}{\partial\dot q_i}\right)-\frac{\partial\mathcal L}{\partial q_i}=F_{q_i}\qquad i=1,\dots,n$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

## 6.2 Coordonnée cyclique, force généralisée

Coordonnée cyclique $q$ :
$$\frac{\partial\mathcal L}{\partial q}=0\Rightarrow\frac{\partial\mathcal L}{\partial\dot q_i}=\text{constante}$$

Travail et force généralisée :
$$\delta W=\sum_{i=1}^n F_{q_i}\,\delta q_i$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 7. Puissance

- Point matériel : $P_{inst}=\boldsymbol F\bullet\boldsymbol v$
- Solide avec un moment de force : $P_{inst}=\boldsymbol M\bullet\boldsymbol\omega$

Puissance instantanée et force généralisée :
$$P_{inst}=\frac{\delta W}{\delta t}=\sum_{i=1}^n F_{q_i}\frac{\delta q}{\delta t}=\sum_{i=1}^n F_{q_i}\,\dot q_i$$

Puissance et énergie :
$$W=\int_{t_1}^{t_2}\boldsymbol F(\tau)\bullet\boldsymbol v(\tau)\,d\tau\qquad P=\frac{dW}{dt}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 8. Trigonométrie

$$\cos^2\theta+\sin^2\theta=1\qquad\theta=\frac sR$$
$$\sin(a\pm b)=\sin a\cos b\pm\sin b\cos a$$
$$\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$$
$$\tan(a\pm b)=\frac{\tan a\pm\tan b}{1\mp\tan a\tan b}$$
$$\cos a\cos b=\tfrac12\left[\cos(a-b)+\cos(a+b)\right]$$
$$\sin a\sin b=\tfrac12\left[\cos(a-b)-\cos(a+b)\right]$$
$$\sin a\cos b=\tfrac12\left[\sin(a+b)+\sin(a-b)\right]$$
$$\sin^2\theta=\frac{1-\cos(2\theta)}{2}\qquad\cos^2\theta=\frac{1+\cos(2\theta)}{2}$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 9. Produits

Produit mixte :
$$\boldsymbol a\bullet(\boldsymbol b\wedge\boldsymbol c)=\begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}$$

Produit triple :
$$\boldsymbol a\wedge(\boldsymbol b\wedge\boldsymbol c)=(\boldsymbol a\bullet\boldsymbol c)\,\boldsymbol b-(\boldsymbol a\bullet\boldsymbol b)\,\boldsymbol c$$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 

---

# 10. Potentiels

- Gravifique terrestre (labo) : $V=mgh$
- Ressort linéaire : $V=\tfrac12 k(l-l_0)^2$
- Ressort spiral : $V=\tfrac12 k_\theta(\theta-\theta_0)^2$
- Gravifique planète : $V=-\dfrac{GMm}{r}$

- [ ] Je maîtrise
> [!note] Mon commentaire
> 
