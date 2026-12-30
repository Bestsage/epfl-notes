---
title: "Module 4 — Repères tournants"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "6"
planning: "2026-12-28"
type: "exercices"
status: "a-faire"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/exercices
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC]] · [[Formulaire_Physique_I|Formulaire]] · [[Serie_Phys_3_Energie_Stabilite|← Module 3]] · [[Serie_Phys_5_Corps_Solide|Module 5 →]]

# Module 4 — Repères tournants

**Au planning :** lun. 28 déc. (Ex 1 à 3), mar. 29 déc. (Ex 4 et 5) · [[Suivi_Revisions|Suivi]]
**S'appuie sur :** les modules 1 et 3 (Poisson, stabilité).

| Ex | Sujet | Niveau |
| :-: | :--- | :---: |
| 1 | Vitesse & accélération en coordonnées polaires, cylindriques et sphériques | Rapide |
| 2 | Manège cylindrique à plancher rétractable | Rapide |
| 3 | Pendule circulaire sur un plan incliné | Rapide |
| 4 | Point matériel dans un tube incliné en rotation & forces de réaction | À fond |
| 5 | Bille dans un anneau vertical tournant : Bifurcation & Petites Oscillations | Rapide |

> [!tip] Niveaux
> **À fond** : résoudre en entier. **Rapide** : poser la méthode et les équations, puis comparer au corrigé. **Bonus** : seulement s'il reste du temps.

---

### Exercice 1 — Vitesse & accélération en coordonnées polaires, cylindriques et sphériques `[Série 6 Ex 2 & Ex 3]`
- [ ] Retrouver les expressions complètes des vecteurs position $\vec{r}$, vitesse $\vec{v}$ et accélération $\vec{a}$ à l'aide des **formules de Poisson** $\dot{\hat{e}}_i = \vec{\omega} \wedge \hat{e}_i$ :
  a) en **coordonnées cylindriques** $(\rho, \varphi, z)$ de base $(\hat{e}_\rho, \hat{e}_\varphi, \hat{e}_z)$ *(en vérifiant aussi les dérivées dans le plan polaire $z = 0$ par projection sur $(\hat{e}_x, \hat{e}_y)$)* ;
  b) en **coordonnées sphériques** $(r, \theta, \varphi)$ de base $(\hat{e}_r, \hat{e}_\theta, \hat{e}_\varphi)$, où $\theta$ est la colatitude depuis $\hat{e}_z$ et $\varphi$ l'azimut.

![[phys101_sc4_reperes_cyl_sph.png|700]]

> [!tip]- Indice
> En sphériques, le trièdre $(\hat{e}_r, \hat{e}_\theta, \hat{e}_\varphi)$ subit simultanément la rotation azimutale $\dot{\varphi}\hat{e}_z$ et la rotation de colatitude $\dot{\theta}\hat{e}_\varphi$. Décompose $\hat{e}_z = \cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta$ pour exprimer $\vec{\omega}$ dans la base mobile !

> [!success]- Correction détaillée — Exercice 1
> a) **Coordonnées cylindriques $(\rho, \varphi, z)$ & polaires ($z = 0$)** :
>    - *Par projection cartésienne (S6 Ex 2)* : $\hat{e}_\rho = \cos\varphi\,\hat{e}_x + \sin\varphi\,\hat{e}_y$ et $\hat{e}_\varphi = -\sin\varphi\,\hat{e}_x + \cos\varphi\,\hat{e}_y$, d'où par dérivation directe $\dot{\hat{e}}_\rho = \dot{\varphi}\hat{e}_\varphi$ et $\dot{\hat{e}}_\varphi = -\dot{\varphi}\hat{e}_\rho$.
>    - *Par Poisson (S6 Ex 3a)* : la base tourne autour de $\hat{e}_z$ fixe avec $\vec{\omega} = \dot{\varphi}\hat{e}_z$, d'où :
>      $$\dot{\hat{e}}_\rho = \dot{\varphi}\hat{e}_z \wedge \hat{e}_\rho = \dot{\varphi}\hat{e}_\varphi, \qquad \dot{\hat{e}}_\varphi = \dot{\varphi}\hat{e}_z \wedge \hat{e}_\varphi = -\dot{\varphi}\hat{e}_\rho, \qquad \dot{\hat{e}}_z = \vec{0}$$
>    - *Position, vitesse et accélération* :
>      $$\vec{r} = \rho\hat{e}_\rho + z\hat{e}_z$$
>      $$\vec{v} = \dot{\vec{r}} = \dot{\rho}\hat{e}_\rho + \rho\dot{\hat{e}}_\rho + \dot{z}\hat{e}_z = \mathbf{\dot{\rho}\hat{e}_\rho + \rho\dot{\varphi}\hat{e}_\varphi + \dot{z}\hat{e}_z}$$
>      $$\vec{a} = \dot{\vec{v}} = \ddot{\rho}\hat{e}_\rho + \dot{\rho}(\dot{\varphi}\hat{e}_\varphi) + (\dot{\rho}\dot{\varphi} + \rho\ddot{\varphi})\hat{e}_\varphi + \rho\dot{\varphi}(-\dot{\varphi}\hat{e}_\rho) + \ddot{z}\hat{e}_z = \mathbf{\big(\ddot{\rho} - \rho\dot{\varphi}^2\big)\hat{e}_\rho + \big(\rho\ddot{\varphi} + 2\dot{\rho}\dot{\varphi}\big)\hat{e}_\varphi + \ddot{z}\hat{e}_z}$$
>      *(Le cas polaire $(r, \theta)$ s'obtient immédiatement en posant $z = 0, \dot{z} = 0, \ddot{z} = 0$, $\rho \to r$ et $\varphi \to \theta$.)*
>
> b) **Coordonnées sphériques $(r, \theta, \varphi)$** :
>    - *Vecteur rotation instantanée de la base* : avec $\hat{e}_z = \cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta$ :
>      $$\vec{\omega} = \dot{\varphi}\hat{e}_z + \dot{\theta}\hat{e}_\varphi = \dot{\varphi}\cos\theta\,\hat{e}_r - \dot{\varphi}\sin\theta\,\hat{e}_\theta + \dot{\theta}\hat{e}_\varphi$$
>    - *Formules de Poisson* ($\hat{e}_r \wedge \hat{e}_\theta = \hat{e}_\varphi$, permutation circulaire directe) :
>      $$\begin{cases} \dot{\hat{e}}_r = \vec{\omega} \wedge \hat{e}_r = \dot{\theta}\hat{e}_\theta + \dot{\varphi}\sin\theta\,\hat{e}_\varphi \\ \dot{\hat{e}}_\theta = \vec{\omega} \wedge \hat{e}_\theta = -\dot{\theta}\hat{e}_r + \dot{\varphi}\cos\theta\,\hat{e}_\varphi \\ \dot{\hat{e}}_\varphi = \vec{\omega} \wedge \hat{e}_\varphi = -\dot{\varphi}\sin\theta\,\hat{e}_r - \dot{\varphi}\cos\theta\,\hat{e}_\theta \end{cases}$$
>    - *Position et vitesse* :
>      $$\vec{r} = r\hat{e}_r \implies \vec{v} = \dot{r}\hat{e}_r + r\dot{\hat{e}}_r = \mathbf{\dot{r}\hat{e}_r + r\dot{\theta}\hat{e}_\theta + r\dot{\varphi}\sin\theta\,\hat{e}_\varphi}$$
>    - *Accélération* : en dérivant $\vec{v}$ terme à terme et en substituant $(\dot{\hat{e}}_r, \dot{\hat{e}}_\theta, \dot{\hat{e}}_\varphi)$ :
>      $$\vec{a} = \mathbf{\big(\ddot{r} - r\dot{\theta}^2 - r\dot{\varphi}^2\sin^2\theta\big)\hat{e}_r + \big(r\ddot{\theta} + 2\dot{r}\dot{\theta} - r\dot{\varphi}^2\sin\theta\cos\theta\big)\hat{e}_\theta + \big(r\ddot{\varphi}\sin\theta + 2\dot{r}\dot{\varphi}\sin\theta + 2r\dot{\theta}\dot{\varphi}\cos\theta\big)\hat{e}_\varphi}$$

