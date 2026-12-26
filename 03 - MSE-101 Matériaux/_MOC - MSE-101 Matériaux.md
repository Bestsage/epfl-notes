---
title: "MOC — MSE-101 Matériaux : De la chimie aux propriétés"
course: "MSE-101"
course_name: "Matériaux : De la chimie aux propriétés"
instructor: "Prof. Véronique Michaud"
semester: "BA1 — Automne 2026"
weeks: "1-14"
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

> [!important] Où j'en suis
> **Module 1 fait, module 2 Ex 1 en cours.** Avant le 15 janvier, seulement les modules 6 à 10 (thèmes d'examen, une session chacun). Le reste à partir du 19. Détail : [[Suivi_Revisions|Suivi]] · [[Avancement|Tableau de bord]].

> [!tip] Ce qui rapporte
> Diagrammes de phases, redox, acide-base, thermo et thermique : **une question chacun à presque chaque examen**, toujours sur le même modèle. Les modules 6 à 11 utilisent les annales 2022 et 2023 ; **2024, 2025 et 2026 restent fermées** jusqu'au 19 janvier.

> [!abstract] Le cœur de la Science des Matériaux (Paradigme Structure $\leftrightarrow$ Propriétés)
> Tout le cours repose sur un lien logique continu :
> **Liaisons atomiques** $\longrightarrow$ **Structure (cristalline / amorphe / défauts)** $\longrightarrow$ **Propriétés mécaniques ($E, \sigma_e, K_{Ic}$, fatigue)** $\longrightarrow$ **Choix & dimensionnement en ingénierie**.

---

## Architecture du Cours (Semaines 1 à 14)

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

    P4["S9-S11 : Réactions"] --> C2["Thermo & équilibre, acides-bases, rédox & corrosion"]
    P5["S12-S14 : Transformations & propriétés"] --> C3["Diagrammes de phases, diffusion, thermique, électrique & magnétique"]

    A1 -.-> B1
    A2 -.-> B2
    A3 -.-> B1
```

---

## Index des Notes

### Cours par semaine
| Semaine | Note | Sujet |
| :---: | :--- | :--- |
| **S1** | [[Ch01_Intro_Structure_Atome]] | Introduction et structure de l'atome |
| **S2** | [[Ch02_Tableau_Periodique_Interactions]] | Tableau périodique et interactions |
| **S3** | [[Ch03_Liaisons_Etat_Cristallin]] | Liaisons et état cristallin |
| **S4** | [[Ch04_Cristallographie_Structures]] | Cristallographie et structures |
| **S5** | [[Ch05_Elasticite]] | Élasticité |
| **S6** | [[Ch06_Plasticite_Durete_Usure]] | Plasticité, dureté, usure |
| **S7** | [[Ch07_Tenacite_Fatigue]] | Ténacité et fatigue |
| **S8** | [[Ch08_Fatigue_Dimensionnement_Thermo]] | Fatigue (fin), dimensionnement, 1er principe |
| **S9** | [[Ch09_Thermodynamique_Equilibre]] | Thermodynamique et équilibre chimique |
| **S10** | [[Ch10_Acides_Bases]] | Acides et bases |
| **S11** | [[Ch11_Redox_Electrochimie_Corrosion]] | Oxydoréduction, électrochimie, corrosion |
| **S12** | [[Ch12_Diagrammes_Phases]] | Diagrammes de phases |
| **S13** | [[Ch13_Diffusion_Proprietes_Thermiques]] | Diffusion et propriétés thermiques |
| **S14** | [[Ch14_Proprietes_Electriques_Magnetiques]] | Propriétés électriques et magnétiques |

### Examen (vendredi 22 janvier 2027, 9h15)
- [[Formulaire_Examen_MSE|Formulaire d'examen annotable]]
- [[Test_Blanc_Novembre_2026|Test blanc du 5 novembre 2026]] (corrigé masqué)
- [[Index_Examens_Complements|Anciens examens 2022–2026, séries 7–14]]

### Synthèse (ancienne, S1–S8 seulement)
| Semaines | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S8** | [[Resume_Complet_S1-S8]] | Synthèse théorique des Parties I, II et début III, ordres de grandeur et formules |

### Fiche Mémo Examens
| Portée | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S8** | [[Fiche_Memo_Ordres_Grandeur_et_Pieges]] | Conversions d'unités piégeuses ($HV \leftrightarrow \text{MPa}$, $K_{Ic}$), tableaux comparatifs express (CC/CFC/HC, 4 durcissements, TP/TD/Élastomères, indices de choix LBB) et pièges conceptuels classiques |

### Exercices Corrigés — Séries Condensées (un module par thème)
| Module | Note | Couverture | Au planning |
| :---: | :--- | :--- | :---: |
| **1** | [[Serie_Mat_1_Atomes_Reactions]] | Atomes & Réactions (4 exercices, semaines 1-3) | fait |
| **2** | [[Serie_Mat_2_Liaisons]] | Liaisons & Potentiel interatomique (3 exercices, semaine 3) | Ex 1 : 26 déc., Ex 2 : 19 janv. |
| **3** | [[Serie_Mat_3_Cristaux]] | Cristaux : réseaux, Miller, sites, diffraction (7 exercices, semaines 4-5) | Ex 2, 4, 5 : 19 janv. |
| **4** | [[Serie_Mat_4_Polymeres_Elasticite]] | Polymères & Élasticité (5 exercices, semaines 5-6) | bonus (voir M11) |
| **5** | [[Serie_Mat_5_Plasticite_Durcissement]] | Plasticité & Durcissement (4 exercices, semaine 6) | bonus (voir M11) |
| **6** | [[Serie_Mat_6_Diagrammes_Phases]] | Invariants, leviers, conversions (Fe–W 2022, Li–Sn 2023) | 28 déc. |
| **7** | [[Serie_Mat_7_Piles_Redox]] | Piles, Nernst, équilibrage, électrolyse | 2 janv. |
| **8** | [[Serie_Mat_8_Acide_Base]] | pH fort, faible, dilué, tampon, neutralisation | 5 janv. |
| **9** | [[Serie_Mat_9_Thermodynamique]] | $\Delta H$, $\Delta S$, $\Delta G$, $K$, Le Châtelier | 8 janv. |
| **10** | [[Serie_Mat_10_Thermique]] | Température d'interface, contraintes thermiques | 11 janv. |
| **11** | [[Serie_Mat_11_Mecanique_Examen]] | Traction, rupture, Goodman, Miner façon examen | 19 janv. |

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
- [ ] **Équilibres** : $\Delta G^0=-RT\ln K$, pH (fort, faible, tampon), Nernst et $\Delta G=-zF\Delta E$
- [ ] **Phases & transport** : règle de Gibbs, leviers, $L=\sqrt{Dt}$, contrainte thermique $E\alpha\Delta T$
- [ ] **Électrique & magnétique** : dia/para/ferro, hystérèse, aimant doux/dur
