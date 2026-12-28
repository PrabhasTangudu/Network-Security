import sys
from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __init__(self,error_message , error_details:sys):
        self.error_message = error_message
        # The two underscores (_, _) mean "ignore the first two, I don't need them."
        # exc_tb grabs the 3rd item (the traceback—basically the exact map 
        # pointing to where the crash happened).
        _,_,exc_tb = error_details.exc_info()

        self.line_no = exc_tb.tb_lineno
        # Follows the traceback map to the code file and
        # pulls out the full file path/name where the error happened.
        self.file_name = exc_tb.tb_frame.f_code.co_filename

    
    def __str__(self):
        return 'Error occured in python script name [{0}] line number [{1}] error message [{2}]'.format(self.file_name,self.line_no,str(self.error_message))
        
    



if __name__ == "__main__":
    try:
        logger.logging.info('Entred the try block')
        a=1/0
        print('This will not be printed')
    except Exception as e:
        print(e)
        logger.logging.info('Divide by zero error')
        raise NetworkSecurityException(e,sys)