pytest_plugins = [
    "step_defs.common_steps",
    "step_defs.products_steps",
]

MAX_EXPLANATIONS = 5
FAILED_SCENARIOS = {}


def pytest_bdd_step_error(request, scenario, step):
    """Remember the steps of a failed scenario, so the AI knows what the test did."""
    lines = [f"Scenario: {scenario.name}"]
    for scenario_step in scenario.steps:
        lines.append(f"{scenario_step.keyword} {scenario_step.name}")
        if scenario_step is step:
            lines.append("^^^ this step failed")
            break
    FAILED_SCENARIOS[request.node.nodeid] = "\n".join(lines)


def pytest_terminal_summary(terminalreporter):
    """After all tests: let the AI explain the failed ones."""
    failed = terminalreporter.stats.get("failed", []) + terminalreporter.stats.get("error", [])
    if not failed:
        return

    from utils.ai_triage import explain_failure

    terminalreporter.section("AI explanation (please check it yourself)")
    for report in failed[:MAX_EXPLANATIONS]:
        steps = FAILED_SCENARIOS.get(report.nodeid, report.nodeid)
        # pytest marks the lines of the error message with an E
        error = "\n".join(line[1:].strip() for line in report.longreprtext.splitlines() if line.startswith("E"))
        terminalreporter.write_line(f"\n{report.nodeid}")
        terminalreporter.write_line(explain_failure(steps, error))
