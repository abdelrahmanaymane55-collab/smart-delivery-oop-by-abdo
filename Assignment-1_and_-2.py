# ==================== Assignment 01 ====================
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


# ==================== Assignment 02 ====================
# Classes

# Create Class DeliveryAddress (same as Assignment 01)
class DeliveryAddress:
    def __init__(self, city, street, buildingNumber):
        self.City = city
        self.Street = street
        self.BuildingNumber = buildingNumber

    def GetFullAddress(self):
        return str(self.BuildingNumber) + " " + self.Street + " St, " + self.City


# Create Class Shipment (base class)
class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, deliveryAddress):
        # private fields
        self.__trackingCode = trackingCode
        self.__description = "No description"
        self.__weight = 1
        self.__deliveryFee = 1
        self.__destination = "Unknown"
        self.DeliveryAddress = deliveryAddress
        # use the properties so the validation runs
        self.Description = description
        self.Weight = weight
        self.__SetDeliveryFee(deliveryFee)
        self.Destination = destination

    # TrackingCode: read only
    @property
    def TrackingCode(self):
        return self.__trackingCode

    # Description: cannot be empty or whitespace
    @property
    def Description(self):
        return self.__description

    @Description.setter
    def Description(self, value):
        if value.strip() != "":
            self.__description = value
        else:
            print("Description cannot be empty.")

    # Weight: must be greater than 0
    @property
    def Weight(self):
        return self.__weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__weight = value
        else:
            print("Weight must be greater than 0.")

    # DeliveryFee: public getter, private setter, must be greater than 0
    @property
    def DeliveryFee(self):
        return self.__deliveryFee

    def __SetDeliveryFee(self, value):
        if value > 0:
            self.__deliveryFee = value
        else:
            print("Delivery fee must be greater than 0.")

    # Destination: cannot be empty or whitespace
    @property
    def Destination(self):
        return self.__destination

    @Destination.setter
    def Destination(self, value):
        if value.strip() != "":
            self.__destination = value
        else:
            print("Destination cannot be empty.")

    # EstimatedCost: calculated property (subclasses can override it)
    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__SetDeliveryFee(newFee)

    # protected method: prints the lines every shipment has
    def _PrintBasicInfo(self):
        print("Tracking Code :", self.TrackingCode)
        print("Description   :", self.Description)
        print("Weight        :", f"{self.Weight:g}", "KG")
        print("Delivery Fee  :", f"{self.DeliveryFee:g}", "EGP")

    def PrintShipment(self):
        self._PrintBasicInfo()
        print("Estimated Cost:", f"{self.EstimatedCost:g}", "EGP")


# Standard Shipment: no extra properties
class StandardShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, deliveryAddress):
        super().__init__(trackingCode, description, weight, deliveryFee, destination, deliveryAddress)

    def PrintShipment(self):
        print("Standard Shipment")
        print()
        super().PrintShipment()


# Express Shipment: adds ExtraFee
class ExpressShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, deliveryAddress, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination, deliveryAddress)
        self.__extraFee = 0
        self.ExtraFee = extraFee

    # ExtraFee: must be greater than or equal to 0
    @property
    def ExtraFee(self):
        return self.__extraFee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value >= 0:
            self.__extraFee = value
        else:
            print("Extra fee cannot be negative.")

    # override EstimatedCost
    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.ExtraFee

    def PrintShipment(self):
        print("Express Shipment")
        print()
        self._PrintBasicInfo()
        print("Extra Fee     :", f"{self.ExtraFee:g}", "EGP")
        print("Estimated Cost:", f"{self.EstimatedCost:g}", "EGP")


