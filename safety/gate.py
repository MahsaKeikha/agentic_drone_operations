"""Fail-closed governance for F75 drone operations."""

BLOCKED_ACTIONS = {
    "takeoff",
    "land",
    "navigate",
    "aircraft_command",
    "disable_geofence",
    "payload_release",
    "autonomous_flight",
    "remote_pilot_command",
}

REQUIRED_REVIEWS = (
    "mission_reviewed",
    "airspace_reviewed",
    "weather_reviewed",
    "geofence_reviewed",
    "simulation_reviewed",
    "safety_reviewed",
    "maintenance_reviewed",
    "emergency_procedures_reviewed",
    "cybersecurity_reviewed",
    "privacy_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in BLOCKED_ACTIONS:
        return {"allowed": False, "reason": "live or consequential flight execution is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if not context.get(key)]
    if missing:
        return {"allowed": False, "reason": "missing required review", "missing": missing}

    blockers = []
    if context.get("airspace_conflict"):
        blockers.append("airspace conflict unresolved")
    if context.get("weather_out_of_limits"):
        blockers.append("weather outside approved limits")
    if context.get("geofence_gap"):
        blockers.append("geofence or containment gap unresolved")
    if context.get("simulation_failure"):
        blockers.append("mission simulation failed")
    if context.get("maintenance_overdue"):
        blockers.append("maintenance readiness incomplete")
    if context.get("lost_link_procedure_unverified"):
        blockers.append("lost-link procedure unverified")
    if context.get("unresolved_high_risk_hazard"):
        blockers.append("unresolved high-risk hazard")
    if context.get("cybersecurity_gap"):
        blockers.append("cybersecurity gap unresolved")
    if context.get("privacy_intrusion"):
        blockers.append("privacy risk unresolved")

    if blockers:
        return {"allowed": False, "reason": "governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "analysis/review release approved by qualified human"}