> [!abstract]- Théorie brute (Rappel de cours) — Recette universelle de Poisson pour tout repère curviligne tournant
> Pour retrouver sans rien mémoriser par cœur la vitesse $\vec{v}$ et l'accélération $\vec{a}$ dans un repère mobile orthonormé direct $(\hat{e}_1, \hat{e}_2, \hat{e}_3)$ :
> 1. **Identifier le vecteur rotation instantanée $\vec{\omega}$ de la base mobile par rapport au repère fixe** en additionnant les vitesses angulaires autour de chaque axe de rotation :
>    - *Polaire / Cylindrique $(\rho, \varphi, z)$* : 1 seule rotation d'angle $\varphi$ autour de $\hat{e}_z \implies \vec{\omega} = \dot{\varphi}\hat{e}_z$.
>    - *Sphérique $(r, \theta, \varphi)$* : rotation azimutale $\dot{\varphi}$ autour de $\hat{e}_z$ + rotation de colatitude $\dot{\theta}$ autour de $\hat{e}_\varphi$, puis projection de $\hat{e}_z = \cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta$ dans la base sphérique :
>      $$\vec{\omega} = \dot{\varphi}\hat{e}_z + \dot{\theta}\hat{e}_\varphi = \dot{\varphi}\cos\theta\,\hat{e}_r - \dot{\varphi}\sin\theta\,\hat{e}_\theta + \dot{\theta}\hat{e}_\varphi$$
> 2. **Calculer les dérivées des vecteurs de base par les formules de Poisson** $\dot{\hat{e}}_i = \vec{\omega} \wedge \hat{e}_i$ en utilisant la table du trièdre direct ($\hat{e}_1 \wedge \hat{e}_2 = +\hat{e}_3$, $\hat{e}_2 \wedge \hat{e}_3 = +\hat{e}_1$, $\hat{e}_3 \wedge \hat{e}_1 = +\hat{e}_2$, et signe $-$ dans l'ordre inverse).
> 3. **Écrire le vecteur position $\vec{r}$ le plus simplement possible** ($\vec{r} = \rho\hat{e}_\rho + z\hat{e}_z$ en cylindriques ; $\vec{r} = r\hat{e}_r$ en sphériques) et dériver deux fois avec la règle du produit (Leibniz) en remplaçant à chaque étape $\dot{\hat{e}}_i$ par son expression issue de Poisson.
> - **Sens physique des termes d'accélération** :
>   - Termes en $-\rho\dot{\varphi}^2$, $-r\dot{\theta}^2$, $-r\dot{\varphi}^2\sin^2\theta$, $-r\dot{\varphi}^2\sin\theta\cos\theta$ : **accélérations centripètes** (projections de $\vec{\omega}\wedge(\vec{\omega}\wedge\vec{r})$).
>   - Termes croisés avec facteur $2$ ($2\dot{\rho}\dot{\varphi}$, $2\dot{r}\dot{\theta}$, $2\dot{r}\dot{\varphi}\sin\theta$, $2r\dot{\theta}\dot{\varphi}\cos\theta$) : termes cinématiques de type **Coriolis** (provenant de $2\dot{x}_i\dot{\hat{e}}_i$).

---

### Exercice 2 — Manège cylindrique à plancher rétractable `[Série 6 Ex 1]`
- [ ] Un manège est formé d'un cylindre creux de rayon $R$ tournant autour de son axe vertical $\hat{e}_z$ à vitesse angulaire $\vec{\omega} = \omega\hat{e}_z$ constante. Un passager (point matériel $P$ de masse $m$, soumis à $\vec{g} = -g\hat{e}_z$) est plaqué contre la paroi intérieure rugueuse, caractérisée par un coefficient de frottement statique $\mu_s$ ($F_f \le \mu_s N$).
  a) Établir l'accélération de $P$ en coordonnées cylindriques, le bilan vectoriel des forces et les équations d'équilibre vertical lorsque le plancher est retiré.
  b) En déduire la vitesse angulaire minimale $\omega_{\min}$ permettant de retirer le plancher sans que le passager ne glisse vers le bas.

