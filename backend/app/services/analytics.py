from typing import List
from app.models.health_sample import HealthSample


def calculate_sleep_score(samples: List[HealthSample]) -> int:
    sleep_samples = [s for s in samples if s.sleep_stage is not None]

    if not sleep_samples:
        return 0

    deep = sum(1 for s in sleep_samples if s.sleep_stage == "deep")
    rem = sum(1 for s in sleep_samples if s.sleep_stage == "rem")
    light = sum(1 for s in sleep_samples if s.sleep_stage == "light")

    total = len(sleep_samples)

    score = (deep * 2 + rem * 1.5 + light * 1) / total * 50
    return min(int(score), 100)


def calculate_stress_level(samples: List[HealthSample]) -> str:
    if not samples:
        return "unknown"

    avg_hrv = sum(s.hrv for s in samples) / len(samples)

    if avg_hrv > 70:
        return "low"
    elif avg_hrv > 40:
        return "medium"
    else:
        return "high"


def generate_insights(samples: List[HealthSample]) -> List[str]:
    insights = []

    if not samples:
        return insights

    avg_hr = sum(s.heart_rate for s in samples) / len(samples)

    if avg_hr > 90:
        insights.append("High average heart rate detected")

    total_steps = sum(s.steps_delta for s in samples)
    if total_steps < 3000:
        insights.append("Low activity level")

    avg_spo2 = sum(s.spo2 for s in samples) / len(samples)
    if avg_spo2 < 95:
        insights.append("Low oxygen level")

    return insights