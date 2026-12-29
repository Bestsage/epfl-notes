---
title: "Ch. 10 — Acides et bases"
course: "MSE-101"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/cours]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Ch09_Thermodynamique_Equilibre|Précédent]] · [[Ch11_Redox_Electrochimie_Corrosion|Suivant : Ch. 11]]
> Source : slides semaine 10 (cours 10.1 et 10.2)

# 10. Acides et bases

> [!example]+ En images
> ![[mse101_gal_acide_base.png|900]]

## 1. Brønsted-Lowry
**Acide** = donneur de H⁺, **base** = accepteur. $AH+B\to A^-+BH^+$ ; couples conjugués AH/A⁻ et BH⁺/B. Possible hors de l'eau (HCl + NH₃). L'eau est **amphotère**.
**Fort** : dissociation totale ; **faible** : équilibre.

## 2. Constantes
$$K_a=\frac{[H_3O^+][A^-]}{[HA]}\qquad K_b=\frac{[BH^+][OH^-]}{[B]}\qquad K_e=[H_3O^+][OH^-]=10^{-14}$$
$$\boxed{K_aK_b=K_e}\qquad pK_a=-\log K_a\qquad pH+pOH=14$$
Plus l'acide est fort, plus sa base conjuguée est faible.

| Acide | $pK_a$ | Acide | $pK_a$ |
|---|---|---|---|
| HCl | −8 | HClO | 7,40 |
| H₂SO₄ | −3 | H₂PO₄⁻ | 7,21 |
| HNO₃ | −2 | HCN | 9,21 |
| HSO₄⁻ | 2 | HPO₄²⁻ | 12,32 |
| H₃PO₄ | 2,16 | CH₃COOH | 4,74 |

## 3. Structure et force
- Acides binaires (HX) : liaison plus faible ⇒ acide plus fort (HF < HCl < HBr < HI).
- Oxacides H–O–E : E plus électronégatif ⇒ plus fort.
- R–COOH : substituants électronégatifs ⇒ plus fort.

## 4. Calcul du pH
Toujours 4 ingrédients : $K_a$, $K_e$, bilan de matière, **électroneutralité**. Pour un acide faible : $c_a=[HA]+[A^-]$, $[H_3O^+]=[A^-]+[OH^-]$.

| Cas | Résultat |
|---|---|
| Acide fort | $pH=-\log c_a$ |
| Acide fort, $c_a<10^{-6}$ M | $[H^+]=\frac12\left(c_a+\sqrt{c_a^2+4K_e}\right)$ |
| Acide faible | $x^2/(c_a-x)=K_a$ ; si $c_a>100K_a$ : $pH=\frac12(pK_a-\log c_a)$ |
| Base forte | $pOH=-\log c_b$ |
| Base faible, $c_b>100K_b$ | $[OH^-]=\sqrt{K_bc_b}$ ; $pH=\frac12(14+pK_a+\log c_b)$ |
| Deux couples, équimolaire | $pH\approx\frac12(pK_a+pK_a')$ |

## 5. Ion commun et tampons
Ajouter de l'acétate à l'acide acétique déplace l'équilibre vers la gauche : le pH monte.
**Tampon** = acide faible + base conjuguée ; le pH varie peu.
$$\boxed{pH\approx pK_a-\log\frac{c_a}{c_b}}\quad\text{(Henderson-Hasselbalch)}$$
Fraction non dissociée : $\alpha_{HA}=\dfrac{[H_3O^+]}{K_a+[H_3O^+]}$.
