import sqlite3

conn = sqlite3.connect("care_cure.db", timeout=10)
cursor = conn.cursor()

def register_patient():
    print("\n--- Register New Patient ---")

    name = input("Enter patient name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    disease = input("Enter disease: ")
    contact = input("Enter contact number: ")

    cursor.execute(
    """
    INSERT INTO patients (name,age,gender,disease,contact)
    VALUES (?,?,?,?,?)
    """,
    (name,age,gender,disease,contact)
    )

    conn.commit()

    print("Patient registered successfully!")

    assign_doctor_and_bed(disease)


def assign_doctor_and_bed(disease):

    cursor.execute(
    """
    SELECT specialization
    FROM disease_specialization
    WHERE disease=?
    """,
    (disease,)
    )

    spec = cursor.fetchone()

    if spec:

        cursor.execute(
        """
        SELECT doctor_id,name
        FROM doctors
        WHERE specialization=?
        LIMIT 1
        """,
        (spec[0],)
        )

        doctor = cursor.fetchone()

        if doctor:
            print("Doctor Assigned:", doctor[1])

            cursor.execute(
            """
            SELECT bed_id,ward
            FROM beds
            WHERE status='Available'
            LIMIT 1
            """
            )

            bed = cursor.fetchone()

            if bed:

                print("Bed Allocated:", bed[1], "Bed", bed[0])

                cursor.execute(
                "UPDATE beds SET status='Occupied' WHERE bed_id=?",
                (bed[0],)
                )

                conn.commit()

            else:
                print("No beds available")

        else:
            print("No doctor available")

    else:
        print("No specialization found for this disease")


def view_doctors():

    print("\n--- Doctors List ---")

    cursor.execute("SELECT * FROM doctors")

    doctors = cursor.fetchall()

    for doc in doctors:
        print(doc)


def check_beds():

    print("\n--- Available Beds ---")

    cursor.execute("SELECT * FROM beds WHERE status='Available'")

    beds = cursor.fetchall()

    for bed in beds:
        print(bed)


def view_reports():

    print("\n--- Patient Reports ---")

    cursor.execute(
    """
    SELECT p.name, r.report_details
    FROM patients p
    JOIN reports r
    ON p.patient_id=r.patient_id
    """
    )

    reports = cursor.fetchall()

    for r in reports:
        print(r)


while True:

    print("\n===== CARE AND CURE HOSPITAL SYSTEM =====")
    print("1. Register Patient")
    print("2. View Doctors")
    print("3. Check Bed Availability")
    print("4. View Reports")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register_patient()

    elif choice == "2":
        view_doctors()

    elif choice == "3":
        check_beds()

    elif choice == "4":
        view_reports()

    elif choice == "5":
        print("Exiting system...")
        break

    else:
        print("Invalid choice")

conn.close()
