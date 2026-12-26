---
title: "MOC — PHYS-101 Physique Générale I (Mécanique)"
course: "PHYS-101"
course_name: "Physique Générale I (Mécanique)"
instructor: "Dr. Ph. Müllhaupt"
semester: "BA1 — Automne 2026"
weeks: "1-14"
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

> [!important] Où j'en suis
> **Module 1 fait, module 2 jusqu'à l'Ex 5.** Ensuite : modules 3 à 9 jusqu'au 6 janvier, puis les [[Annales_PG1|annales]]. Priorité absolue : **modules 5 (solides) et 6 (Lagrange)**. Détail : [[Suivi_Revisions|Suivi]] · [[Avancement|Tableau de bord]].

> [!info] Examen : vendredi 15 janvier 2027
> Formulaire officiel autorisé ([[Formulaire_Examen_annote|version à annoter]]), pas de calculatrice : tout se fait en littéral. Une mise en équation propre rapporte même si le calcul final cale. Lagrange est accepté.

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
    S7 --> C9["Ch. IX : Chocs"]
    C12 --> C13["Ch. XIII-XIV : Frottement, Forces généralisées, Statique"]
```

---

## Index des Notes

### Cours complets & Guides
| Chapitre / Semaines | Note | Contenu principal |
| :---: | :--- | :--- |
| **Ch. I** | [[Ch01_Vecteurs_Cinematique]] | Vecteurs, produits, cinématique, Leibniz |
| **Ch. II** | [[Ch02_Newton_Balistique]] | Newton, moments, centre de masse, balistique, 2 corps |
| **Ch. III** | [[Ch03_Oscillateur_I]] | Ressort, pendule par 3 méthodes, complexes |
| **Ch. IV** | [[Ch04_Energie_Travail_Puissance]] | Travail, potentiel, conservation, stabilité |
| **Ch. V** | [[Ch05_Oscillateur_II]] | Amorti, forcé, résonance, battements, facteur Q |
| **Ch. VI** | [[Ch06_Rotations]] | Matrices de rotation, Poisson, cylindriques, sphériques |
| **Ch. VII** | [[Ch07_Corps_Solide]] | Tenseur d'inertie, Steiner, transferts, énergie |
| **Ch. VIII** | [[Ch08_Gyroscopes_Mouvement_Relatif]] | Référentiels accélérés, angles d'Euler, équations d'Euler |
| **Ch. IX** | [[Ch09_Chocs]] | Percussions, chocs, restitution, centre de percussion |
| **S1–S8** | [[Guide_Revision_S1-S8]] | Théorie + pratique des 8 premières semaines (7 étapes, vecteurs, balistique, pendule 3 méthodes, énergie/stabilité, résonance, Poisson, RSG, tenseur d'inertie, angles d'Euler & gyroscopes) |
| **Ch. X** | [[Ch10_Lagrange_I]] | Lagrangien, coordonnées généralisées, marche à suivre, barre + anneau |
| **Ch. XI** | [[Ch11_Lagrange_II]] | Liaisons parfaites, d'Alembert, pendule, glissière hémisphérique |
| **Ch. XII** | [[Ch12_Kepler_Forces_Centrales]] | Coniques, aires, Binet, Kepler, 2 corps, Coriolis, Foucault |
| **Ch. XIII** | [[Ch13_Frottement]] | Frottements visqueux et sec, forces généralisées, liaisons |
| **Ch. XIV** | [[Ch14_Statique]] | Torseurs, équilibre, coupe virtuelle, travaux virtuels |

### Résumés & Formulaire
| Portée | Note | Quand l'utiliser ? |
| :---: | :--- | :--- |
| **S1–S12** | [[Formulaire_Physique_I]] | **Formulaire tout-en-un** (cinématique curviligne, inerties classiques, Euler, Lagrange, Kepler, Coriolis) |
| **Examen** | [[Formulaire_Examen_annote]] | Le formulaire officiel, à annoter section par section |
| **Ch. XII** | [[Resume_Ch12_Kepler]] | Relecture pédagogique rapide (Explication + "Notes à prendre") de Kepler & Coriolis |

### Exercices Corrigés
| Portée | Note | Contenu |
| :---: | :--- | :--- |
| **S1–S8** | [[Exos_S1-S8_Mecanique_Solide_Euler]] | 7 problèmes complets type Müllhaupt (Balistique/frottement, Oscillateur avec poulie, Stabilité & petites oscillations, Forcé/Résonance $2\times 2$, Tube tournant/Poisson, Cylindre RSG par 2 méthodes, Tenseur d'inertie & Gyroscope) |
| **Ch. X–XII** | [[Exos_Ch10-12_Lagrange_Kepler_Coriolis]] | 7 problèmes complets (Pendule sur chariot mobile par Lagrange + variable cyclique, Barre/Disque roulant par Lagrange, d'Alembert sur coin mobile, Orbite elliptique & vitesse de libération, Formule de Binet en $1/\rho^3$, Système binaire à 2 corps, Chute libre vers l'Est & Foucault) |

#### Examens, tests blancs, assimilation, compléments
| Note | Contenu |
| :--- | :--- |
| **[[Annales_PG1]]** | Examens 2019, 2021, STI 2022, 2015 et collection avant 2018 : quoi faire, quand, avec quelles conditions |
| [[Test_Blanc_Octobre_2026]] | Perles sur rail + 2 QCM, corrigé repliable |
| [[Test_Blanc_Decembre_2026]] | Cylindre « demi-lune » en statique, corrigé repliable |
| [[Exos_Assimilation_Theorie]] | Séries d'assimilation 1, 2, 4–8 et 13 |
| [[Index_Complements_Moodle]] | Exercices en classe, indications et compléments (PDF) |

#### Séries Condensées (un module par thème)
| Module | Note | Couverture | Au planning |
| :---: | :--- | :--- | :---: |
| **1** | [[Serie_Phys_1_Cinematique_Balistique]] | Cinématique & Balistique (7 exercices, semaines 1-2) | fait |
| **2** | [[Serie_Phys_2_Oscillateurs]] | Oscillateurs : libre, couplé, forcé, amorti (6 exercices, semaines 3-5) | Ex 6 : 26 déc. |
| **3** | [[Serie_Phys_3_Energie_Stabilite]] | Énergie & Stabilité (3 exercices, semaine 4) | 27 déc. |
| **4** | [[Serie_Phys_4_Reperes_Tournants]] | Repères tournants (5 exercices, semaine 6) | 28–29 déc. |
| **5** | [[Serie_Phys_5_Corps_Solide]] | Inertie, Steiner, roulement sans glissement, énergie | 30–31 déc. |
| **6** | [[Serie_Phys_6_Lagrange]] | Lagrange, variables cycliques, forces généralisées | 2 et 4 janv. |
| **7** | [[Serie_Phys_7_Statique_Frottement]] | Statique, travaux virtuels, frottement sec | 4 janv. |
| **8** | [[Serie_Phys_8_Chocs_Gyroscopes]] | Chocs, percussions, gyroscopes | 5 janv. |
| **9** | [[Serie_Phys_9_Kepler_Coriolis]] | Orbites, transferts, manège, Coriolis | 6 janv. |

Les modules 1 à 4 reprennent les séries officielles 1 à 6. Le Moodle n'a pas de série au-delà : les modules 5 à 9 mélangent exercices en classe, assimilation, collection et exercices écrits pour ce coffre (marqués « maison »).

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
- [ ] **Chocs** : Choisir le bon point pour conserver $\vec L$, restitution, centre de percussion
- [ ] **Frottement & statique** : $|F|\le\mu_sN$ vérifié à la fin, basculement contre glissement, travaux virtuels, $Q_i$
- [ ] **Coriolis** : Poser le repère Sud–Est–Zénith, calculer $-2\vec{\omega}\wedge\vec{v}_r$, intégrer au 1ᵉʳ ordre en $\omega$
