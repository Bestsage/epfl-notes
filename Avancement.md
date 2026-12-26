---
title: "Avancement des révisions"
type: "suivi"
tags:
  - epfl/ba1
  - type/suivi
---

# Avancement

[[Suivi_Revisions|Suivi des révisions]] · [[README|Accueil]] · [[Annales_PG1|Annales de physique]]

🟩 fait · 🟥 en retard · ⬜ à venir · coche une session pour remplir les barres

```dataviewjs
const texte = await dv.io.load("Suivi_Revisions.md");
const sessions = [];
let jour = "";
let date = null;

const mois = { "décembre": [2026, 11], "janvier": [2027, 0] };
// "Vendredi 1er janvier : off" -> Date, ou null
function lireDate(titre) {
    const m = titre.match(/^(?:Lundi|Mardi|Mercredi|Jeudi|Vendredi|Samedi|Dimanche)\s+(\d+)(?:er)?\s+(décembre|janvier)/);
    return m ? new Date(...mois[m[2]], Number(m[1])) : null;
}
const aujourdhui = new Date();
aujourdhui.setHours(0, 0, 0, 0);
const jours = [];

for (const [n, ligne] of texte.split("\n").entries()) {
    if (ligne.startsWith("## ")) {
        jour = ligne.slice(3).trim();
        date = lireDate(jour);
        if (date) jours.push({ jour, date });
    }
    // Découpe la ligne sur les "|" sauf les "\|" des liens
    const c = ligne.split(/(?<!\\)\|/).map(x => x.trim());
    // Ligne de session : | numéro | branche | à faire | résultat | ...
    if (c.length < 6 || !/^\d+$/.test(c[1])) continue;
    // Fait dès que la colonne « Résultat » contient quelque chose
    const carre = c[4] ? "🟩" : date && date < aujourdhui ? "🟥" : "⬜";
    sessions.push({ jour, date, branche: c[2], carre, quoi: c[3].replace(/\\\|/g, "|"), n, ligne });
}

const couleurs = { "🟩": "#3fb950", "🟥": "#f85149", "⬜": "var(--background-modifier-border)" };
const examens = { "Physique": [2027, 0, 15], "Algèbre": [2027, 0, 18], "Matériaux": [2027, 0, 22] };
const accents = { "Physique": "#58a6ff", "Algèbre": "#bc8cff", "Matériaux": "#ff9e64" };

const compte = liste => liste.filter(s => s.carre === "🟩").length;
const pourcent = liste => liste.length ? Math.round(100 * compte(liste) / liste.length) : 0;

function anneau(pct, couleur, taille) {
    return `<div style="width:${taille}px;height:${taille}px;flex:none;border-radius:50%;display:flex;align-items:center;justify-content:center;background:conic-gradient(${couleur} ${pct}%, var(--background-modifier-border) 0)">
        <div style="width:78%;height:78%;border-radius:50%;background:var(--background-secondary);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:${taille / 5}px">${pct}%</div></div>`;
}

function segments(liste) {
    return `<div style="display:flex;gap:3px;margin-top:10px">` + liste.map(s =>
        `<div title="${s.jour}" style="flex:1;height:10px;border-radius:3px;background:${couleurs[s.carre]}"></div>`).join("") + `</div>`;
}

function joursRestants([a, m, j]) {
    const auj = new Date();
    auj.setHours(0, 0, 0, 0);
    return Math.round((new Date(a, m, j) - auj) / 86400000);
}

const carte = "background:var(--background-secondary);border:1px solid var(--background-modifier-border);border-radius:14px;padding:16px";

const retard = sessions.filter(s => s.carre === "🟥");

// Grande carte : total
dv.el("div", "").innerHTML = `<div style="${carte}">
    <div style="display:flex;gap:20px;align-items:center">
        ${anneau(pourcent(sessions), "#3fb950", 120)}
        <div>
            <div style="font-size:1.4em;font-weight:700">Total</div>
            <div style="color:var(--text-muted)">${compte(sessions)} sessions faites sur ${sessions.length}</div>
            <div style="color:var(--text-muted)">${retard.length ? `${retard.length} en retard` : "Rien en retard"}</div>
        </div>
    </div>${segments(sessions)}</div>`;

// Une carte par branche
const cartes = [...new Set(sessions.map(s => s.branche))].map(b => {
    const liste = sessions.filter(s => s.branche === b);
    const reste = examens[b] ? joursRestants(examens[b]) : null;
    const delai = reste === null || reste < 0 ? "" : reste === 0 ? "Examen aujourd'hui" : `Examen dans ${reste} j`;
    const accent = accents[b] ?? "var(--interactive-accent)";
    return `<div style="${carte};border-top:4px solid ${accent}">
        <div style="display:flex;gap:12px;align-items:center">
            ${anneau(pourcent(liste), accent, 72)}
            <div>
                <div style="font-weight:700">${b}</div>
                <div style="color:var(--text-muted);font-size:0.85em">${compte(liste)}/${liste.length} sessions</div>
                <div style="color:var(--text-muted);font-size:0.85em">${delai}</div>
            </div>
        </div>${segments(liste)}</div>`;
});
dv.el("div", "").innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px">${cartes.join("")}</div>`;

// Écrit ou efface le « x » dans la colonne Résultat du suivi
async function cocher(session, fait) {
    const fichier = app.vault.getAbstractFileByPath("Suivi_Revisions.md");
    await app.vault.process(fichier, contenu => {
        const lignes = contenu.split("\n");
        // Si le suivi a changé entre-temps, on ne touche à rien
        if (lignes[session.n] !== session.ligne) return contenu;
        const c = session.ligne.split(/(?<!\\)\|/);
        c[4] = fait ? " x " : "  ";
        lignes[session.n] = c.join("|");
        return lignes.join("\n");
    });
}

function lignes(liste, parent) {
    for (const s of liste) {
        const rangee = parent.createEl("div");
        rangee.style.cssText = "display:flex;gap:8px;align-items:center;margin:4px 0";
        const boite = rangee.createEl("input", { type: "checkbox" });
        boite.checked = s.carre === "🟩";
        boite.addEventListener("change", () => cocher(s, boite.checked));
        dv.el("span", `**${s.branche}** · ${s.quoi}`, { container: rangee });
    }
}

function bloc(titre, liste, ouvert) {
    const details = dv.el("details", "");
    details.open = ouvert;
    const resume = details.createEl("summary", { text: `${titre} (${compte(liste)}/${liste.length})` });
    resume.style.cssText = "cursor:pointer;font-weight:600;margin:8px 0";
    lignes(liste, details);
}

// Le jour même, sinon le prochain jour du suivi
const cible = jours.find(j => j.date >= aujourdhui);
if (cible) {
    const estAujourdhui = cible.date.getTime() === aujourdhui.getTime();
    dv.header(2, estAujourdhui ? "Aujourd'hui" : "Prochaine étape");
    dv.paragraph(`**${cible.jour}**`);
    const prevu = sessions.filter(s => s.jour === cible.jour);
    if (prevu.length) lignes(prevu, dv.el("div", ""));
    else dv.paragraph("Aucune session prévue.");
}

if (retard.length) {
    dv.header(2, "En retard");
    lignes(retard, dv.el("div", ""));
}

dv.header(2, "Tous les jours");
for (const jour of new Set(sessions.map(s => s.jour))) {
    const liste = sessions.filter(s => s.jour === jour);
    const passe = liste[0].date && liste[0].date < aujourdhui;
    bloc(jour, liste, !passe && jour !== cible?.jour);
}
```
