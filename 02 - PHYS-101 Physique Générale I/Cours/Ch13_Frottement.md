---
title: "Ch. XIII — Frottement et liaisons"
course: "PHYS-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/phys-101, type/cours]
---

> [!note] Navigation
> [[_MOC - Physique Générale I|MOC PHYS-101]] · [[Ch12_Kepler_Forces_Centrales|Précédent]] · [[Ch14_Statique|Suivant : Ch. XIV]]
> Source : slides « Leçon 13 » (`Frottement_complet.pdf`)

# XIII. Frottement

## 1. Frottement visqueux (solide dans un fluide)
$\vec F_{fr}=-f(\vec v)\,\hat v$ avec $f\ge0$.

**Basse vitesse** (laminaire) : $\vec F_{fr}=-k\eta\,\vec v$
- $k$ : coefficient de forme (sphère : $k=6\pi R$)
- $\eta$ : viscosité [N·s/m²]

| Fluide | $\eta$ [N·s/m²] | Gaz | $\eta$ [N·s/m²] |
|---|---|---|---|
| eau 0 / 20 / 40 °C | 1,8 / 1 / 0,66 ·10⁻³ | air 0 / 20 / 40 °C | 1,7 / 1,81 / 1,91 ·10⁻⁵ |
| glycérine | 1490·10⁻³ | H₂ | 0,93·10⁻⁵ |
| huile | 10·10⁻³ | CO₂ | 1,46·10⁻⁵ |
| alcool | 0,37·10⁻³ | | |

**Haute vitesse** (turbulent) : $\vec F_{fr}=-\tfrac12C_x\,\rho_{fl}\,S\,v^2\,\hat v$
- $\rho_{fl}$ : masse volumique du fluide ; $S$ : section maximale perpendiculaire à $\vec v$
- $C_x$ : disque 1,32 ; sphère 0,45 ; demi-sphère + cône 0,04 ; aile d'avion 0,03

## 2. Frottement sec (loi de Coulomb)
Notation : $\vec F=\vec F_{pot}+\vec F_{nc}+\vec T$, avec $\vec F_{nc}=\vec F_{fr}+\vec F_{nc2}$ et $\vec T=\vec N+\vec T_2$. Forces appliquées : $\vec F_a=\vec F_{pot}+\vec F_{nc2}+\vec T$.

**Statique** (vitesse relative nulle) :
$$\|\vec F_{fr}\|\le F_{max}=\mu_s\|\vec N\|\qquad\vec F_{fr}=-\vec F_a$$
Indépendant de la surface de contact, dépend de la nature des surfaces. Au-delà de $F_{max}$, on passe au cinétique.

**Cinétique** (glissement) :
$$\vec F_{fr}=-\mu_c\|\vec N\|\,\hat v$$
$\hat v$ : vitesse relative. Indépendant du module de la vitesse et de la surface.

| Surfaces | $\mu_c$ | $\mu_s$ |
|---|---|---|
| acier/acier dur, sec | 0,42 | 0,78 |
| acier/acier dur, gras | 0,05 | 0,10 |
| acier/acier poli | 10² | 10² |
| bois/bois sec | 0,3 | 0,5 |
| métal/glace | 0,01 | 0,03 |
| pneu, route sèche | 0,6 | 0,8 |
| pneu, route mouillée | 0,1 | 0,15 |

(La ligne « acier poli » est recopiée telle quelle de la slide ; la valeur est surprenante.)

## 3. Forces généralisées
$$\frac{d}{dt}\frac{\partial L}{\partial\dot q_i}-\frac{\partial L}{\partial q_i}=Q_i$$
Pour les obtenir : calculer $\delta W=\sum\vec F_i\cdot\delta\vec r_i$ des forces non conservatives, puis factoriser $\delta W=\sum Q_i\,\delta q_i$. Exemples : [[Exos_Assimilation_Theorie]] (série 13).

## 4. Liaisons
**Liaison** : restriction sur les $q_i$, $\dot q_i$, $t$. On peut toujours la remplacer par une force de liaison : $m_i\ddot{\vec r}_i=\vec F_i+\vec T_i$.

| Type | Définition |
|---|---|
| Bilatérale | égalité $f(q,\dot q,t)=0$ |
| Unilatérale | inégalité $f(q,\dot q,t)\ge0$ (fil souple inextensible, skieur sur tremplin) |
| Holonôme | se ramène à $f(q,t)=0$ ou $\ge0$, sans vitesses (au besoin par intégration) |
| Non holonôme | impossible d'éliminer les vitesses |
| Parfaite | obéit au principe des travaux virtuels (réaction d'un sol sans frottement, fil rigide, forces internes d'un solide) |
