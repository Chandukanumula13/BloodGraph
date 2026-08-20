import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


# Load credentials from .env
load_dotenv()

URI = os.getenv("COGNODB_URI")
USERNAME = os.getenv("COGNODB_USERNAME")
PASSWORD = os.getenv("COGNODB_PASSWORD")


driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)


def seed_database():
    with driver.session() as session:

        # Clear existing demo data
        session.run("MATCH (n) DETACH DELETE n")

        # -------------------------
        # Blood Groups
        # -------------------------
        blood_groups = [
            "A+",
            "A-",
            "B+",
            "B-",
            "AB+",
            "AB-",
            "O+",
            "O-",
        ]

        for blood_group in blood_groups:
            session.run(
                """
                CREATE (:BloodGroup {name: $name})
                """,
                name=blood_group,
            )

        # -------------------------
        # Cities
        # -------------------------
        cities = [
            {"name": "Guntur", "state": "Andhra Pradesh"},
            {"name": "Vijayawada", "state": "Andhra Pradesh"},
            {"name": "Hyderabad", "state": "Telangana"},
            {"name": "Visakhapatnam", "state": "Andhra Pradesh"},
            {"name": "Tirupati", "state": "Andhra Pradesh"},
        ]

        for city in cities:
            session.run(
                """
                CREATE (:City {
                    name: $name,
                    state: $state
                })
                """,
                name=city["name"],
                state=city["state"],
            )

        # -------------------------
        # Hospitals
        # -------------------------
        hospitals = [
            {
                "id": "H001",
                "name": "City Care Hospital",
                "city": "Guntur",
            },
            {
                "id": "H002",
                "name": "LifeLine Medical Center",
                "city": "Vijayawada",
            },
            {
                "id": "H003",
                "name": "Sunrise Hospital",
                "city": "Hyderabad",
            },
            {
                "id": "H004",
                "name": "Coastal Health Hospital",
                "city": "Visakhapatnam",
            },
            {
                "id": "H005",
                "name": "Sri Venkateswara Hospital",
                "city": "Tirupati",
            },
        ]

        for hospital in hospitals:
            session.run(
                """
                MATCH (c:City {name: $city})

                CREATE (h:Hospital {
                    id: $id,
                    name: $name
                })

                CREATE (h)-[:LOCATED_IN]->(c)
                """,
                id=hospital["id"],
                name=hospital["name"],
                city=hospital["city"],
            )

        # -------------------------
        # Donors
        # -------------------------
        donors = [
            {
                "id": "D001",
                "name": "Rahul",
                "age": 24,
                "gender": "Male",
                "blood_group": "O+",
                "city": "Guntur",
            },
            {
                "id": "D002",
                "name": "Kiran",
                "age": 27,
                "gender": "Male",
                "blood_group": "O+",
                "city": "Guntur",
            },
            {
                "id": "D003",
                "name": "Anjali",
                "age": 23,
                "gender": "Female",
                "blood_group": "A+",
                "city": "Vijayawada",
            },
            {
                "id": "D004",
                "name": "Priya",
                "age": 29,
                "gender": "Female",
                "blood_group": "B+",
                "city": "Hyderabad",
            },
            {
                "id": "D005",
                "name": "Arjun",
                "age": 26,
                "gender": "Male",
                "blood_group": "O-",
                "city": "Visakhapatnam",
            },
            {
                "id": "D006",
                "name": "Sandeep",
                "age": 31,
                "gender": "Male",
                "blood_group": "AB+",
                "city": "Tirupati",
            },
            {
                "id": "D007",
                "name": "Divya",
                "age": 25,
                "gender": "Female",
                "blood_group": "O+",
                "city": "Vijayawada",
            },
            {
                "id": "D008",
                "name": "Ravi",
                "age": 28,
                "gender": "Male",
                "blood_group": "A-",
                "city": "Guntur",
            },
            {
                "id": "D009",
                "name": "Sneha",
                "age": 22,
                "gender": "Female",
                "blood_group": "B-",
                "city": "Hyderabad",
            },
            {
                "id": "D010",
                "name": "Vamsi",
                "age": 30,
                "gender": "Male",
                "blood_group": "O+",
                "city": "Guntur",
            },
        ]

        for donor in donors:
            session.run(
                """
                MATCH (bg:BloodGroup {name: $blood_group})
                MATCH (c:City {name: $city})

                CREATE (d:Donor {
                    id: $id,
                    name: $name,
                    age: $age,
                    gender: $gender,
                    available: true
                })

                CREATE (d)-[:HAS_BLOOD_GROUP]->(bg)
                CREATE (d)-[:LIVES_IN]->(c)
                """,
                id=donor["id"],
                name=donor["name"],
                age=donor["age"],
                gender=donor["gender"],
                blood_group=donor["blood_group"],
                city=donor["city"],
            )

        # -------------------------
        # Patients
        # -------------------------
        patients = [
            {
                "id": "P001",
                "name": "Ramesh",
                "age": 45,
                "gender": "Male",
                "blood_group": "O+",
                "hospital": "H001",
            },
            {
                "id": "P002",
                "name": "Lakshmi",
                "age": 36,
                "gender": "Female",
                "blood_group": "A+",
                "hospital": "H002",
            },
            {
                "id": "P003",
                "name": "Suresh",
                "age": 51,
                "gender": "Male",
                "blood_group": "B+",
                "hospital": "H003",
            },
            {
                "id": "P004",
                "name": "Meena",
                "age": 29,
                "gender": "Female",
                "blood_group": "O-",
                "hospital": "H004",
            },
            {
                "id": "P005",
                "name": "Rohit",
                "age": 40,
                "gender": "Male",
                "blood_group": "AB+",
                "hospital": "H005",
            },
        ]

        for patient in patients:
            session.run(
                """
                MATCH (bg:BloodGroup {name: $blood_group})
                MATCH (h:Hospital {id: $hospital})

                CREATE (p:Patient {
                    id: $id,
                    name: $name,
                    age: $age,
                    gender: $gender
                })

                CREATE (p)-[:NEEDS]->(bg)
                CREATE (p)-[:TREATED_AT]->(h)
                """,
                id=patient["id"],
                name=patient["name"],
                age=patient["age"],
                gender=patient["gender"],
                blood_group=patient["blood_group"],
                hospital=patient["hospital"],
            )
                # -------------------------
        # Donations
        # -------------------------
        donations = [
            {
                "id": "DN001",
                "donor_id": "D001",
                "hospital_id": "H001",
                "date": "2026-07-10",
                "units": 1,
            },
            {
                "id": "DN002",
                "donor_id": "D002",
                "hospital_id": "H001",
                "date": "2026-07-15",
                "units": 1,
            },
            {
                "id": "DN003",
                "donor_id": "D003",
                "hospital_id": "H002",
                "date": "2026-07-20",
                "units": 1,
            },
            {
                "id": "DN004",
                "donor_id": "D004",
                "hospital_id": "H003",
                "date": "2026-07-25",
                "units": 1,
            },
            {
                "id": "DN005",
                "donor_id": "D005",
                "hospital_id": "H004",
                "date": "2026-08-01",
                "units": 1,
            },
            {
                "id": "DN006",
                "donor_id": "D007",
                "hospital_id": "H002",
                "date": "2026-08-05",
                "units": 1,
            },
            {
                "id": "DN007",
                "donor_id": "D008",
                "hospital_id": "H001",
                "date": "2026-08-08",
                "units": 1,
            },
            {
                "id": "DN008",
                "donor_id": "D010",
                "hospital_id": "H001",
                "date": "2026-08-12",
                "units": 1,
            },
        ]

        for donation in donations:
            session.run(
                """
                MATCH (d:Donor {id: $donor_id})
                MATCH (h:Hospital {id: $hospital_id})

                CREATE (dn:Donation {
                    id: $id,
                    date: $date,
                    units: $units
                })

                CREATE (d)-[:MADE_DONATION]->(dn)
                CREATE (dn)-[:AT_HOSPITAL]->(h)
                """,
                id=donation["id"],
                donor_id=donation["donor_id"],
                hospital_id=donation["hospital_id"],
                date=donation["date"],
                units=donation["units"],
            )

        # -------------------------
        # Blood Requests
        # -------------------------
        requests = [
            {
                "id": "BR001",
                "patient_id": "P001",
                "blood_group": "O+",
                "hospital_id": "H001",
                "urgency": "High",
                "status": "Open",
                "units_required": 2,
            },
            {
                "id": "BR002",
                "patient_id": "P002",
                "blood_group": "A+",
                "hospital_id": "H002",
                "urgency": "Medium",
                "status": "Open",
                "units_required": 1,
            },
            {
                "id": "BR003",
                "patient_id": "P003",
                "blood_group": "B+",
                "hospital_id": "H003",
                "urgency": "High",
                "status": "Open",
                "units_required": 2,
            },
            {
                "id": "BR004",
                "patient_id": "P004",
                "blood_group": "O-",
                "hospital_id": "H004",
                "urgency": "Critical",
                "status": "Open",
                "units_required": 3,
            },
            {
                "id": "BR005",
                "patient_id": "P005",
                "blood_group": "AB+",
                "hospital_id": "H005",
                "urgency": "Low",
                "status": "Open",
                "units_required": 1,
            },
        ]

        for request in requests:
            session.run(
                """
                MATCH (p:Patient {id: $patient_id})
                MATCH (bg:BloodGroup {name: $blood_group})
                MATCH (h:Hospital {id: $hospital_id})

                CREATE (br:BloodRequest {
                    id: $id,
                    urgency: $urgency,
                    status: $status,
                    units_required: $units_required
                })

                CREATE (br)-[:REQUESTED_FOR]->(p)
                CREATE (br)-[:REQUIRES]->(bg)
                CREATE (br)-[:AT_HOSPITAL]->(h)
                """,
                id=request["id"],
                patient_id=request["patient_id"],
                blood_group=request["blood_group"],
                hospital_id=request["hospital_id"],
                urgency=request["urgency"],
                status=request["status"],
                units_required=request["units_required"],
            )

        print("BloodGraph seed data loaded successfully!")


if __name__ == "__main__":
    try:
        seed_database()
    finally:
        driver.close()