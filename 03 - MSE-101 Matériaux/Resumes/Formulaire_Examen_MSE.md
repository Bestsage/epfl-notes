---
title: "MSE-101 — Formulaire d'examen 2026 (annoté)"
course: "MSE-101"
type: "formulaire"
status: "a-reviser"
tags: [epfl/ba1, epfl/mse-101, type/formulaire]
---

> [!note] Navigation
> [[_MOC - MSE-101 Matériaux|MOC MSE-101]]
> Source : `formulaire_MSE 101a 2026.pdf` (le formulaire fourni à l'examen). Coche et commente chaque section.

# Formulaire d'examen MSE-101

## 1.1 Constantes

| Constante | Symbole | Valeur |
|---|---|---|
| Vitesse de la lumière | $c$ | $3\cdot10^8$ m/s |
| Gravité | $g$ | 9,8 m/s² |
| Planck | $h$ ($\hbar=h/2\pi$) | $6{,}626\cdot10^{-34}$ J·s |
| Boltzmann | $k_B$ | $1{,}38\cdot10^{-23}$ J/K |
| Avogadro | $N_A$ | $6{,}022\cdot10^{23}$ mol⁻¹ |
| Charge élémentaire | $e$ | $1{,}6\cdot10^{-19}$ C |
| Gaz parfaits | $R=N_Ak$ | 8,314 J K⁻¹ mol⁻¹ = 0,08205 L atm = $8{,}314\cdot10^{-2}$ L bar |
| Volume molaire (0 °C, 1 atm) | $V_{mol}$ | 22,4 L/mol |
| Unité de masse atomique | $u$ | $1{,}66\cdot10^{-27}$ kg |
| Faraday | $F=N_Ae$ | 96 485 C/mol |
| Rydberg | $R_\infty$ | $1{,}097\cdot10^7$ m⁻¹ ($R_H=13{,}6$ eV) |
| Masses | $m_p, m_n, m_e$ | $1{,}672\cdot10^{-27}$, $1{,}674\cdot10^{-27}$, $9{,}1\cdot10^{-31}$ kg |

Unités : 1 J = 1 kg m² s⁻², 1 W = 1 J/s, 1 C = 1 A s, 1 V = 1 J/C, 1 Pa = 1 N/m².

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 1.2 Structure atomique

$$E=\frac{hc}{\lambda}=h\nu\qquad E_n=\frac{-13{,}6\text{ eV}}{n^2}\qquad\frac1\lambda=R_\infty\left(\frac1{n_1^2}-\frac1{n_2^2}\right)$$
$$\lambda=\frac{h}{mv}\ \text{(de Broglie)}\qquad\Delta p\,\Delta x\ge\frac\hbar2\qquad pV=nRT$$
Ordre de remplissage : 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p 7s 5f 6d 7p.

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 1.3 Liaisons et cristallographie

$$E(r)=\varepsilon_0\left[\left(\frac{r_0}{r}\right)^{12}-2\left(\frac{r_0}{r}\right)^6\right]\quad\text{(Lennard-Jones)}$$
$$\rho=\frac{N_{at/maille}\,m_{at}}{V_{maille}}\qquad c=\frac{N_{at/maille}\,V_{at}}{V_{maille}}$$
$$\cos\theta=\frac{h_1h_2+k_1k_2+l_1l_2}{\sqrt{h_1^2+k_1^2+l_1^2}\sqrt{h_2^2+k_2^2+l_2^2}}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 2.1 Thermodynamique

$$\Delta U=W+Q\qquad H=U+pV\qquad\Delta S=\frac{Q_{rev}}{T}\qquad c_p=\frac1m\frac{dH}{dT}$$
$$\Delta S_{univ}=\Delta S_{sys}+\Delta S_{env}=\Delta S_r^0+\frac{-\Delta H_r^0}{T}$$
$$\Delta G=\Delta H-T\Delta S=-T\Delta S_{univ}$$
$$\Delta_rX^0=\sum\nu_i X_i^0(\text{produits})-\sum\nu_j X_j^0(\text{réactifs}),\quad X=\Delta_fH,\ S,\ \Delta_fG$$
$$\Delta G_r^0=\Delta H_r^0-T\Delta S_r^0\qquad\Delta G_r=\Delta G_r^0+RT\ln Q\qquad\Delta G_r^0=-RT\ln K$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 2.2 Équilibre chimique

$$aA+bB\rightleftharpoons cC+dD\qquad K=\frac{[C]^c[D]^d}{[A]^a[B]^b}\ \text{(à l'équilibre)}\qquad Q:\text{même expression, à tout instant}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 2.3 Acides et bases

$$K_e=[H_3O^+][OH^-]=10^{-14}\qquad pH=-\log[H_3O^+]\qquad pH+pOH=14\quad(25\,°C)$$
$$K_a=\frac{[H_3O^+][A^-]}{[HA]}\qquad K_b=\frac{[BH^+][OH^-]}{[B]}\qquad K_aK_b=K_e$$

| Cas | Formule |
|---|---|
| Acide fort | $pH=-\log c_a$ |
| Acide fort dilué ($c_a<10^{-6}$) | $[H^+]=\dfrac{c_a+\sqrt{c_a^2+4K_e}}{2}$ |
| Acide faible, général | $[H^+]=\dfrac{-K_a+\sqrt{K_a^2+4K_ac_a}}{2}$ |
| Acide faible, $c_a>100K_a$ | $[H^+]=\sqrt{K_ac_a}$, $pH=\frac12(pK_a-\log c_a)$ |
| Base forte | $pOH=-\log c_b$ |
| Base forte diluée ($c_b<10^{-6}$) | $[OH^-]=\dfrac{c_b+\sqrt{c_b^2+4K_e}}{2}$ |
| Base faible, général | $[OH^-]=\dfrac{-K_b+\sqrt{K_b^2+4K_bc_b}}{2}$ |
| Base faible, $c_b>100K_b$ | $[OH^-]=\sqrt{K_bc_b}$, $pH=\frac12(14+pK_a+\log c_b)$ |
| Tampon (Henderson-Hasselbalch) | $pH\approx pK_a-\log(c_a/c_b)$ |

**Acides forts** (au-dessus de $H_3O^+$) : HI, HBr, HCl, H₂SO₄, HNO₃.
**Faibles**, du plus fort au plus faible : HSO₄⁻, H₃PO₄, HNO₂, HF, CH₃COOH, H₂CO₃, H₂S, H₂PO₄⁻, NH₄⁺, HCO₃⁻, HPO₄²⁻.

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 3.1 Électrochimie

$$\Delta E^0_{pile}=E^0_{cathode}-E^0_{anode}\qquad\Delta G_r^0=-zF\,\Delta E^0\qquad\ln K=\frac{zF\Delta E^0}{RT}$$
$$\Delta E=\Delta E^0-\frac{RT}{zF}\ln Q\ \text{(Nernst)}\qquad n=\frac{It}{zF}\ \text{(Faraday)}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 4.1 Potentiels standard à 25 °C (réductions, V)

| Demi-réaction | $E^0$ | Demi-réaction | $E^0$ |
|---|---|---|---|
| F₂ → F⁻ | 2,87 | Cu²⁺ → Cu | 0,34 |
| H₂O₂ → H₂O | 1,78 | SO₄²⁻ → H₂SO₃ | 0,20 |
| PbO₂ → PbSO₄ | 1,69 | Cu²⁺ → Cu⁺ | 0,16 |
| MnO₄⁻ → MnO₂ | 1,68 | Sn⁴⁺ → Sn²⁺ | 0,15 |
| MnO₄⁻ → Mn²⁺ | 1,51 | **H⁺ → H₂** | **0** |
| Au³⁺ → Au | 1,50 | Fe³⁺ → Fe | −0,036 |
| PbO₂ → Pb²⁺ | 1,46 | Pb²⁺ → Pb | −0,13 |
| Cl₂ → Cl⁻ | 1,36 | Sn²⁺ → Sn | −0,14 |
| Cr₂O₇²⁻ → Cr³⁺ | 1,33 | Ni²⁺ → Ni | −0,23 |
| O₂ → H₂O (acide) | 1,23 | Cd²⁺ → Cd | −0,40 |
| MnO₂ → Mn²⁺ | 1,21 | Fe²⁺ → Fe | −0,45 |
| IO₃⁻ → I₂ | 1,20 | Cr³⁺ → Cr²⁺ | −0,50 |
| Br₂ → Br⁻ | 1,09 | Cr³⁺ → Cr | −0,73 |
| VO₂⁺ → VO²⁺ | 1,00 | Zn²⁺ → Zn | −0,76 |
| NO₃⁻ → NO | 0,96 | H₂O → H₂ + OH⁻ | −0,83 |
| ClO₂ → ClO₂⁻ | 0,95 | Mn²⁺ → Mn | −1,18 |
| Ag⁺ → Ag | 0,80 | Al³⁺ → Al | −1,66 |
| Fe³⁺ → Fe²⁺ | 0,77 | Mg²⁺ → Mg | −2,37 |
| O₂ → H₂O₂ | 0,70 | Na⁺ → Na | −2,71 |
| MnO₄⁻ → MnO₄²⁻ | 0,56 | Ca²⁺ → Ca | −2,76 |
| I₂ → I⁻ | 0,54 | Ba²⁺ → Ba | −2,90 |
| Cu⁺ → Cu | 0,52 | K⁺ → K | −2,92 |
| O₂ → OH⁻ | 0,40 | Li⁺ → Li | −3,04 |

Page 5 du PDF : tableau périodique (non retranscrit).

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 6.1 Liaisons et diffraction

- **Pauli** : un set $(n,l,m_l,m_s)$ = un seul électron.
- **Hund** : sur les orbitales $(n,l)$, on fixe d'abord $m_s$ avant de varier $m_l$.
- **Bragg** : $2d_{hkl}\sin\theta=n\lambda$, avec en cubique $d_{hkl}=\dfrac{a}{\sqrt{h^2+k^2+l^2}}$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 6.2 Élasticité et viscosité

$$\sigma_{xx}=\frac{F_x}{S_x}\quad\sigma_{xy}=\frac{F_x}{S_y}\quad\varepsilon_{xx}=\frac{\Delta L_x}{L_{0x}}\quad\varepsilon_{xy}=\frac\gamma2=\frac12\frac{\Delta L_x}{L_{0y}}$$
$$\sigma_{xx}=E\varepsilon_{xx}\quad\nu=-\frac{\varepsilon_{yy}}{\varepsilon_{xx}}\quad\sigma_{xy}=2G\varepsilon_{xy}\quad G=\frac{E}{2(1+\nu)}$$
$$K=-V_0\frac{\Delta p}{\Delta V}=\frac{E}{3(1-2\nu)}\qquad\frac{\Delta V}{V}=(1-2\nu)\varepsilon_{xx}$$
$$\sigma_{xy}=\mu\frac{dv_x}{dy}\qquad v=\sqrt{E/\rho}\qquad w=\tfrac12E\varepsilon_{xx}^2=\frac{\sigma_{xx}^2}{2E}\qquad E_{LJ}=\frac{72\varepsilon_0}{r_0^3}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 6.3 Plasticité et durcissement

$\sigma_Y$ : limite d'élasticité (métaux $\sigma_{0.2}$, polymères $\sigma_{0.5}$) ; $\sigma_m$ : résistance maximale ; $\varepsilon_R$ : ductilité ; $\varepsilon=\varepsilon^{el}+\varepsilon^{pl}$.

| Durcissement | $\Delta\sigma_Y$ |
|---|---|
| Solution solide | $K_{SS}\,G\,\delta\sqrt X$ |
| Précipités | $K_P\,Gb/L$ |
| Écrouissage | $K_E\,Gb\sqrt{\rho_d}$ |
| Taille de grains (Hall-Petch) | $K_{HP}/\sqrt{\phi_g}$ |

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 6.4 Dureté et ténacité

$$H_V=1{,}854\frac{F[\text{kgf}]}{d^2[\text{mm}^2]}=0{,}189\frac{F[N]}{d^2}\qquad H[\text{MPa}]=9{,}81H_V\approx3\sigma_Y$$
$$H_B=0{,}102\frac{2F[N]}{\pi D\left(D-\sqrt{D^2-d^2}\right)}$$
$$K_{sc}=1+\alpha\sqrt{l/\rho_{sc}}\qquad K_1=\sigma_0\sqrt{\pi l}\qquad r_y=\frac{K_1^2}{\pi\sigma_Y^2}$$
$$K_{1C}=\sqrt{G_CE},\quad G_C=2\gamma+G_C^{pl}\qquad\text{rupture si }K_1\ge K_{1C}\qquad\gamma_{LJ}=\frac{\varepsilon_0}{2r_0^2}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 6.5 Fatigue et usure

- Endurance $\sigma_e$ : amplitude pour une rupture à $10^7$ cycles ($\sigma_{moy}=0$)
- **Goodman** : $\sigma_a(N_f,\sigma_{moy})=\sigma_a^0(N_f)\left(1-\dfrac{\sigma_{moy}}{\sigma_m}\right)$
- **Miner** : $\sum\dfrac{N_i}{N_{fi}(\sigma_{a,i})}=1$
- **Paris** : $\dfrac{dl}{dN}=A\,\Delta K_1^m$
- Frottement : $\mu\approx F_t/F_n$ (statique $v=0$, dynamique $v\ne0$)
- Usure : $\Omega=W/A=k_a\,p=k_aF_n/A$, $W$ = volume enlevé / distance

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 7.1 Propriétés thermiques

$$c_p=\frac1m\frac{dH}{dT}\quad L=\frac{\Delta H}{m}\quad j_T=-k\frac{dT}{dz}\quad\frac{\partial T}{\partial t}=a\frac{\partial^2T}{\partial z^2},\ a=\frac{k}{\rho c_p}$$
$$F_o=\frac{a\Delta t}{\Delta\chi^2}\quad L_{c1}=\sqrt{a_1t}\quad e=\sqrt{k\rho c_p}\quad\alpha=\frac1L\frac{dL}{dT}\quad\varepsilon^{th}=\alpha(T_1-T_0)$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 7.2 Haute température

$$D(T)=D_0\,e^{-Q/RT}\qquad j_C=-D\frac{\partial C}{\partial x}\qquad\frac{\partial C}{\partial t}=D\frac{\partial^2C}{\partial x^2}\qquad F_o=\frac{D\Delta t}{\Delta x^2}$$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 7.3 Diagrammes de phases

$$X_A=\frac{N_A}{N_A+N_B}\qquad C_A=\frac{m_A}{m_A+m_B}$$
**Gibbs** : $NDL=2+N_C-N_P$ (à $P$ fixée : $1+N_C-N_P$)
**Leviers** : $\chi_\alpha=\dfrac{X_{B_\beta}-X_{B_0}}{X_{B_\beta}-X_{B_\alpha}}$

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 7.4 Oxydation et corrosion

Couche dense : $x^2\sim D_0\,e^{-Q_D/RT}C_0\,t=DC_0t$.
Corrosion aqueuse possible si $E^0$ est inférieur à celui de $O_2+2H_2O+4e^-\to4OH^-$.

- [ ] Je maîtrise
> [!question] Mon commentaire
> 

## 7.5 Électricité et magnétisme

$$\vec p=q\vec d\quad\vec P=\frac1V\sum\vec p_i=\varepsilon_0\chi_E\vec E\quad\varepsilon_r=1+\chi_E\quad Q=CV,\ C=\varepsilon_0\varepsilon_r\frac Sd$$
$$\vec m=\tfrac12q\,\vec r\wedge\vec v\quad\vec M=\frac1V\sum\vec m_i=\chi_M\vec H\quad\mu_r=1+\chi_M\quad B=\mu_0(H+M)=\mu_0\mu_r\frac{NI}{L}$$
$$\vec j_e=-n_ee\vec v=\frac{n_ee^2\tau}{m_e}\vec E=\sigma_e\vec E=\rho_e^{-1}\vec E\qquad R=\rho_e\frac lS$$
$\varepsilon_0=8{,}85\cdot10^{-12}$ A s V⁻¹ m⁻¹, $\mu_0=4\pi\cdot10^{-7}$ V s A⁻¹ m⁻¹

- [ ] Je maîtrise
> [!question] Mon commentaire
> 
