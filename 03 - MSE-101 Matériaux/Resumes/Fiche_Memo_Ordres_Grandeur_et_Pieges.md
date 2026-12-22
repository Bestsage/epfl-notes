---
title: "Fiche Mémo — Ordres de Grandeur, Conversions & Pièges (MSE-101)"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-8"
type: "formulaire"
status: "reference"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/formulaire
---

> [!note] Navigation
> [[README|Accueil]] · [[_MOC - MSE-101 Matériaux|MOC MSE-101]] · [[Resume_Complet_S1-S8|Cours complet S1–S8]] · [[Serie_Condensee_1_Thermochimie_Atomistique_Liaisons|Série Condensée 1]] · [[Serie_Condensee_4_Elasticite_Traction_Dislocations_Durcissement|Série Condensée 4]]

# Fiche Mémo MSE-101 : Conversions, Comparatifs & Pièges d'Examen

---

## 1. Conversions d'Unités Indispensables (Cause n°1 d'erreurs !)

| Grandeur | Conversion exacte / piège classique | Astuce de vérification |
| :--- | :--- | :--- |
| **Contrainte $\sigma$** | $1\text{ MPa} = 10^6\text{ Pa} = 1\text{ N/mm}^2$ ; $1\text{ GPa} = 10^3\text{ MPa}$ | Force en $\text{N}$ / aire en $\text{mm}^2$ donne **directement** des $\text{MPa}$ ! |
| **Rayon atomique $\to$ Volume** | $1\text{ Å} = 10^{-10}\text{ m} = 10^{-8}\text{ cm}$ ; $1\text{ nm} = 10^{-7}\text{ cm}$ | Pour $\rho$ en $\text{g/cm}^3$, convertir $a$ en **$\text{cm}$** AVANT d'élever au cube ! |
| **Dureté Vickers ($HV$)** | $H_{\text{[MPa]}} \approx 10 \times HV$ (car $1\text{ kgf/mm}^2 = 9.81\text{ MPa}$) | $\sigma_{e\text{ [MPa]}} \approx \dfrac{H_{\text{[MPa]}}}{3} \approx 3.3 \times HV$ |
| **Ténacité $K_{Ic}$** | $K_I = Y \sigma \sqrt{\pi a}$ en $\text{MPa}\cdot\text{m}^{1/2}$ | $\sigma$ en **$\text{MPa}$** et $a$ impérativement en **mètres ($\text{m}$)** ! |
| **Relation $K_{Ic} = \sqrt{E G_c}$** | $1\text{ MPa}\cdot\text{m}^{1/2} = 10^6\text{ Pa}\cdot\text{m}^{1/2}$ | Passer $E$ en **$\text{Pa}$** et $G_c$ en **$\text{J/m}^2$** $\implies K_{Ic}$ en $\text{Pa}\cdot\text{m}^{1/2}$, puis $\div 10^6$ ! |
| **Énergie atomique** | $1\text{ eV} = 1.602 \times 10^{-19}\text{ J} \iff 1\text{ eV/atome} \approx 96.5\text{ kJ/mol}$ | $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$, $R = 8.314\text{ J/(mol}\cdot\text{K)}$ |

---

## 2. Comparatifs Rapides à Savoir par Cœur

### A. Structures Cristallines Métalliques
| Réseau | $N$ | $a(R)$ | Coordinence | Compacité | Systèmes glissement | Transition ductile-fragile ? |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **CS** | $1$ | $2R$ | $6$ | $0.52$ | — | — |
| **CC (BCC)** | $2$ | $\dfrac{4R}{\sqrt{3}}$ | $8$ | $0.68$ | $12$–$48$ (non-compacts) | **OUI** (aciers ferritiques $\text{Fe}_\alpha$ !) |
| **CFC (FCC)** | $4$ | $2\sqrt{2}R$ | $12$ | $0.74$ | $12$ très faciles | **NON** (toujours ductile, ex. $\text{Al}, \text{Cu}, \text{Fe}_\gamma$) |
| **HC (HCP)** | $6$ *(triple)* | $a = 2R,\; c/a \approx 1.633$ | $12$ | $0.74$ | $3$ (basal, $< 5$ Von Mises) | Peu ductile à $T_{\text{amb}}$ ($\text{Mg}, \text{Zn}$) |

![[mse101_structures_cristallines.png]]

### B. Potentiel $U(r)$ $\longrightarrow$ Propriétés Macroscopiques
- **Profondeur du puits $E_L = |U(r_0)|$** $\nearrow$ $\implies$ Température de fusion $T_f$ $\nearrow$.
- **Courbure au minimum $S_0 = U''(r_0)$** $\nearrow$ $\implies$ Module de Young $E \propto \frac{S_0}{r_0}$ $\nearrow$.
- **Asymétrie du puits** $\searrow$ (puits profond et symétrique) $\implies$ Coefficient de dilatation thermique $\alpha$ $\searrow$.