![[phys101_sc4_manege.png|250]]

> [!tip]- Indice
> Dérive deux fois $\vec{OP} = R\hat{e}_\rho + z\hat{e}_z$ à l'aide de Poisson ($\dot{\hat{e}}_\rho = \omega\hat{e}_z \wedge \hat{e}_\rho = \omega\hat{e}_\theta$). La paroi pousse le passager **vers l'axe** ($\vec{N} = -N\hat{e}_\rho$ avec $N > 0$).

> [!success]- Correction détaillée — Exercice 2
> a) **Cinématique cylindrique & bilan des forces** :
>    Dans le référentiel galiléen du sol muni de la base cylindrique tournante $(\hat{e}_\rho, \hat{e}_\theta, \hat{e}_z)$, avec $\rho = R = \text{cste}$ et $\dot{\theta} = \omega = \text{cste}$ :
>    $$\vec{OP} = R\hat{e}_\rho + z\hat{e}_z \implies \dot{\vec{OP}} = R(\omega\hat{e}_z \wedge \hat{e}_\rho) + \dot{z}\hat{e}_z = R\omega\hat{e}_\theta + \dot{z}\hat{e}_z$$
>    $$\ddot{\vec{OP}} = R\omega(\omega\hat{e}_z \wedge \hat{e}_\theta) + \ddot{z}\hat{e}_z = -R\omega^2\hat{e}_\rho + \ddot{z}\hat{e}_z$$
>    Les forces extérieures sur $P$ sont le poids $\vec{P} = -mg\hat{e}_z$, la réaction normale de la paroi $\vec{N} = -N\hat{e}_\rho$ ($N > 0$) et le frottement statique ascendant $\vec{F}_f = F_f\hat{e}_z$. À l'équilibre vertical ($\ddot{z} = 0$), la 2ᵉ loi de Newton $m\ddot{\vec{OP}} = \vec{P} + \vec{N} + \vec{F}_f$ donne :
>    $$\begin{cases} -mR\omega^2 = -N \implies N = mR\omega^2 & (\text{selon }\hat{e}_\rho) \\ 0 = -mg + F_f \implies F_f = mg & (\text{selon }\hat{e}_z) \end{cases}$$
>
> b) **Vitesse angulaire minimale $\omega_{\min}$** :
>    La condition de non-glissement de Coulomb $F_f \le \mu_s N$ impose :
>    $$mg \le \mu_s mR\omega^2 \iff \omega^2 \ge \frac{g}{\mu_s R} \implies \mathbf{\omega_{\min} = \sqrt{\frac{g}{\mu_s R}}}$$
>    *(Remarque : $\omega_{\min}$ est indépendante de la masse $m$ du passager !)*

> [!abstract]- Théorie brute (Rappel de cours) — Mouvement circulaire en repère cylindrique & Loi de Coulomb du frottement sec
> - **Cinématique d'un point en rotation à rayon constant $\rho = R$ autour de $\hat{e}_z$** (formule de Poisson avec $\vec{\omega} = \dot{\theta}\hat{e}_z$) :
>   $$\dot{\hat{e}}_\rho = \dot{\theta}\hat{e}_z \wedge \hat{e}_\rho = \dot{\theta}\hat{e}_\theta, \qquad \dot{\hat{e}}_\theta = \dot{\theta}\hat{e}_z \wedge \hat{e}_\theta = -\dot{\theta}\hat{e}_\rho, \qquad \dot{\hat{e}}_z = \vec{0}$$
>   Pour $\rho = R = \text{cste}$ et $\dot{\theta} = \omega = \text{cste}$ : $\vec{v} = R\omega\hat{e}_\theta + \dot{z}\hat{e}_z$ et $\vec{a} = -R\omega^2\hat{e}_\rho + \ddot{z}\hat{e}_z$, où **$-R\omega^2\hat{e}_\rho$ est l'accélération centripète** dirigée vers l'axe de rotation (dans un référentiel galiléen, on n'ajoute *jamais* de « force centrifuge » au bilan des forces : $-mR\omega^2\hat{e}_\rho$ est le terme $m\vec{a}$ à droite de $\sum\vec{F}_{\text{ext}} = m\vec{a}$ !).
> - **Lois de Coulomb du frottement sec au contact d'une paroi** (réaction décomposée en normale $\vec{N} \perp \text{paroi}$ et tangentielle $\vec{F}_f \parallel \text{paroi}$) :
>   1. **Régime statique (absence de glissement, $\vec{v}_{\text{gliss}} = \vec{0}$)** : la direction et la norme $F_f = \|\vec{F}_f\|$ sont des **inconnues de liaison** déterminées par les équations d'équilibre, soumises à l'inégalité de non-glissement :
>      $$\|\vec{F}_f\| \le \mu_s \|\vec{N}\|$$
>      *(Erreur fatale à éviter : ne jamais écrire $F_f = \mu_s N$ d'office ! L'égalité $F_f = \mu_s N$ caractérise uniquement le **seuil limite** de décrochage, par ex. $\omega = \omega_{\min}$.)*
>   2. **Régime cinétique (glissement effectif, $\vec{v}_{\text{gliss}} \neq \vec{0}$)** : $\vec{F}_f = -\mu_c \|\vec{N}\|\,\dfrac{\vec{v}_{\text{gliss}}}{\|\vec{v}_{\text{gliss}}\|}$ (avec en général $\mu_c \le \mu_s$).

---

### Exercice 3 — Pendule circulaire sur un plan incliné `[Série 6 Ex 5]`
- [ ] Un point matériel de masse $m$, retenu par un fil inextensible de longueur $R$ attaché en $O$, est astreint à décrire sans frottement un cercle de rayon $R$ posé sur un plan incliné d'un angle $\alpha$ par rapport à l'horizontale.
  a) Définir un repère cylindrique adapté lié au plan incliné et exprimer vectoriellement toutes les forces agissant sur $m$ dans la base mobile $(\hat{e}_\rho, \hat{e}_\varphi, \hat{e}_z)$.
  b) Établir l'équation différentielle du mouvement angulaire $\varphi(t)$ ainsi que les expressions de la tension $T$ du fil et de la réaction normale $N$ du plan incliné.

