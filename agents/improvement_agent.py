from core.api_handler import DeepSeekAPI
from monitoring.analytics import Analytics
from db import DatabaseManager


class ImprovementAgent:
    def __init__(self):
        self.api = DeepSeekAPI()
        self.db = DatabaseManager()
        self.analytics = Analytics()

    def improve_algorithm_page(self, algorithm_id):
        # Recupera dati esistenti
        algorithm_data = self.db.get_algorithm(algorithm_id)
        analytics_data = self.analytics.get_page_analytics(algorithm_id)

        prompt = f"""
        Migliora la seguente pagina algoritmica considerando:
        - Metriche di coinvolgimento: {analytics_data}
        - Contenuto attuale: {str(algorithm_data)[:2000]}

        Focus sui seguenti aspetti:
        1. Spiegare meglio la complessità temporale
        2. Aggiungere visualizzazione animata
        3. Correggere imprecisioni storiche
        4. Aggiornare implementazioni con best practices
        5. Aggiungere sezione "Variazioni" se rilevante

        Ritorna solo il JSON migliorato nello stesso formato.
        """

        response = self.api.generate_content(prompt)
        improved_data = self.api.parse_algorithm(response)

        if improved_data:
            # Applica miglioramenti
            self.db.update_algorithm(algorithm_id, improved_data)
            return True
        return False

    def improve_website_design(self):
        """Migliora il design globale del sito"""
        # Implementazione simile ma per il design
        pass