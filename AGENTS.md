# AURA Vault Instructions

These instructions are for Codex and other assistants working in the AURA Obsidian vault for the SICMA21 robotic training cell. Use the repository root as the vault root.

## Computer use

- Use direct workspace file operations for vault work. Control the user's desktop, browser, or apps only when it is essential to complete the task and the user has explicitly approved that specific use in advance. Explain why access is necessary and wait for approval before opening or interacting with an app, including Obsidian.

## Language and editing

- Use English for assistant communication, instructions, and new working notes. Use Spanish for reports and deliverables. Follow any language the user specifies, and preserve the language of existing notes when editing them.
- Write UTF-8 Markdown with descriptive headings and relative links. Preserve the exact spelling of filenames, equipment models, and document titles. Use `- [ ]` for open tasks and include the page or section when citing a PDF.
- When the user asks for an informe, reporte, or report in this vault, write it in Markdown using [Plantilla de informes](Plantillas/Plantilla%20de%20informes.md) unless they specify another format or structure. Fill in the applicable fields from available evidence, remove drafting guidance and unused examples, and update the index to match the finished report.

## Where to work

- Start with `AURA 1.0/Index.md` for the original cell and `AURA 1.0/Resumen del Proyecto V1.0.md` for the thesis summary. Within `AURA 1.0/TESIS - SICMA21/`, use `5. Documentacion Final/` for the final thesis and drawings and `Anexo/` for supporting and historical material.
- Use `Proyecto Aura.md` for the follow-up project's scope and phases and `AURA 2.0/Índice AURA 2.0.md` to navigate its folders. Record current work and outcomes in `AURA 2.0/Tareas.md`. For hardware work, record what was checked, what was observed, and what remains unverified.
- Ask the user before renaming or moving any note in `AURA 1.0/`, including moves out of that folder. Preserve original CAD and thesis files and label revised copies with their version or date.
- For authorized moves and renames, check links and embeds that point to or live in the affected notes. Update them as needed and keep the relevant index current when adding or moving reference material.
- Vault settings live in `.obsidian/`. Editor and agent skills live in `.agents/skills/` and `copilot/skills/`.

## Verification

- List project notes from the root with `rg --files -g '*.md' 'AURA 1.0' 'AURA 2.0'`. The vault has no build step or automated test suite. Check changed Markdown and resolve new or updated links directly from the workspace. Follow the computer-use rule above if an in-app check is essential. Report any required checks you could not complete.
- If submitting through Git, use a short imperative commit subject that names the affected area. In a pull request, summarize the change, identify the updated files, report verification, and link the related task when available.
