class BaseHandler:
    def process(self):
        pass  # end of chain — no print needed

class LogMixin(BaseHandler):
    def process(self):
        print("Logging start")
        super().process()
        print("Logging end")

class AuthMixin(BaseHandler):
    def process(self):
        print("Authenticating user")
        super().process()

class APIHandler(LogMixin, AuthMixin):
    def process(self):
        print("Handling API request")
        super().process()

class ConcreteHandler(APIHandler):
    def process(self):
        print("ConcreteHandler")
        super().process()

if __name__ == "__main__":
    handler = ConcreteHandler()
    handler.process()
