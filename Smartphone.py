class Smartphone:
    def __init__(self, brand, model, storage_capacity, battery_life):
        self.brand = brand
        self.model = model
        self.storage_capacity = storage_capacity  # in GB
        self.battery_life = battery_life  # in hours

    def make_call(self, phone_number):
        return f"Calling {phone_number} from {self.brand} {self.model}."

    def send_text(self, phone_number, message):
        return f"Sending text to {phone_number}: {message}"

    def get_specs(self):
        return {
            "Brand": self.brand,
            "Model": self.model,
            "Storage Capacity (GB)": self.storage_capacity,
            "Battery Life (hours)": self.battery_life
        }