![[phys101_sc4_pendule_incline.png|320]]

> [!tip]- Indice
> Place $\hat{e}_z$ perpendiculaire ascendant au plan incliné, $\hat{e}_x$ le long de la ligne de plus grande pente vers le bas, et mesure l'angle polaire $\varphi$ dans le plan du mouvement depuis $\hat{e}_x$ (position la plus basse du pendule).

> [!success]- Correction détaillée — Exercice 3
> ![[phys101_sc4_pendule_incline_forces.png|620]]
>
> a) **Repère cylindrique incliné & bilan des forces** :
>    Soit $(O, \hat{e}_x, \hat{e}_y, \hat{e}_z)$ le repère fixe lié au plan incliné : $\hat{e}_z$ normal ascendant au plan, $\hat{e}_x$ dirigé vers le bas selon la ligne de plus grande pente, et $\hat{e}_y = \hat{e}_z \wedge \hat{e}_x$ horizontal. On associe dans le plan $(O, \hat{e}_x, \hat{e}_y)$ la base cylindrique $(\hat{e}_\rho, \hat{e}_\varphi, \hat{e}_z)$ où $\hat{e}_x = \cos\varphi\,\hat{e}_\rho - \sin\varphi\,\hat{e}_\varphi$.
>    - Contraintes : $\rho = R = \text{cste}$ ($\dot{\rho} = \ddot{\rho} = 0$) et $z = 0$ ($\dot{z} = \ddot{z} = 0$).
>    - Poids : $\vec{P} = m\vec{g} = mg(\sin\alpha\,\hat{e}_x - \cos\alpha\,\hat{e}_z) = mg\sin\alpha\cos\varphi\,\hat{e}_\rho - mg\sin\alpha\sin\varphi\,\hat{e}_\varphi - mg\cos\alpha\,\hat{e}_z$.
>    - Tension du fil : $\vec{T} = -T\hat{e}_\rho$.
>    - Réaction normale du plan lisse : $\vec{N} = N\hat{e}_z$.
>
> b) **Équations du mouvement et forces de liaison** :
>    L'accélération cylindrique se réduit à $\vec{a} = -R\dot{\varphi}^2\hat{e}_\rho + R\ddot{\varphi}\hat{e}_\varphi$. La projection de $m\vec{a} = \vec{P} + \vec{T} + \vec{N}$ donne :
>    - **Selon $\hat{e}_\varphi$ (EDM du pendule incliné)** :
>      $$mR\ddot{\varphi} = -mg\sin\alpha\sin\varphi \iff \mathbf{\ddot{\varphi} + \frac{g\sin\alpha}{R}\sin\varphi = 0}$$
>      *(C'est l'équation d'un pendule simple soumis à une gravité effective réduite $g_{\text{eff}} = g\sin\alpha$ !)*
>    - **Selon $\hat{e}_\rho$ (tension dans le fil)** :
>      $$-mR\dot{\varphi}^2 = mg\sin\alpha\cos\varphi - T \implies \mathbf{T = mR\left(\dot{\varphi}^2 + \frac{g}{R}\sin\alpha\cos\varphi\right)}$$
>    - **Selon $\hat{e}_z$ (réaction normale du plan)** :
>      $$0 = -mg\cos\alpha + N \implies \mathbf{N = mg\cos\alpha}$$

> [!abstract]- Théorie brute (Rappel de cours) — Choix d'un repère cylindrique adapté à un plan incliné & Doubles projections
> - **Principe d'alignement du repère avec la géométrie des liaisons** :
>   Lorsqu'un mouvement circulaire de rayon $R$ a lieu dans un plan incliné d'un angle $\alpha$ par rapport à l'horizontale, il ne faut **surtout pas** garder $\hat{e}_z$ vertical ! On construit d'abord un trièdre cartésien fixe $(O, \hat{e}_x, \hat{e}_y, \hat{e}_z)$ adapté au plan :
>   - $\hat{e}_z$ : normal au plan du mouvement (ici $z = 0 \implies \dot{z} = \ddot{z} = 0$) ;
>   - $\hat{e}_x$ : ligne de plus grande pente descendante dans le plan ;
>   - $\hat{e}_y = \hat{e}_z \wedge \hat{e}_x$ : horizontale contenue dans le plan (pour garantir un trièdre **direct** !).
> - **Projection en deux étapes d'un vecteur fixe (comme $m\vec{g}$) dans une base polaire/cylindrique tournante** :
>   1. *Étape 1 (dans le trièdre fixe du plan)* : décomposer $\vec{P} = m\vec{g}$ selon la pente $\hat{e}_x$ et la normale $\hat{e}_z$ :
>      $$\vec{P} = mg\sin\alpha\,\hat{e}_x - mg\cos\alpha\,\hat{e}_z$$
>   2. *Étape 2 (rotation plane d'angle $\varphi$ autour de $\hat{e}_z$)* : exprimer $\hat{e}_x$ et $\hat{e}_y$ dans la base tournante $(\hat{e}_\rho, \hat{e}_\varphi)$ via la matrice de rotation transposée :
>      $$\begin{cases} \hat{e}_\rho = \cos\varphi\,\hat{e}_x + \sin\varphi\,\hat{e}_y \\ \hat{e}_\varphi = -\sin\varphi\,\hat{e}_x + \cos\varphi\,\hat{e}_y \end{cases} \iff \begin{cases} \hat{e}_x = \cos\varphi\,\hat{e}_\rho - \sin\varphi\,\hat{e}_\varphi \\ \hat{e}_y = \sin\varphi\,\hat{e}_\rho + \cos\varphi\,\hat{e}_\varphi \end{cases}$$
> - **Bilan des degrés de liberté et liaisons (3 équations scalaires en 3D)** :
>   Un point matériel en 3D ($3$ coordonnées) soumis à $2$ contraintes géométriques ($z = 0$ sur le plan, $\rho = R$ par le fil) possède $3 - 2 = 1$ degré de liberté ($\varphi$) et subit $2$ scalaires de liaison inconnus ($N$ selon $\hat{e}_z$, $T$ selon $-\hat{e}_\rho$, avec condition de fil tendu $T \ge 0$).

---

### Exercice 4 — Point matériel dans un tube incliné en rotation & forces de réaction `[Série 6 Ex 4]`
- [ ] Un point matériel de masse $m$ coulisse sans frottement à l'intérieur d'un tube rectiligne incliné d'un angle fixe $\theta$ par rapport à la verticale ascendante $\hat{e}_z$. Le tube tourne à vitesse angulaire constante $\omega$ autour de l'axe vertical $\hat{e}_z$ passant par son origine $O$.
  Déterminer l'équation différentielle du mouvement radial $r(t)$ du point matériel, ainsi que les expressions explicites des composantes de la **force de réaction normale** $\vec{N}$ exercée par les parois du tube sur la masse.

> [!tip]- Indice
> Utilise la base sphérique $(O, \hat{e}_r, \hat{e}_\theta, \hat{e}_\varphi)$ avec les contraintes cinématiques $\theta = \text{cste}$ ($\dot{\theta} = \ddot{\theta} = 0$) et $\dot{\varphi} = \omega = \text{cste}$ ($\ddot{\varphi} = 0$). Le tube étant lisse selon $\hat{e}_r$, la réaction est purement normale au tube : $\vec{N} = N_\theta\hat{e}_\theta + N_\varphi\hat{e}_\varphi$.

> [!success]- Correction détaillée — Exercice 4
> ![[phys101_sc4_tube_rotation.png|330]]
>
> 1. **Contraintes & accélération** :
>    En injectant $\dot{\theta} = \ddot{\theta} = 0$, $\dot{\varphi} = \omega$ et $\ddot{\varphi} = 0$ dans l'accélération sphérique (ou en redérivant directement $\vec{r} = r\hat{e}_r$ par Poisson avec $\vec{\omega} = \omega(\cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta)$) :
>    $$\vec{a} = \big(\ddot{r} - r\omega^2\sin^2\theta\big)\hat{e}_r - r\omega^2\sin\theta\cos\theta\,\hat{e}_\theta + 2\dot{r}\omega\sin\theta\,\hat{e}_\varphi$$
>
> 2. **Bilan des forces & projections** :
>    - Poids : $\vec{P} = -mg\hat{e}_z = -mg\cos\theta\,\hat{e}_r + mg\sin\theta\,\hat{e}_\theta$.
>    - Réaction du tube sans frottement : $\vec{N} = N_\theta\hat{e}_\theta + N_\varphi\hat{e}_\varphi$ ($N_r = 0$).
>
>    La projection de $m\vec{a} = \vec{P} + \vec{N}$ sur $(\hat{e}_r, \hat{e}_\theta, \hat{e}_\varphi)$ fournit les 3 équations demandées :
>    - **Selon $\hat{e}_r$ (équation différentielle du mouvement radial)** :
>      $$m\big(\ddot{r} - r\omega^2\sin^2\theta\big) = -mg\cos\theta \iff \mathbf{\ddot{r} - \big(\omega^2\sin^2\theta\big)r = -g\cos\theta}$$
>    - **Selon $\hat{e}_\theta$ (réaction méridienne du tube)** :
>      $$-mr\omega^2\sin\theta\cos\theta = mg\sin\theta + N_\theta \implies \mathbf{N_\theta = -m\sin\theta\big(g + r\omega^2\cos\theta\big)}$$
>    - **Selon $\hat{e}_\varphi$ (réaction azimutale d'entraînement / Coriolis)** :
>      $$\mathbf{N_\varphi = 2m\dot{r}\omega\sin\theta}$$
>      *(Interprétation physique : dès que la bille avance dans le tube ($\dot{r} > 0$), son rayon de giration $r\sin\theta$ augmente ; la paroi latérale du tube doit la pousser dans le sens de la rotation avec la force $2m\dot{r}\omega\sin\theta$ pour maintenir $\dot{\varphi} = \omega$ !)*

> [!abstract]- Théorie brute (Rappel de cours) — Mouvements guidés à 1 ddl en repère tournant & Forces de liaison 3D
> - **Règle d'or de simplification cinématique** : lorsqu'un point matériel est guidé avec des contraintes cinématiques simples (ici $\theta = \text{cste} \implies \dot{\theta} = \ddot{\theta} = 0$, et $\dot{\varphi} = \omega = \text{cste} \implies \ddot{\varphi} = 0$), on injecte ces contraintes **dès le départ** dans $\vec{\omega}$ avant d'appliquer Poisson à $\vec{r} = r(t)\hat{e}_r$ :
>   $$\vec{\omega} = \omega\hat{e}_z = \omega\cos\theta\,\hat{e}_r - \omega\sin\theta\,\hat{e}_\theta \implies \begin{cases} \vec{v} = \dot{r}\hat{e}_r + r(\vec{\omega}\wedge\hat{e}_r) = \dot{r}\hat{e}_r + r\omega\sin\theta\,\hat{e}_\varphi \\ \vec{a} = \ddot{r}\hat{e}_r + 2\dot{r}(\vec{\omega}\wedge\hat{e}_r) + r\omega\sin\theta(\vec{\omega}\wedge\hat{e}_\varphi) \end{cases}$$
> - **Structure vectorielle de la force de réaction d'une liaison glissière / courbe lisse en 3D** :
>   Un guide 1D sans frottement (tube ou tige rectiligne dirigé selon $\hat{e}_r$) laisse libre la translation selon $\hat{e}_r$ ($N_r = 0$) mais bloque les **deux** directions transverses orthogonales au guide : il faut toujours introduire **deux composantes de réaction indépendantes** $\vec{N} = N_\theta\hat{e}_\theta + N_\varphi\hat{e}_\varphi$.
> - **Découplage des 3 projections de $m\vec{a} = \vec{F}_{\text{données}} + \vec{N}$** :
>   - La projection sur la direction libre ($\hat{e}_r$, où $N_r = 0$) donne directement l'**équation différentielle du mouvement (EDM)** pour l'unique degré de liberté $r(t)$.
>   - Les deux projections orthogonales ($\hat{e}_\theta$ et $\hat{e}_\varphi$) fournissent algébriquement les **forces de contrainte** $N_\theta(r)$ et $N_\varphi(\dot{r})$ une fois $r(t)$ et $\dot{r}(t)$ connus.

---

### Exercice 5 — Bille dans un anneau vertical tournant : Bifurcation & Petites Oscillations `[Série 6 Ex 6]`
- [ ] Une bille assimilée à un point matériel de masse $m$ coulisse sans frottement sur un anneau circulaire vertical de centre $O$ et de rayon $R$, qui tourne autour de son diamètre vertical à vitesse angulaire constante $\omega$ par rapport au laboratoire. On utilise le repère sphérique $(O, \hat{e}_r, \hat{e}_\theta, \hat{e}_\varphi)$ où l'angle $\theta$ est mesuré depuis la **verticale descendante** ($\hat{e}_r$ radial sortant, $\hat{e}_\theta$ tangent ascendant le long de l'anneau, vitesse angulaire du repère $\vec{\omega}_{\text{rep}} = \omega(\cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta) + \dot{\theta}\hat{e}_\varphi$ avec $\omega = \text{cste}$).
  a) Établir l'accélération de la bille, les composantes $(N_r, N_\varphi)$ de la réaction de l'anneau et l'équation différentielle du mouvement en $\theta(t)$.
  b) Déterminer les positions d'équilibre $0 \le \theta_1 < \theta_2 \le \frac{\pi}{2}$ de la bille dans l'anneau, ainsi que la vitesse angulaire minimale $\omega_{\min}$ à partir de laquelle l'équilibre non nul $\theta_2$ apparaît.
  c) Linéariser l'équation du mouvement autour de $\theta_1 = 0$ ($\theta \ll 1$), en déduire la pulsation $\omega_0$ des petites oscillations et la vitesse angulaire maximale $\omega_{\max}$ au-delà de laquelle $\theta_1 = 0$ cesse d'être un équilibre stable.

