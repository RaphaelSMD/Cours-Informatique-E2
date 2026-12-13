class Vehicule : #classe mère
    def __init__(self, name : str, in_intervention : bool = False): 
        self.name=name
        self.in_intervention = in_intervention

    def start_intervention(self):
        self.in_intervention = True

    def end_intervention(self):
        self.in_intervention = False

    def __str__(self):
        etat = "intervention" if self.in_intervention else "station"
        return f"{self.name} - {etat}"

class FireTruck(Vehicule): #classe fille
    def __init__(self,name, water_level : int = 1000):
        super().__init__(name)
        self.water_level = water_level

    def use_water(self,liters):
        if not self.in_intervention:
            raise ValueError("Le camion doit être en intervention pour utiliser de l'eau.")
        if self.water_level < liters:
            raise ValueError("Il n'y a pas assez d'eau dans la citerne.")
        self.water_level -= liters

    def refill(self):
        self.water_level = 1000

    def __str__(self):
        if self.water_level > 0:
            return f"Fire Truck {super().__str__()} - {self.water_level}"
        return f"Fire Truck {super().__str__()} - empty tank"

class Ambulance(Vehicule):
    def __init__(self, name: str):
        super().__init__(name)
        self.nb_patients = 0

    def patient_enter(self, nb: int):
        self.nb_patients += nb

    def patient_leave(self, nb: int):
        if nb > self.nb_patients:
            raise ValueError("Impossible de faire sortir plus de patients qu'il n'y en a à bord.")
        self.nb_patients -= nb

    def __str__(self):
        if self.nb_patients > 0:
            return f"Ambulance {super().__str__()} - {self.nb_patients} patients"
        return f"Ambulance {super().__str__()} - no patients"


class RescueHelicopter(Vehicule):
    def __init__(self, name: str):
        super().__init__(name)
        self.mission = ""

    def __str__(self):
        if self.mission != "":
            return f"Rescue helicopter {super().__str__()} - {self.mission}"
        return f"Rescue helicopter {super().__str__()} - no mission"


class FireStation:
    def __init__(self):
        self.fire_trucks = []
        self.ambulances = []
        self.helicopters = []

    def add_truck(self, vehicule: FireTruck):
        self.fire_trucks.append(vehicule)

    def add_ambulance(self, vehicule: Ambulance):
        self.ambulances.append(vehicule)

    def add_helicopter(self, vehicule: RescueHelicopter):
        self.helicopters.append(vehicule)

    def __str__(self):
        res = "[FireStation]\n"
        for truck in self.fire_trucks:
            res += f"{truck}\n"
        for amb in self.ambulances:
            res += f"{amb}\n"
        for heli in self.helicopters:
            res += f"{heli}\n"
        return res


# --- Programme principal ---
if __name__ == "__main__":
    # 1. Créer une caserne
    caserne = FireStation()

    # 2. Créer un véhicule de chaque type et les afficher
    camion = FireTruck("Camion FPT")
    ambulance = Ambulance("VSAV 1")
    helico1 = RescueHelicopter("Dragon 75")

    print(camion)
    print(ambulance)
    print(helico1)
    print("---")

    # 3. Ajouter les véhicules à la caserne
    caserne.add_truck(camion)
    caserne.add_ambulance(ambulance)
    caserne.add_helicopter(helico1)

    # 4. Faire partir le camion en intervention et utiliser 400L d'eau
    camion.start_intervention()
    camion.use_water(400)

    # 5. Créer un nouvel hélicoptère, lui donner une mission, le faire décoller et l'ajouter
    helico2 = RescueHelicopter("Dragon 69")
    helico2.mission = "forest fire"
    helico2.start_intervention()
    caserne.add_helicopter(helico2)

    # 6. Afficher la caserne complète
    print(caserne)

        