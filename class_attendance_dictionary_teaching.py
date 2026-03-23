# This list stores attendance records as dictionaries.
# Each record contains:
# student_id, name, date, status, and note
attendance_records = []

# Keep running the menu until the user exits.
while True:
    print("\n" + "=" * 50)
    print("      CLASS ATTENDANCE SYSTEM")
    print("        DICTIONARY VERSION")
    print("=" * 50)
    print("1. Add Attendance Record")
    print("2. View All Records")
    print("3. Search Record by Student ID")
    print("4. Update Attendance Record")
    print("5. Delete Attendance Record")
    print("6. Show Attendance Summary")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    # Add a new attendance record.
    if choice == "1":
        print("\nADD ATTENDANCE RECORD")
        student_id = input("Enter student ID: ")
        date = input("Enter date (e.g. 2026-03-23): ")

        # Check whether this student already has attendance for the same date.
        record_exists = False
        for record in attendance_records:
            if record["student_id"] == student_id and record["date"] == date:
                record_exists = True
                break

        if record_exists:
            print("Attendance for this student on this date already exists.")
        else:
            name = input("Enter student name: ")
            status = input("Enter attendance (Present/Absent): ")
            note = input("Enter short note: ")

            attendance_records.append(
                {
                    "student_id": student_id,
                    "name": name,
                    "date": date,
                    "status": status,
                    "note": note,
                }
            )
            print("Attendance record added successfully.")

    # Show all records.
    elif choice == "2":
        print("\nALL ATTENDANCE RECORDS")
        if len(attendance_records) == 0:
            print("No records found.")
        else:
            count = 1
            for record in attendance_records:
                print("-" * 50)
                print("Record", count)
                print("Student ID: ", record["student_id"])
                print("Name:       ", record["name"])
                print("Date:       ", record["date"])
                print("Status:     ", record["status"])
                print("Note:       ", record["note"])
                count = count + 1
            print("-" * 50)

    # Search records by student ID.
    elif choice == "3":
        print("\nSEARCH RECORD")
        search_id = input("Enter student ID to search: ")
        found = False

        for record in attendance_records:
            if record["student_id"] == search_id:
                print("-" * 50)
                print("Student ID: ", record["student_id"])
                print("Name:       ", record["name"])
                print("Date:       ", record["date"])
                print("Status:     ", record["status"])
                print("Note:       ", record["note"])
                found = True

        if found == False:
            print("No record found for that student ID.")

    # Update a specific record using student ID and date.
    elif choice == "4":
        print("\nUPDATE ATTENDANCE RECORD")
        update_id = input("Enter student ID: ")
        update_date = input("Enter date of record to update: ")
        found = False

        for record in attendance_records:
            if record["student_id"] == update_id and record["date"] == update_date:
                print("Enter new details below.")
                record["name"] = input("Enter new name: ")
                record["status"] = input("Enter new attendance (Present/Absent): ")
                record["note"] = input("Enter new short note: ")
                print("Attendance record updated successfully.")
                found = True
                break

        if found == False:
            print("Record not found.")

    # Delete a record using student ID and date.
    elif choice == "5":
        print("\nDELETE ATTENDANCE RECORD")
        delete_id = input("Enter student ID: ")
        delete_date = input("Enter date of record to delete: ")
        found = False

        for record in attendance_records:
            if record["student_id"] == delete_id and record["date"] == delete_date:
                attendance_records.remove(record)
                print("Attendance record deleted successfully.")
                found = True
                break

        if found == False:
            print("Record not found.")

    # Count present and absent records.
    elif choice == "6":
        print("\nATTENDANCE SUMMARY")
        if len(attendance_records) == 0:
            print("No records available.")
        else:
            present_count = 0
            absent_count = 0

            for record in attendance_records:
                status_lower = record["status"].lower()
                if status_lower == "present":
                    present_count = present_count + 1
                elif status_lower == "absent":
                    absent_count = absent_count + 1

            print("Total records:", len(attendance_records))
            print("Present:", present_count)
            print("Absent:", absent_count)

    # Exit the program.
    elif choice == "7":
        print("Exiting program. Goodbye.")
        break

    # Message for invalid input.
    else:
        print("Invalid choice. Please enter a number from 1 to 7.")
