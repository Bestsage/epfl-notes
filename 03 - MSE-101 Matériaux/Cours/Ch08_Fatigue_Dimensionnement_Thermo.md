---
title: "Ch. 8 — Fatigue (fin), dimensionnement, 1er principe"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch07_Tenacite_Fatigue|Précédent]] · [[Ch09_Thermodynamique_Equilibre|Suivant : Ch. 9]]
> Source : slides semaine 8 (cours 8.1 et 8.2)

# 8. Fatigue (fin), dimensionnement, 1er principe

## 1. Lois empiriques de fatigue
**Goodman** ($\sigma_{moy}\ne0$) : $\sigma_a(N_f,\sigma_{moy})=\sigma_a^0(N_f)\left(1-\dfrac{\sigma_{moy}}{\sigma_m}\right)$
**Miner** (amplitudes variables) : rupture quand $\sum\dfrac{N_i}{N_{f,i}}=1$
**Paris** (pièce fissurée) : $\dfrac{dl}{dN}=A\,\Delta K_1^m$, avec $\Delta K_1=\Delta\sigma\sqrt{\pi l}$
Trois stades : seuil d'amorçage, régime de Paris, rupture rapide à $K_{1,max}=K_{1C}$. Cycles restants : intégrer de $l_i$ à $l_c$.

## 2. Étude de cas : réservoir sous pression
$D=1{,}68$ m, $p=14$ bar $=1{,}4$ MPa, paroi $t\ll R$. Contrainte dans la paroi : $\sigma=pR/t$ (longitudinale moitié moindre).

| Critère | Condition |
|---|---|
| Pas de plasticité | $t>pR/\sigma_Y$ |
| Plastifier avant de propager la fissure | $l_{max}=\dfrac{K_{1C}^2}{\pi\sigma_Y^2}$, à comparer à la taille détectable |
| **Fuite avant rupture** | fissure traversante stable : $l_{max}>t$ |
| Mobile : masse minimale | $m\approx\rho L\,2\pi Rt$, donc $\sigma_Y/\rho$ grand |
| Fatigue | $\sigma$ sous l'endurance |

Acier inox vs composite : voir slide pour les valeurs. Les composites rompent par fissuration de la matrice, rupture des fibres, décohésion. Test régulier à ≈1,5× la pression nominale avec un liquide incompressible.

## 3. Thermodynamique : bases
Thermodynamique = **sens** et équilibre d'une réaction ; cinétique = **vitesse**.

| Système | Échange |
|---|---|
| Ouvert | énergie et matière |
| Fermé | énergie seulement |
| Isolé | rien |

**Fonction d'état** : indépendante du chemin ($U,H,S,G$) ; $W$ et $Q$ n'en sont pas.
**Extensive** (masse, volume, énergie) / **intensive** ($T$, $p$, densité).

## 4. Premier principe
$$\boxed{\Delta U=Q+W}$$
Positif si **reçu** par le système. L'énergie n'est ni créée ni détruite ; on ne mesure que $\Delta U$.
L'énergie d'une réaction = liaisons rompues (+) et formées (−), ex. Cl₂ → 2Cl : $+243$ kJ/mol.
