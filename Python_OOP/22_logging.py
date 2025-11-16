import logging

class LoggerMixin:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
        logging.basicConfig(level=logging.INFO,
                            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    def log_info(self, message, level=logging.INFO):
        self.logger.log(level, message)


class MyService(LoggerMixin):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.log_info(f"Service {self.name} initialized.", level=logging.INFO)

    def perform_action(self, action_name):
        self.log_info(f"Service '{self.name}' performing action: {action_name}", level=logging.INFO)

        if action_name == "critical_task":
            self.log_info("Critical task encountered an issue!", level=logging.ERROR)


class AnotherComponent(LoggerMixin):
    def __init__(self, component_id):
        super().__init__()
        self.component_id = component_id
        self.log_info(f"Component '{self.component_id}' created.", level=logging.DEBUG)

    def process_data(self, data):
        self.log_info(f"Component '{self.component_id}' processing data: {data}", level=logging.INFO)
        if not data:
            self.log_info("No data provided for processing.", level=logging.WARNING)


if __name__ == "__main__":
    service_a = MyService("Service A")
    service_a.perform_action("normal_operation")
    service_a.perform_action("critical_task")

    component_x = AnotherComponent("Component X")
    component_x.process_data("sample_data_123")
    component_x.process_data(None)
