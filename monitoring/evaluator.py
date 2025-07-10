import time
from monitoring.analytics import Analytics
from config import Config


# TODO
class Evaluator:
    def __init__(self):
        self.analytics = Analytics()
        self.baseline_metrics = self.get_current_metrics()

    def get_current_metrics(self):
        """Ottieni le metriche correnti del sito"""
        return {
            'total_views': self.analytics.get_total_views(),
            'avg_engagement': self.analytics.get_avg_engagement(),
            'bounce_rate': self.analytics.get_avg_bounce_rate(),
            'user_satisfaction': self.analytics.get_user_satisfaction()
        }

    def calculate_improvement(self):
        """Calcola il miglioramento rispetto alla baseline"""
        current_metrics = self.get_current_metrics()
        improvement = {}

        for metric in current_metrics:
            change = ((current_metrics[metric] - self.baseline_metrics[metric]) /
                      self.baseline_metrics[metric]) * 100
            improvement[metric] = change

        return improvement

    def adjust_strategy(self, improvement):
        """Regola la strategia basata sui risultati"""
        # Logica per adattare il comportamento del sistema
        # Es: Se il bounce rate aumenta, attiva più task di miglioramento design
        pass

    def monitor_performance(self):
        while True:
            time.sleep(Config.TASK_INTERVAL * 6)  # Ogni 6 ore

            improvement = self.calculate_improvement()
            self.adjust_strategy(improvement)

            # Aggiorna la baseline ogni settimana
            if time.time() % (7 * 24 * 3600) < Config.TASK_INTERVAL:
                self.baseline_metrics = self.get_current_metrics()
