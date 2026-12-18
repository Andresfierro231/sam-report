# Plain, precise engineering writing

Author-adopted guidance from Dr. Cole’s December 7, 2026 proposal feedback.
Apply to future Trident engineering writing, including LaTeX reports, proposals,
appendices and captions. The document owner still controls scope and format.
Read this reference when drafting or materially revising engineering prose;
compile-only work does not require a prose review.

## Purposeful writing rule — default, high-priority author requirement

Apply this rule by default throughout drafting, revision and review. Treat it as a
high-priority writing requirement, not an optional check reserved for major rewrites.
It does not override scientific accuracy, source evidence or author-text protections.

Before drafting a paragraph, identify its central idea and why the reader needs
it at that point in the argument. Every sentence must develop that idea through
a claim, evidence, explanation, qualification or necessary transition. Check:

- What am I trying to convey with this paragraph?
- What purpose does this sentence serve?
- How does it build upon the preceding discussion?
- Why does the reader need this information here?

After a major rewrite, explicitly schedule and perform a separate purposeful-writing
review before delivery. State each paragraph's job in a short
working reverse outline, inspect how consecutive sentences connect, and revise
jumps, repetition, unsupported detours and material introduced before its need.
A connective word alone does not repair a missing logical step. Keep that working
analysis outside the rendered manuscript; report completion and remaining content
questions without claiming author approval. For small edits, apply the questions
locally rather than imposing a chapter-wide review ritual.

## Build the technical argument

Start with the engineering objective and the decision the work supports. Explain
why the selected physical problem matters, then introduce the apparatus as the
research setting. Describe which phenomena the apparatus represents; a shared
fluid or a diagram does not establish reactor applicability. For the dissertation,
the requested progression is MSR thermal-hydraulic prediction for real-time
feedback and support of control optimization → natural circulation → test loops
→ fast 1D prediction and closure dependence. That progression is specific to this
proposal, not a mandatory opening for every report or a new control objective.

For a reduced physical model, present conventional governing balances and define
states, inputs, outputs and units before describing enhancements. Explain what
information reduction removes and which terms need closure. Name the baseline
relation, original source, physical region, boundary conditions and applicability
range. Explain the suspected failure mechanism and the alternative’s added
capability. Reconcile notation with the relevant standard/code (SAM is recommended
for this proposal); do not silently change signs, meanings or symbols to match it.

Describe at least one comparison end to end: engineering question; baseline and
alternative; common geometry, properties and inputs; quantities used to develop
parameters; separate assessment conditions; output/error definitions; numerical
and reference uncertainty; and the rule for retaining a change. A proposal needs
concrete provisional choices, not results invented in the future tense. Supply
justified numerical bounds, tolerances, prediction horizon and runtime target
when they determine whether the proposed study can answer its question. Give
units, basis and what evidence would revise each provisional choice. A missing
research decision is an open decision to resolve, not a wording defect to hide.

Compare like quantities: model predictions with reference quantities, or
predictions from two closure models under common conditions. Distinguish fitted
reconstruction, separate-condition prediction, numerical checking and physical
assessment. Describe work in its actual completed, prepared or proposed state.
A held-out designation must respect prior use; keep the detailed case-use ledger
with the owner rather than burden the committee text with internal bookkeeping.

Use work sequence and result-dependent next actions rather than repeated aims.
An added state or closure should answer a named deficiency, with a test showing
whether the simpler treatment suffices. Explain uncertainty through its effect
on that decision. Initialization, state estimation and prediction costs must have
explicit inclusion rules when reporting a runtime target or result.

## Nine revision questions

Use these as a contextual postprocessing pass after correcting the argument.
Read paragraphs and equations together; keyword matches are review candidates,
not instructions for global replacement.

1. **Am I starting in the wrong place or interrupting the argument?** Lead with
   the engineering problem. Introduce concepts immediately before use. Definitions
   of RANS/LES, for example, belong with the expected CFD method and the reference
   quantities affected by turbulence treatment. Body text explains physical
   relevance; captions identify colors, symbols and panels.
2. **Am I making a simple action sound complicated?** Name actor, operation,
   object and purpose. Prefer “Run the model with the fitted resistance and check
   that it reproduces the calibration case” to “check inverse/forward meaning.”
   Say what software calculates or displays rather than “provides the connection
   through which” something happens. Retain detail needed to reproduce the action.