### C. Indices de Choix des Matériaux (Réservoir sous Pression)
| Critère de conception | Condition physique | Indice à **maximiser** |
| :--- | :--- | :---: |
| **Résistance minimale en masse** (sphère/cylindre sans plastifier) | $m \propto \dfrac{\rho}{\sigma_e}$ | $\dfrac{\sigma_e}{\rho}$ |
| **Tolérance aux défauts** (à contrainte $\sigma = \sigma_e$) | $a_c = \dfrac{1}{\pi Y^2}\left(\dfrac{K_{Ic}}{\sigma_e}\right)^2$ | $\dfrac{K_{Ic}}{\sigma_e}$ |
| **Fuite avant Rupture (*Leak-Before-Break*, LBB)** | $a_c \ge e = \dfrac{pR}{\sigma_e}$ | $\dfrac{K_{Ic}^2}{\sigma_e}$ |

---

## 3. Top 10 des Pièges Conceptuels MSE-101

> [!warning] Questions favorites d'examen !
> 1. **Fissure interne vs fissure de surface** : Dans $K_I = Y\sigma\sqrt{\pi a}$, pour une fissure **interne de longueur totale $2a$**, $a$ est la **demi-longueur** ($Y = 1$) ! Pour une fissure **débouchante de surface**, $a$ est la **longueur totale** ($Y = 1.12$).
> 2. **Rôle du durcissement sur $K_{Ic}$** : Augmenter $\sigma_e$ (solution solide, écrouissage, précipités) réduit la zone plastique $r_p \propto (K_{Ic}/\sigma_e)^2$ et fait **baisser $K_{Ic}$** — **SAUF l'affinement des grains (Hall-Petch)** qui augmente à la fois $\sigma_e$ **et** $K_{Ic}$ !
> 3. **Élastomères et température** : Contrairement aux métaux et céramiques ($E$ baisse quand $T$ augmente), le module $E$ d'un **élastomère** ($T > T_g$) **augmente proportionnellement à $T$** (élasticité entropique) !
> 4. **Structure $\text{CsCl}$ $\neq$ CC (BCC)** : Même s'il y a un ion au centre et 8 aux sommets, ce sont deux espèces différentes ($\text{Cs}^+$ et $\text{Cl}^-$) $\implies$ réseau **Cubique Simple** avec motif de 2 ions ($N = 1$ paire $\text{CsCl}$).
> 5. **Solubilité du C dans le Fer** : Bien que CFC ($\text{Fe}_\gamma$) soit plus compact ($0.74$) que CC ($\text{Fe}_\alpha$, $0.68$), les sites octaédriques du CFC sont beaucoup plus grands ($0.414 R$ vs $0.155 R$) $\implies$ le carbone est beaucoup plus soluble dans l'austénite CFC !
> 6. **Contrainte nominale vs vraie après striction** : Après $\sigma_m$, $\sigma_n = F/A_0$ chute alors que $\sigma_v = F/A$ continue d'augmenter ; **Attention** : $\sigma_v = \sigma_n(1+\varepsilon_n)$ n'est valable **qu'avant la striction** (déformation uniforme à volume constant) !
> 7. **Loi de Paris avec $\sigma_{\min} < 0$** : La compression ferme la fissure $\implies$ prendre $\Delta\sigma_{\text{eff}} = \sigma_{\max}$ (et non $\sigma_{\max} - \sigma_{\min}$) !
> 8. **Limite d'endurance $\sigma_D$** : Présente chez les **aciers ferritiques (CC)** et alliages de **Ti**, mais **absente chez l'aluminium (CFC)** !
> 9. **Signe de l'enthalpie de réaction** :
>    - Via $\Delta_f H^\circ$ (Hess) : $\Delta_r H^\circ = \sum \Delta_f H^\circ(\textbf{Produits}) - \sum \Delta_f H^\circ(\textbf{Réactifs})$.
>    - Via énergies de liaison $E_L > 0$ : $\Delta_r H^\circ \approx \sum E_L(\textbf{Réactifs rompues}) - \sum E_L(\textbf{Produits formées})$. *(Ordre opposé !)*
> 10. **Corps simple dans son état standard** : $\Delta_f H^\circ(\text{C}_{\text{graphite}}) = 0$, mais $\Delta_f H^\circ(\text{C}_{\text{diamant}}) \neq 0$ !
