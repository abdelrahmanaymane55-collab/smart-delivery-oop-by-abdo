# Smart Delivery Management System

OOP Assignments 01 and 02 - Python console application.
The file `Assignment01_and_02.py` contains the code of both assignments, in order.

## Assignment 01
A simple system for a delivery company. It stores shipments, delivery addresses and prices, and lets the user search for a shipment by its tracking code.

### Classes
- **DeliveryAddress**: city, street, building number, and `GetFullAddress()`.
- **Shipment**: tracking code (read-only), description, weight, delivery fee, destination, and `EstimatedCost` = DeliveryFee + (Weight x 5).
- **DeliveryCenter**: stores up to 10 shipments, with an indexer (`center[0]`) and `AddShipment()`.

### The program
1. Reads the data of three shipments and adds them to the center.
2. Prints them, then searches for one by tracking code.
3. Shows the copy behavior of `DeliveryAddress` (assignment vs `copy.copy`).

## Assignment 02
The same project, refactored to support multiple shipment types using inheritance.

### Classes
- **Shipment** (base class): now also has a delivery address, and validates every property.
- **StandardShipment**: inherits from Shipment, no extra properties.
- **ExpressShipment**: adds `ExtraFee`. Estimated cost = DeliveryFee + (Weight x 5) + ExtraFee.
- **InternationalShipment**: adds `DestinationCountry` and `CustomsFee`. Estimated cost = DeliveryFee + (Weight x 5) + CustomsFee.
- **DeliveryCenter**: now has a `CenterName`, stores up to 20 shipments, and adds `RemoveShipment()` and `PrintAllShipments()`.

### Validation rules
- Description and Destination cannot be empty.
- Weight and DeliveryFee must be greater than 0.
- ExtraFee and CustomsFee must be 0 or more.
- DestinationCountry cannot be empty.

### The program
1. Reads the center name and the data of one standard, one express and one international shipment.
2. Adds them to the center and prints all shipments.
3. Searches for a shipment by tracking code.
4. Removes a shipment by tracking code and prints the remaining ones.

## How to run
```
python Assignment01_and_02.py
```
The Assignment 01 part runs first. When it finishes, the Assignment 02 part starts, so the data is entered twice (once for each assignment).

## Author
Abdelrahman Ayman El Desouky
