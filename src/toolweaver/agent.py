from dataclasses import dataclass

from .catalog import ToolCatalog
from .diagnosis import FailureDiagnoser
from .discovery import DynamicToolDiscoverer
from .replanner import CriticReplanner, RecoveryPlan
from .trace import Trajectory


@dataclass(frozen=True)
class RecoveryAttempt:
    attempt: int
    plan: RecoveryPlan


class SelfHealingAgent:
    def __init__(self, catalog: ToolCatalog):
        self.catalog = catalog
        self.discoverer = DynamicToolDiscoverer(catalog)
        self.diagnoser = FailureDiagnoser(catalog)
        self.replanner = CriticReplanner(catalog, self.discoverer)

    def analyze(self, trajectory: Trajectory, budget: int = 3) -> list[RecoveryAttempt]:
        failure = self.diagnoser.diagnose(trajectory)
        attempts = []
        for i in range(1, max(1, budget) + 1):
            plan = self.replanner.make_plan(trajectory, failure)
            attempts.append(RecoveryAttempt(i, plan))
            # The library produces recovery plans; execution is delegated to the host agent.
            # Repeating here makes bounded-budget evaluation explicit and reproducible.
        return attempts
