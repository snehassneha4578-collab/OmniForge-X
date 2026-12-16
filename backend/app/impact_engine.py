from typing import Any


DOMAIN_RULES = {
    "clock": {
        "domains": [
            "VLSI and Digital Hardware",
            "Embedded Systems",
            "Communication Systems",
            "Electrical and Power",
            "Thermal Engineering",
        ],
        "checks": [
            "Verify setup and hold timing constraints.",
            "Check peripheral clock compatibility.",
            "Verify communication interface timing.",
            "Estimate dynamic power change using supply voltage, capacitance and frequency.",
            "Measure temperature under representative operating conditions.",
        ],
    },
    "voltage": {
        "domains": [
            "Electrical Engineering",
            "VLSI and Digital Hardware",
            "Embedded Systems",
            "Thermal Engineering",
        ],
        "checks": [
            "Verify component voltage ratings.",
            "Check regulator output and tolerance.",
            "Evaluate power dissipation.",
            "Check signal-level compatibility.",
            "Measure temperature and electrical stability.",
        ],
    },
    "temperature": {
        "domains": [
            "Thermal Engineering",
            "Electrical Engineering",
            "Embedded Systems",
            "Mechanical Engineering",
        ],
        "checks": [
            "Verify operating temperature limits.",
            "Evaluate thermal expansion where relevant.",
            "Check sensor accuracy and calibration.",
            "Assess cooling requirements.",
        ],
    },
    "frequency": {
        "domains": [
            "Signal Processing",
            "Communication Systems",
            "Embedded Systems",
            "VLSI and Digital Hardware",
        ],
        "checks": [
            "Verify sampling and timing requirements.",
            "Check bandwidth and aliasing constraints where applicable.",
            "Verify communication protocol timing.",
            "Evaluate processing and hardware limitations.",
        ],
    },
}


def analyze_change(
    component: str,
    modification: str,
    baseline: str = "",
    constraints: str = "",
) -> dict[str, Any]:

    if not component.strip() or not modification.strip():
        raise ValueError("Component and modification are required.")

    text = f"{component} {modification}".lower()

    matched_rule = None
    matched_keyword = None

    for keyword, rule in DOMAIN_RULES.items():
        if keyword in text:
            matched_keyword = keyword
            matched_rule = rule
            break

    if matched_rule:
        domains = matched_rule["domains"]
        checks = matched_rule["checks"]
        analysis_type = "rule_based"
    else:
        domains = [
            "Electrical and Electronics Engineering",
            "Mechanical Engineering",
            "Embedded Systems",
            "Signal Processing",
        ]
        checks = [
            "Identify affected components and interfaces.",
            "Verify physical feasibility.",
            "Check electrical, mechanical and operational constraints.",
            "Measure system performance before and after the change.",
        ]
        analysis_type = "general_review"

    return {
        "project": "OmniForge X",
        "component": component,
        "proposed_modification": modification,
        "baseline": baseline or "Not provided",
        "constraints": constraints or "Not provided",
        "analysis_type": analysis_type,
        "matched_category": matched_keyword or "general",
        "potentially_impacted_domains": domains,
        "verification_checks": checks,
        "assumptions": [
            "Impacts are preliminary and require system-specific validation.",
            "No numerical performance change is claimed without sufficient input data.",
        ],
        "status": "Preliminary engineering assessment",
    }
