---
title: "Ch. 5 — Élasticité"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch04_Cristallographie_Structures|Précédent]] · [[Ch06_Plasticite_Durete_Usure|Suivant : Ch. 6]]
> Source : slides semaine 5 (cours 5.1 et 5.2)

# 5. Élasticité

> [!example]+ En images
> ![[mse101_courbe_traction_ecrouissage.png|900]]

## 1. Contraintes et déformations
$$\sigma_{xx}=\frac{F_x}{S_x}\ \text{[Pa]}\qquad\sigma_{xy}=\frac{F_x}{S_y}\qquad\varepsilon_{xx}=\frac{\Delta L_x}{L_{0x}}\qquad\varepsilon_{xy}=\frac\gamma2=\frac12\frac{\Delta L_x}{L_{0y}}$$

## 2. Élasticité linéaire (réversible)
| Chargement | Loi | Module |
|---|---|---|
| Traction/compression | $\sigma_{xx}=E\varepsilon_{xx}$ | Young $E$ |
| Contraction latérale | $\varepsilon_{yy}=-\nu\varepsilon_{xx}$ | Poisson $\nu\le0{,}5$ |
| Pression hydrostatique | $K=-V_0\,\Delta p/\Delta V=\dfrac{E}{3(1-2\nu)}$ | compressibilité $K$ |
| Cisaillement | $\sigma_{xy}=G\gamma$ | $G=\dfrac{E}{2(1+\nu)}$ (isotrope) |

$$\frac{\Delta V}{V}=(1-2\nu)\,\varepsilon_{xx}$$
$\nu\approx0{,}5$ (caoutchouc) : volume quasi constant. Monocristal **anisotrope** ($E_{[100]}\ne E_{[110]}$), polycristal isotrope.

**Ordres de grandeur ($E$, GPa)** : caoutchouc 0,001–0,1 ; nylon 2–4 ; béton 30 ; Al 69 ; acier 200 ; SiC 450 ; diamant 1220.

**Mesure** : essai de traction, ou ondes : $v=\sqrt{E/\rho}$ (longitudinales).
**Élastomères** : les ponts entre chaînes agissent comme un treillis ; jusqu'à 1000 % élastique, puis durcissement.

## 3. Origine atomique
Avec Lennard-Jones, $E$ vient de la raideur de la liaison autour de $r_0$ (surface d'une maille $r_0^2$) :
$$\boxed{E=\frac{72\,\varepsilon_0}{r_0^3}}$$
Liaison forte et courte ⇒ matériau rigide.

## 4. Énergie élastique
$$dw=\sigma\,d\varepsilon\qquad\boxed{w=\tfrac12E\varepsilon^2=\frac{\sigma^2}{2E}}\ \text{[J/m³]}\qquad W=wV$$
Si on dépasse $\sigma_Y$, l'aire entre charge et décharge est **dissipée** ; la décharge (pente $E$) restitue le reste.

## 5. Courbe de traction
| Matériau | Comportement |
|---|---|
| Céramique | quasi élastique jusqu'à la rupture, $\varepsilon_R\approx0{,}05\%$ |
| Métal | élastique, plastique avec écrouissage, striction, rupture |
| Polymère ductile | faible $\sigma_Y$, très grande ductilité (~300 %) |

$\sigma_Y=\sigma_{0.2}$ (métaux) ; **écrouissage** : $n=d\sigma/d\varepsilon$ au-delà de $\sigma_Y$, la limite élastique monte après décharge.
Limite élastique **théorique** : $\approx E/27$ (Lennard-Jones ; $E/15$ selon Ashby), en pratique bien plus faible (défauts).

## 6. Choix des matériaux (Ashby)
> [!example] Tige en traction, allongement imposé, masse minimale
> $m=\dfrac{F}{\Delta l}L_0^2\,\dfrac{\rho}{E}$ : **maximiser $E/\rho$**. Sur la carte log-log, les matériaux équivalents sont sur une droite de pente 1.
