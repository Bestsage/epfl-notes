---
title: "MOC — MSE-101 Matériaux : De la chimie aux propriétés"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-8"
type: "moc"
status: "reference"
tags:
  - epfl/ba1
  - epfl/mse-101
  - type/moc
---

> [!note] Navigation
> [[README|Accueil EPFL BA1]] · [[_MOC - Algèbre Linéaire|MATH-111]] · [[_MOC - Physique Générale I|PHYS-101]]

# MSE-101 — Matériaux : De la chimie aux propriétés (Prof. Véronique Michaud)

> [!abstract] Le cœur de la Science des Matériaux (Paradigme Structure $\leftrightarrow$ Propriétés)
> Tout le cours repose sur un lien logique continu :
> **Liaisons atomiques** $\longrightarrow$ **Structure (cristalline / amorphe / défauts)** $\longrightarrow$ **Propriétés mécaniques ($E, \sigma_e, K_{Ic}$, fatigue)** $\longrightarrow$ **Choix & dimensionnement en ingénierie**.

---

## Architecture du Cours (Semaines 1 à 8)

```mermaid
flowchart TD
    P1["Partie I (S1-S4) : De l'Atome à la Structure"] --> A1["S1-S2 : Structure électronique, Liaisons & Potentiel U(r)"]
    P1 --> A2["S3-S4.1 : Cristallographie (CS, CC, CFC, HC), Sites & Défauts"]
    P1 --> A3["S4.2 : Céramiques ioniques & Polymères (TP, TD, Élastomères)"]

    P2["Partie II (S5-S8.1) : Propriétés Mécaniques"] --> B1["S5 : Élasticité linéaire (E, G, K, ν) & Polymères"]
    P2 --> B2["S6 : Plasticité, Dislocations, Schmid, 4 Durcissements & Dureté"]
    P2 --> B3["S7.1 : Rupture (Inglis, Griffith, KIc, Zone plastique)"]
    P2 --> B4["S7.2-S8.1 : Fatigue (Wöhler, Goodman, Miner, Paris), Usure & Réservoir LBB"]

    P3["Partie III (S8.2) : Thermodynamique Chimique"] --> C1["S8.2 : 1er Principe, Enthalpie ΔH, Capacités thermiques & Loi de Hess"]

    A1 -.-> B1
    A2 -.-> B2
    A3 -.-> B1
```

---

## Index des Notes

### Cours complet
| Semaines | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S8** | [[Resume_Complet_S1-S8]] | Synthèse théorique exhaustive des Parties I, II et III + tableau comparatif des ordres de grandeur et checklist des formules |

### Fiche Mémo Examens
| Portée | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S8** | [[Fiche_Memo_Ordres_Grandeur_et_Pieges]] | Conversions d'unités piégeuses ($HV \leftrightarrow \text{MPa}$, $K_{Ic}$), tableaux comparatifs express (CC/CFC/HC, 4 durcissements, TP/TD/Élastomères, indices de choix LBB) et pièges conceptuels classiques |

### Exercices Corrigés — Séries Condensées (Séries 1–6, un module par thème)
| Série | Note | Couverture (Séries originales + Schémas & Théorie brute) |
| :---: | :--- | :--- |
| **1** | [[Serie_Mat_1_Atomes_Reactions]] | Atomes & Réactions (4 exercices, semaines 1-3) |
| **2** | [[Serie_Mat_2_Liaisons]] | Liaisons & Potentiel interatomique (3 exercices, semaines 3) |
| **3** | [[Serie_Mat_3_Cristaux]] | Cristaux : réseaux, Miller, sites, diffraction (7 exercices, semaines 4-5) |
| **4** | [[Serie_Mat_4_Polymeres_Elasticite]] | Polymères & Élasticité (5 exercices, semaines 5-6) |
| **5** | [[Serie_Mat_5_Plasticite_Durcissement]] | Plasticité & Durcissement (4 exercices, semaines 6) |

### Visualisations (Python)
- [[mse101_potentiel_interatomique.png|Potentiel interatomique U(r), force F(r) & dilatation thermique]]
- [[mse101_structures_cristallines.png|Mailles cristallines métalliques (CC, CFC, HC) & sites interstitiels]]
- [[mse101_courbe_traction_ecrouissage.png|Courbe de traction nominale vs vraie, écrouissage & classes de matériaux]]
- [[mse101_rupture_fatigue_paris.png|Fatigue (courbe de Wöhler S–N) & loi de Paris]]

---

## (OK) Checklist de Maîtrise
- [ ] **Liaisons & $U(r)$** : Savoir relier $E_L$ à $T_f$, la courbure $U''(r_0)$ au module $E$, et l'asymétrie du puits à la dilatation $\alpha$
- [ ] **Cristallographie** : Connaître par cœur $N$, $a(R)$, coordinence et compacité pour CS, CC, CFC et HC, et calculer $\rho = \frac{NM}{V_{\text{maille}}N_A}$ sans erreur d'unités ($\text{nm} \to \text{cm}$)
- [ ] **Polymères** : Distinguer TP / TD / Élastomères, $T_g$ vs $T_f$, et expliquer l'élasticité entropique ($E \propto T$)
- [ ] **Élasticité & Plasticité** : Passer entre $(\sigma_n, \varepsilon_n)$ et $(\sigma_v, \varepsilon_v)$, appliquer Schmid ($\tau = \sigma\cos\phi\cos\lambda$), Hall-Petch et $H_{\text{[MPa]}} \approx 3\sigma_e \approx 10\cdot HV$
- [ ] **Rupture & Fatigue** : Calculer $a_c$ en **mètres** avec $K_{Ic} = Y\sigma\sqrt{\pi a}$, distinguer Goodman / Miner / Paris, appliquer le critère LBB ($\frac{K_{Ic}^2}{\sigma_e}$)
- [ ] **Thermodynamique** : Convention des signes, $\Delta H = Q_P$, savoir calculer $\Delta_r H^\circ$ par Loi de Hess ou par énergies de liaison (attention au sens : $\text{rompues} - \text{formées}$ vs $\text{produits} - \text{réactifs}$ !)
