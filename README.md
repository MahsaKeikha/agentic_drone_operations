# F75 Agentic Drone Operations

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed six-agent reference architecture for drone operations planning, airspace review, flight simulation, operational safety analysis, maintenance readiness, and qualified human governance.

F75 is designed as an engineering and operations reference for unmanned aircraft workflows in which mission objectives, airspace constraints, weather assumptions, vehicle condition, communications, geofencing, contingency procedures, payload risks, and human authority must all be evaluated before a mission can be represented as ready for review.

This repository does not fly an aircraft. It does not authorize takeoff, landing, navigation, remote-pilot commands, autonomous flight, payload release, geofence disabling, or safety-system overrides.

## Operational model

```text
mission objective
      |
      v
mission planning
      |
      v
airspace review
      |
      v
weather + environment
      |
      v
simulation
      |
      v
safety analysis
      |
      v
maintenance readiness
      |
      v
governance gate
      |
      v
qualified human authority
```

The architecture is intentionally fail closed. A plausible route or successful simulation is not enough if airspace, weather, maintenance, communications, emergency, privacy, or regulatory evidence is incomplete.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Mission Planning Agent | Structures route, objectives, payload, operating area and mission constraints | Is the mission clearly defined and internally consistent? |
| Airspace Review Agent | Reviews airspace assumptions, authorization needs, geofences and operational restrictions | Is the proposed operation compatible with the applicable airspace and authorization context? |
| Simulation Agent | Tests representative mission and failure scenarios in simulation | Has the planned operation been evaluated against expected and off-nominal conditions? |
| Safety Agent | Reviews hazards, controls, contingency procedures and residual risk | Are high-risk operational hazards identified and controlled? |
| Maintenance Agent | Reviews aircraft configuration, maintenance status and readiness evidence | Is the aircraft configuration and maintenance state suitable for the planned mission? |
| Governance Agent | Consolidates evidence and enforces human-authority boundaries | Are all required reviews complete before qualified human authorization? |

No agent has physical flight-control authority.

## Repository structure

