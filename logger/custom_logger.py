import os
import logging
from datetime import datetime
import structlog
import sys
class CustomLogger:
    def __init__(self, log_dir="logs"):
        # Ensure logs directory exists
        self.logs_dir = os.path.join(os.getcwd(), log_dir)
        os.makedirs(self.logs_dir, exist_ok=True)

        # Timestamped log file (for persistence)
        log_file = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
        self.log_file_path = os.path.join(self.logs_dir, log_file)
    
  
    def get_logger(self,name=__file__):
        logger_name = os.path.basename(name)

        # Configure logging for console + file (both JSON)
        file_handler = logging.FileHandler(self.log_file_path)
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(logging.Formatter("%(message)s"))  # Raw JSON lines

        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(logging.Formatter("%(message)s"))

        logging.basicConfig(
            level=logging.INFO,
            format="%(message)s",  # Structlog will handle JSON rendering
            handlers=[console_handler, file_handler]
        )

        # Configure structlog for JSON structured logging
        structlog.configure(
            processors=[
                structlog.processors.TimeStamper(fmt="iso", utc=True, key="timestamp"),
                structlog.processors.add_log_level,
                structlog.processors.EventRenamer(to="event"),
                structlog.processors.JSONRenderer()
            ],
            logger_factory=structlog.stdlib.LoggerFactory(),
            cache_logger_on_first_use=True,
        )

        return structlog.get_logger(logger_name)


# # --- Usage Example ---
# if __name__ == "__main__":
#     logger = CustomLogger().get_logger(__file__)
#     logger.info("User uploaded a file", user_id=123, filename="report.pdf")
#     logger.error("Failed to process PDF", error="File not found", user_id=123)




class Custlogger:
    def __init__(self,log_dir="logs"):
        self.log_dir=os.path.join(os.getcwd(log_dir))
        os.makedirs(self.log_dir,exist_ok=True)
        log_file=f'{datetime.now().strftime("%d_%m_%y_%H_%M_%s")}.log'
        self.path=os.path.join( self.log_dir,log_file)

    def get_log(self,name=__file__):
        filename=os.path.join(name)
        filehandler=logging.FileHandler(self.path)
        filehandler.setLevel(logging.INFO)
        filehandler.setFormatter(logging.Formatter('%(messages)s'))

        stremhandler=logging.StreamHandler(sys.strder)
        stremhandler.setLevel(logging.INFO)
        stremhandler.setFormatter(logging.Formatter("%(messages)s"))




        logging.basicConfig(
            
            level=logging.INFO,
            filename=filename,
            format='%(message)s',
            handlers=[filehandler,stremhandler]
        )
        structlog.configure(
            processor=[

                structlog.processors.TimeStamper(fmt="iso", utc=True, key="timestamp"),
                structlog.processors.add_log_level,
                structlog.processors.EventRenamer(to="event"),
                structlog.processors.JSONRenderer()


            ],
            logger_factory=structlog.stdlib.LoggerFactory(),
            cache_logger_on_first_use=True,
        )

        return structlog.get_log(filename)

        
        
        


