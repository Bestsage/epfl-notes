---
title: "Ch. X — Lagrange I : Formalisme Lagrangien"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "10"
type: "cours"
status: "a-reviser"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/cours
  - theme/lagrange
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Guide_Revision_S1-S8|S1–S8]] · [[Ch11_Lagrange_II|Suivant : Ch. XI Lagrange II]] · [[Formulaire_Physique_I|Formulaire]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]]

# X. Lagrange I : Formalisme Lagrangien

> [!abstract] Pourquoi Lagrange plutôt que Newton ?
> Avec **Newton** ($\sum \vec{F} = m\vec{a}$), on travaille avec des **vecteurs** et on est obligé d'introduire toutes les **forces de liaison** (tension d'un fil, réaction d'un support, pivot, etc.) pour ensuite les éliminer péniblement.
>
> Avec **Lagrange**, on travaille uniquement avec des **grandeurs scalaires** (l'énergie cinétique $T$ et l'énergie potentielle $V$). Les forces de liaison parfaites **disparaissent automatiquement** des équations !

---

## 1. De Newton à Lagrange (Point matériel unique)

Considérons un point matériel de masse $m$ repéré par ses coordonnées cartésiennes $(x_1, x_2, x_3)$ et soumis uniquement à une force **conservative** (issue d'un potentiel $V(x_1, x_2, x_3)$).

Les équations de Newton s'écrivent :
$$m \ddot{x}_i = F_i = -\frac{\partial V}{\partial x_i} \quad \text{pour } i = 1, 2, 3$$

### L'astuce de l'énergie cinétique
L'énergie cinétique du point matériel est :
$$T = \frac{1}{2} m \left( \dot{x}_1^2 + \dot{x}_2^2 + \dot{x}_3^2 \right)$$

Si on dérive partiellement $T$ par rapport à la vitesse $\dot{x}_i$ (en considérant les autres vitesses comme constantes), on remarque que :
$$\frac{\partial T}{\partial \dot{x}_i} = m \dot{x}_i$$

En dérivant cette expression par rapport au temps $t$, on retrouve le membre de gauche de Newton :
$$\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{x}_i}\right) = \frac{d}{dt}(m \dot{x}_i) = m \ddot{x}_i$$

On peut donc réécrire les équations du mouvement d'un point matériel sous la forme :
$$\frac{d}{dt}\left(\frac{\partial T}{\partial \dot{x}_i}\right) = -\frac{\partial V}{\partial x_i} \quad (i = 1, 2, 3)$$

---

## 2. Le Formalisme de Lagrange (Cas général conservatif)

La grande force de cette écriture est qu'elle se généralise à **n'importe quel système mécanique** (plusieurs points matériels, corps solides, liaisons) décrit par des coordonnées quelconques appelées **coordonnées généralisées** $q_1, \dots, q_n$.

> [!important] Définition : Le Lagrangien
> Le **Lagrangien** $L$ d'un système conservatif est la différence entre son énergie cinétique totale $T$ et son énergie potentielle totale $V$ :
> $$L(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n) = T(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n) - V(q_1, \dots, q_n)$$
>
> *Attention au signe **MOINS** !* L'énergie mécanique est $E = T + V$, mais le Lagrangien est bien **$L = T - V$**.

> [!important] Équations d'Euler-Lagrange (cas conservatif)
> Pour chaque coordonnée généralisée $q_i$ ($i = 1, \dots, n$), le mouvement est régi par :
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0$$

> [!warning] Piège classique de dérivation
> Il faut bien distinguer deux types de dérivées dans l'équation de Lagrange :
> 1. **Dérivées partielles** $\frac{\partial L}{\partial q_i}$ et $\frac{\partial L}{\partial \dot{q}_i}$ : on traite $q_i$ et $\dot{q}_i$ comme des **variables indépendantes**. Par exemple, si $L = \frac{1}{2}mr^2\dot{\varphi}^2$, alors $\frac{\partial L}{\partial r} = mr\dot{\varphi}^2$ et $\frac{\partial L}{\partial \dot{\varphi}} = mr^2\dot{\varphi}$.
> 2. **Dérivée totale par rapport au temps** $\frac{d}{dt}\left(\dots\right)$ : ici, **tout ce qui varie dans le temps doit être dérivé** (règle de Leibniz et règle de la chaîne). Par exemple :
>    $$\frac{d}{dt}(mr^2\dot{\varphi}) = 2mr\dot{r}\dot{\varphi} + mr^2\ddot{\varphi}$$

