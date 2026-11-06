# Gemma 4 Autonomous Coding Agent

An autonomous, multi-agent software engineering system designed for repository-level issue investigation, root-cause analysis, code modification, testing, and verified patch submission using Google's Gemma 4 models.

## Project Overview

This project is designed for the **Gemma 4 Developer Agent Competition 2026**.

The agent follows a structured software engineering workflow:

1. Understand the problem statement.
2. Explore the repository and identify relevant files.
3. Investigate dependencies and trace the root cause.
4. Implement a minimal and reliable fix.
5. Identify and execute relevant tests.
6. Review the changes and verify the final patch.
7. Submit the verified patch.

The system uses declarative YAML agent configurations, specialized prompts, and the competition-provided tools.

## Architecture

The system consists of three specialized agents.

### 1. Root Coding Agent

The root agent coordinates the complete software engineering workflow.

Responsibilities:
- Understand repository issues and requirements.
- Coordinate code investigation.
- Implement fixes using the available editing tools.
- Execute tests and inspect results.
- Verify changes before patch submission.

### 2. Code Analyzer Agent

A read-only investigation specialist registered through `AgentTool`.

Responsibilities:
- Explore repository structure.
- Identify relevant source files.
- Trace code dependencies.
- Investigate potential root causes.
- Return focused findings to the root agent.

The analyzer uses `skip_summarization: true` to preserve detailed investigation context.

### 3. Testing Agent

A read-only testing specialist registered as a sub-agent.

Responsibilities:
- Review code changes.
- Identify relevant test cases.
- Analyze edge cases.
- Identify possible regressions.
- Recommend additional testing.

The root agent remains responsible for executing tests.

## Agent Workflow

```text
       Problem Description
               |
               v
        Root Coding Agent
               |
               v
        Code Investigation
               |
               v
         Code Analyzer
               |
               v
         Root Cause Found
               |
               v
        Minimal Code Fix
               |
               v
         Testing Agent
               |
               v
        Test Recommendations
               |
               v
        Root Agent Executes
              Tests
               |
               v
        Review Final Changes
               |
               v
         Submit Verified Patch
```

## Model Configuration

Current configured model:

`gemma-4-e4b-it-qat-w4a16-ct`

The root agent and both specialized agents use the same base model.

The configuration includes:

- Thinking budget: 4096
- Include thoughts: enabled
- Maximum output tokens: 16384

The E4B model is selected as the current development configuration. The competition also documents other supported Gemma 4 model variants.

## Project Structure

```text
gemma4-autonomous-coding-agent/
│
├── agent.yaml
├── eval_config.yaml
├── .gitignore
│
├── prompts/
│   ├── system.md
│   ├── analyzer.md
│   └── tester.md
│
├── sub_agents/
│   ├── code_analyzer.yaml
│   └── tester.yaml
│
├── scripts/
│   └── validate_config.py
│
├── configs/
├── data/
├── docs/
├── evaluation/
└── experiments/
```

## Competition Tools

The configuration uses the competition-provided tools:

- `run_command`
- `submit_patch`
- `get_status`
- `read_file`
- `edit_file`
- `write_file`
- `get_code_neighbors`
- `search_similar_code`
- `get_code_subgraph`

These tools support repository exploration, code editing, testing, dependency investigation, and patch submission.

## Local Configuration Validation

The project includes a local YAML configuration validator.

### Requirements

- Python 3.12
- PyYAML

### Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install pyyaml
```

### Run Validation

```powershell
python scripts/validate_config.py
```

The validator checks:

- Root agent configuration.
- YAML syntax and included prompt files.
- Agent configuration paths.
- Model consistency.
- AgentTool registration.
- Sub-agent registration.
- Evaluation configuration.

**Note:** Passing local validation confirms configuration checks only. It does not establish successful execution inside the official competition harness.

## Evaluation Configuration

The project contains `eval_config.yaml` for evaluation limits, including:

- Command timeout.
- Maximum tool calls.
- Maximum execution time.
- Maximum agent turns.

These values are configuration limits, not measured performance results.

## Engineering Principles

The agent is designed around the following principles:

- Root-cause analysis before implementation.
- Minimal and targeted code changes.
- Preserve existing APIs and backward compatibility.
- Avoid unrelated refactoring.
- Do not hardcode solutions for individual tests.
- Verify changes with relevant tests.
- Inspect the final patch before submission.
- Report limitations and failures honestly.

## Competition Submission Notes

The competition uses declarative agent configuration rather than arbitrary custom Python agent entrypoints.

The submission must follow the official harness requirements, including:

- A supported root YAML configuration.
- Valid agent and sub-agent configurations.
- Supported tools and model identifiers.
- Correct prompt and include paths.
- Evaluation configuration where applicable.

The official evaluation environment provides its own runtime and dependencies. Local configuration validation should not be confused with official harness execution.

## Current Development Status

| Component | Status |
|---|---|
| Root agent YAML | Configured |
| Code Analyzer | Configured |
| Testing Agent | Configured |
| System prompts | Created |
| Evaluation configuration | Created |
| Local YAML validator | Passing |
| Git version control | Initialized |
| Official harness execution | Not yet verified |

## Future Improvements

- Validate against the official competition harness.
- Run repository-level evaluation tasks.
- Improve issue investigation and root-cause accuracy.
- Improve test selection and regression detection.
- Evaluate model configurations against benchmark tasks.
- Measure patch correctness and execution efficiency.

---

**Built for the Gemma 4 Developer Agent Competition 2026.**