---
name: trident-manuscript
description: "Revise or build the Trident LaTeX manuscripts while preserving author format, bibliography alignment and existing build checks."
---

# Manuscript revision

Resolve the requested manuscript owner and read its current `AGENTS.md` and build
entry point. An external reference's default manuscript does not change the task.

- For engineering drafting or material prose revision, read and apply the
  [engineering-writing rules](../trident-writing/references/engineering-writing.md),
  including the nine-question review. This applies to all LaTeX reports; a
  compile-only task does not require prose changes.
- Edit the active source, not an archived staged copy. Preserve the author's
  current structure and format from its latest instructions, not an old template.
- Preserve citation keys and source evidence. Use the owner's bibliography tool
  for numbering; align its Markdown companion if the compiled order changes.
- Prefer the existing build script and a separate output directory. On TACC,
  load `module load texlive/2023` in the build shell if needed; report the actual
  compiler version rather than inferring it from the module name.
- Check compiler exit status, undefined citations/references and overfull boxes
  in text logs. A PDF build does not authorize viewing its pages.
- Use existing numerical transcription/equation checks only when the changed
  content affects them. Do not rebuild or rerun unrelated studies for an agent
  instruction, link or ordinary Markdown-only edit.

Explain the engineering question before the mathematics or figure. Define terms
and state what the reader should conclude, what the evidence establishes and what
remains unresolved. If an explanation did not land, supply the missing context
and a small labeled example rather than repeat the same jargon or reduce precision.
Keep constructed examples distinct from measured or simulated results.

Put detailed source audits and coordination in the owner's existing support
records. Rendered committee text stays brief. No invented results, silent changes
to property laws, new experiments or unrequested journal-submission procedures.

For argument/prose revision, use the relevant branch of the
[writing guide](../trident-writing/WRITING_SKILLS.md). Compile-only work does not
need the writing tree. Keep citation support and author-feedback records with
the existing manuscript owner.