---

## 3. Contraintes, Degrés de Liberté et Coordonnées Généralisées

Avant d'écrire le Lagrangien, il faut choisir les bonnes variables.

1. **Contraintes (liaisons)** : Ce sont les relations géométriques qui lient les coordonnées cartésiennes entre elles.
   - *Exemple* : Un pendule simple dans le plan $(x,y)$ a $2$ coordonnées cartésiennes, mais la tige rigide impose la contrainte $x^2 + y^2 = l^2$ ($1$ contrainte).
   - **Contrainte holonôme** : Une contrainte qui ne dépend que des coordonnées (et éventuellement du temps), sans leurs dérivées temporelles — ou alors dont la relation sur les vitesses peut être intégrée (comme le roulement sans glissement en 2D : $\dot{x} = R\dot{\theta} \implies x = R\theta + \text{cste}$).
2. **Degrés de liberté ($n$)** :
   $$n = (\text{Nombre de coordonnées cartésiennes libres}) - (\text{Nombre de contraintes indépendantes})$$
   - *Rappel* : En 3D, un point matériel libre a $3$ ddl ; un corps solide libre a $6$ ddl ($3$ de translation + $3$ de rotation). En 2D (dans un plan), un point matériel libre a $2$ ddl et un corps solide libre a $3$ ddl ($2$ de translation + $1$ de rotation).
3. **Coordonnées généralisées ($q_1, \dots, q_n$)** :
   - Ce sont $n$ coordonnées **indépendantes** (libres) permettant de repérer entièrement la configuration du système.
   - Elles ne sont pas forcément cartésiennes (angles $\theta, \varphi$, distances $r, \rho, \xi$, etc.).
   - Elles ne sont pas uniques : le choix judicieux des $q_i$ simplifie énormément les calculs !

---

## 4. Formules pour l'Énergie Cinétique ($T$)

C'est souvent l'étape la plus délicate des exercices. Il faut savoir exprimer $T$ pour chaque élément du système.

### A. Point matériel de masse $m$
- **En cartésiennes** :
  $$T = \frac{1}{2} m (\dot{x}^2 + \dot{y}^2 + \dot{z}^2)$$
- **En polaires $(r, \varphi)$ dans un plan** *(très fréquent !)* :
  $$\vec{v} = \dot{r}\hat{e}_r + r\dot{\varphi}\hat{e}_\varphi \implies T = \frac{1}{2} m \left( \dot{r}^2 + r^2 \dot{\varphi}^2 \right)$$

### B. Corps solide de masse $M$

