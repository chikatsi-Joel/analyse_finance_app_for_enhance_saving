from .baseline import calculate_robust_baseline
from .trends import calculate_trend
from .anomaly import robust_z_score
from .drift import calculate_cusum
from .expected import calculate_expected_spending


class FinancialAnalyticsEngine:

    def analyze_category( self, values: list[float], current: float,
            essential: bool, optimization_potential: float,):

        baseline = calculate_robust_baseline(values)
        trend = calculate_trend(values)

        anomaly = robust_z_score(values, current,)

        drift = calculate_cusum(values)

        expected = calculate_expected_spending(baseline, trend,)

        deviation = current - expected

        variation = ( deviation / expected if expected > 0 else 0)

        confidence = self._confidence( len(values))

        potential_saving = max( current - baseline, 0,)

        return {
            "baseline": baseline,
            "trend": trend,
            "anomaly": anomaly,
            "drift": drift,
            "expected": expected,
            "deviation": deviation,
            "variation": variation,
            "confidence": confidence,
            "potential_saving": potential_saving,
        }

    @staticmethod
    def _confidence(observation_count: int,) -> float:
        return min( observation_count / 24, 1.0,)