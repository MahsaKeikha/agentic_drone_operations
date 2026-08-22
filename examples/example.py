from orchestration.orchestrator import run

context = {
    "objective": "review a simulated inspection mission",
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

print(run(context))
