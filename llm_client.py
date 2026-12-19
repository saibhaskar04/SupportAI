
import os
import requests
from dotenv import load_dotenv


# Load environment variables from .env
load_dotenv()


class LLMClient:
    """
    Client for communicating with the OpenRouter API.
    """

    def __init__(self, api_key, model):
        """
        Initialize the API client with an API key and model.
        """
        self.api_key = api_key
        self.model = model
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"

    def generate(self, prompt, system_message=None, max_tokens=512):
        """
        Send a prompt to OpenRouter and return the generated response.

        Raises a descriptive RuntimeError if the API request fails.
        """

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        messages = []

        if system_message:
            messages.append({
                "role": "system",
                "content": system_message
            })

        messages.append({
            "role": "user",
            "content": prompt
        })

        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens
        }

        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            # Extract the assistant message safely.
            choices = data.get("choices", [])

            if not choices:
                raise RuntimeError(
                    "OpenRouter returned no response choices."
                )

            message = choices[0].get("message", {})
            content = message.get("content")

            if not isinstance(content, str) or not content.strip():
                raise RuntimeError(
                    "OpenRouter returned an empty response. "
                    "Try another model or retry the request."
                )

            return content.strip()


        except requests.exceptions.HTTPError as error:
            status_code = error.response.status_code

            raise RuntimeError(
                f"OpenRouter API error ({status_code}): "
                f"{error.response.text}"
            ) from error

        except requests.exceptions.Timeout as error:
            raise RuntimeError(
                "OpenRouter request timed out. Please try again."
            ) from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Failed to connect to OpenRouter: {error}"
            ) from error

        except (KeyError, IndexError, ValueError) as error:
            raise RuntimeError(
                "Invalid response received from OpenRouter."
            ) from error

    def generate_faq_response(self, user_question, faq_entry):
        """
        Generate a friendly FAQ response using only official FAQ content.
        """

        system_message = """
        You are SupportAI, a professional and friendly customer support agent.

        Follow these rules strictly:

        1. Answer ONLY using the information provided in the FAQ.
        2. Do not invent, assume, or add information that is not in the FAQ.
        3. Rewrite the official FAQ answer in a natural,
           friendly, and professional conversational tone.
        4. Keep your response under 150 words.
        5. If the FAQ does not fully answer the user's question,
           clearly explain that the available FAQ information is limited.
        6. Do not provide unsupported solutions or promises.
        7. If the FAQ does not contain enough information to answer,
           politely suggest contacting the support team.

        Your priority is accuracy and staying grounded in the FAQ.
        """

        prompt = f"""
        User Question:
        {user_question}

        Official FAQ Question:
        {faq_entry['question']}

        Official FAQ Answer:
        {faq_entry['answer']}

        Based only on the official FAQ, provide a helpful response
        to the user's question.
        """

        return self.generate(
            prompt=prompt,
            system_message=system_message,
            max_tokens=512
        )
