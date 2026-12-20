from dataclasses import dataclass


@dataclass
class RunState:
    status: str = "planned"
    operator_approved: bool = False
