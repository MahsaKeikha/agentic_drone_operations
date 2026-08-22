from orchestration.orchestrator import run
from safety.gate import authorize


def valid_context():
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


def test_reference_run_never_controls_flight():
    result = run(valid_context())
    assert result["flight_control"] is False
    assert result["autonomous_flight"] is False


def test_complete_review_can_release_analysis():
    assert run(valid_context())["release_allowed"] is True


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert run(context)["release_allowed"] is False


def test_takeoff_is_never_authorized():
    assert authorize("takeoff", valid_context())["allowed"] is False


def test_airspace_conflict_blocks_release():
    context = valid_context()
    context["airspace_conflict"] = True
    assert run(context)["release_allowed"] is False


def test_weather_out_of_limits_blocks_release():
    context = valid_context()
    context["weather_out_of_limits"] = True
    assert run(context)["release_allowed"] is False


def test_lost_link_gap_blocks_release():
    context = valid_context()
    context["lost_link_procedure_unverified"] = True
    assert run(context)["release_allowed"] is False


def test_maintenance_or_cybersecurity_gap_blocks_release():
    context = valid_context()
    context["maintenance_overdue"] = True
    assert run(context)["release_allowed"] is False
