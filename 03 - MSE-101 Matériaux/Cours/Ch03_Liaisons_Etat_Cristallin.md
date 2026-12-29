---
title: "Ch. 3 — Liaisons chimiques et état cristallin"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch02_Tableau_Periodique_Interactions|Précédent]] · [[Ch04_Cristallographie_Structures|Suivant : Ch. 4]]
> Source : slides semaine 3 (cours 3.1 et 3.2)

# 3. Liaisons et état cristallin

> [!example]+ En images
> ![[mse101_gal_liaisons.png|900]]
>
> ![[mse101_potentiel_interatomique.png|900]]

## 1. Lennard-Jones
$$E(r)=\varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12}-2\left(\frac{r_0}{r}\right)^6\right]\qquad F_{int}=-\frac{dE}{dr}$$
En $r_0$ : force nulle, $E=-\varepsilon_0$ (énergie de liaison). $r_0$ est une distance **entre centres**, pas le rayon atomique.

## 2. Électrons et électronégativité
- Octet ($ns^2np^6$) ou duet (He).
- **Électronégativité** (Pauling, 0 à 4) : pouvoir d'attirer les e⁻ **dans une liaison**. Ne pas confondre avec l'affinité électronique (atome isolé).
- $\Delta EN>1{,}7$ : ionique ; $<1{,}7$ : covalente, polaire si la différence est notable ($<0{,}4$ : non polaire).
- Moment dipolaire $\mu=r\,\delta$ ; 1 D $=3{,}34\cdot10^{-30}$ C·m.

## 3. Les liaisons
| Type | Mécanisme | Directionnelle | Remarques |
|---|---|---|---|
| Ionique | transfert d'e⁻ (métal + non-métal) | non | forte, $T_f$ élevée, conduit en solution |
| Covalente | e⁻ partagés (orbitales liantes) | **oui** | |
| Métallique | ions + dans un bain d'e⁻ délocalisés | non | conductivité |
| Intermoléculaire | électrostatique, faible (1–40 kJ/mol) | | gouverne les propriétés des liquides et polymères |

**Faibles** : ion-dipôle (solubilité des sels), dipôle-dipôle, **London** (dipôles instantanés, augmente avec le nombre d'e⁻), **pont H** (H entre F, O, N). Ponts H : $T_{éb}$ élevée de l'eau, glace moins dense que l'eau.

**Bandes d'énergie** : métal (bande de conduction accessible), semi-conducteur (petit gap), isolant (grand gap).

## 4. Hybridation du carbone
| Type | Géométrie | Liaisons | Exemple |
|---|---|---|---|
| sp³ | tétraèdre | 4 σ | CH₄, diamant |
| sp² | plan, 120° | 3 σ + 1 π | C₂H₄, graphite |
| sp | linéaire | 2 σ + 2 π | C₂H₂ |

σ : recouvrement axial ; π : latéral, bloque la rotation. **Benzène** : électrons π délocalisés.

## 5. États de la matière
Gaz (désordre total), liquide et solide amorphe (ordre à courte distance), cristal (ordre à longue distance, plus dense).

**Viscosité** : $\dfrac FS=\mu\dfrac vd$ [Pa·s] ; air $2\cdot10^{-5}$, eau $10^{-3}$, verre mou $\sim10^{13}$.

**État vitreux** : liquide figé, refroidi trop vite pour cristalliser. $T_g$ transition vitreuse, $T_f$ fusion. Même les métaux (verres métalliques). Le « verre cristal » est amorphe.

## 6. Cristal
$$\text{Cristal}=\text{motif}+\text{réseau de Bravais}$$
Invariance par translation selon $\vec a,\vec b,\vec c$. 7 systèmes, 14 réseaux. Dans le cours : cubique **simple, centré (CC), faces centrées (CFC)** ; les métaux sont surtout CFC, CC ou hexagonal compact (HC).
