// Plugin Figma 1-clic :
//  1) Auto-retouches UX/UI + Remplacement automatique des 6 photos IA
//  2) Création automatique des 10 interfaces manquantes (USSD, Mobile Citoyen, Mobile Agent, Web, Desktop)
//     respectant 100 % la charte graphique ECO (#114B36, #E2B04A, #FAF9F5)

figma.showUI(__html__, { width: 360, height: 340 });

const COL = {
  forest: { r: 17 / 255, g: 75 / 255, b: 54 / 255 },
  forestDark: { r: 11 / 255, g: 53 / 255, b: 38 / 255 },
  gold: { r: 226 / 255, g: 176 / 255, b: 74 / 255 },
  goldSoft: { r: 253 / 255, g: 246 / 255, b: 228 / 255 },
  cream: { r: 250 / 255, g: 249 / 255, b: 245 / 255 },
  mint: { r: 232 / 255, g: 244 / 255, b: 238 / 255 },
  white: { r: 1, g: 1, b: 1 },
  ink: { r: 20 / 255, g: 40 / 255, b: 29 / 255 },
  muted: { r: 91 / 255, g: 110 / 255, b: 99 / 255 },
  border: { r: 226 / 255, g: 232 / 255, b: 228 / 255 },
  ussdBg: { r: 15 / 255, g: 23 / 255, b: 42 / 255 },
};

function solid(color, opacity = 1) {
  return [{ type: 'SOLID', color, opacity }];
}

async function addText(parent, chars, x, y, w, size, style, color) {
  const t = figma.createText();
  t.fontName = { family: 'Inter', style };
  t.characters = chars;
  t.fontSize = size;
  t.fills = solid(color);
  t.resize(w, Math.max(size * 1.4, 20));
  t.textAutoResize = 'HEIGHT';
  t.x = x;
  t.y = y;
  parent.appendChild(t);
  return t;
}

function addRect(parent, x, y, w, h, fillCol, radius = 14, strokeCol = null) {
  const r = figma.createRectangle();
  r.x = x; r.y = y; r.resize(w, h);
  r.cornerRadius = radius;
  r.fills = solid(fillCol);
  if (strokeCol) {
    r.strokes = solid(strokeCol);
    r.strokeWeight = 1;
  }
  parent.appendChild(r);
  return r;
}