3. **Am I using awkward or imprecise technical terminology?** For prescribed
   heating/cooling inputs, prefer “predict the transient response” and “prediction
   error.” Review “forecast” in context; it can be appropriate for an operational
   prediction, quoted source or title. Use buoyancy head, pressure difference and
   pressure loss according to the equation: pressure differences can include
   gravity and momentum-flux changes as well as irreversible loss. Name heated
   steady runs or heater-step measurements, not unexplained “heated records.”
4. **Do my headings or claims read like taglines?** Headings name the content or
   operation: “One-dimensional governing equations and closure terms,” for
   example. Replace maxims with what is being integrated, solved or compared.
   Name the practical decision, such as comparing peak pipe temperatures and
   settling times for candidate heater settings.
5. **Am I repeating statements or saying something that adds little?** Keep a
   sentence if it adds a claim, evidence, explanation or necessary transition.
   After explaining buoyancy, locate the heated/cooled regions instead of
   defining natural circulation again. After describing a fiber profile, state
   the model profile and sampling used for comparison. Explain local versus bulk
   sensor temperature rather than the obvious fact that an immersed tip is inside.
6. **Am I promising to make technical decisions later?** Find phrases such as
   “will be fixed,” “a baseline relation,” “a stated requirement,” “target of
   seconds” and “refinement checks.” Resolve the underlying choice with a named
   relation, parameter range, output tolerance, refinement criterion or horizon
   and cost target, with evidence and units. Do not manufacture a choice for
   apparent specificity or present a provisional design value as measured fact.
7. **Does my phrasing change or obscure technical meaning?** Inputs are
   prescribed; responses are predicted. Define a resistance using its two
   temperatures, area, units and included layers before transferring it between
   models. An equivalent boundary is not automatically an identified inner film.
   Transported enthalpy is weighted by mass flux, including density; a temperature
   equivalent needs stated heat-capacity assumptions. Energy terms may all have
   units watts without all being heat transfer. Compare stabilized prediction
   intervals with corresponding local-sensitivity estimates, not sampling with
   a method. If a wording repair changes a calculation, use the owner’s equation
   and source checks rather than treating it as a copy edit.
8. **Am I carrying internal project or code language into the report?** Replace
   branch labels, “pinned,” “revision-qualified” and dated author instructions
   with selected properties, geometry, source ranges and engineering rationale.
   Explain implementation features physically: first axial mesh cell, or minimum
   multiplier of one, including their effect on the calculation. Preserve source
   hashes, code history and exact as-run details in linked model documentation;
   expose an implementation detail in the main text when it changes the result.
9. **Am I naming collaborators or internal tools instead of explaining work?**
   Describe protocol, data supplied, calculation, display and demonstration test.
   Name people/software when needed for actual credit, citation, responsibilities
   or an author-required acknowledgment. Do not erase attribution or invent a
   protocol citation. When named, use the author’s required honorifics, including
   Dr. Nick Luciano initially and Dr. Luciano thereafter. Planned experiments
   remain planned. Explain recorded-data replay before conditional live use.

## Put detail where it supports a choice

Keep equations and assumptions needed to understand the conventional formulation,
locate closures and judge the proposed comparisons. Put a property law or
necessary derivation beside the decision it affects in the main text. Detailed
property catalogs, configuration history and derivations of an existing model
normally belong in its documentation. Preserve their versioned sources and
verify the receiving owner/link before shortening the compiled appendix. Do not
move an unexplained result to an appendix as a substitute for explaining it.

## Finish with evidence, not a style score

Preserve annotated before-text and record each substantive comment’s disposition:
implemented location, already satisfied with evidence, decision still required,
or intentionally retained with reason. Review the actual changed passages for
meaning and reader progression. Apply the owner’s bibliography, equation, case,
build and publication checks as relevant. A successful compile, keyword scan or
skill validator does not establish scientific validity or reader understanding.

Source: [Dr. Cole’s original feedback](../../../../X.Reference/phD_goals/Feedback_historic/'26_dec_7_cole_Proposal_feedback.md).
The professor’s opening/appendix directions are direct feedback; his nine wording
categories include examples he identifies as ChatGPT-assisted. They guide editing,
not scientific verification. The author explicitly adopted the general principles
for future agent writing on December 7, 2026. Proposal-specific requested changes
are tracked separately in the dated Cole revision plan under `X.Reference/phD_goals/`.
