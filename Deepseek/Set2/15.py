import json
class Vehicle:
  def __init__(self, plate, driver):
    self.plate = plate
    self.driver = driver
    self.logs = {}
  def log_trip(self, date, distance):
    self.logs[date] = self.logs.get(date, 0) + distance
    
  def total_distance(self):
    return sum(self.logs.values())
  
  def to_dict(self):
    """Return student data as a dictionary."""
    return {
        "Plate": self.plate,
        "driver": self.driver,
        "logs": self.logs
    }

class Fleet:
  def __init__(self):
    self.vehicles = {}
    
  def add_vehicle(self, vehicle):
    self.vehicles[vehicle.plate] = vehicle
  
  def log_trip(self, plate, date, distance):
    if plate in self.vehicles:
      self.vehicles[plate].log_trip(date, distance)
      
  def get_most_used_vehicle(self):
    if not self.vehicles:
      return None
    return max(self.vehicles.values(), key = lambda v: v.total_distance()).plate
  
  def save_to_json(self, filename):
      data = {plate: vehicle.to_dict() for plate, vehicle in self.vehicles.items()}
      with open(filename, "w") as f:
          json.dump(data, f, indent=4)
      print(f"Data saved to {filename}")

if __name__ == "__main__":
    f = Fleet()

    v1 = Vehicle("SGX1234", "Alice")
    v2 = Vehicle("SGZ5678", "Bob")

    f.add_vehicle(v1)
    f.add_vehicle(v2)

    f.log_trip("SGX1234", "2025-01-01", 50)
    f.log_trip("SGX1234", "2025-01-02", 40)
    f.log_trip("SGZ5678", "2025-01-01", 20)

    print("Most used:", f.get_most_used_vehicle())  # SGX1234
    
    f.save_to_json("fleet.json")