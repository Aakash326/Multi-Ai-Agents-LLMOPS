import subprocess
import threading
import time
import os
from dotenv import load_dotenv
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger=get_logger(__name__)

load_dotenv()

# Get the project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_backend():
    try:
        logger.info("starting backend service..")
        # Set up environment with PYTHONPATH
        env = os.environ.copy()
        env['PYTHONPATH'] = PROJECT_ROOT
        
        # Ensure logs directory exists and create log file path
        log_dir = os.path.join(PROJECT_ROOT, "logs")
        os.makedirs(log_dir, exist_ok=True)
        log_path = os.path.join(log_dir, "backend.log")

        # Open a log file to capture backend output
        with open(log_path, "wb") as log_file:
            process = subprocess.Popen(
                ["uvicorn" , "app.backend.api:app" , "--host" , "127.0.0.1" , "--port" , "9999"],
                cwd=PROJECT_ROOT,
                env=env,
                stdout=log_file,
                stderr=log_file
            )
        logger.info(f"Backend process started with PID: {process.pid}. Output is being logged to {log_path}")

    except Exception as e:
        logger.error(f"Problem starting backend service: {e}")
        raise CustomException("Failed to start backend" , e)
    
def run_frontend():
    try:
        logger.info("Starting Frontend service")
        # Set up environment with PYTHONPATH
        env = os.environ.copy()
        env['PYTHONPATH'] = PROJECT_ROOT
        subprocess.run(["streamlit" , "run" , "app/frontend/ui.py"], 
                      check=True, cwd=PROJECT_ROOT, env=env)
    except CustomException as e:
        logger.error("Problem with frontend service")
        raise CustomException("Failed to start frontend" , e)
    
if __name__=="__main__":
    try:
        threading.Thread(target=run_backend).start()
        time.sleep(2)
        run_frontend()
    
    except CustomException as e:
        logger.exception(f"CustomException occured : {str(e)}")


    