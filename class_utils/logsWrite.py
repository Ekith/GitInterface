

class Output(enumerate):
    """
    Output class to handle different output types.
    """
    COMMAND = 0
    STDOUT = 1
    STDERR = 2
    INFO = 3




def write_log(message, output : Output):
    import os
    import datetime
    if output == Output.COMMAND:
        file_name = "command_log"
    elif output == Output.STDOUT:
        file_name = "stdout_log"
    elif output == Output.STDERR:
        file_name = "stderr_log"
    elif output == Output.INFO:
        file_name = "info_log"
        
    else:
        raise ValueError("Invalid output type")
    
    log_directory = os.path.join(os.path.dirname(__file__), 'logs')
    if not os.path.exists(log_directory):
        os.makedirs(log_directory)
    log_file_path = os.path.join(log_directory, file_name)
    
    with open(log_file_path, 'a') as log_file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file.write(f"{timestamp} - {message}\n")