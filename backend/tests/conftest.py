import os

# Set dummy env vars before importing app modules that load settings.
os.environ.setdefault("OPENAI_API_KEY", "test-key")
os.environ.setdefault("OPENAI_MODEL", "gpt-5")
