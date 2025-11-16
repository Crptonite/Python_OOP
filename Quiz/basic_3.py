from abc import ABC, abstractmethod
from typing import Any

class Database(ABC):
    @abstractmethod
    def connect(self, connection_string: str) -> None:
        pass

    @abstractmethod
    def disconnect(self) -> None:
        pass

    @abstractmethod
    def execute_query(self, query: str) -> Any:
        pass
      
class MySQLDatabase(Database):
  def connect(self):
    return "Connected to MySQL Database."
  def disconnect(self):
    return "Disconnected from MySQL Database."
  def execute_query(self, query):
    return f"Executing '{query}' on MySQL Database."

class MongoDBDatabase(Database):
  def connect(self):
    return "Connected to MongoDB Database."
  def disconnect(self):
    return "Disconnected from MongoDB Database."
  def execute_query(self, query):
    return f"Executing '{query}' on MongoDB Database."
for db in [MySQLDatabase(), MongoDBDatabase()]:
  print(db.connect())
  print(db.execute_query("SELECT * FROM users"))
  print(db.disconnect())

class Notification(ABC):
  @abstractmethod
  def send(self, message: str) -> None:
      pass

class EmailNotification(Notification):
  def send(self, message: str) -> None:
    return f"Sending Email with message: {message}"
class SMSNotification(Notification):
  def send (self, message):
    return f"Sending SMS with message: {message}"

for notification in [EmailNotification(), SMSNotification()]:
  print(notification.send("Hello, this is a test notification!"))


class Document(ABC):
  @abstractmethod
  def save(self, content):
    pass

class WordDocument(Document):
  def save(self, content):
    return f"Saving content to Word Document: {content}"

class PDFDocument(Document):
  def save(self, content):
    return f"Saving content to PDF Document: {content}"

for d in [WordDocument(), PDFDocument()]:
    print(d.save(content="This is a sample document."))
    
class Logger(ABC):
  @abstractmethod
  def log(self, message):
    pass

class Filelogger(Logger):
  def log(self, message):
    return f"Logging to file: {message}"

class ConsoleLogger(Logger):
  def log(self, message):
    return f"Logging to console: {message}"

for logger in [Filelogger(), ConsoleLogger()]:
  print(logger.log("This is a log message."))
  
class A:
  def loop(self):
    for i in range(2):
      j = 0
      while j < 2:
        print(i + j , end='\n')
        j += 1

A().loop()

class Loop:
  def __init__(self):
    self.n = 0

  def run(self):
    while self.n < 3:
      for i in range(self.n):
        print(i, end='\n')
      self.n += 1
Loop().run()

class Demo: 
  def show(self, n):
    while n > 0:
      for i in range(n):
        print(i, end='\n')
      n -= 2
Demo().show(5)

# Q6
class Calc:
  def process(self, n):
    total = 0
    for i in range(1, n):
      j = i
      while j > 0:
        total += j
        j -= 1
    return total
print(Calc().process(4))

# Q7
class A:
  def __init__(self, n):
    self.n = n
  def print_n(self):
    for i in range(self.n):
      print(i, end='\n')
      break

A(3).print_n()

# Q8
class X:
  def run(self, num):
    while num:
      for i in range(num):
        if i == 2:
          break
        print(i, end='\n')
      num -= 2

X().run(4)

#Q9
class Counter:
  def __init__(self):
    self.count = 0
  
  def increment(self, n):
    for i in range(n):
      j = 0
      while j < i:
        self.count += j
        j += 1

obj = Counter()
obj.increment(4)
print(obj.count)

# Q10
class Mixer:
  def mix(self, text):
    for ch in text:
      i = 0
      while i < len(text)//2:
        print(ch + text[i], end='\n')
        i += 2

Mixer().mix("ABCD")