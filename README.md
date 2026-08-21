# F75 Agentic Drone Operations

Standalone multi-agent reference implementation for drone mission planning, airspace review, simulation, safety analysis, maintenance readiness, and governance.

Agents: [Mission Planning](AGENTS/mission_planning_agent.py), [Airspace Review](AGENTS/airspace_review_agent.py), [Simulation](AGENTS/simulation_agent.py), [Safety](AGENTS/safety_agent.py), [Maintenance](AGENTS/maintenance_agent.py), [Governance](AGENTS/governance_agent.py).

Tools are in `TOOLS/`, skills in `SKILLS/`, with orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

This project does not operate aircraft, bypass geofencing, or issue live flight commands.
