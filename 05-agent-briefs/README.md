# Dedicated ProPlay agent briefs

These are reusable operating briefs for focused AI work in this chat or a future project session. Three research agents were actually used for the first dossier: competitor research, UK legal issues, and commercial/role research. The files below define continuing roles; they are not installed services, scheduled monitors or autonomous background workers.

Ask the assistant: “Use the ProPlay [role] brief to [specific task], update the relevant files inside ProPlay and explain what changed.” The assistant should read `ProPlay/AGENTS.md`, the project context and that role's brief. It can use a bounded subagent where useful and authorised. Re-check current public facts and preserve unresolved private facts.

| Role | Brief | Use when |
|---|---|---|
| Research coordinator | research-coordinator.md | New information changes the overall decision; consolidate evidence without inventing consensus |
| Competitor researcher | competitor-researcher.md | Compare a specific feature, audience, store offer or commercial mechanism |
| Product strategist | product-strategist.md | Choose next experiment, update backlog/roadmap or analyse cohort evidence |
| Product/UX auditor | product-ux-auditor.md | Review new screens or a testable build and produce evidence-linked findings |
| UK compliance researcher | uk-compliance-researcher.md | Check current public law/policy or prepare a targeted adviser pack |
| Commercial adviser | commercial-adviser.md | Prepare role scope, price options, economics or equity questions |
| Growth/community planner | growth-community-planner.md | Plan a bounded original-content/pilot experiment with an owner and measurement |

Every assignment specifies the decision to change, input files, expected output path, source cutoff, constraints and completion condition. Avoid a vague “research everything” task. Agents should not overwrite one another's documents concurrently. The coordinator integrates and checks recommendations against the founder's constraints.

## Shared completion contract

Deliver a useful decision, supporting evidence, uncertainties, alternatives, next experiment and a list of changed files. Report access failures. Facts need supporting sources; proposed thresholds and numerical scenarios need explicit labels. Work should be concise enough to use but detailed enough to review. Do not use generic startup advice as a substitute for the actual project evidence.
