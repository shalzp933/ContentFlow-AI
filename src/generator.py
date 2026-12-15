
import os

from dotenv import load_dotenv
from google import genai


# Load API key from the root .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_content(prompt):
    """
    Sends the generated prompt to Gemini
    and returns the AI-generated content.
    """

    if not API_KEY:
        raise ValueError(
            "GEMINI_API_KEY not found. "
            "Please check your .env file."
        )

    if not prompt or not prompt.strip():
        raise ValueError("The prompt cannot be empty.")

    try:
        client = genai.Client(api_key=API_KEY)

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty response. Please try again."
            )

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Content generation failed: {error}"
        ) from error
