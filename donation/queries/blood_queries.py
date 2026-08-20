from django.shortcuts import render

from donation.graph_db import driver


def get_available_donors(blood_group=None, city=None):
    """
    Find available donors.
    Optionally filter by blood group and city.
    """

    query = """
    MATCH (d:Donor)-[:HAS_BLOOD_GROUP]->(bg:BloodGroup)
    MATCH (d)-[:LIVES_IN]->(c:City)
    WHERE d.available = true
    """

    parameters = {}

    if blood_group:
        query += " AND bg.name = $blood_group"
        parameters["blood_group"] = blood_group

    if city:
        query += " AND c.name = $city"
        parameters["city"] = city

    query += """
    RETURN
        d.id AS id,
        d.name AS name,
        d.age AS age,
        d.gender AS gender,
        bg.name AS blood_group,
        c.name AS city
    ORDER BY d.name
    """

    with driver.session() as session:
        result = session.run(query, parameters)
        return [record.data() for record in result]


def get_blood_requests():
    """
    Return all open blood requests.
    """

    query = """
    MATCH (br:BloodRequest)-[:REQUESTED_FOR]->(p:Patient)
    MATCH (br)-[:REQUIRES]->(bg:BloodGroup)
    MATCH (br)-[:AT_HOSPITAL]->(h:Hospital)

    WHERE br.status = 'Open'

    RETURN
        br.id AS request_id,
        p.name AS patient,
        bg.name AS blood_group,
        h.name AS hospital,
        br.urgency AS urgency,
        br.units_required AS units_required,
        br.status AS status

    ORDER BY
        CASE br.urgency
            WHEN 'Critical' THEN 1
            WHEN 'High' THEN 2
            WHEN 'Medium' THEN 3
            ELSE 4
        END
    """

    with driver.session() as session:
        result = session.run(query)
        return [record.data() for record in result]


def get_request_matches(request_id):
    """
    Multi-hop graph query.

    BloodRequest
        -> Patient
        -> Hospital
        -> City
        -> Donor
    """

    query = """
    MATCH (br:BloodRequest {id: $request_id})
          -[:REQUIRES]->(bg:BloodGroup)

    MATCH (br)-[:AT_HOSPITAL]->(h:Hospital)
          -[:LOCATED_IN]->(city:City)

    MATCH (d:Donor)-[:HAS_BLOOD_GROUP]->(bg)

    MATCH (d)-[:LIVES_IN]->(city)

    WHERE d.available = true

    RETURN
        d.id AS donor_id,
        d.name AS donor,
        bg.name AS blood_group,
        city.name AS city,
        h.name AS hospital,
        br.urgency AS urgency

    ORDER BY d.name
    """

    with driver.session() as session:
        result = session.run(
            query,
            request_id=request_id
        )
        return [record.data() for record in result]


def get_donation_history(donor_id):
    """
    Find a donor's donation history.
    """

    query = """
    MATCH (d:Donor {id: $donor_id})
          -[:MADE_DONATION]->(donation:Donation)
          -[:AT_HOSPITAL]->(h:Hospital)

    RETURN
        donation.id AS donation_id,
        donation.date AS date,
        donation.units AS units,
        h.name AS hospital

    ORDER BY donation.date DESC
    """

    with driver.session() as session:
        result = session.run(
            query,
            donor_id=donor_id
        )
        return [record.data() for record in result]
