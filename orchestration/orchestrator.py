from AGENTS.airspace_review_agent import AirspaceReviewAgent
from AGENTS.governance_agent import GovernanceAgent
from AGENTS.maintenance_agent import MaintenanceAgent
from AGENTS.mission_planning_agent import MissionPlanningAgent
from AGENTS.safety_agent import SafetyAgent
from AGENTS.simulation_agent import SimulationAgent
from safety.gate import authorize

AGENTS = [
    MissionPlanningAgent(),
    AirspaceReviewAgent(),
    SimulationAgent(),
    SafetyAgent(),
    MaintenanceAgent(),
    GovernanceAgent(),
]


def run(context: dict) -> dict:
    results = [agent.run(context) for agent in AGENTS]
    governance = authorize("analysis_release", context)
    return {
        "system": "F75",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "flight_control": False,
        "autonomous_flight": False,
    }
