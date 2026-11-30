import copy

# Classes

# Create Class DeliveryAddress
class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.City = city
        self.Street = street
        self.BuildingNumber = buildingNumber

    def GetFullAddress(self):
        return str(self.BuildingNumber) + " " + self.Street + " St, " + self.City


# Create Class Shipment
class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        # private fields
        self.__trackingCode = trackingCode
        self.__description = "No description"
        self.__weight = 1
        self.__deliveryFee = deliveryFee
        self.Destination = destination
        # these two use the properties so the validation runs
        self.Description = description
        self.Weight = weight

    # TrackingCode: read only
    @property
    def TrackingCode(self):
        return self.__trackingCode

    # Description: read/write with validation
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value.strip() != "":
            self.__description = value
        else:
            print("Description cannot be empty.")

    # Weight: read/write with validation
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Weight must be greater than 0.")

    # DeliveryFee: public getter, private setter
    @property
    def DeliveryFee(self):
        return self.__deliveryFee

    def __SetDeliveryFee(self, value):
        self.__deliveryFee = value

    # EstimatedCost: calculated property
    @property
    def EstimatedCost(self):
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__SetDeliveryFee(newFee)

    def PrintShipment(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", self.Weight)
        print("Delivery Fee  :", self.DeliveryFee)
        print("Destination   :", self.Destination.GetFullAddress())
        print("Estimated Cost:", self.EstimatedCost)


# Create Class DeliveryCenter
class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    # indexer: get
    def __getitem__(self, index):
        if index >= 0 and index < 10:
            return self.__shipments[index]
        return None

    # indexer: set
    def __setitem__(self, index, shipment):
        if index >= 0 and index < 10:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# main
def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments and add them
    for i in range(3):
        print("--- Shipment", i + 1, "---")
        trackingCode = input("Tracking code: ")
        description = input("Description: ")
        weight = float(input("Weight: "))
        deliveryFee = float(input("Delivery fee: "))
        city = input("City: ")
        street = input("Street: ")
        buildingNumber = int(input("Building number: "))

        address = DeliveryAddress(city, street, buildingNumber)
        shipment = Shipment(trackingCode, description, weight, deliveryFee, address)
        center.AddShipment(shipment)
        print()

    # d. Print the three shipments using the indexer
    print("===== All Shipments =====")
    for i in range(3):
        center[i].PrintShipment()
        print()

    # e. Ask for a tracking code
    code = input("Enter a tracking code to search: ")

    # f. Print the shipment if found
    found = False
    for i in range(10):
        s = center[i]
        if s is not None and s.TrackingCode == code:
            s.PrintShipment()
            found = True
            break
    if not found:
        print("Shipment not found.")

    # g. Demonstrate the DeliveryAddress copy behavior
    print()
    print("===== Copy Behavior =====")
    address1 = DeliveryAddress("Cairo", "Saad Zaghloul", 15)

    # normal assignment: both names point to the same object
    address2 = address1
    address2.City = "Sharqia"
    address2.Street = "Al Mohafaza"
    address2.BuildingNumber = 8
    print("address1:", address1.GetFullAddress())
    print("address2:", address2.GetFullAddress())

    # real copy: a new separate object
    address3 = copy.copy(address1)
    address3.City = "Cairo"
    address3.Street = "Saad Zaghloul"
    address3.BuildingNumber = 15
    print("address1:", address1.GetFullAddress())
    print("address3:", address3.GetFullAddress())


main()