# International Shipment: adds DestinationCountry and CustomsFee
class InternationalShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, deliveryAddress,
                 destinationCountry, customsFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination, deliveryAddress)
        self.__destinationCountry = "Unknown"
        self.__customsFee = 0
        self.DestinationCountry = destinationCountry
        self.CustomsFee = customsFee

    # DestinationCountry: cannot be empty or whitespace
    @property
    def DestinationCountry(self):
        return self.__destinationCountry

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value is not None and value.strip() != "":
            self.__destinationCountry = value
        else:
            print("Destination country cannot be empty.")

    # CustomsFee: must be greater than or equal to 0
    @property
    def CustomsFee(self):
        return self.__customsFee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value >= 0:
            self.__customsFee = value
        else:
            print("Customs fee cannot be negative.")

    # override EstimatedCost
    @property
    def EstimatedCost(self):
        return super().EstimatedCost + self.CustomsFee

    def PrintShipment(self):
        print("International Shipment")
        print()
        self._PrintBasicInfo()
        print("Destination Country :", self.DestinationCountry)
        print("Customs Fee         :", f"{self.CustomsFee:g}", "EGP")
        print("Estimated Cost      :", f"{self.EstimatedCost:g}", "EGP")


# Create Class DeliveryCenter
class DeliveryCenter:
    def __init__(self, centerName=""):
        self.CenterName = centerName
        self.__shipments = [None] * 20

    # indexer: get
    def __getitem__(self, index):
        if index >= 0 and index < 20:
            return self.__shipments[index]
        return None

    # indexer: set
    def __setitem__(self, index, shipment):
        if index >= 0 and index < 20:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def RemoveShipment(self, trackingCode):
        for i in range(20):
            s = self.__shipments[i]
            if s is not None and s.TrackingCode == trackingCode:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print("=" * 40)
        print("Delivery Center :", self.CenterName)
        print("=" * 40)
        for i in range(20):
            s = self.__shipments[i]
            if s is not None:
                s.PrintShipment()
                print()
                print("-" * 40)
                print()


# main
def ReadBasicData():
    trackingCode = input("Tracking code: ")
    description = input("Description: ")
    weight = float(input("Weight: "))
    deliveryFee = float(input("Delivery fee: "))
    destination = input("Destination: ")
    city = input("City: ")
    street = input("Street: ")
    buildingNumber = int(input("Building number: "))
    address = DeliveryAddress(city, street, buildingNumber)
    return trackingCode, description, weight, deliveryFee, destination, address


def main():
    # 1 + 2. Create a DeliveryCenter and read its name
    center = DeliveryCenter()
    center.CenterName = input("Enter Delivery Center Name: ")
    print()

    # 3 + 6. Standard shipment
    print("--- Standard Shipment ---")
    code, desc, weight, fee, dest, address = ReadBasicData()
    standard = StandardShipment(code, desc, weight, fee, dest, address)
    print()

    # 4 + 6. Express shipment
    print("--- Express Shipment ---")
    code, desc, weight, fee, dest, address = ReadBasicData()
    extraFee = float(input("Extra fee: "))
    express = ExpressShipment(code, desc, weight, fee, dest, address, extraFee)
    print()

    # 5 + 6. International shipment
    print("--- International Shipment ---")
    code, desc, weight, fee, dest, address = ReadBasicData()
    country = input("Destination country: ")
    customsFee = float(input("Customs fee: "))
    international = InternationalShipment(code, desc, weight, fee, dest, address, country, customsFee)
    print()

    # 7. Add the shipments to the center
    for shipment in [standard, express, international]:
        if center.AddShipment(shipment):
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full.")
    print()

    # 8. Print all shipments
    center.PrintAllShipments()

    # 9. Search for a shipment by tracking code
    code = input("Enter a tracking code to search: ")
    found = False
    for i in range(20):
        s = center[i]
        if s is not None and s.TrackingCode == code:
            print()
            s.PrintShipment()
            found = True
            break
    if not found:
        print("Shipment not found.")
    print()

    # 10. Remove a shipment by tracking code
    code = input("Enter a tracking code to remove: ")
    if center.RemoveShipment(code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")
    print()

    # 11. Print the remaining shipments
    center.PrintAllShipments()


main()
