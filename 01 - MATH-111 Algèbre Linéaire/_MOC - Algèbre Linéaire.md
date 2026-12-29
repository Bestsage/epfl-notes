---
title: "MOC — MATH-111 Algèbre Linéaire"
course: "MATH-111"
course_name: "Algèbre Linéaire (Linear Algebra)"
instructor: "Dr. Aline Zanardini"
semester: "BA1 — Automne 2026"
weeks: "1-14"
type: "moc"
status: "reference"
tags:
  - epfl/ba1
  - epfl/math-111
  - type/moc
---

> [!note] Navigation
> [[README|Accueil EPFL BA1]] · [[_MOC - Physique Générale I|PHYS-101]] · [[_MOC - MSE-101 Matériaux|MSE-101]]

# MATH-111 — Algèbre Linéaire (Dr. Aline Zanardini)

> [!important] Où j'en suis
> **SC1 à SC4 faites.** Ensuite : Vrai/Faux de A22, puis SC5 → SC8 (théorie en haut de chaque série) jusqu'au 6 janvier, puis les QCM de A22, A23, A24 et A25. Détail : [[Suivi_Revisions|Suivi]] · [[Avancement|Tableau de bord]].

> [!info] Format d'examen EPFL (MATH-111)
> Les examens combinent généralement :
> - **QCM** ($+3 / 0 / -1$) : répondre dès qu'**une** option est éliminée, jamais au hasard complet.
> - **Vrai / Faux** ($+1 / 0 / -1$) : répondre seulement si tu penches d'un côté. Tester immédiatement sur des contre-exemples simples ($0$, $I_n$, $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, matrices non carrées).
> - **Preuves** (2 ou 3, 3 points chacune) et questions ouvertes : rédaction propre, pivots clairs, vérification rapide du résultat ($A\mathbf{x} = \mathbf{b}$, $P^T P = I$, $A\mathbf{v} = \lambda\mathbf{v}$).
> - **Tombe chaque année (A22 à A25)** : déterminant, inverse ou système, valeurs propres, moindres carrés, projection / Gram-Schmidt / QR, base ou matrice de $T$. **Jamais dans ces parties communes, mais au programme 2026** : SVD et systèmes différentiels ([[Serie_Condensee_8_Symetriques_SVD_Systemes_Diff|SC8]]).

---

## Progression du Cours

```mermaid
flowchart TD
    S1["S1-S2 : Systèmes linéaires, Gauss-Jordan, Span"] --> S3["S3-S4 : Indépendance, Transfo. linéaires, Inverse"]
    S3 --> S5["S5 : Déterminants & IMT"]
    S5 --> S6["S6 : Espaces vectoriels, Nul(A), Col(A), Ker/Im"]
    S6 --> S7["S7-S8 : Bases, Coordonnées, Chgt de base, Rang"]
    S7 --> S9["S9-S10 : Valeurs propres, Diagonalisation, Complexes"]
    S9 --> S11["S11 : Produit scalaire, Orthogonalité, Projections"]
    S11 --> S12["S12-S13 : Gram-Schmidt, QR, Moindres carrés, Spectral & SVD"]
    S12 --> S14["S14 : Systèmes différentiels"]
```

---

## Index des Notes

