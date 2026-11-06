
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

ALLOWED_TOOLS = {
    "run_command",
    "submit_patch",
    "get_status",
    "read_file",
    "edit_file",
    "write_file",
    "get_code_neighbors",
    "search_similar_code",
    "get_code_subgraph",
}


class CompetitionLoader(yaml.SafeLoader):
    pass


def include_file(loader, node):
    relative_path = Path(loader.name).parent / loader.construct_scalar(node)
    resolved_path = relative_path.resolve()

    if not resolved_path.is_relative_to(ROOT):
        raise ValueError(f"Include path outside project: {resolved_path}")

    if not resolved_path.is_file():
        raise FileNotFoundError(f"Included file not found: {resolved_path}")

    return resolved_path.read_text(encoding="utf-8")


CompetitionLoader.add_constructor("!include", include_file)


def load_config(path):
    with path.open(encoding="utf-8") as file:
        return yaml.load(file, Loader=CompetitionLoader)


def validate_agent(path, expected_tools=None):
    config = load_config(path)

    assert config.get("name"), f"Missing agent name: {path}"
    assert config.get("model"), f"Missing model: {path}"
    assert config.get("instruction"), f"Instruction not loaded: {path}"

    tools = config.get("tools", [])

    assert isinstance(tools, list), f"Tools must be a list: {path}"

    unknown_tools = set(tools) - ALLOWED_TOOLS
    assert not unknown_tools, f"Unknown tools: {unknown_tools}"

    if expected_tools is not None:
        assert set(tools) == expected_tools, (
            f"Unexpected tools in {path}"
        )

    return config


def main():
    # 1. Validate Root Agent
    root_config = validate_agent(ROOT / "agent.yaml")

    # 2. Validate Code Analyzer
    read_only_tools = {
        "read_file",
        "search_similar_code",
        "get_code_neighbors",
        "get_code_subgraph",
    }

    analyzer_config = validate_agent(
        ROOT / "sub_agents" / "code_analyzer.yaml",
        expected_tools=read_only_tools,
    )

    # 3. Validate Testing Agent
    tester_config = validate_agent(
        ROOT / "sub_agents" / "tester.yaml",
        expected_tools=read_only_tools,
    )

    # 4. Check model consistency
    models = {
        root_config["model"],
        analyzer_config["model"],
        tester_config["model"],
    }

    assert len(models) == 1, "All agents must use the same model"

    # 5. Check sub-agent connections
    sub_agents = root_config.get("sub_agents", [])

    connected_paths = {
        item.get("config_path") for item in sub_agents
    }

    required_agents = {
        "sub_agents/code_analyzer.yaml",
        "sub_agents/tester.yaml",
    }

    missing_agents = required_agents - connected_paths

    assert not missing_agents, (
        f"Missing sub-agent connections: {missing_agents}"
    )

    # 6. Display validation report
    print("=" * 45)
    print("GEMMA AGENT CONFIGURATION VALIDATION")
    print("=" * 45)

    print("\nRoot Agent:", root_config["name"])
    print("Code Analyzer:", analyzer_config["name"])
    print("Testing Agent:", tester_config["name"])

    print("\nModel:", root_config["model"])

    print("\nRoot Agent Tools:", len(root_config["tools"]))
    print("Analyzer Tools:", len(analyzer_config["tools"]))
    print("Tester Tools:", len(tester_config["tools"]))

    print("\nSub-agent connections: Valid")
    print("\nAll local configuration checks passed!")


if __name__ == "__main__":
    main()
