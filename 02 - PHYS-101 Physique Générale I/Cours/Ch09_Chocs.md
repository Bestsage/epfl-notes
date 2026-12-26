---
title: "Ch. IX — Chocs et collisions"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch08_Gyroscopes_Mouvement_Relatif|Précédent]] · [[Ch10_Lagrange_I|Suivant : Ch. X]]
> Source : slides « Leçon 9 » (`ChocsIX_complet.pdf`)

# IX. Chocs et collisions

## 1. Percussion
Force « infinie » pendant un temps « nul » mais d'intégrale finie :
$$\vec\Pi=\lim_{\bar t\to0}\int_0^{\bar t}\vec F^{ext}dt\neq0$$
Une force ordinaire (poids, ressort) donne 0. $(-)$ : juste avant le choc, $(+)$ : juste après.

## 2. Lois de Newton des chocs
$$\vec p^{(+)}-\vec p^{(-)}=\sum\vec\Pi^{ext}$$
$$\vec L_O^{(+)}-\vec L_O^{(-)}=\sum\vec{OP}_\alpha\wedge\vec\Pi_\alpha^{ext}$$
Même forme en $G$ et en un point $A$ quelconque (le terme $M\,\vec v_G\wedge\vec v_A$ ne contribue pas : son intégrale sur un temps nul est nulle).

**Système isolé** : $\vec p$ et $\vec L_O$ sont **toujours** conservés, que le choc soit élastique ou non. Les percussions internes ne contribuent pas.

## 3. Types de chocs
| Type | Énergie cinétique |
|---|---|
| Parfaitement élastique | $T^{(+)}=T^{(-)}$ |
| Inélastique (mou) | $T^{(+)}<T^{(-)}$ |
| Parfaitement mou | les objets restent liés |

Pour un solide : $T=\frac12Mv_G^2+\frac12\vec\omega\cdot\mathsf I_G\vec\omega$.

**Coefficient de restitution** ($0<e<1$) : $\|\vec v_r^{(+)}\|=e\,\|\vec v_r^{(-)}\|$, $\vec v_r=\vec v_2-\vec v_1$.

## 4. Problème corrigé : centre de percussion d'une barre suspendue
Barre ($a=1$ cm, $b=1$ m) pivotant en $O$, au repos. À quelle distance $d$ la frapper pour qu'il n'y ait **aucune percussion en $O$** ?

- Centre de masse : $m\vec v_G=\vec\Pi_P+\vec\Pi_O$, avec $v_G=\omega\,b/2$
- Moment en $O$ : $I_O\,\omega=d\,\Pi_P$
- $\Pi_O=0\Rightarrow m\dfrac b2\dfrac{d\,\Pi_P}{I_O}=\Pi_P\Rightarrow d=\dfrac{2I_O}{mb}$
- Steiner : $I_O=\frac1{12}m(a^2+b^2)+m\frac{b^2}4\approx\frac13mb^2$
$$\boxed{d=\tfrac23b}$$

## 5. Rappels démontrés dans la leçon
- Forces internes : se compensent dans $\dot{\vec p}=\vec F^{ext}$ (3ᵉ loi) et dans $\dot{\vec L}_O=\vec M_O^{ext}$ (3ᵉ loi **et** forces alignées avec la droite $P_\alpha P_\beta$).
- $\sum m_\alpha\vec{GP}_\alpha=0$ et $M\dot{\vec v}_G=\vec F^{ext}$.
- $\dot{\vec L}_A=\vec M_A+M\,\vec v_G\wedge\vec v_A$ et $\dot{\vec L}_G=\vec M_G$.
