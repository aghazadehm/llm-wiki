---
type: concept
status: draft
tags:
  - llm
  - architecture
  - agents
  - evaluation
aliases:
  - LLM Judge
  - Judge Hooks
  - LLM Judge Hooks
---

# LLM Judge Hooks

**LLM Judge Hooks** are evaluation callbacks that use an LLM (often a different model) to assess agent output quality. They sit at the end of the verifier pipeline, catching semantic failures that schema and execution verifiers miss.

## Why LLM Judges?

| Verifier Tier | Catches | Misses |
|---------------|---------|--------|
| Schema | Malformed JSON, missing fields | Semantic correctness, style |
| Build/Test | Compile errors, test failures | Design quality, maintainability |
| Lint/Static Analysis | Style violations, anti-patterns | Intent alignment, completeness |
| **LLM Judge** | **All of the above, holistically** | **Cost, latency, non-determinism** |

The LLM judge is the "court of last resort" — expensive but comprehensive.

## Judge Hook Architecture

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol
import asyncio

@dataclass
class JudgeInput:
    task: TaskFormulation
    agent_output: AgentOutput
    verification_context: VerificationContext  # build logs, test results, diffs
    rubric: JudgeRubric

@dataclass
class JudgeResult:
    passed: bool
    score: float  # 0.0 - 1.0
    reasoning: str
    failure_mode: FailureMode | None
    suggested_fix: str | None

class JudgeRubric:
    def __init__(self, criteria: list[JudgeCriterion]):
        self.criteria = criteria

@dataclass
class JudgeCriterion:
    name: str
    description: str
    weight: float
    threshold: float  # minimum score for this criterion

class LLMJudge(Protocol):
    async def judge(self, input: JudgeInput) -> JudgeResult: ...

# Concrete implementation using a separate model
class SeparateModelJudge:
    def __init__(self, model: str = "claude-3-5-sonnet", rubric: JudgeRubric = DEFAULT_RUBRIC):
        self.model = model
        self.rubric = rubric
    
    async def judge(self, input: JudgeInput) -> JudgeResult:
        prompt = self._build_prompt(input)
        response = await self._call_model(prompt)
        return self._parse_response(response)
    
    def _build_prompt(self, input: JudgeInput) -> str:
        return f"""You are an expert code reviewer evaluating an AI agent's output.

TASK:
{input.task.task_statement}

SUCCESS CRITERIA:
{input.task.success_criteria}

AGENT OUTPUT:
{input.agent_output.summary}

FILES CHANGED:
{input.verification_context.diff}

BUILD/TEST RESULTS:
{input.verification_context.test_summary}

EVALUATE AGAINST THESE CRITERIA:
{self._format_rubric()}

Return JSON: {{"passed": bool, "score": float, "reasoning": str, "failure_mode": str|null, "suggested_fix": str|null}}"""

# Default rubric for coding agents
DEFAULT_RUBRIC = JudgeRubric(criteria=[
    JudgeCriterion("correctness", "Solves the stated problem", 0.30, 0.8),
    JudgeCriterion("code_quality", "Clean, maintainable, follows conventions", 0.20, 0.7),
    JudgeCriterion("test_coverage", "Adequate tests for new behavior", 0.15, 0.7),
    JudgeCriterion("intent_alignment", "Does what the user actually needs", 0.20, 0.8),
    JudgeCriterion("no_regressions", "Does not break existing behavior", 0.15, 0.9),
])
```

## Hook Integration Points

```python
class AgentLoop:
    def __init__(self, verifiers: list[Verifier], judge: LLMJudge | None = None):
        self.verifiers = verifiers
        self.judge = judge
    
    async def run(self, task: TaskFormulation) -> AgentResult:
        # ... agent execution ...
        raw_output = await self._execute_agent(task)
        
        # Fast verifiers
        for verifier in self.verifiers:
            if not await verifier.verify(task, raw_output):
                return AgentResult.Rejected(raw_output, verifier.failure_reason)
        
        # LLM Judge (optional, expensive)
        if self.judge:
            judge_result = await self.judge.judge(JudgeInput(
                task=task,
                agent_output=raw_output,
                verification_context=self._collect_context(),
                rubric=self.judge.rubric
            ))
            
            if not judge_result.passed:
                # Option 1: Reject and retry with judge feedback
                return await self._retry_with_feedback(task, raw_output, judge_result)
            
            # Option 2: Accept but log for observability
            self._log_judge_result(task, judge_result)
        
        return AgentResult.Accepted(raw_output)
```

## Judge Model Selection

| Scenario | Judge Model | Rationale |
|----------|-------------|-----------|
| **High-stakes** (prod code, security) | Frontier (Opus 4, GPT-4o, Sonnet 4) | Maximum reasoning, worth the cost |
| **Routine** (refactors, tests) | Mid-tier (Haiku, GPT-4o-mini) | 10x cheaper, sufficient for clear criteria |
| **High-volume** (CI gate) | Specialized small model | Fine-tuned on judge task, fixed latency |

## Failure Mode Taxonomy

| Failure Mode | Description | Retry Strategy |
|--------------|-------------|----------------|
| `INCOMPLETE` | Missing required functionality | Re-run with stricter task formulation |
| `HALLUCINATED` | Invented APIs, false claims | Add retrieval verifier, more few-shots |
| `STYLE_VIOLATION` | Violates team conventions | Add style verifier, more examples |
| `OVER_ENGINEERED` | Solves more than asked | Constrain task formulation, add "YAGNI" rule |
| `WRONG_APPROACH` | Technically works but wrong design | Improve intent engineering, add design review |

## Observability

```python
@dataclass
class JudgeMetrics:
    judge_model: str
    latency_ms: int
    input_tokens: int
    output_tokens: int
    score: float
    passed: bool
    failure_mode: str | None
    retry_count: int

# Log every judge call for:
# - Cost tracking (tokens × model pricing)
# - Calibration (judge score vs. human review)
# - Drift detection (score distribution over time)
# - Rubric tuning (which criteria correlate with production issues)
```

## Related Concepts

- [[04-verifiers-and-mcp|Verifiers and MCP]] — the pipeline LLM judge hooks into
- [[02-task-formulation|Task Formulation]] — defines the rubric criteria
- Intent Engineering — the "what to want" that judges evaluate
- Context Engineering — judges are the quality gate for context assembly
- Evaluation — broader discipline including offline benchmarks

## My Understanding

LLM judges are not a replacement for deterministic verifiers — they are the semantic tier that catches what code cannot. The key discipline: **use them sparingly, log everything, and calibrate against human review**. A judge that runs on every call is a cost center; a judge that runs on failures and samples is a quality sensor.

## Sources

- Sourcegraph, [Context Engineering for AI Agents: Complete 2026 Guide](https://sourcegraph.com/blog/context-engineering), 2026.
- SurePrompts, [Context Engineering Best Practices (2026): A 12-Point Checklist](https://sureprompts.com/blog/context-engineering-best-practices-2026), 2026.
- Anthropic, [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), 2024.
- LangChain, [LangSmith Evaluation](https://docs.smith.langchain.com/evaluation), 2024.