---
title: "Ch. 13 — Diffusion et propriétés thermiques"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch12_Diagrammes_Phases|Précédent]] · [[Ch14_Proprietes_Electriques_Magnetiques|Suivant : Ch. 14]]
> Source : slides semaine 13 (cours 13.1 et 13.2)

# 13. Diffusion et propriétés thermiques

> [!example]+ En images
> ![[mse101_gal_diffusion.png|900]]
>
> ![[mse101_gal_thermique.png|900]]

## 1. Diffusion atomique
Sauts aléatoires activés par $T$ : $\langle(r-r_0)^2\rangle\propto Dt$, $D$ [m²/s].
$$D(T)=D_0\,e^{-Q/RT}\quad\text{(complément, pas dans le texte des slides)}$$
**Fick** : $\ j_C=-D\dfrac{\partial c}{\partial x}\qquad\dfrac{\partial c}{\partial t}=D\dfrac{\partial^2c}{\partial x^2}$
Modèle à sauts : $D=a^2/(2t_c)$.
**Interstitiels** : rapides ; **substitutionnels** : il faut des lacunes, plus lents.
**Fourier** : $Fo=D\tau/L^2$ ; distance caractéristique $\boxed{L_c=\sqrt{Dt}}$ (concentration moyenne atteinte).
> [!example] $D=3\cdot10^{-14}$ m²/s, profondeur 10 µm : $t=L^2/D\approx3300$ s.

Applications : homogénéisation, nitruration et **cémentation** ($c_{surface}$ constante), dopage du Si (quantité fixe, $c_{surface}$ diminue).

## 2. Dilatation
Due à l'**asymétrie** du potentiel interatomique.
$$\alpha=\frac1L\frac{dL}{dT}\qquad\beta=\frac1V\frac{dV}{dT}=3\alpha\qquad\rho(T_1)=\rho(T_0)[1-\beta\Delta T]$$
## 3. Contraintes thermiques
Libre : $\varepsilon=\alpha\Delta T$, pas de contrainte. Bloqué : $\varepsilon_{tot}=0$, donc $\boxed{\sigma=-E\alpha\Delta T}$.
Conséquences : fatigue thermique, joints de dilatation, bilame.
Propriétés : $E(T)=E_0[1+\alpha_E(T-T_0)]$ (en général décroît) ; résistivité des métaux augmente avec $T$.

## 4. Chaleur
$$c_p=\frac1m\frac{dH}{dT}\qquad j_T=-k\frac{dT}{dz}\qquad\frac{\partial T}{\partial t}=a\frac{\partial^2T}{\partial z^2},\quad a=\frac{k}{\rho c_p}$$
Les métaux conduisent aussi par leurs électrons.
**Stationnaire** : profil linéaire, résistances en série $\Delta T=\dot Q\sum\dfrac{L_i}{k_iA}$.
**Transitoire** : $T=(T_1+T_2)/2$ à $L_c=\sqrt{at}$.

| | $k$ [W/m/K] | $\rho c_p$ [J/m³/K] |
|---|---|---|
| Bois | 0,15 | $0{,}5\cdot10^6$ |
| Argent | 418 | $2{,}4\cdot10^6$ |
| Aérogel | 0,012 | $1{,}6\cdot10^3$ (slide) |

> [!warning] Exemple de l'aérogel (slide)
> La slide trouve $t\approx333$ s (5 min) pour $L_c=5$ mm. Avec ses propres valeurs, $a=7{,}5\cdot10^{-6}$ m²/s donne $t\approx3{,}3$ s. Le résultat 333 s correspond à $\rho c_p=1{,}6\cdot10^5$ : probable faute de frappe sur $\rho c_p$.
