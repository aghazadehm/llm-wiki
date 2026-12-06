---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - tooling
  - evaluation
aliases:
  - Maintainability Sensors
  - Coding Agent Sensors
  - Computational Sensors
  - Inferential Sensors
---

# Maintainability Sensors

**Maintainability Sensors** are computational and inferential feedback mechanisms that observe agent-generated code and provide self-correction signals. They are the "feedback" half of the harness engineering cybernetic loop, running during coding sessions, in CI pipelines, on schedules, and in production.

## Sensor Taxonomy

| Category | Computational (Deterministic) | Inferential (LLM-based) |
|----------|------------------------------|-------------------------|
| **File/Function Level** | ESLint, type checker, cyclomatic complexity, max lines/args | Semantic duplication detection, over-engineering judgment |
| **Cross-Module** | dependency-cruiser (layer rules), coupling metrics | AI modularity review (Vlad Khononov's Modularity Skills) |
| **Regression** | Test suite, mutation testing (Stryker), coverage | — |
| **Security** | GitLeaks, Semgrep (SAST) | Security review prompts (AppSec checklist) |
| **Drift** | Dependency freshness, dead code detection | Data handling review, architecture drift review |
| **Architecture** | ArchUnit (structural tests) | Architecture fitness skills, performance skills |

## Computational Sensors: Static Analysis

### Basic Linting (ESLint)
**Low-hanging fruit for AI failure modes:**
- Max function arguments
- File length
- Function length
- Cyclomatic complexity

*Not in default presets — must configure explicitly for AI usage.*

**Self-correction guidance in lint messages:**
```javascript
// Custom ESLint formatter for no-explicit-any
"We want things typed to make errors easier to avoid, especially for key concepts.
But we also want to avoid cluttering with unnecessary types. Make a judgment call.
If you choose not to introduce a type, suppress with:
// eslint-disable-next-line @typescript-eslint/no-explicit-any -- (give reason why)"
```

**Threshold management:** Allow agents to slightly increase thresholds (e.g., max lines) with guidance that increase should be the exception. Preserves constraints without binary suppress-or-comply.

### Dependency Rules (dependency-cruiser)
Enforce layered architecture via import rules:
```json
{
  "name": "clients-no-services",
  "comment": "API clients must not depend on orchestration layer above them. [Layers: routes -> services -> clients + domain]",
  "severity": "error",
  "from": { "path": "^server/clients/", "pathNot": "^/__tests__/" },
  "to": { "path": "^server/services/" }
}
```
**Self-correction guidance in error messages:** Recap the layering concept so agent understands the "why."

### Coupling Metrics
Extract incoming/outgoing imports per file via TypeScript compiler API. Provide:
- **Human view**: DSM visualizations, dependency graphs
- **Agent view**: CLI with token-efficient summaries grounded in actual data

*Observation*: Raw coupling data is noisy without semantic interpretation. LLM-led analysis grounded in deterministic tool output works better than either alone.

### Mutation Testing (Stryker)
**Crucial for AI-generated test suites.** Coverage ≠ effectiveness.

Example: `mappers.ts` with 100% statement coverage, 75% branch coverage — but 13 mutation survivors (no unit tests, only acceptance test execution).

**Agent-friendly querying:**
```python
# query_stryker.py -- query mutation JSON from CLI
python query_stryker.py report.json summary           # Overall health
python query_stryker.py report.json files --top 10    # Worst files first
python query_stryker.py report.json files --changed   # Only changed files
python query_stryker.py report.json hotspots --file X # Zoom into file
```

## Inferential Sensors: LLM-Based Reviews

### AI Modularity Review (Modularity Skills)
Vlad Khononov's Modularity Skills with strong prompting:
- Finds semantic duplication (e.g., 3 nearly identical route files)
- Detects inconsistent patterns (e.g., 3rd page reimplements backend calling differently)
- Identifies parameter spreading (40+ files changed for date range modification)
- Finds misplaced responsibilities (auth code in factory)
- **Better at interpreting "acceptable hubs"** than raw coupling data

**Key insight**: Run multiple times — second run surfaced issues first missed.

### Security & Data Handling Reviews
Prompt-derived from checklists:
- "No user names should ever be sent to web frontend"
- AppSec checklist for internal applications

### Dependency Freshness
Script gets library age/activity → AI creates upgrade/deprecation report.

## Sensor Integration Patterns

### Sidecar Architecture
A CLI "sidecar" runs sensors continuously and provides:
- **Human view**: Dashboard with sensor status, trends, history
- **Agent view**: Token-efficient summary with self-correction guidance

```yaml
# sensors config
global_guidance: "Follow scouting rule: check sensors before wrapping up"
sensors:
  - name: eslint
    command: npx eslint --format json .
    parser: eslint_json_parser
  - name: dependency-cruiser
    command: npx depcruise --validate .
    parser: depcruise_parser
```

**Agent summary format:**
```
Stylelint: 0 issues (Worse than snapshot)
Structure: 1 violation — clients-no-services (below target threshold of 0)
Typecheck: Clean
```

### Harness Integration: Getting Agents to Check Sensors

| Method | Reliability | Notes |
|--------|-------------|-------|
| **Guide (AGENTS.md/Skill)** | Low | Easy but unreliable; agents forget |
| **Hooks** | Medium | After every file edit? May distract |
| **Git hooks (pre-commit)** | High | Forces check before commit |
| **Custom extension** | High | Pi extension: asks user on startup, shows status in status line |

## Sensor Effectiveness Metrics

Log sensor state history to answer:
- **Trend down** → guides/models improving
- **Never fails** → sensor unnecessary
- **Frequently fails** → improve guides there
- **Always green** → suspicious (not catching anything)
- **Always red** → too sensitive or code quality low

## Key Takeaways

1. **Computational sensors impress at file/function level** — cheap, deterministic, actionable
2. **Cross-file concerns need semantic interpretation** — raw coupling data too noisy; inferential sensors (Modularity Skills) work well
3. **Mutation testing is crucial** when AI generates tests — catches false confidence from acceptance-test-only coverage
4. **Self-correction guidance in sensor output** is a force multiplier — custom lint messages with "positive prompt injection"
5. **Token-efficient agent summaries** matter — sidecar parses verbose tool output into concise guidance
6. **Harness integration is the gap** — getting agents to actually check sensors reliably requires hooks/extensions, not just guides
7. **Sandboxability** — sensor tooling must run in agent sandboxes (registry distribution)

## Related Concepts

- [[Harness Engineering]] — the cybernetic framework (feedforward/feedback)
- [[Agent Harness]] — the infrastructure sensors integrate into
- [[Verifiers and MCP]] — computational sensors exposed via MCP
- [[LLM Judge Hooks]] — inferential sensors as LLM judges
- [[Maturity Pyramid]] — sensor sophistication as maturity indicator
- [[Context Engineering]] — sensors manage context quality

## My Understanding

Maintainability sensors transform "trust but verify" into "verify continuously with signals the agent can act on." The computational/inferential distinction is crucial: deterministic sensors for structural hygiene, LLM-based sensors for semantic judgment. The sidecar pattern (parsing verbose tool output into token-efficient, guidance-enriched summaries) is a practical harness engineering pattern worth adopting.

## Sources

- Martin Fowler / Birgitta Böckeler, [Maintainability Sensors for Coding Agents](https://martinfowler.com/articles/sensors-for-coding-agents.html), 2026.
- Martin Fowler / Birgitta Böckeler, [Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html), 2026.
- Stryker Mutator, [Mutation Testing](https://stryker-mutator.io/), 2026.
- dependency-cruiser, [GitHub](https://github.com/sverweij/dependency-cruiser), 2026.
- Vlad Khononov, [Modularity Skills](https://github.com/vladikk/modularity), 2026.