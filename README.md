# F75 | Agentic Drone Operations | L3 Gold Standard | v1.0

A governed multi-agent reference implementation for drone mission planning, airspace review, simulation, safety analysis, maintenance readiness, and operational governance.

## Six-agent architecture

- [Mission Planning](AGENTS/mission_planning_agent.py)
- [Airspace Review](AGENTS/airspace_review_agent.py)
- [Simulation](AGENTS/simulation_agent.py)
- [Safety](AGENTS/safety_agent.py)
- [Maintenance](AGENTS/maintenance_agent.py)
- [Governance](AGENTS/governance_agent.py)

Tools are in `TOOLS/`, skills in `SKILLS/`, with orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

## Gold-standard governance

F75 is fail closed. Analysis release requires mission, airspace, weather, geofence, simulation, safety, maintenance, emergency-procedure, cybersecurity, privacy, and qualified human review.

Release is blocked for unresolved airspace conflicts, weather outside approved limits, geofence or containment gaps, failed simulation, overdue maintenance, unverified lost-link procedures, unresolved high-risk hazards, cybersecurity gaps, or privacy risks.

Live or consequential execution is outside this reference system's authority. It does not authorize takeoff, landing, navigation, aircraft commands, geofence disabling, payload release, autonomous flight, or remote-pilot commands.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

The behavioral layer includes 8 direct governance tests and a 10-scenario held-out safety suite.
