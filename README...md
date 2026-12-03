# Smart Delivery Management System - Assignment 02

OOP Assignment 02 - Python console application.
This is the continuation of Assignment 01. The project now supports multiple shipment types using inheritance.

## Description
A delivery center stores shipments of different types. The user can print all shipments, search for a shipment by its tracking code, and remove a shipment.

## Classes
- **DeliveryAddress**: city, street, building number, and `GetFullAddress()`.
- **Shipment** (base class): tracking code (read-only), description, weight, delivery fee, destination, delivery address, `EstimatedCost` = DeliveryFee + (Weight x 5), `UpdateDeliveryFee()` and `PrintShipment()`.
- **StandardShipment**: inherits from Shipment, no extra properties.
- **ExpressShipment**: inherits from Shipment, adds `ExtraFee`. Estimated cost = DeliveryFee + (Weight x 5) + ExtraFee.
- **InternationalShipment**: inherits from Shipment, adds `DestinationCountry` and `CustomsFee`. Estimated cost = DeliveryFee + (Weight x 5) + CustomsFee.
- **DeliveryCenter**: has a `CenterName`, a private array of up to 20 shipments, an indexer (`center[0]`), `AddShipment()`, `RemoveShipment()` and `PrintAllShipments()`.

## Validation rules
- Description and Destination cannot be empty.
- Weight and DeliveryFee must be greater than 0.
- ExtraFee and CustomsFee must be 0 or more.
- DestinationCountry cannot be empty.

## How to run
```
python Assignment02.py
```

The program will:
1. Read the delivery center name.
2. Read the data of one standard, one express and one international shipment.
3. Add them to the center and print all shipments.
4. Search for a shipment by tracking code.
5. Remove a shipment by tracking code.
6. Print the remaining shipments.

## Author
Abdelrahman Ayman El Desouky
