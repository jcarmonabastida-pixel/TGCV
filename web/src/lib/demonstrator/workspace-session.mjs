const key = 'tgcv-integrated-workspace-v1';
const legacyKey = 'tgcv-integrated-interaction';

export function workspaceSession(getStorage) {
  const cases = new Map();
  try {
    const storage = getStorage();
    const versioned = storage.getItem(key);
    if (versioned) {
      for (const [id, entry] of Object.entries(JSON.parse(versioned))) cases.set(id, entry);
    } else {
      const legacy = JSON.parse(storage.getItem(legacyKey));
      if (legacy?.caseId && legacy.interaction) {
        cases.set(legacy.caseId, { interaction: legacy.interaction });
      }
    }
  } catch {
    // The workspace remains usable when session storage is disabled.
  }

  function update(caseId, patch) {
    cases.set(caseId, { ...cases.get(caseId), ...patch });
    try {
      getStorage().setItem(key, JSON.stringify(Object.fromEntries(cases)));
    } catch {
      // Preserve the draft in this page when tab storage is unavailable or full.
    }
  }

  const documentKey = ({ cycle, code, locale }) => [cycle, code, locale].join(':');
  return {
    interaction: (caseId) => cases.get(caseId)?.interaction,
    saveInteraction(caseId, interaction) {
      if (cases.get(caseId)?.interaction !== interaction) update(caseId, { interaction });
    },
    draft: (caseId, document) => cases.get(caseId)?.drafts?.[documentKey(document)],
    saveDraft(caseId, document, draft) {
      const drafts = { ...cases.get(caseId)?.drafts };
      if (draft) drafts[documentKey(document)] = draft;
      else delete drafts[documentKey(document)];
      update(caseId, { drafts });
    },
  };
}

export function restorableInteraction(state, interaction) {
  if (
    !state ||
    !interaction ||
    !['free', 'guided'].includes(interaction.mode) ||
    !['essential', 'expanded', 'detail'].includes(interaction.depth)
  )
    return null;

  const scenarioExists = (id) => state.model?.scenarios.some((scenario) => scenario.id === id);
  return {
    ...interaction,
    scenario: scenarioExists(interaction.scenario) ? interaction.scenario : 'baseline',
    referenceId: scenarioExists(interaction.referenceId) ? interaction.referenceId : null,
    referenceCase: scenarioExists(interaction.referenceId) ? state.id : null,
  };
}
