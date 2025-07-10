import shutil
import os
import hashlib
from datetime import datetime
from config import Config


class ChangeManager:
    def __init__(self):
        self.backup_dir = "backups"
        os.makedirs(self.backup_dir, exist_ok=True)

    def create_backup(self, db_path):
        """Create backup before starting editing db"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(self.backup_dir, f"backup_{timestamp}.db")
        shutil.copy2(db_path, backup_path)
        print(f"Backup created at {db_path}/backup_{timestamp}.db.")
        return backup_path

    # TODO
    '''
    def apply_database_changes(self, changes):
        """Applica modifiche al database con rollback automatico"""
        self.create_backup(Config.DB_PATH)

        try:
            # Implementa logica di applicazione delle modifiche
            # ...
            return True
        except Exception as e:
            self.restore_backup()
            return False

    def restore_backup(self):
        """Ripristina l'ultimo backup valido"""
        backups = sorted(os.listdir(self.backup_dir))
        if backups:
            latest_backup = os.path.join(self.backup_dir, backups[-1])
            shutil.copy2(latest_backup, Config.DB_PATH)

    def verify_changes(self, expected_impact, actual_impact):
        """Verifica che le modifiche abbiano l'effetto previsto"""
        return actual_impact >= expected_impact * 0.8  # Tolleranza 20%
    '''