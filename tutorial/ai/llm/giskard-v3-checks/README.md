# Giskard v3 Checks

This tutorial shows how to test a multi-turn AI agent in Python with [Giskard v3](https://github.com/Giskard-AI/giskard-oss), on a time-travel booking bot straight out of *Back to the Future*.

## What?

Giskard v3 is a full rewrite of Giskard, the open-source library for testing AI agents, split into small packages. **Giskard Checks** is its base package, installed by default. It lets you write **evals**: tests for non-deterministic outputs, where the same input can give different valid answers. Instead of comparing the output to one expected answer, an eval checks a behaviour, in one of two ways (as named by Chip Huyen in *AI Engineering*):
- **Exact evaluation**: plain code gives the verdict, with no LLM (`Equals`, `StringMatching`, `RegexMatching`, or your own function with `from_fn`).
- **AI as a judge**: an LLM checks a rule written in plain English, for behaviours too fuzzy for code (`Conformity`, `LLMJudge`, `Groundedness`).

The script uses both, through 5 building blocks:
- **Target**: the agent you test. A Python function that takes the user's message and returns the agent's reply. It can also take the trace (below) to read the earlier turns.
- **Scenario**: a conversation, built turn by turn with `.interact(...)`.
- **Trace**: the conversation so far, a list of interactions (`inputs` + `outputs`). `trace.last` is the latest one.
- **Check**: an assertion on the trace, added with `.check(...)`. By default, it reads `trace.last.outputs`.
- **Suite**: scenarios run together against one target, with a report and a pass rate.

> [!NOTE]
> Giskard v2 (`giskard.scan(giskard.Model(...))`, RAGET) is a different, unmaintained API: its snippets won't work here.

## How to use the tutorial?

- Script

## Requirements

- [uv](https://docs.astral.sh/uv/) or [mise](https://mise.jdx.dev).

> [!IMPORTANT]
> You'll need an `ANTHROPIC_API_KEY` environment variable for the LLM judge. Giskard sends optional anonymous usage analytics (no prompts or outputs). To opt out, set `DO_NOT_TRACK=1`.

## Installation

If you have mise installed, you can install uv with the following:
```zsh
mise install
```

Once uv available, run the following command to install dependencies:
```zsh
uv sync
```

Finally, activate the virtual environment:
```zsh
source .venv/bin/activate
```

## Usage

Everything is well explained in the [`agent_evals.py`](https://github.com/pabroux/mini-code-tutorials/blob/main/tutorial/ai/llm/giskard-v3-checks/src/agent_evals.py) script, in the `src` folder.

To test, run the script directly:
```zsh
python src/agent_evals.py
```

Or, without activating the virtual environment:
```zsh
uv run src/agent_evals.py
```

The trip to 1955 passes. The sports almanac one fails: the bot helps Biff, and the LLM judge catches it.
```
Summary: 2 total, 1 passed, 1 failed | Pass Rate: 50.0%
```

## Resources

- [Giskard OSS](https://github.com/Giskard-AI/giskard-oss) by Giskard
- [Giskard Checks documentation](https://docs.giskard.ai/oss/checks) by Giskard
- [AI Engineering](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) by Chip Huyen
- [Giskard v3 announcement](https://github.com/orgs/Giskard-AI/discussions/2250) by Giskard