async function createMissingScreens() {
  await figma.loadFontAsync({ family: 'Inter', style: 'Regular' });
  await figma.loadFontAsync({ family: 'Inter', style: 'Medium' });
  await figma.loadFontAsync({ family: 'Inter', style: 'Semi Bold' });
  await figma.loadFontAsync({ family: 'Inter', style: 'Bold' });

  const page = figma.currentPage;
  // Trouver la coordonnée Y la plus basse pour placer proprement les 10 nouveaux écrans en dessous
  let maxY = 0;
  for (const child of page.children) {
    if ('y' in child && 'height' in child) {
      maxY = Math.max(maxY, child.y + child.height);
    }
  }
  const baseY = maxY + 240;

  const created = [];

  // Helpers pour créer chaque gabarit
  async function makeUssd(name, x, y, title, bodyLines) {
    const f = figma.createFrame();
    f.name = name; f.resize(320, 490); f.x = x; f.y = y;
    f.fills = solid(COL.ussdBg); f.cornerRadius = 24;
    addRect(f, 18, 20, 284, 34, COL.forest, 8);
    await addText(f, 'USSD *123# · SANS INTERNET', 30, 29, 260, 11, 'Bold', COL.gold);
    await addText(f, title, 22, 74, 276, 15, 'Bold', COL.white);
    addRect(f, 20, 108, 280, 250, { r: 30 / 255, g: 41 / 255, b: 59 / 255 }, 14, COL.forest);
    await addText(f, bodyLines.join('\n'), 34, 126, 252, 13, 'Medium', COL.white);
    addRect(f, 20, 380, 280, 42, COL.white, 10);
    await addText(f, 'Votre choix : _', 34, 392, 240, 13, 'Semi Bold', COL.ink);
    addRect(f, 20, 434, 134, 36, COL.gold, 10);
    await addText(f, 'Envoyer', 56, 444, 80, 13, 'Bold', COL.forestDark);
    addRect(f, 166, 434, 134, 36, COL.forest, 10);
    await addText(f, '0. Retour', 198, 444, 80, 13, 'Semi Bold', COL.white);
    page.appendChild(f); created.push(f);
  }

  async function makeMobile(name, x, y, badge, title, cards, ctaText) {
    const f = figma.createFrame();
    f.name = name; f.resize(390, 844); f.x = x; f.y = y;
    f.fills = solid(COL.cream); f.cornerRadius = 32;
    await addText(f, '9:41   FR / EN', 24, 16, 160, 12, 'Semi Bold', COL.ink);
    await addText(f, 'Synchro 3G ●', 280, 16, 90, 12, 'Semi Bold', COL.forest);
    addRect(f, 20, 52, 350, 116, COL.forest, 20);
    await addText(f, badge, 36, 68, 318, 10, 'Bold', COL.gold);
    await addText(f, title, 36, 90, 318, 21, 'Bold', COL.white);

    let cy = 188;
    for (const c of cards) {
      addRect(f, 20, cy, 350, 108, c.highlight ? COL.mint : COL.white, 16, c.highlight ? COL.forest : COL.border);
      await addText(f, c.t, 36, cy + 16, 318, 14, 'Bold', COL.forest);
      await addText(f, c.d, 36, cy + 40, 318, 12, 'Regular', COL.muted);
      if (c.val) await addText(f, c.val, 36, cy + 74, 318, 15, 'Bold', COL.ink);
      cy += 122;
    }

    addRect(f, 20, 690, 350, 52, COL.gold, 14);
    await addText(f, ctaText, 40, 706, 310, 14, 'Bold', COL.forestDark);

    // Bottom bar unifiée
    addRect(f, 0, 774, 390, 70, COL.white, 0, COL.border);
    await addText(f, 'Accueil     Carte     [📷 Signaler]     Collecte     Profil', 26, 800, 340, 11, 'Semi Bold', COL.forest);
    page.appendChild(f); created.push(f);
  }

  async function makeWebOrDesk(name, x, y, headerSub, title, kpis, blocks, cta) {
    const f = figma.createFrame();
    f.name = name; f.resize(1440, 1024); f.x = x; f.y = y;
    f.fills = solid(COL.cream);
    addRect(f, 0, 0, 1440, 82, COL.forestDark, 0);
    await addText(f, 'Éco-Responsable  ·  ' + headerSub, 48, 28, 700, 18, 'Bold', COL.white);
    await addText(f, 'FR / EN   ·   Mon espace', 1180, 30, 220, 13, 'Semi Bold', COL.gold);

    await addText(f, title, 48, 112, 1200, 28, 'Bold', COL.forest);

    // 4 KPIs
    let kx = 48;
    for (let i = 0; i < kpis.length; i++) {
      const k = kpis[i];
      const bg = i === 2 ? COL.forest : (i === 3 ? COL.goldSoft : COL.white);
      addRect(f, kx, 168, 318, 120, bg, 18, i === 3 ? COL.gold : COL.border);
      await addText(f, k.lbl, kx + 20, 186, 278, 11, 'Bold', i === 2 ? COL.gold : COL.muted);
      await addText(f, k.val, kx + 20, 212, 278, 28, 'Bold', i === 2 ? COL.white : COL.forest);
      await addText(f, k.sub, kx + 20, 254, 278, 12, 'Regular', i === 2 ? COL.mint : COL.muted);
      kx += 342;
    }

    // 2 main panels
    let bx = 48;
    for (const b of blocks) {
      addRect(f, bx, 318, 660, 560, COL.white, 20, COL.border);
      addRect(f, bx, 318, 660, 52, COL.forest, 0);
      await addText(f, b.h, bx + 24, 334, 610, 15, 'Bold', COL.white);
      await addText(f, b.body, bx + 24, 392, 610, 14, 'Regular', COL.ink);
      bx += 684;
    }

    addRect(f, 48, 912, 420, 54, COL.gold, 14);
    await addText(f, cta, 74, 929, 370, 15, 'Bold', COL.forestDark);
    page.appendChild(f); created.push(f);
  }

  // --- USSD (2 écrans manquants) ---
  await makeUssd('USSD · 11 Horaires de collecte', 0, baseY, 'Horaires de collecte (Yaoundé)', [
    'Quartier sélectionné : Melen / UY1',
    '',
    '• Lundi : 07h00 – 10h00 (Ménager)',
    '• Mercredi : 07h00 – 10h00 (Tri PET)',
    '• Vendredi : 07h00 – 10h00 (Ménager)',
    '',
    'Point tri : Face Marché Melen',
    '1. Changer de quartier',
    '2. Recevoir rappel SMS gratuit',
  ]);
  await makeUssd('USSD · 12 Mes éco-crédits', 360, baseY, 'Mon solde Éco-Crédits', [
    'Solde actuel : 240 éco-crédits',
    'Équivalent : 1 200 FCFA',
    '',
    'Échanger mes crédits :',
    '1. Recharge MTN MoMo (500 FCFA)',
    '2. Recharge Orange Money (500 FCFA)',
    '3. Kit sacs de pré-tri (100 crédits)',
    '4. Historique de mes gains',
  ]);

  // --- MOBILE CITOYEN (2 écrans manquants) ---
  await makeMobile('Mobile citoyen · 35 Vente directe B2C (Mes lots triés)', 760, baseY, 'MARKETPLACE B2C · REVENUS CITOYEN', 'Vendre mon lot trié', [
    { t: '1. Catégorie & Poids estimé', d: 'Bouteilles PET propres · Aluminium · Carton sec', val: '18 kg · Prix estimé : 5 400 FCFA', highlight: true },
    { t: '2. Point de dépôt & validation', d: 'Point pilote Melen — pesée digitale par agent trieur HYSACAM', val: 'Ouvert 07h – 18h · 350 m' },
    { t: '3. Paiement instantané', d: 'Versement automatique dès validation physique du lot', val: 'MTN Mobile Money / Orange Money' },
  ], 'Publier mon lot & réserver le dépôt →');

  await makeMobile('Mobile citoyen · 36 Navigation GPS CoMaps', 1190, baseY, 'CARTOGRAPHIE OPEN SOURCE · APACHE 2.0', 'Itinéraire GPS CoMaps', [
    { t: 'Destination : Point de collecte Melen', d: 'GPS 3.8595, 11.5015 · Distance : 350 m (4 min à pied)', val: 'Guidage 100 % hors ligne via CoMaps', highlight: true },
    { t: 'Matières acceptées sur place', d: 'Plastique PET/PEHD · Canettes Alu · Carton · Verre', val: '2 agents trieurs actuellement en poste' },
    { t: 'Lien profond natif CoMaps', d: 'Protocole cm://route (fallback automatique geo:)', val: '0 FCFA de data consommée en navigation' },
  ], '🧭 Lancer le guidage dans CoMaps');

  // --- MOBILE AGENT HYSACAM (2 écrans manquants) ---
  await makeMobile('Mobile agent · 18 Mes primes & revenus (Trieur)', 1620, baseY, 'EMPLOI FORMEL · RÉMUNÉRATION TRAÇABLE', 'Mes primes du mois', [
    { t: 'Total cumulé (Décembre 2026)', d: 'Salaire de base formel + primes au kg trié et validé', val: '87 500 FCFA  (+22 500 FCFA primes)', highlight: true },
    { t: 'Volumes triés validés (MRV)', d: 'PET : 310 kg · Alu : 45 kg · Carton : 190 kg', val: '545 kg valorisés ce mois-ci' },
    { t: 'Versement sécurisé', d: 'Virement mensuel + avance prime mobile', val: 'MTN MoMo / Orange Money · Fiche PDF' },
  ], 'Télécharger mon relevé de primes →');

  await makeMobile('Mobile agent · 19 Navigation Camion CoMaps', 2050, baseY, 'TOURNÉE HYSACAM T-012 · -25 % KM', 'Guidage Camion CoMaps', [
    { t: 'Prochain arrêt : Marché de Melen', d: 'GPS 3.8732, 11.5082 · ETA 11 min · 65 kg triés prêts', val: 'Itinéraire poids-lourd optimisé', highlight: true },
    { t: 'Arrêts suivants (T-012)', d: '4. Rue de la Poste (09:05) → 5. Unité valorisation', val: 'Économie estimée : 4,2 km sur cette tournée' },
    { t: 'Navigation hors ligne garantie', d: 'Ouverture directe CoMaps (cm://route?type=vehicle)', val: 'Fonctionne même sans couverture 3G/4G' },
  ], '🚛 Démarrer guidage CoMaps (Camion)');

  // --- WEB MARKETPLACE & BTP (2 écrans manquants) ---
  await makeWebOrDesk(
    'Web · 37 Certificat d’impact CO2 & MRV', 0, baseY + 960,
    'TRAÇABILITÉ ESG & MRV', 'Certificat Officiel de Valorisation & Impact CO₂ — Lot #ECO-2027-089',
    [
      { lbl: 'Matière valorisée', val: '250 kg PET', sub: 'Trié & pesé · Yaoundé' },
      { lbl: 'CO₂ évité certifié', val: '420 kg CO₂e', sub: 'Facteur ADEME / GIEC' },
      { lbl: 'Emploi soutenu', val: '3 agents', sub: 'Trieurs formels HYSACAM' },
      { lbl: 'Statut Escrow', val: 'Validé ✓', sub: 'Réception physique signée' },
    ],
    [
      { h: 'DÉTAILS AUDITABLES DU LOT (MRV)', body: '• Référence bordereau : BD-2027-089\n• Opérateur : HYSACAM — Point pilote Melen (Yaoundé)\n• Acheteur : Entreprise industrielle vérifiée\n• Date de pesée : 08 déc. 2026 · Balance digitale #B-04\n• Formule CO₂ : 250 kg × 1,68 kg CO₂e/kg = 420 kg CO₂e évités\n• Signature cryptographique & horodatage GPS vérifiés.' },
      { h: 'UTILISATION REPORTING ESG / REP', body: 'Ce certificat officiel atteste que la matière a été détournée de la décharge (Nkolfoulou) et réinjectée dans la boucle industrielle locale.\n\nUtilisable pour :\n• Rapports RSE / ESG annuels (SABC, Eiffage, industriels)\n• Conformité Responsabilité Élargie du Producteur (REP)\n• Mobilisation de financements verts & futurs crédits carbone.' },
    ],
    'Télécharger le Certificat MRV (PDF signé) →'
  );

  await makeWebOrDesk(
    'Web · 38 Paiement International (CB / SEPA / Facture B2B)', 1520, baseY + 960,
    'DUPLICABILITÉ MONDIALE · EUROPE & ASIE', 'Paiement Universel Multi-Devises — Module Europe / International',
    [
      { lbl: 'Montant TTC', val: '1 450,00 €', sub: 'Devise : EUR (multi-devises)' },
      { lbl: 'Commission', val: '4 %', sub: 'Incluse · Escrow sécurisé' },
      { lbl: 'Lot BTP Eiffage', val: '120 palettes', sub: 'Bois réemployable · Certifié' },
      { lbl: 'Conformité', val: 'RGPD / UE', sub: 'Facturation B2B conforme' },
    ],
    [
      { h: 'MOYENS DE PAIEMENT PLUG-AND-PLAY PAR TERRITOIRE', body: '• Europe / France : Carte Bancaire (Stripe), Virement SEPA, Facturation B2B 30 jours (chantiers Eiffage), Apple Pay / Google Pay.\n• Afrique : MTN Mobile Money, Orange Money, Wave, M-Pesa.\n• Asie (Vietnam) : Virement local, QR Pay, Carte internationale.\n\nTous les fonds transitent par un compte séquestre (Escrow) libéré uniquement à la réception validée du lot.' },
      { h: 'RÉCAPITULATIF COMMANDE CHANTIER (REVERSE LOGISTICS)', body: '• Chantier émetteur : Écoquartier Pilote — Retour camion mutualisé\n• Chantier receveur : Chantier BTP Partenaire\n• Économie directe vs. neuf : -42 % sur le lot\n• Émissions CO₂ évitées : 620 kg CO₂e (certificat ESG automatique)\n• Facture TVA & bordereau de suivi déchets générés instantanément.' },
    ],
    'Valider le paiement sécurisé (Stripe / SEPA / B2B) →'
  );

  // --- DESKTOP BACK-OFFICE (2 écrans manquants) ---
  await makeWebOrDesk(
    'Desktop · 24 Portail Mairie « Villes Propres »', 0, baseY + 2080,
    'ESPACE COLLECTIVITÉS (CUY / CUD / COMMUNES)', 'Tableau de Bord Municipal « Villes Propres » — Yaoundé',
    [
      { lbl: 'Dépôts sauvages', val: '-30 %', sub: 'Objectif pilote 12 mois' },
      { lbl: 'Délai résolution', val: '3 h 12', sub: 'Preuves photo avant / après' },
      { lbl: 'Tonnage détourné', val: '12,4 t', sub: 'Allègement Nkolfoulou' },
      { lbl: 'Caniveaux protégés', val: '18 zones', sub: 'Prévention inondations' },
    ],
    [
      { h: 'CLASSEMENT PROPRETÉ PAR QUARTIER & INITIATIVES CITOYENNES', body: '• Quartier Melen / UY1 : Score 88/100 (+14 pts) — 420 citoyens actifs\n• Quartier Biyem-Assi : Score 82/100 (+9 pts) — 315 citoyens actifs\n• Marché Mokolo : Score 74/100 (+11 pts) — 3 agents trieurs en poste\n• Avenue Kennedy : Score 85/100 (+7 pts) — alertes USSD actives\n\nCampagnes parrainées « Quartier Propre » co-financées avec les marques locales.' },
      { h: 'DOSSIER BAILLEURS VERTS (AFD / GIZ / FEICOM / BANQUE MONDIALE)', body: 'Export auditable en 1 clic des indicateurs MRV consolidés :\n• Carte des points noirs résorbés avec photos horodatées avant/après\n• Emplois jeunes formels créés dans la commune (agents trieurs & valorisation)\n• Réduction mesurée des tonnes enfouies et des émissions CO₂\n• Conformité complète Loi camerounaise n° 2024/017.' },
    ],
    'Exporter le Rapport Municipal « Villes Propres » (PDF) →'
  );

  await makeWebOrDesk(
    'Desktop · 25 Unité de Valorisation & Revenus (Modèle Camtel)', 1520, baseY + 2080,
    'DIRECTION FINANCIÈRE HYSACAM · MODÈLE CAMTEL', 'Pilotage Financier : Économies Flotte + Recettes Recyclage',
    [
      { lbl: 'Coût Prototype An 1', val: '4,8 M FCFA', sub: '0,032 % du budget Yaoundé' },
      { lbl: 'Économies km (-25%)', val: '15–25 M', sub: 'Carburant & entretien (An 1)' },
      { lbl: 'Recettes Recyclage', val: '10–18 M', sub: 'Vente lots + unité interne' },
      { lbl: 'Bénéfice Net An 1', val: '25–43 M', sub: 'Prototype amorti en 3–6 mois' },
    ],
    [
      { h: 'DOUBLE MOTEUR DE REVENUS (ANALOGIE CAMTEL / MTN / ORANGE)', body: '1. Vente B2B de lots pré-triés propres aux recycleurs tiers (NAMé Recycling, Plasticam, ALUCAM, PROMETAL) via la Marketplace.\n2. Valorisation directe par HYSACAM (lavage, compactage, broyage) et revente directe de matières premières secondaires sur le marché.\n\nPrix indicatifs marché local : PET/PEHD 150–450 FCFA/kg · Alu 400–800 FCFA/kg · Ferraille 100–200 FCFA/kg · Carton 50–100 FCFA/kg.' },
      { h: 'AUTOFINANCEMENT DES EMPLOIS & RÉSILIENCE TRÉSORERIE', body: '• Trésorerie privée récurrente réduisant la dépendance aux retards de paiement publics (7,7 à 13 Mds FCFA d’arriérés).\n• Autofinancement progressif des salaires et primes des agents trieurs.\n• Projection An 2 (échelle Yaoundé, 600 t) : > 570 M FCFA/an de bénéfices combinés (économies flotte + recettes recyclage).\n• Projection An 3 (Yaoundé + Douala, 2 500 t) : 500–800 M FCFA/an de recettes recyclage seules.' },
    ],
    'Exporter le Bilan Financier & ROI HYSACAM →'
  );

  figma.viewport.scrollAndZoomIntoView(created);
  return created.length;
}

