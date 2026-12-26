---
title: "Ch. I — Vecteurs et cinématique"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch02_Newton_Balistique|Suivant : Ch. II]]
> Source : slides « Leçon 1 » (`CinVect.pdf`, Ph. Müllhaupt)

# I. Vecteurs et cinématique

## 1. Addition et soustraction
- Addition : règle du parallélogramme, $\vec{OC}=\vec{OA}+\vec{OB}$. Ne pas confondre les points $A,B$ et les vecteurs $\vec{OA},\vec{OB}$.
- Soustraction = addition de l'opposé : $\vec{OB}-\vec{OA}=\vec{AB}$.
- Dans un repère : on additionne composante par composante.

## 2. Produit scalaire
$$\vec{OA}\cdot\vec{OB}=\|\vec{OA}\|\,\|\vec{OB}\|\cos\alpha=\sum_{i=1}^3 a_ib_i$$

## 3. Déterminant
Notion géométrique : surface orientée (2D), volume orienté (3D, $V=A_{base}\times h$).
$$\begin{vmatrix}a_1&b_1\\a_2&b_2\end{vmatrix}=a_1b_2-a_2b_1$$

## 4. Produit vectoriel
$$\vec v_1\wedge\vec v_2=-\vec v_2\wedge\vec v_1=\begin{vmatrix}\hat x&x_1&x_2\\\hat y&y_1&y_2\\\hat z&z_1&z_2\end{vmatrix}=\hat x(y_1z_2-y_2z_1)-\hat y(x_1z_2-x_2z_1)+\hat z(x_1y_2-x_2y_1)$$
- Norme = aire du parallélogramme construit sur $\vec v_1,\vec v_2$.
- Sens : règle de la main droite (repère orthonormé direct).

## 5. Produit mixte
$$\vec a\cdot(\vec b\wedge\vec c)=\begin{vmatrix}a_1&a_2&a_3\\b_1&b_2&b_3\\c_1&c_2&c_3\end{vmatrix}=\text{volume orienté du parallélépipède}$$
Car $\vec a\cdot(\vec b\wedge\vec c)=\|\vec a\|\cos\alpha\cdot\|\vec b\wedge\vec c\|=h\times A_{base}$.

## 6. Produit triple
$$\vec a\wedge(\vec b\wedge\vec c)=(\vec a\cdot\vec c)\,\vec b-(\vec a\cdot\vec b)\,\vec c$$
Démonstration : on développe en composantes et on ajoute des termes nuls ($a_ib_ic_i-a_ib_ic_i$) pour regrouper.

## 7. Repère, trajectoire, équation horaire
- Repère $(O,\hat x_1,\hat x_2,\hat x_3)$ avec $\hat x_i\cdot\hat x_j=0$ si $i\neq j$ et $\|\hat x_i\|=1$.
- **Trajectoire** : ensemble des points $P(t)$, sans dépendance au temps.
- **Équation horaire** : la fonction $t\mapsto\vec r(t)$.

## 8. Vitesse et accélération
$$\vec v_{moy}=\frac{\vec{AB}}{t_B-t_A}\qquad \vec v_P(t)=\lim_{h\to0}\frac{\vec{OP}(t+h)-\vec{OP}(t)}{h}=\dot x\,\hat x+\dot y\,\hat y+\dot z\,\hat z$$
$$\vec a_P=\ddot x\,\hat x+\ddot y\,\hat y+\ddot z\,\hat z$$

## 9. Règles de dérivation
- Composée : $\dfrac{d}{dt}f(g(t))=f'(g(t))\,\dot g$. Exemple clé : $\dfrac{d}{dt}\sin\theta=\dot\theta\cos\theta$.
- Leibniz, valable pour les trois produits (ordre conservé pour $\wedge$) :
$$\frac{d}{dt}(\vec a\cdot\vec b)=\dot{\vec a}\cdot\vec b+\vec a\cdot\dot{\vec b}\qquad\frac{d}{dt}(\vec a\wedge\vec b)=\dot{\vec a}\wedge\vec b+\vec a\wedge\dot{\vec b}$$

## 10. Calcul des déterminants 3×3
- Développement selon une colonne, signes $\begin{smallmatrix}+&-&+\\-&+&-\\+&-&+\end{smallmatrix}$.
- Sarrus : $a_1b_2c_3+a_2b_3c_1+a_3b_1c_2-a_3b_2c_1-a_2b_1c_3-a_1b_3c_2$
- Signe $+$ pour les permutations circulaires de (1,2,3), $-$ pour celles de (3,2,1).
