---
title: "Ch. 9 — Thermodynamique et équilibre chimique"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch08_Fatigue_Dimensionnement_Thermo|Précédent]] · [[Ch10_Acides_Bases|Suivant : Ch. 10]]
> Source : slides semaine 9 (cours 9.1 et 9.2)

# 9. Thermodynamique et équilibre chimique

> [!example]+ En images
> ![[mse101_gal_thermo.png|900]]

## 1. Enthalpie
$W=-p\Delta V$. À $V$ constant $\Delta U=Q_V$ ; à $p$ constant, avec $H=U+pV$ : $\boxed{\Delta H=Q_p}$.
$\Delta H<0$ exothermique, $>0$ endothermique.
**État standard** : 1 bar, $T$ précisée (souvent 298 K) ; gaz à 1 bar, liquide/solide pur, solution 1 mol/L.
$$\Delta_rH^0=\sum n_i\Delta_fH^0_i(\text{prod})-\sum n_j\Delta_fH^0_j(\text{réac})$$
$\Delta_fH^0=0$ pour les éléments dans leur état de référence. **Hess** : $\Delta H$ ne dépend pas du chemin.

| Composé | $\Delta_fH^0$ (kJ/mol) | Composé | $\Delta_fH^0$ |
|---|---|---|---|
| CO₂(g) | −393,5 | H₂O(l) | −285,8 |
| CH₄(g) | −74,6 | H₂O(g) | −241,8 |
| NH₃(g) | −46,1 | C diamant | +1,9 |

## 2. Chauffage et changements d'état
$$c_p=\frac1m\frac{dH}{dT}\ \Rightarrow\ \Delta H=mc_p\Delta T$$
Eau : $\Delta_{fus}H=6$, $\Delta_{vap}H=40{,}7$ kJ/mol ; $\Delta_{sub}H=\Delta_{fus}H+\Delta_{vap}H$.

## 3. Entropie, 2e et 3e principes
Entropie = désordre. $\Delta S=Q_{rev}/T$ ; changement d'état : $\Delta S=\Delta H_{trans}/T_{trans}$.
- **2e** : une transformation spontanée augmente $S_{univers}$.
- **3e** : cristal parfait à 0 K : $S=0$, donc $S^0$ est absolue. $S(\text{gaz})\gg S(\text{liq, sol})$.
$$\Delta S_{univ}=\Delta_rS^0-\frac{\Delta_rH^0}{T}$$

## 4. Enthalpie libre
$$\boxed{\Delta G=\Delta H-T\Delta S=-T\Delta S_{univ}}$$
$\Delta G<0$ spontané ; $>0$ l'inverse est spontané ; $=0$ équilibre. Valable à $T,p$ constants. $-\Delta G$ = travail maximal hors expansion.
> [!example] H₂ + ½O₂ → H₂O(l)
> $\Delta H^0=-285{,}8$ kJ/mol, $\Delta S^0=-163{,}4$ J/K/mol : $\Delta G^0=-237{,}1$ kJ/mol.

Une réaction endothermique peut être spontanée si $\Delta S_{sys}$ est assez grand.

## 5. Équilibre
Réaction réversible : équilibre **dynamique** (vitesses égales). Pour $n_1A+n_2B\rightleftharpoons n_3D+n_4E$ :
$$Q=\frac{a_D^{n_3}a_E^{n_4}}{a_A^{n_1}a_B^{n_2}}$$
**Activités** : gaz $p_i/p^0$ (1 bar) ; soluté dilué $c/c^0$ (1 M) ; solide ou liquide pur $=1$ (donc absent de $K$ : CaCO₃ ⇌ CaO + CO₂ donne $K=p_{CO_2}$).
$$\boxed{\Delta_rG=\Delta_rG^0+RT\ln Q}\qquad\Delta_rG^0=-RT\ln K$$
$Q<K$ : vers les produits ; $Q>K$ : vers les réactifs. Réaction inversée : $1/K$.

## 6. Le Chatelier
Le système s'oppose à la contrainte :
- ajout d'une espèce → il la consomme ;
- compression → côté avec **moins de moles de gaz** ;
- $T$ augmente → sens **endothermique** (seul cas où $K$ change).

## 7. Cinétique (pour info)
Pour $aA+bB\to mM+nN$ : $v=-\dfrac1a\dfrac{d[A]}{dt}=\dfrac1m\dfrac{d[M]}{dt}$ ; loi $v=k[A]^\alpha[B]^\beta$, ordres **expérimentaux**.