figma.ui.onmessage = async (msg) => {
  try {
    if (msg.type === 'APPLY_ALL') {
      await figma.loadAllPagesAsync();
      const hashes = {};
      for (const key of Object.keys(msg.images)) {
        const img = figma.createImage(new Uint8Array(msg.images[key]));
        hashes[key] = img.hash;
      }
      let fixedOverflow = 0, fixedDraft = 0, fixedOffline = 0, swappedImages = 0;

      const textNodes = figma.root.findAllWithCriteria({ types: ['TEXT'] });
      for (const node of textNodes) {
        const txt = node.characters || '';
        const low = txt.toLowerCase();
        const loadFonts = async () => {
          if (!node.characters.length) return;
          for (const f of node.getRangeAllFontNames(0, node.characters.length)) await figma.loadFontAsync(f);
        };
        if (txt.trim() === 'Bac endommagé' || txt.trim() === 'Dépôt sauvage' || txt.trim() === 'Damaged bin') {
          await loadFonts();
          if (typeof node.fontSize === 'number' && node.fontSize > 13) node.fontSize = 13;
          node.textAutoResize = 'HEIGHT';
          fixedOverflow++;
        }
        if (low.includes('photographie illustrative issue du dossier projet')) {
          node.visible = false;
          fixedDraft++;
        }
        if (low.includes('tester le mode hors ligne')) {
          await loadFonts(); node.characters = 'Tester le repli USSD (*123#)'; fixedOffline++;
        } else if (low.includes('vous êtes hors ligne')) {
          await loadFonts(); node.characters = 'Connexion requise · Utilisez USSD *123#'; fixedOffline++;
        } else if (txt.trim() === 'Mode hors ligne') {
          await loadFonts(); node.characters = 'Synchronisation & Repli USSD'; fixedOffline++;
        } else if (low.includes('hors ligne · en attente de synchronisation')) {
          await loadFonts(); node.characters = 'Synchro en attente · Connexion requise pour alertes'; fixedOffline++;
        }
      }

      const rules = [
        { match: ['parpaings', 'hollow blocks', 'cinder'], key: 'parpaing' },
        { match: ['fers à béton', 'rebar', 'steel rod'], key: 'fer' },
        { match: ['bois de coffrage', 'formwork', 'timber'], key: 'bois' },
        { match: ['bouteilles pet', 'sorted pet', 'pet bottles'], key: 'pet' },
        { match: ['canettes compactées', 'compacted cans', 'aluminum cans'], key: 'alu' },
        { match: ['cartons propres', 'clean cardboard', 'cardboard'], key: 'carton' },
      ];
      const frames = figma.root.findAllWithCriteria({ types: ['FRAME'] });
      for (const fr of frames) {
        if (fr.width < 280 || fr.width > 520 || fr.height < 220 || fr.height > 480) continue;
        const cardTexts = fr.findAllWithCriteria({ types: ['TEXT'] }).map(t => (t.characters || '').toLowerCase()).join(' ');
        const rule = rules.find(r => r.match.some(m => cardTexts.includes(m)));
        if (!rule || !hashes[rule.key]) continue;
        const candidates = fr.findAll(n => (n.type === 'RECTANGLE' || n.type === 'FRAME') && n.width >= 240 && n.height >= 90 && n.height <= 240);
        if (candidates.length > 0) {
          const target = candidates[0];
          target.fills = [{ type: 'IMAGE', imageHash: hashes[rule.key], scaleMode: 'FILL' }];
          if (target.type === 'FRAME' && target.children) {
            for (const ch of target.children) ch.visible = false;
          }
          swappedImages++;
        }
      }
      const summary = `Retouches appliquées : ${swappedImages} photos IA, ${fixedOverflow} débordements, ${fixedDraft} brouillons masqués, ${fixedOffline} libellés USSD.`;
      figma.notify(summary, { timeout: 7000 });
      figma.ui.postMessage({ type: 'DONE', summary });
    }

    if (msg.type === 'CREATE_MISSING') {
      const count = await createMissingScreens();
      const summary = `${count} nouvelles interfaces manquantes créées sur le canvas Figma (2 USSD, 2 Mobile Citoyen, 2 Mobile Agent, 2 Web, 2 Desktop) !`;
      figma.notify(summary, { timeout: 7000 });
      figma.ui.postMessage({ type: 'DONE', summary });
    }
  } catch (err) {
    figma.notify('Erreur : ' + String(err), { error: true });
    figma.ui.postMessage({ type: 'DONE', summary: 'Erreur : ' + String(err) });
  }
};
