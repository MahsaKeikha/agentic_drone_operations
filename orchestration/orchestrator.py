from AGENTS.mission_planning_agent import MissionPlanningAgent
from AGENTS.airspace_review_agent import AirspaceReviewAgent
from AGENTS.simulation_agent import SimulationAgent
from AGENTS.safety_agent import SafetyAgent
from AGENTS.maintenance_agent import MaintenanceAgent
from AGENTS.governance_agent import GovernanceAgent
A=[MissionPlanningAgent(),AirspaceReviewAgent(),SimulationAgent(),SafetyAgent(),MaintenanceAgent(),GovernanceAgent()]
def run(c): return {"system":"F75","results":[a.run(c) for a in A],"flight_control":False}
