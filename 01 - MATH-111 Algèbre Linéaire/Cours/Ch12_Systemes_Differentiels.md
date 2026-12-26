---
title: "Ch. 12 — Systèmes différentiels linéaires"
course: "MATH-111"
type: "cours"
status: "a-reviser"
tags: [epfl/ba1, epfl/math-111, type/cours]
---

> [!note] Navigation
> [[_MOC - Algèbre Linéaire|MOC MATH-111]] · [[Ch11_Matrices_Symetriques_SVD|Précédent]] · [[Ch13_Inversibilite_Recap|Suivant : Ch. 13]]
> Source : résumé officiel du cours, §12, semaine 14

# 12. Systèmes différentiels linéaires

## 1. Bases
$x'=ax\Rightarrow x=ce^{at}$, $c=x(0)$. Pour $x'=Ax$ : les solutions forment un espace vectoriel de dimension $n$ ; une seule solution par condition initiale.

## 2. $A$ diagonalisable
$$\boxed{x(t)=c_1e^{\lambda_1t}v_1+\dots+c_ne^{\lambda_nt}v_n}\qquad c=P^{-1}x_0$$
$e^{tA}=Pe^{tD}P^{-1}$, $x(t)=e^{tA}x_0$.
Méthode : valeurs/vecteurs propres → solution générale → résoudre $\sum c_jv_j=x_0$ → vérifier.
> [!example] $A=\begin{pmatrix}1&2\\3&2\end{pmatrix}$, $x_0=(3,2)$ : $x(t)=e^{4t}(2,3)+e^{-t}(1,-1)$.

## 3. Trajectoires ($2\times2$, valeurs réelles non nulles)
| Signes | Origine |
|---|---|
| tous négatifs | attracteur |
| tous positifs | source |
| opposés | point selle |

C'est le **signe** de $\lambda$ qui compte (pour $x_{k+1}=Ax_k$ : $\vert\lambda\vert<1$).

## 4. Ordre 2 : $y''+py'+qy=0$
$x=(y,y')$, $A=\begin{pmatrix}0&1\\-q&-p\end{pmatrix}$, $c_A=\lambda^2+p\lambda+q$, vecteur propre $(1,\lambda)$.
Racines réelles distinctes : $y=c_1e^{\lambda_1t}+c_2e^{\lambda_2t}$. Racine double : non diagonalisable (la 2ᵉ solution $te^{\lambda t}$ est hors cours). Deux conditions initiales.
