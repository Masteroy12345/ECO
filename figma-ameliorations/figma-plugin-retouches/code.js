// Plugin Figma 1-clic : Auto-retouches UX/UI + Remplacement automatique des 6 images IA
figma.showUI(__html__, { width: 340, height: 270 });

figma.ui.onmessage = async (msg) => {
  if (msg.type !== 'APPLY_ALL') return;
  try {
    await figma.loadAllPagesAsync();

    // Créer les 6 images Figma à partir des octets embarqués
    const hashes = {};
    for (const key of Object.keys(msg.images)) {
      const img = figma.createImage(new Uint8Array(msg.images[key]));
      hashes[key] = img.hash;
    }

    let fixedOverflow = 0;
    let fixedDraft = 0;
    let fixedOffline = 0;
    let swappedImages = 0;

    // 1. Retouches textes & débordements
    const textNodes = figma.root.findAllWithCriteria({ types: ['TEXT'] });
    for (const node of textNodes) {
      const txt = node.characters || '';
      const low = txt.toLowerCase();

      const loadFonts = async () => {
        if (!node.characters.length) return;
        const fonts = node.getRangeAllFontNames(0, node.characters.length);
        for (const f of fonts) await figma.loadFontAsync(f);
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
        await loadFonts();
        node.characters = 'Tester le repli USSD (*123#)';
        fixedOffline++;
      } else if (low.includes('vous êtes hors ligne')) {
        await loadFonts();
        node.characters = 'Connexion requise · Utilisez USSD *123#';
        fixedOffline++;
      } else if (txt.trim() === 'Mode hors ligne') {
        await loadFonts();
        node.characters = 'Synchronisation & Repli USSD';
        fixedOffline++;
      } else if (low.includes('hors ligne · en attente de synchronisation')) {
        await loadFonts();
        node.characters = 'Synchro en attente · Connexion requise pour alertes';
        fixedOffline++;
      }
    }

    // 2. Remplacement automatique des images sur toutes les cartes Marketplace & Réemploi BTP (FR & EN)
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

      // Cherche le rectangle/frame visuel en haut de la carte (largeur >= 240, hauteur 90..240)
      const candidates = fr.findAll(n =>
        (n.type === 'RECTANGLE' || n.type === 'FRAME') &&
        n.width >= 240 && n.height >= 90 && n.height <= 240
      );
      if (candidates.length > 0) {
        const target = candidates[0];
        target.fills = [{ type: 'IMAGE', imageHash: hashes[rule.key], scaleMode: 'FILL' }];
        // Masquer les éventuelles petites icônes vectorielles superposées sur l'aplat
        if (target.type === 'FRAME' && target.children) {
          for (const ch of target.children) ch.visible = false;
        }
        swappedImages++;
      }
    }

    const summary = `Retouches appliquées : ${swappedImages} photos IA remplacées, ${fixedOverflow} débordements corrigés, ${fixedDraft} mentions brouillon masquées, ${fixedOffline} libellés USSD/synchro mis à jour !`;
    figma.notify(summary, { timeout: 7000 });
    figma.ui.postMessage({ type: 'DONE', summary });
  } catch (err) {
    figma.notify('Erreur : ' + String(err), { error: true });
    figma.ui.postMessage({ type: 'DONE', summary: 'Erreur : ' + String(err) });
  }
};
