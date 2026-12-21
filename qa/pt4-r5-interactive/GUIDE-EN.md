# Experiment with the TGCV Integrated Demonstrator

Start the site with the [WSL guide](WSL.md) and open **Experiment**. Choose **Open Diamond**, **Explore the clinical case**, or **Create a case**. **Recover a case or package** opens a saved session or lets you review a JSON file. [Entry screenshot](evidencia/M4/capturas/guia-en-entrada.png)

**Guided** gives you the case activity and its interpretation alongside the workspace. **Free** keeps the instruments available and lets you open help when you need it. The three detail levels progressively reveal representations, evidence and identifiers. You can change modes or instruments while keeping the active case.

## Diamond · From intervention to synthetic outcome

1. Open Diamond and choose **Try A → C** to switch to Experiment. The reference has A → C disabled. **Change A → C** opens the preview from the variant heading or graph edge. Use **State in the variant** to choose the condition. Enabling the transition raises the reachable states from 3 to 4 and paths to D from 1 to 2. **Cancel** keeps the reference and returns focus. **Create variant** saves an independent revision. [Preview screenshot](evidencia/M4/capturas/guia-en-diamond-previa.png)
2. In **Explore**, set A as the origin and D as the target. Look at local accessibility, reachability and candidate paths. Local accessibility describes transitions enabled from the current origin. Reachability and bounded path enumeration answer different questions. Send A → C → D to **Realize** to prepare the sequence for review.
3. In **Realize**, simulate A → C → D in both scenarios. The first step blocks in the reference and C → D remains unexecuted. In the variant the trace reaches D. Simulate A → B → D as a control. In **Assess value**, review the synthetic outcome populated from the current trace. The unit identifies what was measured. Source, date and scenario identify its provenance. Context and uncertainty qualify its interpretation. Confirm when you are ready to record it.

## CLINIC-001 · Evidence, decisions and learning

Open the clinical example. ALIGN introduces the purpose and safeguards. SENSE presents H1–H6 as hypotheses to investigate. CONNECT links to the VSM and its five views. Use **Fit**, **Zoom in** and the structured list to inspect nodes and relationships. [Model screenshot](evidencia/M4/capturas/guia-en-modelizar.png)

In DESIGN and DECIDE, compare O0–O4 by criterion. Open an observation to read its unit, context, observer, rationale and limits. A5 includes contradictory evidence. The matrix labels missing observations explicitly. Use the decision editor to record the judgment, alternative or abstention. [Evaluate screenshot](evidencia/M4/capturas/guia-en-evaluar.png)

In ACT, review A7 for scope, responsibilities, actions, resources, dependencies, safeguards and conditions. Authorization remains pending in the fictional case. In LEARN, compare delays (56/200 → 36/200, −10 pp), priority quality (48/50 → 48/50, 0 pp, assumed denominator) and returns (30/200 → 24/200, −3 pp). The four-week windows are fictional. Workload, coverage and equity have insufficient evidence. The example supports practice in assessing outcomes while leaving causation, effectiveness and overall value open. [Assess value screenshot](evidencia/M4/capturas/guia-en-valorar.png)

Open draft A8 and record your assessment, outstanding questions and proposed next action. Use **Case records** to consult A1–A8 and A5. Close the record and return to SENSE with the history intact.

## Your own case · Build and recover

Enter a case name to open the empty workspace. Add two actors with descriptive names, then add a relationship by choosing its origin, destination and type. Select it from the graph or structured list, check its identity and edit it. [Case creation screenshot](evidencia/M4/capturas/guia-en-caso-propio.png)

Use **Session** to inspect the revision, export, or switch cases. From the entry screen, **Recover a case or package** lets you choose a local copy or review a file. Review the summary before confirming import. The invalid-file diagnosis preserves the active case. An inspection package exposes its recorded data. A verified replay records the available reproduction checks. Example cases and their copies keep separate case records.