### Cours par chapitre (suit le résumé officiel)
| Ch. | Note | Sujet |
| :---: | :--- | :--- |
| 1 | [[Ch01_Systemes_Lineaires]] | Systèmes linéaires |
| 2 | [[Ch02_Vecteurs_Ax_b]] | Vecteurs de Rⁿ et Ax = b |
| 3 | [[Ch03_Applications_Lineaires]] | Applications linéaires de Rᵐ dans Rⁿ |
| 4 | [[Ch04_Calcul_Matriciel_Inverse]] | Calcul matriciel et inverse |
| 5 | [[Ch05_Determinants]] | Déterminants |
| 6 | [[Ch06_Espaces_Vectoriels_Bases]] | Espaces vectoriels, bases, dimension |
| 7 | [[Ch07_Noyau_Image_Rang]] | Noyau, image et rang |
| 8 | [[Ch08_Matrices_Changement_Base]] | Matrices d'applications et changement de base |
| 9 | [[Ch09_Valeurs_Propres_Diagonalisation]] | Valeurs propres et diagonalisation |
| 10 | [[Ch10_Orthogonalite_Moindres_Carres]] | Orthogonalité, projections, moindres carrés |
| 11 | [[Ch11_Matrices_Symetriques_SVD]] | Matrices symétriques et SVD |
| 12 | [[Ch12_Systemes_Differentiels]] | Systèmes différentiels linéaires |
| 13 | [[Ch13_Inversibilite_Recap]] | Récapitulatif : inversibilité et colonnes libres |

### Examen (lundi 18 janvier 2027, 9h15, sans aucun document)
- [[A_Connaitre_Examen_annote|À connaître par cœur (à annoter)]]
- [[Midterm_Blanc_A26|Midterm blanc 2026]] (corrigé masqué)
- Examens transcrits, Vrai/Faux corrigés propriété par propriété : [[Examen_A22|2022]] · [[Examen_A23|2023]] · [[Examen_A24|2024]] · [[Examen_A25|2025]]
- [[Index_Examens_Documents|Anciens examens 2022–2025, séries 1–13, PDF du cours]]

### Anciennes synthèses
| Semaines | Note | Contenu principal |
| :---: | :--- | :--- |
| **S1–S6** | [[Synthese_Theorie_S1-S6]] | Gauss, RREF, Span, indépendance, matrices standard, inversibilité, déterminants, IMT, espaces abstraits, $\text{Nul}$/$\text{Col}$, $\text{Ker}$/$\text{Im}$ |
| **S7–S12** | [[Cours_Complet_S7-S12]] | Bases & coordonnées, $[T]_{\mathcal{B},\mathcal{C}}$, $P_{\mathcal{B}\to\mathcal{C}}$, théorème du rang, diagonalisation, complexes, orthogonalité, projections, Gram-Schmidt, $QR$, moindres carrés, spectral & SVD |

### Résumés & Formulaires
| Semaines | Note | Quand l'utiliser ? |
| :---: | :--- | :--- |
| **S1–S12** | [[Formulaire_Algebre_Lineaire]] | **Référence ultra-rapide** + arbre de décision ("Quelle méthode appliquer ?") |
| **S1–S10** | [[Resume_Examens_S1-S10]] | Révision hiérarchisée selon le **poids réel aux examens** |
| **S7–S12** | [[Resume_Condense_S7-S12]] | Relecture express des formules de la 2ᵉ moitié du semestre |
| **HW 7–12** | [[Kit_Survie_HW7-12]] | **Recettes de calcul** et **pièges Vrai/Faux** des séries 7 à 12 (inclut Théorème spectral & SVD) |

