---
title: "Ch. 14 — Propriétés électriques et magnétiques"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch13_Diffusion_Proprietes_Thermiques|Précédent]]
> Source : slides semaine 14 (cours 14.1 et 14.2)

# 14. Propriétés électriques et magnétiques

> [!example]+ En images
> ![[mse101_gal_elec_magn.png|900]]

## 1. Charges et dipôles
$\vec p=q\vec d$ ; $\vec m=\frac12q\,\vec r\wedge\vec v$ (+ spin). $\vec P=\frac1V\sum\vec p_i$, $\vec M=\frac1V\sum\vec m_i$.

## 2. Conduction
Bandes : métal (pas de gap), semi-conducteur (Si 1,12 eV, Ge 0,66), isolant (diamant 5,47 eV).
$$\sigma_e=\frac{n_ee^2\tau}{m_e}=\frac1{\rho_e}\qquad R=\rho_e\frac LS$$
$T$ augmente ⇒ $\tau$ diminue ⇒ résistivité des métaux augmente.

## 3. Diélectriques
$$Q=CV\qquad C=\varepsilon_0\varepsilon_r\frac Sd\qquad\varepsilon_r=1+\chi_E\qquad\vec P=\varepsilon_0\chi_E\vec E$$
**Claquage** au-delà du champ disruptif (MV/m : quartz 8, nylon 14, téflon 60).
| Type | Propriété |
|---|---|
| Piézoélectrique (quartz) | cristal non centrosymétrique : déformation ↔ polarisation |
| Ferroélectrique (BaTiO₃) | polarisation réversible et rémanente sous $T_c$ |
| Pyroélectrique | polarisation dépendant de $T$ |

## 4. Magnétisme
$$\vec M=\chi_M\vec H\qquad B=\mu_0(H+M)=\mu_0\mu_rH\qquad\mu_r=1+\chi_M$$
| Type | $\chi_M$ | Exemples |
|---|---|---|
| Diamagnétique | négative, faible (≈−10⁻⁵) | Cu, Zn, Si, Ag, Au |
| Paramagnétique | positive, faible | Al, Cr, Mo, Ti, Na |
| Ferromagnétique (sous $T_c$) | grande, aimantation permanente | Fe, Ni, Co, Nd-Fe-B |

**Hystérèse** : susceptibilité initiale, saturation $M_{sat}$, champ coercitif $H_C$, rémanence $M_R$ ($B_R=\mu_0M_R$).
**Aimant doux** : boucle étroite, faibles pertes. **Aimant dur** : large $H_C$, permanent.

## 5. Bilan du cours
Structure ↔ propriétés ↔ mise en œuvre ↔ performance. Lennard-Jones est le fil rouge ($E=72\varepsilon_0/r_0^3$). Les slides sur le ski (14.2) **ne sont pas à l'examen**.

> [!important] Examen
> **Vendredi 22 janvier 2027, 9h15–12h15.** Seul le formulaire fourni ([[Formulaire_Examen_MSE]]), calculatrice non programmable ou en mode examen. Réponses à l'encre, sur le questionnaire ; prendre une règle.
