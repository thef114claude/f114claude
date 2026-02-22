import statistics


class HypeAnalyzer:
    def analyze(self, mention_series: list) -> float:
        if len(mention_series) < 2:
            return 50.0

        baseline = mention_series[0] if mention_series[0] > 0 else 1.0
        latest = mention_series[-1]
        raw_growth = (latest - baseline) / baseline * 100
        growth_score = min(max(raw_growth / 2, 0), 100)

        try:
            mean = statistics.mean(mention_series)
            stdev = statistics.stdev(mention_series)
            cv = stdev / mean if mean > 0 else 1.0
            decay_resistance = max(0.0, 100.0 - cv * 100.0)
        except Exception:
            decay_resistance = 50.0

        return (growth_score * 0.6) + (decay_resistance * 0.4)
