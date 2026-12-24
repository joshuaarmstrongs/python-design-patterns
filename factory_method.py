class Logger:
    def log(self, msg): raise NotImplementedError
class FileLogger(Logger):
    def log(self, msg): print("FILE:", msg)
class ConsoleLogger(Logger):
    def log(self, msg): print(msg)
def make_logger(kind):
    return {"file": FileLogger, "console": ConsoleLogger}[kind]()
