# Template: Developer Agent

> Build, test, and review code with purpose-built development skills

**Version**: v3.40.2 | **Archetype**: Developer | **Skills**: 42 installed; 29 required universal

---

## Why Developer?

The Developer archetype brings **software engineering expertise** to your AI coding workflow. Unlike generic coding assistants, developer agents understand:

- **Test-driven development** — Run tests, interpret results, suggest fixes
- **Code quality standards** — Lint code with project-aware configuration
- **Review discipline** — Structured PR reviews with categorized feedback

**Domain knowledge that compounds**: Developer agents build persistent expertise in your codebase — project conventions, common failure patterns, test strategies, and architectural decisions. Unlike tools that start fresh each session, your agent accumulates context that makes each code review sharper, each test run more targeted, and each fix more informed.

**For evaluators**: If your team needs an AI that understands the full development lifecycle — not just code generation — the Developer archetype provides specialized skills for building, testing, and maintaining quality code.

---

## Skills

Developer agents come with **3 archetype-specific skills** plus the universal AGET skills.

### Archetype Skills

| Skill | Description |
|-------|-------------|
| **aget-run-tests** | Execute test suites (pytest, jest, go test) with auto-detection. Reports pass/fail counts, captures failures with locations, suggests next steps. |
| **aget-lint-code** | Run linting with project configuration (ruff, eslint, golangci-lint). Categorizes issues by severity, identifies auto-fixable problems. |
| **aget-review-pr** | Review pull requests for quality and standards. Produces structured feedback: blocking issues, suggestions, nitpicks, and praise. |

### Universal Skills

All AGET agents include session management, knowledge capture, and health monitoring:

- `aget-wake-up` / `aget-wind-down` — Session lifecycle
- `aget-create-project` / `aget-review-project` — Project management
- `aget-record-lesson` / `aget-record-observation` — Learning capture
- `aget-check-health` / `aget-check-kb` / `aget-check-evolution` — Health monitoring
- `aget-propose-skill` / `aget-create-skill` — Skill development
- `aget-save-state` / `aget-file-issue` — State and issue management

---

## Ontology

Developer agents use a **formal vocabulary** of 10 concepts organized into 4 clusters:

| Cluster | Concepts |
|---------|----------|
| **Code Management** | Code, Code_Change |
| **Testing** | Test, Unit_Test, Integration_Test, Test_Result |
| **Build Management** | Build, Dependency |
| **Code Review** | Pull_Request, Code_Review |

This vocabulary enables precise communication about development artifacts and processes.

See: [`ontology/ONTOLOGY_developer.yaml`](ontology/ONTOLOGY_developer.yaml)

---

## Quick Start

Once, a Python environment with the two packages the checks need:

```bash
python3 -m venv ~/.venvs/aget
source ~/.venvs/aget/bin/activate
python3 -m pip install pytest pyyaml
```

In every new terminal window, run the `source` line again first.

Fetch the template:

```bash
git clone https://github.com/aget-framework/template-developer-aget.git my-dev-agent
cd my-dev-agent
```

In `.aget/version.json`, change `"agent_name"` to `"my-dev-agent"` and keep every other line: the tests check them. Then test it:

```bash
python3 -m pytest tests/ -v
```

All tests should pass. Open your CLI agent from this same window and say "wake up".

### Try the Skills

In your CLI agent:

- `/aget-run-tests`: Execute project tests
- `/aget-lint-code`: Check code quality
- `/aget-review-pr 42`: Review PR #42

---

## What Makes Developer Different

| Aspect | Generic Coding AI | Developer Agent |
|--------|-------------------|-----------------|
| **Test execution** | Basic pytest run | Framework detection, failure analysis, suggested fixes |
| **Linting** | Single tool | Project-aware configuration precedence |
| **PR review** | Line-by-line comments | Structured review with blocking/suggestion/nitpick categories |
| **Vocabulary** | Informal | Formal ontology (Code_Change, Test_Result, Pull_Request) |
| **Domain memory** | Starts fresh each session | Accumulates codebase expertise over time |

---

## .claude/ Directory

| Directory | Purpose | Owner |
|-----------|---------|-------|
| `.claude/skills/` | Slash command definitions | Framework + Agent |
| `.claude/agents/` | Subagent definitions | Agent |
| `.claude/rules/` | Path-scoped context rules | Agent |

Skills are provided by the template. Agents and rules directories are scaffolded for your customization.

---

## Framework Specification

| Attribute | Value |
|-----------|-------|
| **Framework** | [AGET v3.40.2](https://github.com/aget-framework/aget) |
| **Archetype** | Developer |
| **Skills** | 42 installed (29 required universal + 13 additional); see `.claude/skills/` |
| **Ontology** | 10 concepts, 4 clusters |
| **License** | Apache 2.0 |

---

## Learn More

- **[AGET Framework](https://github.com/aget-framework/aget)** — Core framework documentation
- **[Archetype Guide](https://github.com/aget-framework/aget/blob/main/docs/GETTING_STARTED.md)** — All 12 archetypes explained
- **[Getting Started](https://github.com/aget-framework/aget/blob/main/docs/GETTING_STARTED.md)** — Full onboarding guide

---

## Related Archetypes

| Archetype | Best For |
|-----------|----------|
| **[Worker](https://github.com/aget-framework/template-worker-aget)** | Task execution with progress reporting |
| **[Reviewer](https://github.com/aget-framework/template-reviewer-aget)** | Quality assurance and feedback |
| **[Architect](https://github.com/aget-framework/template-architect-aget)** | System design and tradeoff analysis |

---

**AGET Framework** | Apache 2.0 | [Issues](https://github.com/aget-framework/aget/issues)

AGET version: 3.40.2