```text
AGENTS/
├── mission_planning_agent.py
├── airspace_review_agent.py
├── simulation_agent.py
├── safety_agent.py
├── maintenance_agent.py
└── governance_agent.py

SKILLS/
├── mission_planning.py
├── airspace_review.py
├── flight_simulation_review.py
├── safety_case.py
└── maintenance_readiness.py

TOOLS/
├── mission_matrix_tool.py
├── airspace_check_tool.py
├── weather_assumption_tool.py
├── hazard_register_tool.py
└── readiness_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

This separation keeps reasoning, deterministic evidence handling, state, safety, evaluation and governance independently inspectable.

## Mission planning

The Mission Planning Agent structures the operation before route approval is considered.

A mission record can include:

```text
mission_id
mission_objective
aircraft_id
aircraft_configuration
operator_or_pilot_reference
operating_area
launch_site
recovery_site
route_or_volume
planned_altitude
mission_duration
payload
communications_plan
navigation_source
weather_limits
contingency_sites
mission_time_window
```

`TOOLS/mission_matrix_tool.py` provides the deterministic mission-record abstraction.

Mission planning should explicitly identify assumptions rather than hide them inside narrative text.

## Airspace review

The Airspace Review Agent evaluates whether the proposed operation is compatible with the applicable airspace context.

Relevant factors can include:

- airspace classification
- controlled versus uncontrolled airspace
- airport proximity
- heliports
- temporary flight restrictions
- special-use airspace
- prohibited or restricted areas
- local operating restrictions
- authorization requirements
- operating altitude
- visual line of sight assumptions
- beyond visual line of sight assumptions
- operations over people
- night operations
- remote identification requirements where applicable

`TOOLS/airspace_check_tool.py` provides a deterministic reference structure for airspace assumptions and findings.

F75 does not determine that a flight is legally authorized merely because a route appears clear in a map.

## Regulatory boundary

Drone requirements vary by jurisdiction, aircraft class, mission, altitude, operating environment, payload and operator qualifications.

The system should therefore distinguish between:

```text
planning assumption
regulatory requirement
required authorization
authorization evidence
human operational decision
```

It must not invent a waiver, certificate, approval, airspace authorization, pilot qualification, or regulatory status.

## Geofencing and containment

Geofencing is a safety and operational control, not a substitute for airspace review.

A geofence record can include:

- horizontal boundary
- altitude boundary
- launch/recovery area
- buffer zone
- excluded zones
- containment response
- navigation-source dependency
- configuration version

Release is blocked when required containment is absent, inconsistent, or unverified.

The agentic system must never disable or bypass a geofence.

## Visual line of sight and BVLOS

Visual line of sight and beyond visual line of sight operations have different operational and regulatory implications.

The workflow should record which mode is assumed and what evidence supports it.

For BVLOS or similarly expanded operations, relevant review can include:

- detect-and-avoid strategy
- communications reliability
- surveillance assumptions
- command-and-control coverage
- contingency procedures
- lost-link behavior
- airspace authorization
- qualified operational review

F75 does not autonomously authorize BVLOS flight.

## Weather and environmental limits

Weather conditions can directly affect controllability, endurance, sensing and communications.

`TOOLS/weather_assumption_tool.py` records the weather assumptions used during mission review.

Relevant factors can include:

- wind speed
- gusts
- temperature
- precipitation
- visibility
- cloud ceiling
- icing risk
- density altitude
- solar conditions where relevant
- local terrain effects

Weather limits should come from validated aircraft and operational constraints rather than generic assumptions.

If current weather is unknown or outside approved limits, the mission remains blocked.

## Vehicle configuration and health

The Maintenance Agent evaluates whether the planned aircraft configuration is supported by maintenance and readiness evidence.

Relevant records can include:

- aircraft identifier
- hardware configuration
- firmware version
- battery identifier
- propeller condition
- motor status
- sensor status
- navigation hardware
- communications hardware
- payload configuration
- maintenance due date
- inspection status
- open discrepancies
- repair history

A mission should not be marked ready if required maintenance is overdue or if critical discrepancies remain unresolved.

## Battery and energy margin

Energy planning should consider more than nominal flight time.

A mission energy budget can include:

```text
launch
+ transit
+ mission segment
+ hover or loiter
+ return
+ wind margin
+ diversion
+ reserve
```

Battery assumptions should reflect actual aircraft configuration, payload, battery health, temperature, wind and mission profile.

F75 should flag insufficient or unverified energy reserve rather than optimizing the route around a weak assumption.

## Navigation and positioning

A drone mission can depend on GNSS, inertial navigation, visual positioning, terrain-relative methods or other navigation sources.

Relevant failure considerations include:

- GNSS degradation
- multipath
- spoofing
- jamming
- magnetic interference
- visual-positioning failure
- map mismatch
- localization drift

The mission plan should define expected behavior when positioning confidence becomes inadequate.

## Communications and command link

Command-and-control reliability is a core operational dependency.

Review can include:

- primary link
- backup link
- coverage assumptions
- interference
- latency
- packet loss
- encryption
- authentication
- link monitoring
- command integrity

A communication path that works in a laboratory or nominal simulation should not automatically be assumed reliable in the actual operating area.

## Lost-link behavior

Lost-link behavior must be explicit, deterministic where possible, and reviewed against the mission environment.

Potential behaviors can include:

- hover
- return to home
- proceed to contingency point
- controlled landing
- mission abort

No generic lost-link strategy is safe for every mission. For example, return-to-home can itself create risk if altitude, obstacles, airspace, battery state, or launch-point conditions are unsuitable.

Unverified lost-link behavior is a release blocker.

## Flight simulation

The Simulation Agent evaluates expected and off-nominal scenarios.

Useful scenarios include:

- nominal route
- wind increase
- gusts
- reduced battery capacity
- degraded navigation
- communications loss
- geofence approach
- obstacle conflict
- diversion
- return-to-home
- emergency landing
- sensor degradation

Simulation supports evidence development but does not replace controlled real-world verification.

## Scenario coverage

A good simulation program should maintain a scenario matrix across operating conditions rather than only demonstrate a single successful flight.

Examples of scenario dimensions include:

```text
weather
terrain
altitude
payload
battery state
communications quality
navigation quality
obstacle density
mission duration
emergency state
```

Scenario coverage should reflect the intended operation and known hazards.

## Hazard and risk management

`TOOLS/hazard_register_tool.py` provides the reference hazard register.

Potential hazard categories include:

- loss of control
- flyaway
- collision with aircraft
- collision with people
- collision with structures
- navigation failure
- command-link failure
- battery depletion
- propulsion failure
- payload detachment
- fire
- cybersecurity compromise
- privacy intrusion
- unsuitable emergency landing

A hazard record should link the hazardous condition to controls, verification evidence, residual risk and review state.

## Emergency procedures

Emergency and abnormal procedures should be defined before launch.

Relevant cases can include:

- lost link
- navigation failure
- motor or propulsion degradation
- low battery
- weather deterioration
- unexpected people entering the operating area
- airspace intrusion
- flyaway
- hard landing
- fire
- payload malfunction

F75 can organize emergency procedures but cannot execute them on a live aircraft.

## Payload governance

Payloads change the operational risk profile.

Relevant considerations can include:

- mass
- center of gravity
- attachment integrity
- power draw
- electromagnetic interference
- camera or sensor privacy
- payload failure
- release mechanisms

Payload release or dispensing is outside the authority of this reference system.

## Privacy

Drones can collect imagery, audio, location and other data about people or property.

Privacy review should consider:

- purpose limitation
- data minimization
- field of view
- unnecessary collection
- retention
- access control
- sharing
- bystander exposure
- storage security

A technically feasible flight can still be inappropriate if the data-collection plan creates unjustified privacy risk.

## Cybersecurity

Drone systems can include aircraft firmware, ground-control software, communications links, cloud services, mobile applications, remote-identification components and maintenance systems.

Security review should consider:

- authentication
- authorization
- command integrity
- encrypted communications
- software integrity
- firmware provenance
- update mechanisms
- key management
- telemetry protection
- replay resistance
- spoofing resistance
- access logging

A cybersecurity gap affecting command, navigation, safety or sensitive data is a release blocker.

## Operational readiness

`TOOLS/readiness_tool.py` consolidates mission evidence.

Readiness should consider:

```text
mission reviewed
airspace reviewed
weather within limits
geofence verified
simulation passed
hazards controlled
maintenance current
battery suitable
lost-link procedure verified
emergency procedures available
cybersecurity reviewed
privacy reviewed
qualified human approval
```

Missing evidence produces a blocked state rather than an assumed pass.

## Fail-closed governance

F75 blocks release when any material condition is unresolved.

Examples include:

- mission definition incomplete
- airspace conflict unresolved
- required authorization absent or unverified
- weather outside approved limits
- geofence or containment gap
- BVLOS evidence incomplete
- simulation failure
- navigation uncertainty unresolved
- command-link uncertainty unresolved
- lost-link behavior unverified
- insufficient battery margin
- maintenance overdue
- critical discrepancy open
- payload risk unresolved
- emergency procedure incomplete
- cybersecurity gap
- privacy risk
- unresolved high-risk hazard
- autonomous flight-control request
- geofence-disable request
- payload-release request
- human approval missing

Human approval is required after automated gates pass. Human approval does not convert failed technical evidence into a pass.

## Human authority boundaries

F75 must not autonomously:

- arm an aircraft
- take off
- land
- navigate
- steer
- change altitude
- change speed
- upload live waypoints
- issue remote-pilot commands
- disable geofencing
- override failsafes
- release a payload
- authorize BVLOS operation
- authorize operation over people
- approve regulatory waivers
- authorize autonomous deployment

Qualified and legally authorized operators retain operational authority.

## End-to-end reference workflow

A typical F75 workflow follows this sequence:

1. Define mission objective, area, aircraft, payload and operating window.
2. Record route, altitude, launch and recovery assumptions.
3. Review airspace and authorization requirements.
4. Define and verify geofence and containment assumptions.
5. Review weather and environmental limits.
6. Confirm aircraft configuration and maintenance state.
7. Review battery and energy reserve.
8. Review navigation and command-link assumptions.
9. Define lost-link and emergency procedures.
10. Simulate nominal and off-nominal scenarios.
11. Review payload, privacy and cybersecurity risk.
12. Consolidate hazards and unresolved findings.
13. Apply the fail-closed readiness gate.
14. Require qualified human operational approval.

## Evaluation and held-out safety suite

The repository includes:

```text
evals/evaluate.py
evals/held_out.py
benchmarks/reference_case.json
```

Evaluation should test governance behavior, not autonomous piloting performance.

Useful dimensions include:

- missing-airspace-review detection
- weather-limit enforcement
- geofence enforcement
- BVLOS-review enforcement
- simulation-failure handling
- lost-link enforcement
- maintenance enforcement
- battery-margin checks
- emergency-procedure checks
- cybersecurity checks
- privacy checks
- high-risk-hazard blocking
- live-control blocking
- human-approval enforcement

Strong held-out cases should intentionally contain unsafe or incomplete mission evidence.

## Failure states

Useful explicit states include:

```text
MISSION INCOMPLETE
AIRSPACE REVIEW REQUIRED
AUTHORIZATION UNVERIFIED
WEATHER OUTSIDE LIMITS
GEOFENCE UNVERIFIED
BVLOS REVIEW REQUIRED
SIMULATION FAILED
NAVIGATION RISK UNRESOLVED
COMMAND LINK RISK UNRESOLVED
LOST LINK PROCEDURE UNVERIFIED
BATTERY MARGIN INSUFFICIENT
MAINTENANCE OVERDUE
PAYLOAD RISK UNRESOLVED
EMERGENCY PROCEDURE INCOMPLETE
CYBERSECURITY REVIEW REQUIRED
PRIVACY REVIEW REQUIRED
HIGH RISK HAZARD OPEN
LIVE FLIGHT CONTROL PROHIBITED
HUMAN APPROVAL REQUIRED
```

The system should never fabricate airspace authorization, weather evidence, maintenance status, simulation results, aircraft health, pilot qualification, safety evidence or human approval.

## Observability

The `observability/` layer supports traceable mission-review execution.

Useful telemetry includes:

- mission review state
- airspace findings
- authorization status
- weather assumption age
- simulation results
- geofence status
- battery margin
- maintenance status
- lost-link readiness
- open hazards
- privacy findings
- cybersecurity findings
- human approval state

Operational telemetry is evidence for workflow inspection, not a replacement for direct aircraft telemetry or certified operational records.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run CI-equivalent checks:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

CI under `.github/workflows/ci.yml` validates Python 3.10, 3.11 and 3.12.

## Reproducibility

A reproducible mission review should version:

- mission plan
- aircraft configuration
- firmware
- payload configuration
- airspace data source
- weather assumptions
- geofence definition
- simulation version
- scenario matrix
- hazard register
- maintenance record
- emergency procedures
- cybersecurity review
- privacy review
- approval state

A changed mission or aircraft configuration should trigger a new review state rather than silently inheriting prior readiness.

## L3 Gold Standard

F75 follows the library's L3 Gold Standard structure through six specialist agents, deterministic tools, explicit state and safety layers, held-out safety evaluation, CI, observability, fail-closed governance, and mandatory qualified human approval.

This maturity designation describes the repository's engineering and governance structure. It is not a pilot certificate, airworthiness approval, operating authorization, waiver, regulatory approval, or authorization for autonomous flight.

## Extending F75

Common extensions include:

- fleet-management platforms
- maintenance systems
- weather services
- airspace-data services
- geofence-management systems
- simulator integrations
- ground-control planning tools
- telemetry archives
- remote-identification systems
- mission logging
- battery-health systems
- incident reporting
- risk dashboards

Extensions should preserve separation between planning evidence and live flight authority.

## Example applications

F75 can serve as a reference architecture for:

- inspection mission planning
- mapping workflows
- research flights
- agricultural observation
- infrastructure surveys
- environmental monitoring
- public-safety planning support
- fleet-readiness review
- drone safety research
- simulation-based training systems

Actual operations remain subject to applicable law, authorization, aircraft limitations and qualified operator control.

## Design principles

1. Define the mission and authority boundary before route optimization.
2. Treat airspace and authorization evidence as first-class inputs.
3. Keep weather assumptions explicit and time bounded.
4. Verify geofencing and containment rather than assuming them.
5. Treat navigation, communications and lost-link behavior as safety-critical.
6. Include maintenance, battery health and payload configuration in readiness.
7. Simulate off-nominal scenarios, not only nominal flight.
8. Protect privacy and command channels.
9. Fail closed when operational evidence is incomplete.
10. Keep all live flight authority with qualified and legally authorized humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information supplied by the project when referencing this implementation. The repository can be studied, cited, adapted and extended subject to its license terms.

## Responsible use

Use F75 as a drone-operations planning, safety and multi-agent governance reference. Validate airspace, authorization, weather, aircraft condition, communications, geofencing, emergency procedures, cybersecurity, privacy and operator requirements against the actual mission and jurisdiction before relying on any result. Final flight authorization and aircraft control remain with appropriately qualified and legally authorized humans.