### Exercices Corrigés
| Semaines | Note | Contenu |
| :---: | :--- | :--- |
| **S1–S6** | [[Exos_S1-S6_Systemes_Determinants_Espaces]] | 8 Vrai/Faux piégeux + 6 exercices progressifs (Gauss à paramètre, Span/indépendance, matrices d'applications, déterminants, IMT, sous-espaces & $\text{Nul}$/$\text{Col}$) |
| **S7–S12** | [[Exos_S7-S12_Bases_Diag_Orthogonalite_SVD]] | 10 Vrai/Faux style examen + 8 exercices complets (Bases & polynômes, changement de base, diagonalisation & $A^k$, valeurs propres complexes, projections, Gram-Schmidt & $QR$, régression linéaire, spectral & SVD complète) |

#### Séries Condensées (HW 1–13 → 8 séries)
| Série | Note | Couverture (HW originaux) | Au planning |
| :---: | :--- | :--- | :---: |
| **1** | [[Serie_Condensee_1_Systemes_Gauss]] | Systèmes linéaires, Gauss-Jordan, paramètres, $\mathbf{p}+\mathbf{v}$, combinaisons linéaires *(HW1 + début HW2)* | fait |
| **2** | [[Serie_Condensee_2_Span_Independance_Transformations]] | Span, indépendance linéaire, matrices standard, rotation, injectivité/surjectivité *(fin HW2 + HW3)* | fait |
| **3** | [[Serie_Condensee_3_Matrices_Inverses]] | Produit matriciel, composition, inverses, $I_n-A$, matrices élémentaires *(HW4 + début HW5)* | fait |
| **4** | [[Serie_Condensee_4_Determinants_Espaces_Vectoriels]] | Déterminants, Vandermonde, volume, sous-espaces, polynômes, $\operatorname{Ker}/\operatorname{Im}$ *(fin HW5 + HW6)* | fait |
| **5** | [[Serie_Condensee_5_Bases_Changement_Rang]] | Bases, coordonnées, changement de base, matrice de $T$, rang *(HW7 + HW8)* | 29–30 déc. |
| **6** | [[Serie_Condensee_6_Valeurs_Propres_Diagonalisation]] | Valeurs propres, diagonalisation, $A^n$ *(HW9)* | 31 déc., 2 janv. |
| **7** | [[Serie_Condensee_7_Orthogonalite_Moindres_Carres]] | Projection, Gram-Schmidt, QR, moindres carrés, régression *(HW10 + HW11)* | 3–4 janv. |
| **8** | [[Serie_Condensee_8_Symetriques_SVD_Systemes_Diff]] | Théorème spectral, SVD, $x'=Ax$, ordre 2 *(HW12 + HW13)* | 5–6 janv. |

### Visualisations (Python)
- [[math111_vecteurs_propres_diag.png|Action géométrique : valeurs propres réelles vs complexes]]
- [[math111_projection_gram_schmidt.png|Projection orthogonale & procédé de Gram-Schmidt]]
- [[math111_moindres_carres.png|Régression linéaire au sens des moindres carrés]]
- [[math111_svd_geometrie.png|Interprétation géométrique de la SVD (A = U Σ Vᵀ)]]

---

## (OK) Checklist de Maîtrise par Semaine
- [ ] **S1–S2** : Échelonner rapidement en RREF, discuter compatibilité avec paramètre, écrire la solution en forme paramétrique $x_p + \text{Nul}(A)$
- [ ] **S3–S4** : Tester injectivité/surjectivité, construire la matrice standard, inverser $2\times 2$ et par Gauss-Jordan
- [ ] **S5** : Calculer un déterminant efficacement (opérations de lignes + cofacteurs), ne pas oublier $\det(kA) = k^n\det(A)$
- [ ] **S6** : Vérifier les 3 axiomes d'un sous-espace, trouver bases de $\text{Nul}(A)$, $\text{Col}(A)$, $\text{Ker}(T)$, $\text{Im}(T)$
- [ ] **S7–S8** : Passer par les coordonnées $[v]_{\mathcal{B}}$ (polynômes/matrices), calculer $[T]_{\mathcal{B},\mathcal{C}}$ et $P_{\mathcal{B}\to\mathcal{C}}$, appliquer le théorème du rang
- [ ] **S9–S10** : Diagonaliser $A = PDP^{-1}$, comparer multiplicité algébrique vs géométrique, traiter les valeurs propres complexes ($A = PCP^{-1}$)
- [ ] **S11** : Projeter orthogonalement sur un sous-espace, utiliser $Q^TQ = I$ et $(\text{Row } A)^\perp = \text{Nul } A$
- [ ] **S12** : Appliquer Gram-Schmidt, trouver $A = QR$, résoudre les équations normales $A^T A \hat{x} = A^T b$, diagonaliser orthogonalement ($A = PDP^T$) et calculer une SVD ($A = U\Sigma V^T$)
- [ ] **S14** : Résoudre $x'=Ax$ avec condition initiale, et une équation linéaire d'ordre 2
