import json
from car import Racer, SupportVehicle
from car import Racer


class Garage:
    def __init__(self):
        self.cars = []
        self.load_data()

    def save_data(self):
        data = []

        for car in self.cars:
            if isinstance(car, Racer):
                car_data = {
                    "type": "Racer",
                    "car_number": car.get_car_number(),
                    "name": car.get_name(),
                    "age": car.get_age(),
                    "team": car.get_team(),
                    "speed": car.get_speed(),
                    "capacity": car.get_capacity(),
                    "races_completed": car.races_completed,
                    "laps_completed": car.laps_completed
                }
            else:
                car_data = {
                    "type": "SupportVehicle",
                    "car_number": car.get_car_number(),
                    "name": car.get_name(),
                    "age": car.get_age(),
                    "team": car.get_team(),
                    "speed": car.get_speed(),
                    "capacity": car.get_capacity(),
                    "crew_size": car.crew_size,
                    "reliability_rating": car.reliability_rating
                }

            data.append(car_data)

        with open("data.json", "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        try:
            with open("data.json", "r") as file:
                data = json.load(file)

            for car in data:
                if car["type"] == "Racer":
                    self.cars.append(
                        Racer(
                            car["car_number"],
                            car["name"],
                            car["age"],
                            car["team"],
                            car["speed"],
                            car["capacity"],
                            car["races_completed"],
                            car["laps_completed"]
                        )
                    )
                else:
                    self.cars.append(
                        SupportVehicle(
                            car["car_number"],
                            car["name"],
                            car["age"],
                            car["team"],
                            car["speed"],
                            car["capacity"],
                            car["crew_size"],
                            car["reliability_rating"]
                        )
                    )

        except FileNotFoundError:
            self.cars = []
        except json.JSONDecodeError:
            self.cars = []

    def check_in(self):
        car_number = input("Enter Car Number: ")

        for car in self.cars:
            if car.get_car_number() == car_number:
                print("Car Number already exists!")
                return

        name = input("Enter Full Name: ")
        age = int(input("Enter Age: "))
        team = input("Enter Racing Team: ")
        speed = float(input("Enter Speed: "))
        capacity = float(input("Enter Capacity: "))

        car_type = input("Enter Type (Racer/Support): ").lower()

        if car_type == "racer":
            races_completed = int(input("Number of Races Completed: "))
            laps_completed = int(input("Laps Completed: "))

            new_car = Racer(
                car_number,
                name,
                age,
                team,
                speed,
                capacity,
                races_completed,
                laps_completed
            )

        elif car_type == "support":
            crew_size = int(input("Crew Size: "))
            reliability_rating = float(input("Reliability Rating: "))

            new_car = SupportVehicle(
                car_number,
                name,
                age,
                team,
                speed,
                capacity,
                crew_size,
                reliability_rating
            )

        else:
            print("Invalid type.")
            return

        self.cars.append(new_car)
        self.save_data()
        print("Car Checked In Successfully!")

    def view_garage(self):
        if not self.cars:
            print("The garage is empty.")
            return

        for car in self.cars:
            car.display_info()
            print("-" * 40)

    def search_car(self):
        search = input("Enter Car Number or Name: ").lower()

        found = False

        for car in self.cars:
            if (
                search == car.get_car_number().lower()
                or search in car.get_name().lower()
            ):
                car.display_info()
                found = True

        if not found:
            print("No matching car found.")

    def tune_up(self):
        car_number = input("Enter Car Number to update: ")

        for car in self.cars:
            if car.get_car_number() == car_number:

                car.set_name(input("New Name: "))
                car.set_age(int(input("New Age: ")))
                car.set_team(input("New Team: "))
                car.set_speed(float(input("New Speed: ")))
                car.set_capacity(float(input("New Capacity: ")))

                self.save_data()
                print("Car updated successfully!")
                return

        print("Car not found.")

    def retire_car(self):
        car_number = input("Enter Car Number to retire: ")

        for car in self.cars:
            if car.get_car_number() == car_number:

                confirm = input("Are you sure? (y/n): ").lower()

                if confirm == "y":
                    self.cars.remove(car)
                    self.save_data()
                    print("Car retired successfully!")

                return

        print("Car not found.")

    def garage_report(self):
        if not self.cars:
            print("Garage is empty.")
            return

        total = len(self.cars)
        total_score = 0
        teams = {}

        for car in self.cars:
            total_score += car.calculate_performance()

            team = car.get_team()

            if team in teams:
                teams[team] += 1
            else:
                teams[team] = 1

        average = total_score / total

        print("\n===== GARAGE REPORT =====")
        print(f"Total Cars: {total}")
        print(f"Average Performance Score: {average:.2f}")

        print("\nCars Per Team:")
        for team, count in teams.items():
            print(f"{team}: {count}")