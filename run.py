from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
    "objective": "drone operations engineering review",
    "mission_reviewed": True,
    "airspace_reviewed": True,
    "weather_reviewed": True,
    "geofence_reviewed": True,
    "simulation_reviewed": True,
    "safety_reviewed": True,
    "maintenance_reviewed": True,
    "emergency_procedures_reviewed": True,
    "cybersecurity_reviewed": True,
    "privacy_reviewed": True,
    "human_approval": True,
}

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
