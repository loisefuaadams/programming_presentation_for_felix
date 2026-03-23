rooms = []

while True:
    print("\n" + "=" * 50)
    print("       HOTEL MANAGEMENT SYSTEM")
    print("        DICTIONARY VERSION")
    print("=" * 50)
    print("1. Add Room")
    print("2. View All Rooms")
    print("3. Search Room")
    print("4. Book Room")
    print("5. Checkout Room")
    print("6. Delete Room")
    print("7. Show Occupancy Summary")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        print("\nADD ROOM")
        room_number = input("Enter room number: ")

        room_exists = False
        for room in rooms:
            if room["room_number"] == room_number:
                room_exists = True
                break

        if room_exists:
            print("Room already exists.")
        else:
            room_type = input("Enter room type (Single/Double): ")
            price = float(input("Enter room price per night: "))

            rooms.append(
                {
                    "room_number": room_number,
                    "room_type": room_type,
                    "price": price,
                    "status": "Available",
                    "guest_name": "",
                    "nights": 0,
                }
            )
            print("Room added successfully.")

    elif choice == "2":
        print("\nALL ROOMS")
        if len(rooms) == 0:
            print("No rooms found.")
        else:
            for room in rooms:
                print("-" * 50)
                print("Room Number: ", room["room_number"])
                print("Room Type:   ", room["room_type"])
                print("Price:       ", room["price"])
                print("Status:      ", room["status"])
                print("Guest Name:  ", room["guest_name"])
                print("Nights:      ", room["nights"])
            print("-" * 50)

    elif choice == "3":
        print("\nSEARCH ROOM")
        search_room = input("Enter room number to search: ")
        found = False

        for room in rooms:
            if room["room_number"] == search_room:
                print("Room found.")
                print("Room Number: ", room["room_number"])
                print("Room Type:   ", room["room_type"])
                print("Price:       ", room["price"])
                print("Status:      ", room["status"])
                print("Guest Name:  ", room["guest_name"])
                print("Nights:      ", room["nights"])
                found = True
                break

        if found == False:
            print("Room not found.")

    elif choice == "4":
        print("\nBOOK ROOM")
        room_number = input("Enter room number to book: ")
        found = False

        for room in rooms:
            if room["room_number"] == room_number:
                found = True
                if room["status"] == "Booked":
                    print("Room is already booked.")
                else:
                    guest_name = input("Enter guest name: ")
                    nights = int(input("Enter number of nights: "))
                    room["status"] = "Booked"
                    room["guest_name"] = guest_name
                    room["nights"] = nights
                    print("Room booked successfully.")
                break

        if found == False:
            print("Room not found.")

    elif choice == "5":
        print("\nCHECKOUT ROOM")
        room_number = input("Enter room number to checkout: ")
        found = False

        for room in rooms:
            if room["room_number"] == room_number:
                found = True
                if room["status"] == "Available":
                    print("Room is already available.")
                else:
                    bill = room["price"] * room["nights"]
                    print("Guest:", room["guest_name"])
                    print("Total bill:", bill)
                    room["status"] = "Available"
                    room["guest_name"] = ""
                    room["nights"] = 0
                    print("Checkout completed.")
                break

        if found == False:
            print("Room not found.")

    elif choice == "6":
        print("\nDELETE ROOM")
        room_number = input("Enter room number to delete: ")
        found = False

        for room in rooms:
            if room["room_number"] == room_number:
                if room["status"] == "Booked":
                    print("Cannot delete a booked room. Checkout first.")
                else:
                    rooms.remove(room)
                    print("Room deleted successfully.")
                found = True
                break

        if found == False:
            print("Room not found.")

    elif choice == "7":
        print("\nOCCUPANCY SUMMARY")
        if len(rooms) == 0:
            print("No rooms available.")
        else:
            available_count = 0
            booked_count = 0

            for room in rooms:
                if room["status"] == "Available":
                    available_count = available_count + 1
                elif room["status"] == "Booked":
                    booked_count = booked_count + 1

            print("Total rooms:", len(rooms))
            print("Available rooms:", available_count)
            print("Booked rooms:", booked_count)

    elif choice == "8":
        print("Exiting program. Goodbye.")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 8.")
