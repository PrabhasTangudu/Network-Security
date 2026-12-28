'''
It creates a logs/ folder with a timestamped subfolder and .log file inside it.
Any time your project calls logging.info("Some message"), Python appends a neat, 
timestamped line to that file showing the exact time, line number, and message.
'''


import logging 
import os
from datetime import datetime

LOG_FILE=f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

logs_path=os.path.join(os.getcwd(),"logs",LOG_FILE)
os.makedirs(logs_path,exist_ok=True)


LOG_FILE_PATH=os.path.join(logs_path,LOG_FILE)


logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s ] %(lineno)d %(name)s -%(levelname)s -%(message)s",
    level=logging.INFO
)