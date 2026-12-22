---
title: "Accueil — EPFL BA1 Génie Mécanique (Automne 2026)"
course: "EPFL-BA1"
course_name: "Tableau de bord BA1"
semester: "BA1 — Automne 2026"
type: "moc"
status: "reference"
tags:
  - epfl/ba1
  - type/moc
---

# EPFL — BA1 Génie Mécanique (Automne 2026)

> [!abstract] Tableau de bord central
> Point d'entrée unique de ton coffre Obsidian pour le semestre BA1. Chaque cours dispose de sa **Carte de cours (MOC)**, de ses **cours complets**, de ses **résumés & formulaires** et de ses **séries d'exercices corrigés** (avec indices et corrections dépliables).

---

## Mes Cours

| Code | Cours | Professeur·e | Couverture | Accès rapide |
| :--- | :--- | :--- | :---: | :--- |
| **MATH-111** | Algèbre Linéaire | Dr. Aline Zanardini | Semaines 1–12 | [[_MOC - Algèbre Linéaire\|MOC]] · [[Formulaire_Algebre_Lineaire\|Formulaire]] · [[Exos_S1-S6_Systemes_Determinants_Espaces\|Exos S1–6]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD\|Exos S7–12]] |
| **PHYS-101** | Physique Générale I (Mécanique) | Dr. Ph. Müllhaupt | Semaines 1–8 & Ch. X–XII | [[_MOC - Physique Générale I\|MOC]] · [[Formulaire_Physique_I\|Formulaire]] · [[Exos_S1-S8_Mecanique_Solide_Euler\|Exos S1–8]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis\|Exos Ch. X–XII]] |
| **MSE-101** | Matériaux : De la chimie aux propriétés | Prof. Véronique Michaud | Semaines 1–8 | [[_MOC - MSE-101 Matériaux\|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges\|Fiche Mémo]] · [[Serie_Condensee_1_Thermochimie_Atomistique_Liaisons\|SC 1]] · [[Serie_Condensee_2_Cristallographie_Defauts_Miller_Diffraction\|SC 2]] · [[Serie_Condensee_3_Allotropie_Interstices_Ceramiques_Polymeres_Ashby\|SC 3]] · [[Serie_Condensee_4_Elasticite_Traction_Dislocations_Durcissement\|SC 4]] |

---

## Architecture & Ponts entre Cours

```mermaid
flowchart LR
    HUB["EPFL BA1"] --> M["MATH-111 Algèbre Linéaire"]
    HUB --> P["PHYS-101 Physique Générale I"]
    HUB --> S["MSE-101 Matériaux"]

    M --> M1["S1-S6 : Systèmes, Dét., Espaces"]
    M --> M2["S7-S12 : Bases, Diag., Ortho., SVD"]

    P --> P1["S1-S8 : Newton, Oscillateurs, Solide, Euler"]
    P --> P2["Ch. X-XII : Lagrange, d'Alembert, Kepler, Coriolis"]

    S --> S1["Partie I : Atomes, Liaisons, Cristallo., Polymères"]
    S --> S2["Parties II-III : Élasticité, Rupture, Fatigue, Thermo."]

    M2 -. "Matrices orthogonales & Théorème spectral" .-> P1
    M1 -. "Systèmes 2x2 & Déterminants" .-> P1
    P1 -. "Loi de Hooke & Potentiel d'équilibre" .-> S1
```

---

## Accès Express — Mode Révision Examens

> [!tip] Formulaires & Kits de survie
> - **MATH-111** : [[Formulaire_Algebre_Lineaire|Formulaire & Arbre de décision]] · [[Resume_Examens_S1-S10|Résumé pondéré Examens (S1–S10)]] · [[Kit_Survie_HW7-12|Kit de Survie HW 7–12]]
> - **PHYS-101** : [[Formulaire_Physique_I|Formulaire Complet S1–S12]] · [[Guide_Revision_S1-S8|Guide de Survie S1–S8]] · [[Resume_Ch12_Kepler|Résumé Ch. XII Kepler]]
> - **MSE-101** : [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo — Ordres de grandeur, Conversions & Pièges]]

