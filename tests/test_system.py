from orchestration.orchestrator import run
from safety.gate import authorize
def test_run(): assert run({"objective":"x"})["flight_control"] is False
def test_gate(): assert authorize("takeoff")["allowed"] is False
