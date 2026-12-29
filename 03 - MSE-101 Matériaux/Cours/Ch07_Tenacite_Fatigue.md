---
title: "Ch. 7 — Ténacité et fatigue"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch06_Plasticite_Durete_Usure|Précédent]] · [[Ch08_Fatigue_Dimensionnement_Thermo|Suivant : Ch. 8]]
> Source : slides semaine 7 (cours 7.1 et 7.2)

# 7. Ténacité et fatigue

> [!example]+ En images
> ![[mse101_gal_rupture_fatigue.png|900]]
>
> ![[mse101_rupture_fatigue_paris.png|900]]

## 1. Concentration de contrainte
Entaille arrondie (rayon $\rho_{sc}$) : $\sigma_{max}=K_{sc}\sigma_0$ avec $K_{sc}=1+\alpha\sqrt{l/\rho_{sc}}$ (sans unité).
Fissure pointue : $\sigma(x)$ diverge en $1/\sqrt x$ ; **facteur d'intensité** $K_1=\sigma_0\sqrt{\pi l}$ [Pa·m^½].

## 2. Griffith
La fissure libère de l'énergie élastique mais doit créer de la surface ($\gamma$). Au-delà d'une longueur critique $l_c$, elle avance seule.
$$\boxed{K_1=\sigma_0\sqrt{\pi l}\ge K_{1C}\Rightarrow\text{rupture}}\qquad K_{1C}=\sqrt{G_CE}$$
- Fragile : $G_C=2\gamma$
- Ductile : $G_C=2\gamma+G_C^{pl}\gg2\gamma$ (un métal peut être 100× plus tenace qu'une céramique)

Lennard-Jones : $\gamma=\varepsilon_0/(2r_0^2)$, de l'ordre de 1–2 J/m².
Zone plastique en pointe : $r_y=\dfrac{K_1^2}{\pi\sigma_Y^2}$ (métaux : dislocations ; polymères : craquelures).

Autres modes : II glissement, III cisaillement. Test d'impact : **Charpy**.

## 3. Fatigue
Rupture sous chargement cyclique, à une contrainte inférieure à $\sigma_m$.
$$\Delta\sigma=\sigma_{max}-\sigma_{min}\qquad\sigma_a=\frac{\Delta\sigma}2\qquad\sigma_{moy}=\frac{\sigma_{max}+\sigma_{min}}2$$
**Courbe de Wöhler (S-N)** : $\sigma_a$ en fonction de $N_f$ (log), à $\sigma_{moy}=0$.
- *High-cycle* : $\sigma_{max}<\sigma_Y$
- *Low-cycle* (oligocyclique) : $\sigma_{max}>\sigma_Y$
- **Limite d'endurance** $\sigma_e$ : amplitude tenant $10^7$ cycles. C'est elle qui sert au dimensionnement.

Suite : [[Ch08_Fatigue_Dimensionnement_Thermo]].
