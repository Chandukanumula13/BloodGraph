import os

from dotenv import load_dotenv
from neo4j import GraphDatabase


# Load values from .env
load_dotenv()


COGNODB_PASSWORD = os.getenv("COGNODB_PASSWORD")
COGNODB_URI = os.getenv("COGNODB_URI")
COGNODB_USERNAME = os.getenv("COGNODB_USERNAME")
# Check whether required environment variables exist
if not COGNODB_URI:
    raise ValueError("COGNODB_URI is missing from .env")

if not COGNODB_USERNAME:
    raise ValueError("COGNODB_USERNAME is missing from .env")

if not COGNODB_PASSWORD:
    raise ValueError("COGNODB_PASSWORD is missing from .env")


# Create Neo4j/CognoDB driver
driver = GraphDatabase.driver(
    COGNODB_URI,
    auth=(COGNODB_USERNAME, COGNODB_PASSWORD)
)


# Test the connection
try:
    driver.verify_connectivity()
    print("Successfully connected to CognoDB!")
except Exception as e:
    print("CognoDB connection failed:")
    print(e)