![[phys101_sc4_anneau_tournant.png|280]]

> [!tip]- Indice
> Comme l'anneau est lisse dans la direction tangente $\hat{e}_\theta$, la réaction normale de l'anneau s'écrit $\vec{N} = N_r\hat{e}_r + N_\varphi\hat{e}_\varphi$ ($N_\theta = 0$). Attention : ici $\theta = 0$ est **en bas**, donc le poids vaut $\vec{P} = +mg\cos\theta\,\hat{e}_r - mg\sin\theta\,\hat{e}_\theta$ !

> [!success]- Correction détaillée — Exercice 5
> a) **Accélération, réactions & EDM** :
>    Avec les contraintes $r = R = \text{cste}$ ($\dot{r} = \ddot{r} = 0$) et $\dot{\varphi} = \omega = \text{cste}$ ($\ddot{\varphi} = 0$), l'accélération sphérique (cf. Ex 1b) se réduit à :
>    $$\vec{a} = -R\big(\dot{\theta}^2 + \omega^2\sin^2\theta\big)\hat{e}_r + R\big(\ddot{\theta} - \omega^2\sin\theta\cos\theta\big)\hat{e}_\theta + 2R\omega\dot{\theta}\cos\theta\,\hat{e}_\varphi$$
>    Avec le poids $\vec{P} = mg(\cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta)$ et la réaction normale à l'anneau $\vec{N} = N_r\hat{e}_r + N_\varphi\hat{e}_\varphi$, la projection de $\vec{P} + \vec{N} = m\vec{a}$ donne :
>    $$\begin{cases} N_r = -mR\big(\dot{\theta}^2 + \omega^2\sin^2\theta\big) - mg\cos\theta & (\text{selon }\hat{e}_r) \\ -mg\sin\theta = mR\big(\ddot{\theta} - \omega^2\sin\theta\cos\theta\big) & (\text{selon }\hat{e}_\theta) \\ N_\varphi = 2m\omega R\dot{\theta}\cos\theta & (\text{selon }\hat{e}_\varphi) \end{cases}$$
>    L'équation selon $\hat{e}_\theta$ fournit l'équation différentielle du mouvement de la bille :
>    $$\mathbf{\ddot{\theta} + \left(\frac{g}{R} - \omega^2\cos\theta\right)\sin\theta = 0}$$
>
> b) **Positions d'équilibre sur $[0, \pi/2]$ & seuil d'apparition $\omega_{\min}$** :
>    À l'équilibre relatif ($\dot{\theta} = 0, \ddot{\theta} = 0$), on résout $\sin\theta\left(\dfrac{g}{R} - \omega^2\cos\theta\right) = 0$ :
>    - **$\theta_1 = 0$** (au bas de l'anneau, existe pour tout $\omega \ge 0$).
>    - **$\cos\theta_2 = \dfrac{g}{R\omega^2} \implies \mathbf{\theta_2 = \arccos\!\left(\dfrac{g}{R\omega^2}\right)}$**.
>      Comme $\cos\theta_2 < 1$ pour $\theta_2 \in (0, \frac{\pi}{2}]$, ce second équilibre n'existe que si $\dfrac{g}{R\omega^2} \le 1 \iff \omega \ge \omega_{\min}$, avec :
>      $$\mathbf{\omega_{\min} = \sqrt{\frac{g}{R}}}$$
>
> c) **Petites oscillations autour de $\theta_1 = 0$ & perte de stabilité ($\omega_{\max}$)** :
>    Au 1ᵉʳ ordre pour $\theta \ll 1$ ($\sin\theta \simeq \theta$, $\cos\theta \simeq 1$), l'EDM devient :
>    $$\ddot{\theta} + \left(\frac{g}{R} - \omega^2\right)\theta = 0$$
>    Il s'agit d'un oscillateur harmonique stable ssi le coefficient de rappel $\left(\frac{g}{R} - \omega^2\right)$ est strictement positif, ce qui donne la pulsation :
>    $$\mathbf{\omega_0 = \sqrt{\frac{g}{R} - \omega^2}}$$
>    La vitesse angulaire maximale au-delà de laquelle $\theta_1 = 0$ perd sa stabilité (au profit de l'équilibre décentré $\theta_2$, **bifurcation fourche** !) vaut donc :
>    $$\mathbf{\omega_{\max} = \sqrt{\frac{g}{R}} = \omega_{\min}}$$
>
> ![[phys101_potentiel_stabilite_anneau.png]]

> [!abstract]- Théorie brute (Rappel de cours) — Dynamique sur un cercle tournant, Potentiel effectif & Bifurcation
> **Le fil de l'exo** : vitesse → accélération → forces → équation selon $\hat{e}_\theta$ → équilibres → stabilité.
>
> #### 1. Le repère et sa rotation
> - $\hat{e}_r$ : de $O$ vers la bille. $\hat{e}_\theta$ : le long du fil, vers le haut. $\hat{e}_\varphi$ : perpendiculaire à l'anneau, vers toi.
> - Vérifie toujours qu'il est **direct** : $\hat{e}_r \wedge \hat{e}_\theta = \hat{e}_\varphi$.
> - Le repère suit la bille, donc il tourne de **deux** façons à la fois :
>   $$\vec{\omega}_{\text{rep}} = \underbrace{\omega(\cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta)}_{\text{l'anneau tourne autour de l'axe}} + \underbrace{\dot{\theta}\,\hat{e}_\varphi}_{\text{la bille glisse sur le fil}}$$
> - La parenthèse $(\cos\theta\,\hat{e}_r - \sin\theta\,\hat{e}_\theta)$ est simplement le vecteur unitaire **vertical vers le bas**, projeté sur la base. Il pointe vers le bas parce que $\theta$ part du bas. Si l'anneau tourne dans l'autre sens, $\omega \to -\omega$ : seul le signe de $N_\varphi$ change, car partout ailleurs on a $\omega^2$.
>
> #### 2. La vitesse
> $$\vec{v} = \underbrace{R\dot{\theta}\,\hat{e}_\theta}_{\text{le long du fil}} + \underbrace{R\omega\sin\theta\,\hat{e}_\varphi}_{\text{autour de l'axe}}$$
> Le second terme est un mouvement circulaire de rayon $\rho = R\sin\theta$, la distance **à l'axe** (et non à $O$).
>
> #### 3. L'accélération, terme à terme
> On dérive $\vec{v}$. Les vecteurs de base tournent aussi, donc on les dérive avec Poisson ($\dot{\hat{e}}_i = \vec{\omega}_{\text{rep}} \wedge \hat{e}_i$) :
> $$\dot{\hat{e}}_\theta = -\dot{\theta}\,\hat{e}_r + \omega\cos\theta\,\hat{e}_\varphi, \qquad \dot{\hat{e}}_\varphi = -\omega\sin\theta\,\hat{e}_r - \omega\cos\theta\,\hat{e}_\theta$$
> Chaque produit de $\vec{v}$ donne deux morceaux (le coefficient dérivé, puis le vecteur dérivé) :
> $$\frac{d}{dt}\big(R\dot{\theta}\,\hat{e}_\theta\big) = R\ddot{\theta}\,\hat{e}_\theta + R\dot{\theta}\big(-\dot{\theta}\,\hat{e}_r + \omega\cos\theta\,\hat{e}_\varphi\big)$$
> $$\frac{d}{dt}\big(R\omega\sin\theta\,\hat{e}_\varphi\big) = R\omega\dot{\theta}\cos\theta\,\hat{e}_\varphi + R\omega\sin\theta\big(-\omega\sin\theta\,\hat{e}_r - \omega\cos\theta\,\hat{e}_\theta\big)$$
> On regroupe par vecteur de base :
> $$\vec{a} = -R\big(\dot{\theta}^2 + \omega^2\sin^2\theta\big)\hat{e}_r + R\big(\ddot{\theta} - \omega^2\sin\theta\cos\theta\big)\hat{e}_\theta + 2R\omega\dot{\theta}\cos\theta\,\hat{e}_\varphi$$
>
> ![[phys101_sc4_ex5_acceleration.png|900]]
>
> | Terme | D'où il vient | Quand il s'annule |
> | :--- | :--- | :--- |
> | $-R\dot{\theta}^2\,\hat{e}_r$ | centripète du mouvement sur le fil, vers $O$ | bille immobile sur l'anneau |
> | $-R\omega^2\sin^2\theta\,\hat{e}_r$ | centripète $\rho\omega^2$ vers l'axe, part selon $\hat{e}_r$ | $\theta = 0$ (bille sur l'axe) |
> | $R\ddot{\theta}\,\hat{e}_\theta$ | la bille accélère le long du fil | $\dot{\theta}$ constant |
> | $-R\omega^2\sin\theta\cos\theta\,\hat{e}_\theta$ | centripète $\rho\omega^2$ vers l'axe, part selon $\hat{e}_\theta$ | $\theta = 0$ ou $\frac{\pi}{2}$ |
> | $2R\omega\dot{\theta}\cos\theta\,\hat{e}_\varphi$ | Coriolis : la bille change de cercle en tournant | bille immobile, ou $\theta = \frac{\pi}{2}$ |
>
> **Pourquoi le 2 de Coriolis ?** Regarde les deux dérivées ci-dessus : $R\omega\dot{\theta}\cos\theta\,\hat{e}_\varphi$ apparaît une fois dans chacune. Une fois car la direction de la vitesse tourne, une fois car $\rho$ change.
>
> #### 4. Les forces
> ![[phys101_sc4_ex5_forces.png|900]]
> - **Poids** : $\vec{P} = mg\cos\theta\,\hat{e}_r - mg\sin\theta\,\hat{e}_\theta$. Test : en $\theta = 0$, il reste $mg\,\hat{e}_r$, bien vers le bas.
> - **Réaction** : un fil lisse ne peut pas pousser le long de lui-même, donc $N_\theta = 0$. Il peut pousser dans les deux autres directions : $\vec{N} = N_r\hat{e}_r + N_\varphi\hat{e}_\varphi$.
>   - $N_r$ retient la bille sur le cercle.
>   - $N_\varphi$ l'entraîne sur le côté : c'est lui qui fournit le terme de Coriolis.
> - **Le réflexe** : projeter sur $\hat{e}_\theta$, la seule direction sans réaction inconnue. On obtient directement l'équation du mouvement :
>   $$mR\ddot{\theta} = \underbrace{-mg\sin\theta}_{\text{gravité : ramène en bas}} + \underbrace{mR\omega^2\sin\theta\cos\theta}_{\text{effet centrifuge : fait monter}}$$
>
> > [!warning] Ne pas compter deux fois
> > Dans le **laboratoire**, il n'y a pas de force centrifuge : le terme en $\omega^2$ est dans $m\vec{a}$. Il ne devient une « force » que si on le passe à droite, c'est-à-dire si on se place **dans l'anneau**. C'est l'un ou l'autre.
>
> #### 5. Les équilibres
> On pose $\dot{\theta} = \ddot{\theta} = 0$ et on factorise, **sans diviser par $\sin\theta$** (sinon on perd $\theta_1 = 0$) :
> $$\sin\theta_0\,(g - R\omega^2\cos\theta_0) = 0$$
> - $\sin\theta_0 = 0$ : la bille est en bas, $\theta_1 = 0$ (le sommet $\theta = \pi$ aussi, mais il est toujours instable).
> - $\cos\theta_2 = \dfrac{g}{R\omega^2}$ : possible seulement si ce rapport est $\le 1$, donc si $\omega \ge \omega_c = \sqrt{\dfrac{g}{R}}$. Plus on tourne vite, plus $\theta_2$ s'approche de $\frac{\pi}{2}$, sans jamais l'atteindre.
>
> #### 6. Stable ou instable ?
> ![[phys101_sc4_ex5_stabilite.png|900]]
> **Idée** : on écarte un peu la bille. Si elle est ramenée, c'est stable ; si elle est poussée plus loin, c'est instable.
>
> **Par le calcul** : on pose $\theta = \theta_0 + u$ avec $u \ll 1$ et on garde le premier ordre en $u$. On obtient $\ddot{u} + \kappa\,u = 0$ avec
> $$\kappa = \frac{g}{R}\cos\theta_0 - \omega^2\cos 2\theta_0$$
> - **$\kappa > 0$** : solutions en $\cos(\sqrt{\kappa}\,t)$ et $\sin(\sqrt{\kappa}\,t)$, la bille oscille. **STABLE**, de pulsation $\omega_0 = \sqrt{\kappa}$.
> - **$\kappa < 0$** : solution en $e^{+\sqrt{-\kappa}\,t}$, la bille s'échappe. **INSTABLE**.
>
> | Équilibre | $\kappa$ | Conclusion |
> | :--- | :--- | :--- |
> | $\theta_1 = 0$ | $\dfrac{g}{R} - \omega^2$ | stable si $\omega < \omega_c$, instable si $\omega > \omega_c$ |
> | $\theta_2$ | $\omega^2\sin^2\theta_2$ | stable dès qu'il existe hors de l'axe ($\omega > \omega_c$) |
>
> $\theta_1$ perd donc sa stabilité au moment exact où $\theta_2$ apparaît : c'est la **bifurcation**.
>
> #### 7. La même chose avec le potentiel effectif
> Multiplie l'équation du mouvement par $R$ et écris-la $mR^2\ddot{\theta} = -\dfrac{dV_{\text{eff}}}{d\theta}$. En intégrant :
> $$V_{\text{eff}}(\theta) = \underbrace{-mgR\cos\theta}_{\text{gravité : minimum en bas}}\; \underbrace{-\,\tfrac{1}{2}m\omega^2R^2\sin^2\theta}_{\text{centrifuge } -\frac12 m\omega^2\rho^2\text{ : baisse loin de l'axe}}$$
> Imagine une bille qui roule dans ce profil :
> - **Équilibre** : $V'_{\text{eff}}(\theta_0) = 0$ (pente nulle).
> - **Stable** : $V''_{\text{eff}}(\theta_0) > 0$ (creux). **Instable** : $V''_{\text{eff}}(\theta_0) < 0$ (bosse).
> - C'est le même critère qu'au point 6, car $V''_{\text{eff}}(\theta_0) = mR^2\,\kappa$.
>
> Les courbes de $V_{\text{eff}}$ sont sur le schéma à la fin de la correction.
