# BloodGraph

## Blood Donation Management System

BloodGraph is a blood donation management system developed using Django and CognoDB.

The project uses a graph database to represent relationships between donors, patients, blood groups, hospitals, cities, blood requests and donations.

## Technologies Used

- Python 3.11
- Django 5.2
- CognoDB Cloud
- Neo4j Python Driver
- Cypher
- HTML
- CSS

## Main Features

1. Donor Search
2. Blood Request Management
3. Blood Group Filtering
4. City-based Donor Search
5. Available Donor Matching
6. Blood Request Matching
7. Donation History
8. Graph-based Relationship Queries

## Database

CognoDB is used as the graph database.

Main graph entities include:

- Donor
- BloodGroup
- Patient
- BloodRequest
- Hospital
- City
- Donation

## Graph Relationships

Examples:

Donor -> HAS_BLOOD_GROUP -> BloodGroup

Donor -> LIVES_IN -> City

BloodRequest -> REQUIRES -> BloodGroup

BloodRequest -> REQUESTED_FOR -> Patient

BloodRequest -> AT_HOSPITAL -> Hospital

Hospital -> LOCATED_IN -> City

Donor -> MADE_DONATION -> Donation

Donation -> AT_HOSPITAL -> Hospital

## Running the Project

Create and activate a virtual environment.

Install dependencies:

```bash
pip install -r requirements.txt