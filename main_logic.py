import os
import google.generativeai as genai
from dotenv import load_dotenv  # importing important libraries

load_dotenv() # loading data from .env file
my_key = os.getenv('GOOGLE_API_KEY') # getting api key
if not my_key:
    raise ValueError("API Key is missing! Check your .env file and variable name.") # Check to see if key exist
genai.configure(api_key=my_key) # connecting to the gemini api

def get_gemini_response(user_query, chat_history=None): # to get response
    model = genai.GenerativeModel("gemini-2.5-flash") # creating AI model
    response = model.generate_content(user_query) # user input is sent
    return response.text # response is received