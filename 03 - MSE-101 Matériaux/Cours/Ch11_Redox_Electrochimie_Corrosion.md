---
title: "Ch. 11 — Oxydoréduction, électrochimie, corrosion"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch10_Acides_Bases|Précédent]] · [[Ch12_Diagrammes_Phases|Suivant : Ch. 12]]
> Source : slides semaine 11 (cours 11.1 et 11.2)

# 11. Oxydoréduction, électrochimie, corrosion

> [!example]+ En images
> ![[mse101_gal_pile.png|900]]
>
> ![[mse101_gal_corrosion.png|900]]

## 1. Rédox
**Oxydation** = perte d'e⁻ ; **réduction** = gain. L'oxydant est réduit, le réducteur est oxydé. Couple noté Ox/Réd (Zn²⁺/Zn).

## 2. Degré d'oxydation
Élément seul : 0 ; ion monoatomique : sa charge ; F : −1 ; alcalins +1 ; alcalino-terreux +2 ; H : +1 (−1 dans les hydrures) ; O : −2 (−1 dans les peroxydes) ; somme = charge de l'espèce.
S dans SO₂ : +4 ; dans SO₄²⁻ : +6.

## 3. Équilibrer
1. Repérer les d.o. qui changent. 2. Égaliser les électrons. 3. Bilan de masse. 4. Bilan de charges.
> [!example] $6HBr+KClO_3\to3Br_2+3H_2O+KCl$

## 4. Piles
Réaction spontanée, demi-réactions séparées, **pont salin** pour l'électroneutralité.
**Anode** = oxydation (pôle −, à gauche) ; **cathode** = réduction (pôle +).
$$\text{Daniell : } Zn|Zn^{2+}\,\|\,Cu^{2+}|Cu\qquad E^0=1{,}1\text{ V}$$
Référence : électrode à hydrogène, $E^0=0$.
$$E^0_{pile}=E^0_{cathode}-E^0_{anode}\qquad\boxed{\Delta_rG^0=-zF\,\Delta E^0}\qquad\ln K=\frac{zF\Delta E^0}{RT}$$
$$\boxed{\Delta E=\Delta E^0-\frac{RT}{zF}\ln Q}\quad\text{(Nernst)}$$
$\Delta E>0$ : spontanée ; $\Delta E=0$ : équilibre, pile « plate ». Daniell : $\Delta G^0=-212$ kJ/mol, $K\approx10^{37}$.

## 5. Électrolyse
Potentiel externe forçant la réaction non spontanée. **Faraday** :
$$n=\frac{It}{zF}$$
Exemple industriel : aluminium à partir d'Al₂O₃ (≈4 V).

## 6. Oxydation des métaux
$M+\tfrac12O_2\to MO$, spontanée si $\Delta G<0$ ; la plupart des métaux existent à l'état d'oxydes ou de sulfures. La cinétique dépend de $T$ et de la couche : **protectrice** (la prise de masse ralentit) ou non.
Protections par oxyde : émail, barrière thermique ZrO₂, anodisation, Cr dans l'inox.

## 7. Corrosion
Retour du matériau à son état stable ; coût ≈ 3–4 % du PIB.
- Au, Ag, Pt : corrosion humide impossible ; Cu, Pb, Sn, Ni, Fe, Zn, Al, Mg… : possible.
- Fer : l'eau seule (−0,42 V à pH 7) ne l'oxyde presque pas ; c'est **O₂** (+0,81 V à pH 7). Goutte : pile de concentration, le fer s'oxyde là où O₂ est rare (centre).
- **Galvanique** : deux métaux en contact, le moins noble (anode) se corrode.

## 8. Protections
Conception ; **protection cathodique** (anode sacrificielle Zn, acier galvanisé) ; revêtement passif (peinture, émail), actif (Zn, inhibiteurs), auto-généré (inox 18 % Cr, 8 % Ni).
