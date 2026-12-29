---
title: "Ch. 4 — Cristallographie et structure des matériaux"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch03_Liaisons_Etat_Cristallin|Précédent]] · [[Ch05_Elasticite|Suivant : Ch. 5]]
> Source : slides semaine 4 (cours 4.1 et 4.2)

# 4. Cristallographie et structures

> [!example]+ En images
> ![[mse101_structures_cristallines.png|900]]
>
> ![[mse101_gal_polymeres.png|900]]

## 1. Indices de Miller (cubique)
**Direction** $[uvw]$ : composantes du vecteur, réduites aux plus petits entiers. Famille $\langle uvw\rangle$.
**Plan** $(hkl)$ : intersections avec les axes ($p,q,r$) → inverses (∞ → 0) → entiers. Famille $\{hkl\}$. Le plan ne doit pas passer par l'origine. Indice négatif : barre au-dessus.

En cubique seulement : $[hkl]\perp(hkl)$. Angle entre directions : voir [[Formulaire_Examen_MSE]] §1.3.

## 2. Structures
| | CS | CC | CFC | HC |
|---|---|---|---|---|
| Atomes par maille $N$ | 1 | 2 | 4 | |
| $a$ en fonction de $R$ | $2R$ | $4R/\sqrt3$ | $2\sqrt2R$ | |
| Coordinence | 6 | 8 | 12 | 12 |
| Compacité | 0,52 | 0,68 | 0,74 | 0,74 |
| Métaux | | Cr, Fe, Mo, V, W, Ta | Al, Cu, Ni, Ag, Au, Fe | Zn, Mg, Ti, Zr |

$$\rho=\frac{NM}{a^3N_A}\qquad c=\frac{N\,\frac43\pi R^3}{a^3}$$
Empilement : HC = ABAB… (plans (0001)) ; CFC = ABCABC… (plans (111)).
**Polymorphisme** du fer : CC sous 910 °C, CFC de 910 à 1403 °C, CC au-dessus.

## 3. Diffraction des rayons X
$$\boxed{2d_{hkl}\sin\theta=n\lambda}\qquad d_{hkl}=\frac{a}{\sqrt{h^2+k^2+l^2}}$$
Monocristal + rayons polychromatiques : taches de Laue. Polycristal : cercles (Debye-Scherrer). Cu Kα : $\lambda=1{,}54$ Å.

## 4. Sites interstitiels
| | Octaédriques | Tétraédriques |
|---|---|---|
| CFC | 4 (centre + milieux d'arêtes) | 8 (sur les diagonales, à ¼) |
| CC | 6 (faces + arêtes) | 12 (sur les faces) |

Exemple : C dans Fe CFC (austénite) → acier.

## 5. Défauts et microstructure
Lacune, atome substitutionnel, interstitiel, **dislocation**, joints de grains, précipités. Les solides réels sont polycristallins et souvent multiphasés. Un alliage métallique = matrice ductile + précipités durs.

## 6. Céramiques
Structure compacte mais plus complexe (valence et rayons des ions), tendance à former des amorphes. La coordinence dépend du rapport $R_c/R_a$ : NaCl (0,56) → 6 ; CsCl (0,92) → 8.
Silice : tétraèdres SiO₄, cristalline (quartz) ou amorphe (verre, avec Na₂O, CaO, B₂O₃).

## 7. Polymères
Macromolécule répétant un monomère (PE : M = 28 g/mol par motif). Liaisons **covalentes** dans la chaîne, faibles ou ponts entre chaînes. Degré de polymérisation = nombre moyen de motifs.
Homopolymère / copolymère ; linéaire / branché / réticulé.

| Famille | Structure | Recyclable | Exemples |
|---|---|---|---|
| Thermoplastiques | pas de réticulation, amorphes ou semi-cristallins | oui | PE, PET, PMMA, PC |
| Élastomères | réticulés (vulcanisation), amorphes | non | caoutchouc, silicone |
| Thermodurcissables | très réticulés (10–100× plus) | non | époxy, bakélite |
