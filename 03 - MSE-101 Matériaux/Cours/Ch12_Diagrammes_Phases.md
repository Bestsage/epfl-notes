---
title: "Ch. 12 — Diagrammes de phases"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch11_Redox_Electrochimie_Corrosion|Précédent]] · [[Ch13_Diffusion_Proprietes_Thermiques|Suivant : Ch. 13]]
> Source : slides semaine 12 (cours 12.1 et 12.2)

# 12. Diagrammes de phases

> [!example]+ En images
> ![[mse101_sc6_theorie_lecture.png|900]]
>
> ![[mse101_sc6_theorie_invariants.png|900]]

## 1. Définitions
**Constituant** : espèce chimique (unaire, binaire, ternaire). **Phase** : même état et même structure (Fe CC et Fe CFC sont deux phases). **Solvant** : majoritaire ; **soluté** : le reste.
$$X_A=\frac{N_A}{N_A+N_B}\qquad C_A=\frac{m_A}{m_A+m_B}$$
Attention aux axes en % molaire ou % massique.

## 2. Règle de Gibbs
$$\boxed{NDL=2+N_C-N_P}\qquad(P\text{ fixée : }1+N_C-N_P)$$

## 3. Corps pur
1 phase : 2 ddl ; 2 phases (frontière) : 1 ; 3 phases : 0 (**point triple**). Au-delà du **point critique** : fluide supercritique.
Chaleur latente $L=\Delta H/m$ ; eau : fusion 333,5 kJ/kg, vaporisation 2257 kJ/kg.

## 4. Binaire totalement miscible (Cu-Ni)
Liquide / **liquidus** / domaine liquide + solide / **solidus** / solution solide. La solidification s'étale sur un intervalle de $T$. À $T_0$, les compositions $X_B^s$ et $X_B^l$ sont fixées.

## 5. Règle des leviers
$$f_s=\frac{X_B^l-X_{B0}}{X_B^l-X_B^s}\qquad f_l=\frac{X_{B0}-X_B^s}{X_B^l-X_B^s}$$
La fraction d'une phase = bras **opposé** / longueur totale.

## 6. Invariants (lignes horizontales, 3 phases)
| Nom | Réaction au refroidissement |
|---|---|
| Eutectique | $L\to\alpha+\beta$ |
| Péritectique | $L+\alpha\to\beta$ |
| Eutectoïde | $\gamma\to\alpha+\beta$ |
| Péritectoïde | $\alpha+\gamma\to\beta$ |

L'alliage eutectique fond à une seule température, plus basse que les corps purs (Al-Si, eau-sel, eau-éthanol).
Non-miscibilité en phase liquide : démixtion $l_1+l_2$.

## 7. Transformations
**Germination** freinée par l'énergie d'interface $\gamma_{\alpha\beta}$ : d'où surfusion, ou ajout de germes (inoculation). **Croissance** limitée par la diffusion. Fraction finale donnée par les leviers.
**Traitement thermique** : remise en solution puis précipitation (durcissement, voir [[Ch06_Plasticite_Durete_Usure]]).
Fer-carbone : fonte grise (graphite) ou blanche (Fe₃C).
