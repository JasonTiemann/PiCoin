from typing import List,Callable
import time
from io import TextIOWrapper

class Logger:
    logFuncs:List[Callable[[str],None]] = []
    logFile:TextIOWrapper = None
    def __init__(self, logFileStr:str, logFunctions:List[Callable[[str],None]]):
        self.logFuncs = logFunctions
        self.logFile = open(logFileStr,"a")
    
    def log(self, toLog:str):
        print(toLog)
        self.logFile.write(f"{time.ctime()}>  {toLog}\n")
        for logFunc in self.logFuncs:
            logFunc(toLog)

    def close(self):
        self.logFile.close()

