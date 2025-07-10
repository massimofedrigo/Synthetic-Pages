import re
import sqlite3
import random
import time
from config import Config


class Analytics:
    def __init__(self):
        self.db_path = Config.DB_PATH
        # Stato interno per simulare metriche che cambiano nel tempo
        self._total_views = 100000
        self._avg_engagement = 120
        self._avg_bounce_rate = 0.45
        self._user_satisfaction = 4.2
        self.last_update = time.time()

    # TODO
    '''
    def get_page_analytics(self, page_id):
        """Simula dati di analytics reali per una pagina specifica"""
        # TODO: call Google Trend or other trend API 
        return {
            'views': random.randint(500, 5000),
            'avg_time': random.randint(30, 300),
            'bounce_rate': random.uniform(0.3, 0.6),
            'user_rating': round(random.uniform(3.5, 5.0), 1)
        }
    '''

    def get_trending_topics(self):
        """Get trending topics"""
        # TODO: call Google Trend or other trend API
        return ['machine learning', 'quantum computing', 'blockchain', 'computer vision']

    # TODO
    '''
    def get_low_performing_pages(self):
        """Identifica pagine con performance scarse"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, name, 
                   (SELECT COUNT(*) FROM page_views WHERE page_id = algorithms.id) AS views
            FROM algorithms
            ORDER BY views ASC
            LIMIT 10
        """)

        return [{'id': row[0], 'name': row[1], 'views': row[2]} for row in cursor.fetchall()]
    '''
    def get_existing_topics(self, include_algorithms=True, min_count=1):
        """
        Returns all existing topics in the system
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        topics = set()

        try:
            # 1. Get all categories
            '''
            cursor.execute("SELECT name FROM categories")
            categories = [row[0] for row in cursor.fetchall()]
            topics.update(categories)
            '''

            # 2. If required, add algorithms names to the topics
            if include_algorithms:
                cursor.execute("SELECT name FROM algorithms")
                algorithms = [row[0].lower() for row in cursor.fetchall()]  # Converti direttamente in minuscolo
                topics.update(algorithms)  # Aggiungi tutti i nomi in existing_topics

            '''
            if include_algorithms:
                cursor.execute("SELECT name FROM algorithms")
                algorithms = [row[0] for row in cursor.fetchall()]

                # Normalize algorithms names to use them as topics
                for algo in algorithms:
                    # Remove non-significant words
                    normalized = re.sub(r'\b(search|method|technique)\b', '', algo, flags=re.IGNORECASE)
                    parts = re.split(r'\W+', normalized)
                    topics.update([p.lower() for p in parts if p and len(p) > 2])
            '''
            # 3. Filter for min frequency (if required)
            if min_count > 1:
                # Count occurrences in algorithms
                topic_counts = {}
                for topic in topics:
                    cursor.execute("""
                        SELECT COUNT(*) 
                        FROM algorithms a
                        JOIN algorithm_category ac ON a.id = ac.algorithm_id
                        JOIN categories c ON ac.category_id = c.id
                        WHERE c.name = ? OR a.name LIKE ?
                    """, (topic, f'%{topic}%'))
                    count = cursor.fetchone()[0]
                    topic_counts[topic] = count

                # Remove topics with fewer occurrences than min_count
                topics = {t for t in topics if topic_counts.get(t, 0) >= min_count}
            print(f"Existing topics: {topics}.")
            return topics

        except sqlite3.Error as e:
            print(f"Database error in get_existing_topics: {e}")
            return set()
        finally:
            conn.close()

    # TODO
    '''    
    def get_total_views(self):
        """Restituisce il numero totale di visualizzazioni di tutte le pagine"""
        # Simula una crescita organica nel tempo
        elapsed_time = time.time() - self.last_update
        growth = elapsed_time / 3600  # Crescita per ora

        # Aggiorna il valore con una crescita simulata
        self._total_views += int(growth * random.randint(100, 500))
        self.last_update = time.time()

        return self._total_views

    def get_avg_engagement(self):
        """Restituisce il tempo medio di coinvolgimento in secondi"""
        # Simula un leggero miglioramento nel tempo
        self._avg_engagement += random.uniform(-1, 2)

        # Mantieni valori realistici
        self._avg_engagement = max(30, min(self._avg_engagement, 300))
        return self._avg_engagement

    def get_avg_bounce_rate(self):
        """Restituisce la percentuale media di abbandono (bounce rate)"""
        # Simula una leggera riduzione nel tempo
        self._avg_bounce_rate += random.uniform(-0.01, 0.005)

        # Mantieni valori realistici
        self._avg_bounce_rate = max(0.2, min(self._avg_bounce_rate, 0.7))
        return self._avg_bounce_rate

    def get_user_satisfaction(self):
        """Restituisce la soddisfazione media degli utenti (scala 1-5)"""
        # Simula un leggero miglioramento nel tempo
        self._user_satisfaction += random.uniform(-0.1, 0.15)

        # Mantieni valori realistici
        self._user_satisfaction = max(3.0, min(self._user_satisfaction, 5.0))
        return round(self._user_satisfaction, 1)
    
    '''