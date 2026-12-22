---
title: "MOC — PHYS-101 Physique Générale I (Mécanique)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-12"
type: "moc"
status: "reference"
tags:
  - epfl/ba1
  - epfl/phys-101
  - type/moc
---

> [!note] Navigation
> [[README|Accueil EPFL BA1]] · [[_MOC - Algèbre Linéaire|MATH-111]] · [[_MOC - MSE-101 Matériaux|MSE-101]]

# PHYS-101 — Physique Générale I : Mécanique (Dr. Ph. Müllhaupt)

> [!important] Les deux méthodes reines du cours
> 1. **Approche Newtonienne (S1–S8)** : Suivre strictement la **méthode en 7 étapes** (Référentiel/Repère $\to$ Liaisons $\to$ Bilan des forces $\to$ Lois de la dynamique $\to$ Projection/EDM $\to$ Intégration/Constantes $\to$ Réponse).
> 2. **Approche Analytique (Ch. X–XI)** : Suivre la **méthode de Lagrange en 9 étapes** pour éliminer automatiquement les forces de liaison parfaites et repérer immédiatement les **variables cycliques** !

---

## Progression du Cours

```mermaid
flowchart TD
    S1["S1-S2 : Vecteurs, Newton, Balistique, 2 Corps"] --> S3["S3-S5 : Oscillateurs (Libre, Amorti, Forcé), Énergie & Stabilité"]
    S3 --> S6["S6 : Rotations, Poisson, Cylindriques & Sphériques"]
    S6 --> S7["S7-S8 : Corps Solide, RSG, Inertie, Angles d'Euler & Gyroscopes"]
    S7 --> C10["Ch. X-XI : Lagrange I & II, Principe de d'Alembert"]
    C10 --> C12["Ch. XII : Coniques, Binet, Lois de Kepler, 2 Corps, Coriolis & Foucault"]
```

---

## Index des Notes

### Cours complets & Guides
| Chapitre / Semaines | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S8** | [[Guide_Revision_S1-S8]] | Théorie + pratique des 8 premières semaines (7 étapes, vecteurs, balistique, pendule 3 méthodes, énergie/stabilité, résonance, Poisson, RSG, tenseur d'inertie, angles d'Euler & gyroscopes) |
| **Ch. X (S10)** | [[Ch10_Lagrange_I]] | Formalisme Lagrangien $L = T - V$, énergie cinétique du solide (en $G$, en $A$, point fixe $O$), méthode en 9 étapes, exemple barre + anneau, variables cycliques |
| **Ch. XI (S11)** | [[Ch11_Lagrange_II]] | Contraintes holonômes, déplacements virtuels $\delta\vec{r}$, liaisons parfaites, principe de d'Alembert, déduction des équations d'Euler-Lagrange, glissière hémisphérique |
| **Ch. XIII–XIV** | [[cours_physique_i_frottement_statique]] | Frottement visqueux et sec, liaisons, torseurs, statique, travaux virtuels |
| **Ch. XII (S12)** | [[Ch12_Kepler_Forces_Centrales]] | Coniques, mouvement central, loi des aires, formule de Binet, force en $1/\rho^2$, 1ʳᵉ/2ᵉ/3ᵉ lois de Kepler, problème à 2 corps, dynamique terrestre, Coriolis & pendule de Foucault |

### Résumés & Formulaire
| Portée | Note | Quand l'utiliser ? |
| :---: | :--- | :--- |
| **S1–S12** | [[Formulaire_Physique_I]] | **Formulaire tout-en-un** (cinématique curviligne, inerties classiques, Euler, Lagrange, Kepler, Coriolis) |
| **Ch. XII** | [[Resume_Ch12_Kepler]] | Relecture pédagogique rapide (Explication + "Notes à prendre") de Kepler & Coriolis |

