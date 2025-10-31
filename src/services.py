# Services module for the Sentinel project
# Takes keys and configs from config.py and uses them to connect to the services

# Imports
import requests
import google.generativeai as genai

# Import the secret keys from the config file (local, personal, and sensitive information)
try:
    from config import GEMINI_API_KEY, ABUSEIPDB_API_KEY
except ImportError:
    print("Error: config.py not found. Please create a config.py file and add your API keys.")
    exit()

# Configure services
genai.configure(api_key=GEMINI_API_KEY)

def call_ip_intel_api(ip_address):
    # Function logic for IP Abuse DB API call here