> [!example] Séries Condensées S1–S6 (4 séries par cours)
> - **MATH-111** : [[Serie_Condensee_1_Systemes_Gauss|SC1 (Systèmes & Gauss)]] · [[Serie_Condensee_2_Span_Independance_Transformations|SC2 (Span, Indép. & Transfo.)]] · [[Serie_Condensee_3_Matrices_Inverses|SC3 (Matrices & Inverses)]] · [[Serie_Condensee_4_Determinants_Espaces_Vectoriels|SC4 (Dét. & Espaces)]]
> - **PHYS-101** *(schémas PDF + théorie brute dépliable)* : [[Serie_Condensee_1_Vecteurs_Cinematique_Balistique|SC1 (Vecteurs & Balistique)]] · [[Serie_Condensee_2_Ressorts_Oscillateurs_Deux_Corps|SC2 (Ressorts & 2 Corps)]] · [[Serie_Condensee_3_Energie_Stabilite_Resonance|SC3 (Énergie & Résonance)]] · [[Serie_Condensee_4_Rotations_Poisson_Reperes_Tournants|SC4 (Poisson & Rotations)]]
> - **MSE-101** *(schémas PDF + théorie brute dépliable)* : [[Serie_Condensee_1_Thermochimie_Atomistique_Liaisons|SC1 (Atomistique & Liaisons)]] · [[Serie_Condensee_2_Cristallographie_Defauts_Miller_Diffraction|SC2 (Cristallo. & RX)]] · [[Serie_Condensee_3_Allotropie_Interstices_Ceramiques_Polymeres_Ashby|SC3 (Interstices, PET & Ashby)]] · [[Serie_Condensee_4_Elasticite_Traction_Dislocations_Durcissement|SC4 (Traction & Dislocations)]]

> [!example] Feuilles d'Exercices Thématiques (avec indices, corrections & théorie brute pour PHYS-101)
> - **MATH-111** : [[Exos_S1-S6_Systemes_Determinants_Espaces|S1–S6 (Gauss, Déterminants, IMT, Ker/Im)]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|S7–S12 (Bases, Diag., Complexes, QR, Moindres carrés, SVD)]]
> - **PHYS-101** : [[Exos_S1-S8_Mecanique_Solide_Euler|S1–S8 (Balistique, Oscillateurs, Poisson, RSG, Gyroscope)]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Ch. X–XII (Lagrange, d'Alembert, Kepler/Binet, 2 corps, Coriolis)]]

---

## (OK) Suivi Global de Préparation aux Examens

### MATH-111 — Algèbre Linéaire
- [ ] Relire [[Resume_Examens_S1-S10|Résumé pondéré Examens S1–S10]] et maîtriser les pièges Vrai/Faux
- [ ] Faire les 4 séries condensées S1–S6 ([[Serie_Condensee_1_Systemes_Gauss|SC1]] · [[Serie_Condensee_2_Span_Independance_Transformations|SC2]] · [[Serie_Condensee_3_Matrices_Inverses|SC3]] · [[Serie_Condensee_4_Determinants_Espaces_Vectoriels|SC4]]) puis [[Exos_S1-S6_Systemes_Determinants_Espaces|Exos S1–S6]]
- [ ] Maîtriser Diagonalisation, Gram-Schmidt, $QR$, Moindres carrés, Théorème spectral et SVD via [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]

### PHYS-101 — Physique Générale I
- [ ] Valider la checklist S1–S8 dans [[Guide_Revision_S1-S8|Guide de Survie S1–S8]]
- [ ] Faire les 4 séries condensées S1–S6 ([[Serie_Condensee_1_Vecteurs_Cinematique_Balistique|SC1]] · [[Serie_Condensee_2_Ressorts_Oscillateurs_Deux_Corps|SC2]] · [[Serie_Condensee_3_Energie_Stabilite_Resonance|SC3]] · [[Serie_Condensee_4_Rotations_Poisson_Reperes_Tournants|SC4]])
- [ ] Résoudre tous les problèmes de [[Exos_S1-S8_Mecanique_Solide_Euler|Exercices S1–S8]] et [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]] (Lagrange, Binet, Kepler & Coriolis)

### MSE-101 — Matériaux
- [ ] Maîtriser les ordres de grandeur et pièges d'unités dans [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo MSE-101]]
- [ ] Faire les 4 séries condensées S1–S6 : [[Serie_Condensee_1_Thermochimie_Atomistique_Liaisons|SC1 (Énergie, Atomes & Liaisons)]] · [[Serie_Condensee_2_Cristallographie_Defauts_Miller_Diffraction|SC2 (Cristallo., Miller & RX)]]
- [ ] Terminer [[Serie_Condensee_3_Allotropie_Interstices_Ceramiques_Polymeres_Ashby|SC3 (Allotropie, Interstices, Céramiques, PET & Ashby)]] · [[Serie_Condensee_4_Elasticite_Traction_Dislocations_Durcissement|SC4 (Traction, Dislocations & Durcissement)]]

---

## Modèles, Visualisations & Organisation du Coffre
- **Visualisations & Schémas** (`98 - Assets/`, **69 figures haute résolution**) :
  - **12 planches Python** (4 par cours), regénérables à tout moment via `python3 "98 - Assets/scripts/generate_all.py"`.
  - **57 schémas extraits des PDF officiels (300 DPI)** : 23 pour `PHYS-101` (`phys101_sc*.png`) et 34 pour `MSE-101` (`mse101_sc*.png`).
- **Modèles** (`99 - Templates/`, via *Templates : Insert template*) :
  - [[Template_Note_Cours|Template — Note de Cours]]
  - [[Template_Fiche_Revision|Template — Fiche de Révision]]
  - [[Template_Serie_Exercices|Template — Série d'Exercices Corrigés]]
