""""""
from stat import filemode

"""1. What is Logging?
Logging is the process of recording events that happen while a program is running."""
"""
ఉదాహరణకు, మన Python application‌లో:
- Application ఎప్పుడు start అయింది?
- User login అయ్యాడా లేదా?
- Database connection fail అయిందా?
- ఏ line దగ్గర error వచ్చింది?
ఈ సమాచారాన్ని record చేయడానికి logging ఉపయోగిస్తాం.
"""
# 2. print() vs logging
# Using print()
# print("Application started")
# print("Something went wrong")
#
# import logging
#
# logging.basicConfig(level=logging.DEBUG)
#
# logging.debug("Debugging information")
# logging.info("Application started")
# logging.warning("Something may go wrong")
# logging.error("Something went wrong")
# logging.critical("Application failure")

"""
4. basicConfig() ఎలా పనిచేస్తుంది?
"""
# import logging
#
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )
#
# logging.info("Python logging started")
# logging.error("Database connection failed")

"""
basicConfig()లోని ముఖ్యమైన parameters:
Parameter	ఉపయోగం
level	ఏ severity నుంచి messages చూపించాలో నిర్ణయిస్తుంది
format	Log message ఎలా కనిపించాలో నిర్ణయిస్తుంది
filename	Logs‌ను file‌లో save చేస్తుంది
filemode	File‌ను append (a) లేదా overwrite (w) చేయాలా నిర్ణయిస్తుంది
datefmt	Timestamp format మార్చుతుంది
"""
"""
5. Logging‌ను file‌లో save చేయడం
"""
import logging
#
# logging.basicConfig(
#     filename="app.log",
#     level=logging.DEBUG,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )
#
# logging.info("Application started")
# logging.warning("Invalid input received")
# logging.error("Unable to connect to database")

# logging.basicConfig(
#     filename="app.log",
#     filemode='w',
#     level=logging.DEBUG,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )
# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logging.exception("An error occurred")


# import logging
#
# logging.basicConfig(level=logging.WARNING)
#
# logging.debug("Debug message") # DEBUG, INFO messages కనిపించవు.
#
# logging.info("Info message")     #     ఎందుకంటే మనం WARNING level‌ను configure చేశాం
# logging.warning("Warning message")
# logging.error("Error message")
# logging.critical("Critical message")
"""
7. Real-time example — Login system
"""
# import logging
#
# logging.basicConfig(
#     filename="login.log",
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s"
# )
#
# def login(username, password):
#     if username == "raju" and password == "python123":
#         logging.info("Login successful")
#         return True
#
#     logging.warning("Login failed")
#     return False
#
# login("raju", "python123")
# login("raju", "wrong")
"""
Logger అంటే ఏమిటి?
Logger is a object which is used to create log messages .

logging.getLogger()
"""
# import logging
#
# logging.basicConfig(level=logging.INFO)
#
# logger = logging.getLogger("my_application")
#
# logger.info("Application started")
# logger.warning("Unexpected input")
# logger.error("Operation failed")
"""
16. datefmt
Timestamp format మార్చడానికి datefmt ఉపయోగిస్తాం.
"""
# import logging
#
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(levelname)s - %(message)s",
#     datefmt="%Y-%m-%d %H:%M:%S"
# )
#
# logging.info("Application started")

"""
Placeholder	           Meaning
%(asctime)s   ->	  Log record creation time‌ను formatted string‌గా చూపిస్తుంది
%(name)s	  ->      Logger పేరు
%(levelname)s ->      Logging level
%(message)s   ->      Actual log message
%(filename)s  ->      Source filename
%(module)s	  ->      Module పేరు saved file name ex: logging_concept
%(funcName)s  ->	  Function పేరు
%(lineno)d	  ->      Log call ఉన్న line number
%(process)d	  ->      Process ID
%(thread)d	  ->      Thread ID
"""
"""
17. Handler అంటే ఏమిటి?
A Handler determines where log records are sent.


| Handler | Purpose |
|---|---|
| `StreamHandler` | Console లేదా stream‌కు పంపడం |
| `FileHandler` | File‌లో save చేయడం |
| `RotatingFileHandler` | File size ఆధారంగా log files rotate చేయడం |
| `TimedRotatingFileHandler` | సమయాన్ని బట్టి log files rotate చేయడం |
| `NullHandler` | Log records‌ను ఎక్కడికీ పంపకుండా ఉండటం |
| `QueueHandler` | Queue ద్వారా log records పంపడం |
"""
# import logging
#
# logger = logging.getLogger("my_app")
# logger.setLevel(logging.DEBUG)
#
# console_handler = logging.StreamHandler()
# console_handler.setLevel(logging.INFO)
#
# formatter = logging.Formatter(
#     "%(name)s - %(levelname)s - %(message)s"
# )
#
# console_handler.setFormatter(formatter)
#
# logger.addHandler(console_handler)
#
# logger.debug("Debug message")
# logger.info("Application started")
# logger.error("Something failed")

"""
19. FileHandler
"""
# import logging
#
# logger = logging.getLogger("file_app")
# logger.setLevel(logging.DEBUG)
#
# file_handler = logging.FileHandler(
#     "application.log",
#     encoding="utf-8"
# )
#
# file_handler.setLevel(logging.DEBUG)
#
# formatter = logging.Formatter(
#     "%(asctime)s - %(levelname)s - %(message)s"
# )
#
# file_handler.setFormatter(formatter)
# logger.addHandler(file_handler)
#
# logger.debug("Debug information")
# logger.info("Application started")
# logger.error("An error occurred")


"""
Console + File Logging
"""
# import logging
#
# logger=logging.getLogger("Raju")
# logger.setLevel(logging.DEBUG)
#
# formatter=logging.Formatter(
#     "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
# )
# console_streamhandler=logging.StreamHandler()
# console_streamhandler.setLevel(logging.INFO)
#
# console_streamhandler.setFormatter(formatter)
#
# logger.addHandler(console_streamhandler)
# # for file logs
# file_handler = logging.FileHandler(
#     "raj.log",
#     encoding="utf-8",
# )
# file_handler.setLevel(logging.DEBUG)
# file_handler.setFormatter(formatter)
#
# logger.addHandler(file_handler)
#
# logger.debug("Debug details")
# logger.info("Application started")
# logger.error("Database connection failed")


"""
logger.exception()--- error+Traceback
"""

# import logging
#
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(levelname)s - %(message)s"
# )
#
# logger = logging.getLogger(__name__)
#
# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logger.exception("Calculation failed")

"""
logger.error()--only error msg
"""
# import logging
#
# logging.basicConfig(
#     level=logging.DEBUG,
#     format="%(levelname)s - %(message)s"
# )
#
# logger = logging.getLogger(__name__)
#
# try:
#     result = 10 / 0
# except ZeroDivisionError:
#     logger.error("Calculation failed")

"""
multiple logger objects
"""
import logging
logger1 = logging.getLogger("Ram")
logger2 = logging.getLogger("Rama")
logger3 = logging.getLogger("Raju")
logging.basicConfig(
    level=logging.DEBUG,
    format="%(name)s - %(levelname)s - %(message)s - %(module)s "
)
logger1.debug("Debug information")
logger3.info("Application started")
logger2.error("An error occurred")