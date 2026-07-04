from core.database import create_database
from core.monitor import start_monitoring


folder_path = "test_folder"
baseline_file = "data/baseline.json"


create_database()
start_monitoring(folder_path, baseline_file)