#### Cas 1 : Au centre de masse $G$ (Formule la plus utilisée)
$$T = \underbrace{\frac{1}{2} M \vec{v}_G \cdot \vec{v}_G}_{\text{Translation de } G} + \underbrace{\frac{1}{2} \vec{\omega} \cdot (I_G \vec{\omega})}_{\text{Rotation autour de } G}$$
- **En mouvement plan** (rotation autour d'un axe fixe en direction, perpendiculaire au plan, de vitesse angulaire $\dot{\varphi}$) :
  $$T = \frac{1}{2} M v_G^2 + \frac{1}{2} I_G \dot{\varphi}^2$$

#### Cas 2 : En un point $A$ quelconque du solide
$$T = \frac{1}{2} M \vec{v}_A \cdot \vec{v}_A + M \vec{v}_A \cdot (\vec{\omega} \wedge \overrightarrow{AG}) + \frac{1}{2} \vec{\omega} \cdot (I_A \vec{\omega})$$

> [!tip] Cas particulier ultra-pratique : Point fixe $O$
> Si le solide possède un **point fixe $O$** ($\vec{v}_O = \vec{0}$), les deux premiers termes s'annulent et la formule se réduit à :
> $$T = \frac{1}{2} \vec{\omega} \cdot (I_O \vec{\omega}) \quad \xrightarrow{\text{en 2D}} \quad T = \frac{1}{2} I_O \dot{\varphi}^2$$
> où $I_O$ s'obtient souvent par le **théorème de Steiner** : $I_O = I_G + M d^2$ (avec $d = OG$).

> [!note]- Démonstration complète de la formule en un point $A$ quelconque (du cours)
> On décompose le solide en points matériels $P_\alpha$ de masse $m_\alpha$. Par la cinématique du solide :
> $$\vec{v}_\alpha = \vec{v}_A + \vec{\omega} \wedge \overrightarrow{AP_\alpha}$$
>
> L'énergie cinétique totale est la somme des énergies cinétiques de chaque point :
> $$T = \frac{1}{2} \sum_\alpha m_\alpha \vec{v}_\alpha \cdot \vec{v}_\alpha = \frac{1}{2} \sum_\alpha m_\alpha (\vec{v}_A + \vec{\omega} \wedge \overrightarrow{AP_\alpha}) \cdot (\vec{v}_A + \vec{\omega} \wedge \overrightarrow{AP_\alpha})$$
>
> En développant le produit scalaire (et sachant que $\vec{\omega} \wedge \overrightarrow{AP_\alpha} = - \overrightarrow{AP_\alpha} \wedge \vec{\omega}$) :
> $$T = \frac{1}{2} \left(\sum_\alpha m_\alpha\right) \vec{v}_A \cdot \vec{v}_A - \sum_\alpha m_\alpha (\overrightarrow{AP_\alpha} \wedge \vec{\omega}) \cdot \vec{v}_A + \frac{1}{2} \sum_\alpha m_\alpha (\overrightarrow{AP_\alpha} \wedge \vec{\omega}) \cdot (\overrightarrow{AP_\alpha} \wedge \vec{\omega})$$
>
> 1. **Premier terme** : $\sum_\alpha m_\alpha = M$, donc $\frac{1}{2} M \vec{v}_A \cdot \vec{v}_A$.
> 2. **Deuxième terme** : On décompose $\overrightarrow{AP_\alpha} = \overrightarrow{AG} + \overrightarrow{GP_\alpha}$. Comme $\sum_\alpha m_\alpha \overrightarrow{GP_\alpha} = \vec{0}$ par définition du centre de masse $G$, il reste :
>    $$-M (\overrightarrow{AG} \wedge \vec{\omega}) \cdot \vec{v}_A = +M \vec{v}_A \cdot (\vec{\omega} \wedge \overrightarrow{AG})$$
>    *(Note : si $A = G$, alors $\overrightarrow{AG} = \vec{0}$ et ce terme croisé disparaît !)*
> 3. **Troisième terme (apparition du tenseur d'inertie $I_A$)** :
>    En notation matricielle, le produit vectoriel $\overrightarrow{AP_\alpha} \wedge \vec{\omega}$ s'écrit $[\overrightarrow{AP_\alpha}\wedge] \vec{\omega}$, où pour $\overrightarrow{AP_\alpha} = (x_\alpha, y_\alpha, z_\alpha)^T$ :
>    $$[\overrightarrow{AP_\alpha}\wedge] = \begin{pmatrix} 0 & -z_\alpha & y_\alpha \\ z_\alpha & 0 & -x_\alpha \\ -y_\alpha & x_\alpha & 0 \end{pmatrix}$$
>    Ainsi :
>    $$\frac{1}{2} \sum_\alpha m_\alpha (\overrightarrow{AP_\alpha} \wedge \vec{\omega}) \cdot (\overrightarrow{AP_\alpha} \wedge \vec{\omega}) = \frac{1}{2} \vec{\omega}^T \left( \sum_\alpha m_\alpha [\overrightarrow{AP_\alpha}\wedge]^T [\overrightarrow{AP_\alpha}\wedge] \right) \vec{\omega}$$
>    Or le produit matriciel donne :
>    $$[\overrightarrow{AP_\alpha}\wedge]^T [\overrightarrow{AP_\alpha}\wedge] = \begin{pmatrix} 0 & z_\alpha & -y_\alpha \\ -z_\alpha & 0 & x_\alpha \\ y_\alpha & -x_\alpha & 0 \end{pmatrix} \begin{pmatrix} 0 & -z_\alpha & y_\alpha \\ z_\alpha & 0 & -x_\alpha \\ -y_\alpha & x_\alpha & 0 \end{pmatrix} = \begin{pmatrix} y_\alpha^2 + z_\alpha^2 & -x_\alpha y_\alpha & -x_\alpha z_\alpha \\ -x_\alpha y_\alpha & x_\alpha^2 + z_\alpha^2 & -y_\alpha z_\alpha \\ -x_\alpha z_\alpha & -y_\alpha z_\alpha & x_\alpha^2 + y_\alpha^2 \end{pmatrix}$$
>    En sommant sur $\alpha$, on reconnaît exactement le **tenseur d'inertie en $A$**, noté $I_A$ :
>    $$I_A = \sum_\alpha m_\alpha \begin{pmatrix} y_\alpha^2 + z_\alpha^2 & -x_\alpha y_\alpha & -x_\alpha z_\alpha \\ -x_\alpha y_\alpha & x_\alpha^2 + z_\alpha^2 & -y_\alpha z_\alpha \\ -x_\alpha z_\alpha & -y_\alpha z_\alpha & x_\alpha^2 + y_\alpha^2 \end{pmatrix}$$
>    Ce qui donne finalement :
>    $$T = \frac{1}{2} M \vec{v}_A \cdot \vec{v}_A + M \vec{v}_A \cdot (\vec{\omega} \wedge \overrightarrow{AG}) + \frac{1}{2} \vec{\omega} \cdot (I_A \vec{\omega})$$

---

## 5. Rappels utiles : Potentiels et Moments d'Inertie

- **Énergie potentielle gravitationnelle** : $V_g = m g h$ (avec $h$ l'altitude par rapport à une référence choisie ; pour un solide, $h$ est l'altitude de son centre de masse $G$).
- **Énergie potentielle élastique (ressort)** : $V_e = \frac{1}{2} k (l - l_0)^2$.
- **Moments d'inertie classiques (en $G$)** :
  - Barre uniforme de masse $M$ et de longueur $L$ : $I_G = \frac{1}{12} M L^2$ *(Attention : si la barre est de longueur $2l$, alors $L = 2l \implies I_G = \frac{1}{12}M(2l)^2 = \frac{1}{3} M l^2$ !)*
  - Disque / cylindre plein de masse $M$ et rayon $R$ : $I_G = \frac{1}{2} M R^2$.

---

## 6. Marche à suivre en 9 étapes (Méthode du cours)

Pour résoudre n'importe quel exercice de Lagrange I, suis systématiquement cette recette :

1. **Identifier les liaisons (contraintes)** et vérifier qu'elles sont **holonômes** (purement géométriques ou intégrables).
2. **Calculer le degré de liberté $n$** = (nb de coordonnées libres) $-$ (nb de contraintes indépendantes).
3. **Choisir $n$ coordonnées généralisées** $q_1, \dots, q_n$.
4. **Points matériels** : écrire l'énergie cinétique de chaque point matériel en fonction des $q_i$ et $\dot{q}_i$.
5. **Corps solides** : identifier tous les corps solides et écrire l'énergie cinétique de chacun d'eux.
6. **Énergie cinétique totale** : sommer toutes les contributions pour obtenir $T(q_1, \dots, q_n, \dot{q}_1, \dots, \dot{q}_n)$.
7. **Énergie potentielle totale** : identifier toutes les forces conservatives et sommer leurs potentiels dans une fonction unique $V(q_1, \dots, q_n)$.
8. **Construire le Lagrangien** : $L = T - V$.
9. **Écrire les $n$ équations de Lagrange** :
   $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0 \quad (i = 1, \dots, n)$$

---

## 7. Exemple complet du cours : Barre pivotante + Anneau coulissant

> [!example] Énoncé
> Une barre homogène de masse $M$ et de longueur $L$ (centre de masse $G$ au milieu) peut tourner dans un plan vertical autour d'un axe fixe en son extrémité $O$. Elle fait un angle $\varphi$ avec l'horizontale. Un anneau (point matériel $P$ de masse $m$) coulisse sans frottement le long de la barre à une distance radiale $r$ de $O$.

### Étapes 1 à 3 : Degrés de liberté et coordonnées
- La barre pivote autour de $O$ dans un plan $\implies 1$ ddl ($\varphi$).
- L'anneau glisse le long de la barre $\implies 1$ ddl ($r$).
- Total : $n = 2$ degrés de liberté, coordonnées généralisées : $q_1 = \varphi$, $q_2 = r$.

### Étapes 4 à 6 : Énergie cinétique $T$
- **Pour la barre (corps solide)** :
  La vitesse du centre de masse $G$ (situé à $L/2$ de $O$) est $v_G = \frac{L}{2}\dot{\varphi}$.
  $$T_{\text{barre}} = \frac{1}{2} M v_G^2 + \frac{1}{2} I_G \dot{\varphi}^2 = \frac{1}{2} M \frac{L^2}{4}\dot{\varphi}^2 + \frac{1}{2} I_G \dot{\varphi}^2 = \frac{1}{2} \underbrace{\left( I_G + M\frac{L^2}{4} \right)}_{I_O \text{ (Steiner)}} \dot{\varphi}^2 = \frac{1}{2} I_O \dot{\varphi}^2$$
- **Pour l'anneau (point matériel en polaires)** :
  $$T_{\text{anneau}} = \frac{1}{2} m \dot{r}^2 + \frac{1}{2} m r^2 \dot{\varphi}^2$$
- **Total** :
  $$T = \frac{1}{2} I_O \dot{\varphi}^2 + \frac{1}{2} m \dot{r}^2 + \frac{1}{2} m r^2 \dot{\varphi}^2$$

### Étape 7 : Énergie potentielle $V$
On prend la référence $V = 0$ à la hauteur de l'axe $O$.
- Altitude de l'anneau : $h_P = r \sin\varphi$.
- Altitude de $G$ : $h_G = \frac{L}{2} \sin\varphi$.
$$V = m g r \sin\varphi + M g \frac{L}{2} \sin\varphi$$

### Étape 8 : Lagrangien $L = T - V$
$$L(\varphi, r, \dot{\varphi}, \dot{r}) = \frac{1}{2} I_O \dot{\varphi}^2 + \frac{1}{2} m \dot{r}^2 + \frac{1}{2} m r^2 \dot{\varphi}^2 - m g r \sin\varphi - M g \frac{L}{2} \sin\varphi$$

### Étape 9 : Équations de Lagrange

#### 1. Pour la coordonnée $\varphi$ :
$$\frac{\partial L}{\partial \dot{\varphi}} = I_O \dot{\varphi} + m r^2 \dot{\varphi}$$
$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\varphi}}\right) = I_O \ddot{\varphi} + 2 m r \dot{r} \dot{\varphi} + m r^2 \ddot{\varphi}$$
$$\frac{\partial L}{\partial \varphi} = -m g r \cos\varphi - M g \frac{L}{2} \cos\varphi$$

