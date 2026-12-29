---
title: "Ch. 6 — Plasticité, dureté, usure"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch05_Elasticite|Précédent]] · [[Ch07_Tenacite_Fatigue|Suivant : Ch. 7]]
> Source : slides semaine 6 (cours 6.1 et 6.2)

# 6. Plasticité, dureté, usure

> [!example]+ En images
> ![[mse101_gal_durcissements.png|900]]

## 1. Dislocations
La limite élastique réelle est bien inférieure à la théorique à cause des **dislocations** (défauts linéaires) : faire glisser un pli de tapis demande moins de force que tout le tapis. La déformation se fait par **cisaillement**.

| | Coin | Vis |
|---|---|---|
| Vecteur de Burgers $\vec b$ vs ligne $\vec t$ | $\vec b\perp\vec t$ | $\vec b\parallel\vec t$ |

La dislocation bouge quand la cission dépasse $\tau_y\approx T/(bL)$ ($T$ tension de ligne, $L$ longueur entre points d'ancrage).

## 2. Les 4 durcissements (bloquer les dislocations)
| Mécanisme | $\Delta\sigma_Y$ |
|---|---|
| Solution solide | $K_{SS}\,G\,\delta\sqrt X$ |
| Précipités (quelques nm) | $K_P\,Gb/L$ |
| Écrouissage (densité $\rho_d$) | $K_E\,Gb\sqrt{\rho_d}$ |
| Joints de grains (Hall-Petch) | $K_{HP}/\sqrt{\phi_g}$ |

Les contributions s'additionnent.

## 3. Polymères et céramiques
- Polymères : pas de dislocations. Comportement dépendant de la température et de la vitesse ; fragile sous $\approx0{,}75\,T_g$, ductile au-dessus (bandes de cisaillement, craquelures). $\sigma_Y$ à 0,5 %.
- Céramiques et béton : fragiles en traction, bien plus résistants en compression (saphir : 2000 contre 400 MPa ; béton : 30 contre 3 MPa).

## 4. Dureté
| Test | Indenteur | Formule |
|---|---|---|
| Vickers | pyramide 136° | $H_V=0{,}189\,F/d^2$ (N, mm) |
| Brinell | bille $D$ | $H_B=0{,}102\dfrac{2F}{\pi D(D-\sqrt{D^2-d^2})}$ |
| Mohs | rayure | 1 (talc) à 10 (diamant) |

$d=(d_1+d_2)/2$ ; $H[\text{MPa}]\approx10\,H_V\approx3\,\sigma_Y$.
Dureté instrumentée : la pente au début de la décharge donne la rigidité ; les aires donnent l'énergie dissipée et restituée.

## 5. Frottement et usure (tribologie)
$$\mu_s\approx\frac{F_t}{F_n}\ (v=0)\qquad\mu_d\approx\frac{F_t}{F_n}\ (v\ne0)$$
**Taux d'usure** $W$ = volume enlevé / distance [m²] ; spécifique $\Omega=W/A=k_a\,p$, avec $p=F_n/A$.
Le contact se fait sur les aspérités : $A_c/A=p/\sigma_Y$. Réduire $p$ ou augmenter la dureté réduit l'usure.
Modes : **adhésive** (matériaux équivalents), **abrasive** (dur sur mou), *stick-slip* (vibrations). L'usure est une propriété d'un **couple** de matériaux.
