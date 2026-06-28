import os
from src.utils.logger import logger

def save_report_to_disk(data: str, filename: str = "local_storage/market_report.txt") -> str:
    """
    Saves or appends the final research findings into a localized text file on physical storage.
    Automatically establishes missing directory parameters before attempting file writes.
    """
    try:
        logger.info(f"Initiating file system write buffer for target file: '{filename}'")
        
        # Isolate directory parameters and build if missing
        dir_name = os.path.dirname(filename)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name)
            logger.info(f"Established missing runtime directories: {dir_name}")

        with open(filename, "w", encoding="utf-8") as file:
            file.write(data)
            
        logger.info(f"Successfully flushed buffer and committed file to disk: '{filename}'")
        return f"Process completed successfully. The final research file was generated at: {filename}"

    except IOError as io_err:
        logger.error(f"Physical input/output exception locked file operation: {str(io_err)}")
        return f"File System Failure: Write permission denied or device busy: {str(io_err)}"
    except Exception as e:
        logger.error(f"Unhandled system crash inside File Operation Tool pipeline: {str(e)}")
        return f"Tool Execution Interrupted: Unhandled exception during file write: {str(e)}"