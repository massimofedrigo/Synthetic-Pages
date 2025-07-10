from config import Config
from tasks.task_scheduler import main_loop
from monitoring.evaluator import Evaluator
from core.change_manager import ChangeManager
import threading
from web.generate_website import generate


def run_autonomous_system():
    # Start the scheduler
    print("Scheduler started.")
    scheduler_thread = threading.Thread(target=main_loop)
    scheduler_thread.daemon = True
    scheduler_thread.start()

    # TODO
    '''
    # Start the evaluator
    print("Evaluator started.")
    evaluator = Evaluator()
    evaluator_thread = threading.Thread(target=evaluator.monitor_performance)
    evaluator_thread.daemon = True
    evaluator_thread.start()
    '''
    # Keep the script running
    while True:
        pass


if __name__ == "__main__":
    print("Application started.")
    # Initial checks
    ChangeManager().create_backup(Config.DB_PATH)

    # Run the system
    run_autonomous_system()
    print("Application finished.")
