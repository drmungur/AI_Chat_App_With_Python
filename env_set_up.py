import os


API_KEY_ENV_VAR = "ai-helper-api-key"


def check_and_set_api_key():
    """Prompt for an API key only when one is not already configured."""
    api_key = os.getenv(API_KEY_ENV_VAR)
    if not api_key:
        api_key = input("Enter your OpenAI API key: ").strip()
        if not api_key:
            raise ValueError("An OpenAI API key is required.")
        os.environ[API_KEY_ENV_VAR] = api_key
        print("API key set successfully.")
    return api_key


def get_api_key():
    """Return the configured API key, prompting if necessary."""
    return os.getenv(API_KEY_ENV_VAR) or check_and_set_api_key()
