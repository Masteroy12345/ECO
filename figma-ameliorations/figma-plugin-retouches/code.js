// Plugin Figma d'auto-retouche pour le fichier ECO (Hmd267VTx65G8cuegHRfe6)
// Corrige automatiquement :
//  1. Les débordements de texte sur "Bac endommagé" & "Dépôt sauvage"
//  2. La suppression des mentions brouillon ("Photographie illustrative issue du dossier projet")
//  3. Le remplacement des mentions "hors ligne" par "Repli USSD *123# (connexion requise pour alertes)"

async function run() {
  await figma.loadAllPagesAsync();
  let fixedOverflow = 0;
  let fixedDraft = 0;
  let fixedOffline = 0;

  const textNodes = figma.root.findAllWithCriteria({ types: ['TEXT'] });

  for (const node of textNodes) {
    const txt = node.characters || '';
    const low = txt.toLowerCase();

    // Charger la police avant toute modification
    const loadNodeFonts = async () => {
      const len = node.characters.length;
      if (len === 0) return;
      const fonts = node.getRangeAllFontNames(0, len);
      for (const f of fonts) {
        await figma.loadFontAsync(f);
      }
    };

    // 1. Corriger débordement "Bac endommagé" et "Dépôt sauvage"
    if (txt.trim() === 'Bac endommagé' || txt.trim() === 'Dépôt sauvage') {
      await loadNodeFonts();
      if (typeof node.fontSize === 'number' && node.fontSize > 13) {
        node.fontSize = 13;
      }
      node.textAutoResize = 'HEIGHT';
      fixedOverflow++;
    }

    // 2. Masquer la mention brouillon sous la bannière Marketplace
    if (low.includes('photographie illustrative issue du dossier projet')) {
      node.visible = false;
      fixedDraft++;
    }

    // 3. Remplacer les mentions "hors ligne" par la formulation technique validée
    if (low.includes('tester le mode hors ligne')) {
      await loadNodeFonts();
      node.characters = 'Tester le repli USSD (*123#)';
      fixedOffline++;
    } else if (low.includes('vous êtes hors ligne')) {
      await loadNodeFonts();
      node.characters = 'Connexion requise · Utilisez USSD *123#';
      fixedOffline++;
    } else if (txt.trim() === 'Mode hors ligne') {
      await loadNodeFonts();
      node.characters = 'Synchronisation & Repli USSD';
      fixedOffline++;
    } else if (low.includes('hors ligne · en attente de synchronisation')) {
      await loadNodeFonts();
      node.characters = 'Synchro en attente · Connexion requise pour alertes';
      fixedOffline++;
    }
  }

  figma.notify(
    `Éco-Responsable : ${fixedOverflow} débordements corrigés, ${fixedDraft} mentions brouillon masquées, ${fixedOffline} libellés USSD/synchro mis à jour !`,
    { timeout: 6000 }
  );
  figma.closePlugin();
}

run().catch((err) => {
  figma.notify('Erreur plugin : ' + String(err), { error: true });
  figma.closePlugin();
});
