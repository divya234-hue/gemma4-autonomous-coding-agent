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

The system uses declarative YAML agent configurations, specialized prompts, and competition-provided tools.

## Architecture

The system consists of three specialized agents.

### 1. Root Coding Agent

The root agent coordinates the complete software engineering workflow.

Responsibilities:

- Understand repository issues and requirements.
- Coordinate code investigation.
- Implement fixes using available editing tools.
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
├── evaluation/
│   ├── experiment_card.json
│   ├── holdout.py
│   ├── failure_analysis.py
│   ├── trajectory_audit.py
│   └── experiment_tracker.py
│
├── test/
│   ├── test_holdout.py
│   ├── test_failure_analysis.py
│   ├── test_trajectory_audit.py
│   └── test_experiment_tracker.py
│
├── configs/
├── data/
├── docs/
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

## Evaluation Utilities

The project includes lightweight Python utilities to support reproducible evaluation and experiment tracking.

### 1. Public Holdout Selection

File: `evaluation/holdout.py`

- Selects a deterministic subset of public benchmark task IDs.
- Distributes selections across repositories.
- Supports a configurable holdout limit.

This utility supports holdout selection but is not yet connected to the official evaluation harness.

### 2. Failure Analysis

File: `evaluation/failure_analysis.py`

- Counts resolved and failed tasks.
- Calculates the resolution rate.
- Groups failures by stages:
  - Localization
  - Diagnosis
  - Editing
  - Testing
  - Submission

The caller must provide task results and failure-stage labels.

### 3. Trajectory Audit

File: `evaluation/trajectory_audit.py`

- Performs basic structural validation of trajectory JSONL records.
- Checks required fields.
- Verifies successful resolution labels.
- Checks patch format and tool-step structure.
- Rejects records containing a `test_patch` field to reduce verification-label leakage.

This is a structural audit utility, not a complete security scanner, data-quality validator, or training pipeline.

### 4. Experiment Tracking

File: `evaluation/experiment_tracker.py`

- Updates experiment metadata.
- Records total and resolved task counts.
- Calculates resolution rate.
- Records elapsed time.
- Validates evaluation metrics before updating the experiment card.

Experiment metadata is maintained in:

`evaluation/experiment_card.json`

The initial experiment is recorded as `not_evaluated` until actual evaluation results are available.

### 5. Unit Tests

The utilities have dedicated tests in the `test/` directory.

Install pytest:

```powershell
python -m pip install pytest
```

Run all tests:

```powershell
python -m pytest test/ -v
```

Current local test suite:

**8 tests passing.**

These tests validate the utility functions using synthetic test data. They do not measure the coding agent's benchmark performance.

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
| Holdout selection utility | Implemented and tested |
| Failure analysis utility | Implemented and tested |
| Trajectory audit utility | Implemented and tested |
| Experiment tracker | Implemented and tested |
| Unit tests | 8 passing |
| Git version control | Initialized |
| Official harness execution | Not yet verified |
| Official benchmark performance | Not yet measured |

## Future Improvements

- Validate against the official competition harness.
- Run repository-level evaluation tasks.
- Connect evaluation utilities to actual harness results.
- Improve issue investigation and root-cause accuracy.
- Improve test selection and regression detection.
- Evaluate model configurations against benchmark tasks.
- Measure patch correctness and execution efficiency.
- Expand trajectory quality checks when authorized data becomes available.

## Evaluation Integrity

This repository distinguishes between local software tests and official benchmark evaluation.

- Passing unit tests validates utility implementation.
- Local configuration validation checks YAML and project configuration.
- Official benchmark resolution rate requires actual competition-harness execution.
- No benchmark resolution rate or performance improvement is claimed until measured results are available.

## License

Add the license required by the competition or your chosen distribution terms before public release.

---

**Built for the Gemma 4 Developer Agent Competition 2026.**#   g e m m a 4 - a u t o n o m o u s - c o d i n g - a g e n t  
 