L'équation $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\varphi}}\right) - \frac{\partial L}{\partial \varphi} = 0$ donne :
$$(I_O + m r^2)\ddot{\varphi} + 2 m r \dot{r} \dot{\varphi} + m g r \cos\varphi + M g \frac{L}{2} \cos\varphi = 0$$

#### 2. Pour la coordonnée $r$ :
$$\frac{\partial L}{\partial \dot{r}} = m \dot{r} \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{r}}\right) = m \ddot{r}$$
$$\frac{\partial L}{\partial r} = m r \dot{\varphi}^2 - m g \sin\varphi$$

L'équation $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{r}}\right) - \frac{\partial L}{\partial r} = 0$ donne :
$$m \ddot{r} - m r \dot{\varphi}^2 + m g \sin\varphi = 0 \iff \ddot{r} - r \dot{\varphi}^2 + g \sin\varphi = 0$$

---

## 8. Astuces Bonus pour la Série 10 (Constantes du mouvement !)

Dans la Série 10, on te demande plusieurs fois de trouver les **constantes du mouvement** à partir du Lagrangien. Voici les deux réflexes absolus à avoir :

> [!tip] 1. Variable cyclique (ou ignorable) $\implies$ Moment conjugué conservé
> Si une coordonnée $q_k$ **n'apparaît pas explicitement dans $L$** (seule sa dérivée $\dot{q}_k$ apparaît), alors $\frac{\partial L}{\partial q_k} = 0$.
> L'équation de Lagrange devient immédiatement :
> $$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_k}\right) = 0 \implies p_k = \frac{\partial L}{\partial \dot{q}_k} = \text{Constante}$$
> *Exemple* : Si le système est sur un plan horizontal (pas de gravité, $V = 0$) et que $L$ ne dépend pas de l'angle $\varphi$ (mais seulement de $\dot{\varphi}$), alors $\frac{\partial L}{\partial \dot{\varphi}} = \text{cste}$ (c'est souvent la conservation du moment cinétique !).

> [!tip] 2. Conservation de l'énergie mécanique
> Si le système est conservatif et que les liaisons ne dépendent pas explicitement du temps $t$ (ce qui est le cas dans tous les exercices de Lagrange I), alors l'énergie totale est une constante du mouvement :
> $$E = T + V = \text{Constante}$$

---

## Pour aller plus loin
- **Chapitre suivant** : [[Ch11_Lagrange_II|Ch. XI — Lagrange II (d'Alembert & Démonstration des équations de Lagrange)]]
- **Mise en pratique** : [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices corrigés — Lagrange, Kepler & Coriolis]]
- **Formulaire** : [[Formulaire_Physique_I|Formulaire Physique Générale I]]