### Exercices Corrigés
| Portée | Note | Contenu |
| :---: | :--- | :--- |
| **S1–S8** | [[Exos_S1-S8_Mecanique_Solide_Euler]] | 7 problèmes complets type Müllhaupt (Balistique/frottement, Oscillateur avec poulie, Stabilité & petites oscillations, Forcé/Résonance $2\times 2$, Tube tournant/Poisson, Cylindre RSG par 2 méthodes, Tenseur d'inertie & Gyroscope) |
| **Ch. X–XII** | [[Exos_Ch10-12_Lagrange_Kepler_Coriolis]] | 7 problèmes complets (Pendule sur chariot mobile par Lagrange + variable cyclique, Barre/Disque roulant par Lagrange, d'Alembert sur coin mobile, Orbite elliptique & vitesse de libération, Formule de Binet en $1/\rho^3$, Système binaire à 2 corps, Chute libre vers l'Est & Foucault) |

#### Séries Condensées (Séries 1–6 → 4 séries complètes)
| Série | Note | Couverture (Séries originales) |
| :---: | :--- | :--- |
| **1** | [[Serie_Condensee_1_Vecteurs_Cinematique_Balistique]] | Vecteurs 3D, formule de Poisson, roue/cycloïde, bielle-piston, double trajectoire balistique, expertise d'accident, rivière parabolique *(Séries 1 & 2)* |
| **2** | [[Serie_Condensee_2_Ressorts_Oscillateurs_Deux_Corps]] | Oscillateur sur plan incliné, accéléromètre de sous-marin, palan à 2 poulies ($4k$), 2 corps reliés par un ressort & rupture en vol *(Série 3)* |
| **3** | [[Serie_Condensee_3_Energie_Stabilite_Resonance]] | Conservation de l'énergie, pendule à ressorts & bifurcation de stabilité, toboggan circulaire, champ de bosses, piston amorti & matrice $2\times 2$ *(Séries 4 & 5)* |
| **4** | [[Serie_Condensee_4_Rotations_Poisson_Reperes_Tournants]] | Manège à plancher rétractable, cylindriques & sphériques par Poisson, tube incliné tournant, pendule incliné, anneau tournant *(Série 6)* |

### Visualisations (Python)
- [[phys101_potentiel_stabilite_anneau.png|Potentiel effectif, stabilité & bifurcation (anneau tournant)]]
- [[phys101_oscillateur_amorti_resonance.png|Oscillateur amorti libre & courbes de résonance forcée]]
- [[phys101_euler_angles_gyroscope.png|Angles d'Euler (3-1-3) & précession gyroscopique]]
- [[phys101_kepler_coniques_coriolis.png|Coniques de Kepler & repère local de Coriolis]]

---

## (OK) Checklist de Maîtrise
- [ ] **Cinématique** : Retrouver $\vec{v}$ et $\vec{a}$ en polaires/cylindriques/sphériques en 30 s grâce à Poisson ($\frac{d\hat{e}_i}{dt} = \vec{\omega} \wedge \hat{e}_i$)
- [ ] **Oscillateurs** : Changement de variable $u = x - x_{\text{eq}}$, linéarisation via $V''(q_0)$, système $2\times 2$ pour la réponse forcée, pulsation de résonance $\omega_r$
- [ ] **Corps solide** : RSG ($\vec{v}_C = \vec{v}_G + \vec{\omega} \wedge \vec{GC}$), Steiner ($I_O = I_G + Md^2$), choix judicieux du repère intermédiaire $\hat{x}''_i$ pour un gyroscope
- [ ] **Lagrange** : Compter les ddl, écrire $T$ proprement (point + solide), repérer les variables cycliques ($\frac{\partial L}{\partial q_k} = 0$)
- [ ] **Kepler** : Maîtriser $\frac{p}{\rho} = 1 + e\cos\phi$, $C = \rho^2\dot{\phi}$, Binet, signe de $K = \frac{1}{2}v^2 - \frac{\chi}{\rho}$, $T = 2\pi\sqrt{a^3/\chi}$, masse réduite $\mu$
- [ ] **Coriolis** : Poser le repère Sud–Est–Zénith, calculer $-2\vec{\omega}\wedge\vec{v}_r$, intégrer au 1ᵉʳ ordre en $\omega$
