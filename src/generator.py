
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


# Load local environment variables
load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"


def get_api_key():
    """
    Read the Gemini API key from:
    1. Local .env file
    2. Streamlit Cloud Secrets
    """

    # First check local .env
    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    # If not found, check Streamlit Cloud Secrets
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        api_key = None

    if api_key:
        return api_key

    raise ValueError(
        "GEMINI_API_KEY not found. "
        "Please configure it in Streamlit Cloud Secrets "
        "or your local .env file."
    )


def generate_content(prompt):

    if not prompt or not prompt.strip():
        raise ValueError("The prompt cannot be empty.")

    try:
        api_key = get_api_key()

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response."
            )

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Content generation failed: {error}"
        ) from error
