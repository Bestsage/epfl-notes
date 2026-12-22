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
| **MSE-101** | Matériaux : De la chimie aux propriétés | Prof. Véronique Michaud | Semaines 1–8 | [[_MOC - MSE-101 Matériaux\|MOC]] · [[Fiche_Memo_Ordres_Grandeur_et_Pieges\|Fiche Mémo]] · [[Exos_Partie_I_Structure_Cristallo_Polymeres\|Exos Partie I]] · [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo\|Exos Parties II–III]] |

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

> [!example] Séries d'Exercices Corrigés (avec indices & corrections pliables)
> - **MATH-111** : [[Exos_S1-S6_Systemes_Determinants_Espaces|S1–S6 (Gauss, Déterminants, IMT, Ker/Im)]] · [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|S7–S12 (Bases, Diag., Complexes, QR, Moindres carrés, SVD)]]
> - **PHYS-101** : [[Exos_S1-S8_Mecanique_Solide_Euler|S1–S8 (Balistique, Oscillateurs, Poisson, RSG, Gyroscope)]] · [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Ch. X–XII (Lagrange, d'Alembert, Kepler/Binet, 2 corps, Coriolis)]]
> - **MSE-101** : [[Exos_Partie_I_Structure_Cristallo_Polymeres|Partie I (Potentiels, Cristallographie, Céramiques, Polymères)]] · [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo|Parties II–III (Traction, Schmid, Hall-Petch, Rupture, Fatigue/Paris, LBB, Thermo)]]

---

## (OK) Suivi Global de Préparation aux Examens

### MATH-111 — Algèbre Linéaire
- [ ] Relire [[Resume_Examens_S1-S10|Résumé pondéré Examens S1–S10]] et maîtriser les pièges Vrai/Faux
- [ ] Terminer [[Exos_S1-S6_Systemes_Determinants_Espaces|Exercices S1–S6]] sans regarder les corrigés
- [ ] Maîtriser Diagonalisation, Gram-Schmidt, $QR$, Moindres carrés, Théorème spectral et SVD via [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD|Exercices S7–S12]]

### PHYS-101 — Physique Générale I
- [ ] Valider la checklist S1–S8 dans [[Guide_Revision_S1-S8|Guide de Survie S1–S8]]
- [ ] Résoudre tous les problèmes de [[Exos_S1-S8_Mecanique_Solide_Euler|Exercices S1–S8]] (en appliquant la méthode en 7 étapes)
- [ ] Maîtriser Lagrange (9 étapes + variables cycliques), Binet, Kepler et Coriolis dans [[Exos_Ch10-12_Lagrange_Kepler_Coriolis|Exercices Ch. X–XII]]

### MSE-101 — Matériaux
- [ ] Maîtriser les ordres de grandeur et pièges d'unités dans [[Fiche_Memo_Ordres_Grandeur_et_Pieges|Fiche Mémo MSE-101]]
- [ ] Terminer [[Exos_Partie_I_Structure_Cristallo_Polymeres|Exercices Partie I]] (cristallographie, compacité, céramiques, polymères)
- [ ] Terminer [[Exos_Parties_II-III_Mecanique_Rupture_Fatigue_Thermo|Exercices Parties II–III]] (Schmid, Hall-Petch, $K_{Ic}$, Paris, LBB, Loi de Hess)

---

## Modèles, Visualisations & Organisation du Coffre
- **Visualisations Python** (`98 - Assets/`) : 12 figures haute résolution (4 par cours) intégrées dans les notes et regénérables à tout moment via `python3 "98 - Assets/scripts/generate_all.py"`.
- **Modèles** (`99 - Templates/`, via *Templates : Insert template*) :
  - [[Template_Note_Cours|Template — Note de Cours]]
  - [[Template_Fiche_Revision|Template — Fiche de Révision]]
  - [[Template_Serie_Exercices|Template — Série d'Exercices Corrigés]]
