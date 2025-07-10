import time
from datetime import datetime
from monitoring.analytics import Analytics
from agents.content_agent import ContentAgent
from config import Config


class TaskScheduler:
    def __init__(self):
        self.analytics = Analytics()
        self.content_agent = ContentAgent()
        self.last_run = datetime.now()
        self.total_tasks_executed = 0  # Contatore globale dei task eseguiti
        self.max_tasks = 30  # Massimo numero di task da eseguire

    def determine_next_tasks(self, new_topics):
        """Choose next tasks to run based on current database state"""
        tasks = []

        if self.total_tasks_executed < self.max_tasks:
            existing_topics = self.analytics.get_existing_topics(include_algorithms=True)

            # Se non ci sono più topic da processare, chiedine di nuovi
            if not new_topics:
                new_topics.extend(self.content_agent.get_new_topics(existing_topics))

            # Filtra quelli già esistenti
            missing_topics = [t for t in new_topics if t not in existing_topics]
            print(f"Missing topics: {missing_topics}")

            for topic in missing_topics[:3]:
                tasks.append({
                    'type': 'new_algorithm',
                    'topic': topic,
                    'priority': 1
                })

        return tasks

    def execute_task(self, task):
        """Execute a single task and return result"""
        if task['type'] == 'new_algorithm':
            result = self.content_agent.generate_new_algorithm(task['topic'])
            self.total_tasks_executed += 1  # Incrementa il contatore
            return f"Algorithm created: {result}"

        elif task['type'] == 'improve_page':
            # TODO: implement page improvement
            self.total_tasks_executed += 1  # Incrementa il contatore
            return f"Improved page: {task['page_id']}"

        return f"Unknown task type: {task['type']}"

    def run_cycle(self, new_topics):
        """Run a single task cycle: determine, execute, log"""
        # Ricalcola sempre i prossimi task basandosi sullo stato attuale del DB
        tasks = self.determine_next_tasks(new_topics)

        if not tasks:
            print("No tasks available.")
            return None

        # Prendi il task con la priorità più alta
        task = max(tasks, key=lambda x: x['priority'])
        print(f"Executing task: {task}")

        # Esegui il singolo task
        result = self.execute_task(task)
        self.last_run = datetime.now()

        print(f"Task completed at {self.last_run}: {result}")
        print(f"Total tasks executed: {self.total_tasks_executed}/{self.max_tasks}")

        # Salva i risultati nel log
        with open("task_log.log", "a") as log:
            log.write(f"Task at {self.last_run}:\n")
            log.write(f"- {result}\n")
            log.write(f"Total tasks: {self.total_tasks_executed}/{self.max_tasks}\n\n")

        return result


def main_loop():
    try:
        scheduler = TaskScheduler()
        cycle_index = 0
        new_topics = []  # Questa lista verrà aggiornata dinamicamente

        while scheduler.total_tasks_executed < scheduler.max_tasks:
            print(f"\n=== Cycle {cycle_index} started ===")
            result = scheduler.run_cycle(new_topics)
            cycle_index += 1

            if result is None:
                print("No more tasks available. Exiting.")
                break

            print(f"=== Cycle {cycle_index} ended ===")
            time.sleep(Config.TASK_INTERVAL)

        print(f"Reached maximum of {scheduler.max_tasks} tasks. Total executed: {scheduler.total_tasks_executed}")
    except Exception as e:
        print(f"Error in main loop: {e}")
