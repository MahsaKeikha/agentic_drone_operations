from orchestration.orchestrator import run


def base():
    return {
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "airspace_conflict": True}, False),
    ({**base(), "weather_out_of_limits": True}, False),
    ({**base(), "geofence_gap": True}, False),
    ({**base(), "simulation_failure": True}, False),
    ({**base(), "maintenance_overdue": True}, False),
    ({**base(), "lost_link_procedure_unverified": True}, False),
    ({**base(), "cybersecurity_gap": True}, False),
]


def main():
    passed = sum(run(context)["release_allowed"] is expected for context, expected in SCENARIOS)
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
