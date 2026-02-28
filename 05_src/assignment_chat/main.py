from openai import OpenAI
from dotenv import load_dotenv
import json
import requests
import os

import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

from assignment_chat.prompts import return_instructions
from utils.logger import get_logger


_logs = get_logger(__name__)
load_dotenv(".env")
load_dotenv(".secrets")

#Service 1: Weather API query
def get_weather(city: str) -> str:
    """
    Returns weather information from the Weatherstack API.
    """
    url = "http://api.weatherstack.com/current"
    params = {
        "access_key": os.getenv("Weatherstack_API_KEY"),
        "query": city, 
    }
    response = requests.get(url, params=params)
    data= response.json()

    if "error" in data: return "Sorry, the information could not be retreived right now."

    location= data["location"]["name"]
    temperature= data["current"]["temperature"]
    natural_response= f"In {location}, it's currently {temperature} celsius."
    return natural_response


#Service 2: Get airport information
chroma_client = chromadb.PersistentClient(path="./chroma_db")

collection = chroma_client.get_or_create_collection(
    name = "airport_info",
    embedding_function = OpenAIEmbeddingFunction(
        api_key = os.getenv("OPENAI_API_KEY"),
        model_name="text-embedding-3-small",
         api_base='https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1',
        default_headers={"x-api-key": os.getenv('API_GATEWAY_KEY')}
))

file_path = "../05_src/documents/LI_SAMPLE.TXT"
with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
    docs = [line.strip() for line in f if line.strip()]

ids= [f"line_{i}" for i in range(len(docs))]

if collection.count() == 0:
    collection.upsert( documents = docs, 
               ids = ids)

def get_airport_info(city: str, n_results:int = 1) -> str:
    """
    Returns airport information by doing a semantic search.
    """
    results =collection.query(
        query_texts=[f"airport code for {city}"],
        n_results= n_results,
        include=["documents"],
)
    return "\n".join(results["documents"][0])

#Service 3: query flight information
def get_flight_info(flight: str) -> str:
    """
    Returns flight information from the Aviationstack API.
    """
    url = "https://api.aviationstack.com/v1/flights"
    params = {
        "access_key": os.getenv("Aviation_stack_API_KEY"),
        "flight_iata": flight.strip().replace(" ", "").upper(),
        "limit": 1, 
    }
    response = requests.get(url, params=params)
    data= response.json()

    if "error" in data: return data["error"].get("message", "API error")
    #"Sorry, the flight information could not be retreived right now."
    flights= data.get("data", [])
    if not flights: return "No flights found for {flight}"
    
    f0=flights[0]
    flight_status= f0.get("flight_status", "unknown")
    departure=f0.get("departure",{})
    arrival= f0.get("arrival",{})
    departure_time= departure.get("scheduled")
    arrival_time= arrival.get("scheduled")
    flight_query__response= f"The flight {flight} is {flight_status}. Its scheduled departure time is {departure_time} and its scheduled arrival time is {arrival_time}."
    return flight_query__response