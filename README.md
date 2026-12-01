# Smart Delivery Management System

OOP Assignment 01 - Python console application.

## Description
A simple system for a delivery company. It stores shipments, delivery addresses and prices, and lets the user search for a shipment by its tracking code.

## Classes
- **DeliveryAddress**: city, street, building number, and `GetFullAddress()`.
- **Shipment**: tracking code (read-only), description, weight, delivery fee, destination, and `EstimatedCost` = DeliveryFee + (Weight x 5).
- **DeliveryCenter**: stores up to 10 shipments, with an indexer (`center[0]`) and `AddShipment()`.

## How to run
```
python Assignment01.py
```

The program will:
1. Read the data of three shipments.
2. Print them.
3. Ask for a tracking code and print the matching shipment, or `Shipment not found.`
4. Show the copy behavior of `DeliveryAddress`.

## Author
Abdelrahman Ayman El Desouky
