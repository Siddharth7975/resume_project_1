from app.core.config import settings

print("Application:", settings.app_name)
print("Environment:", settings.app_env)
print("Debug:", settings.debug)

print("Database URL loaded:", bool(settings.database_url))
print("Gemini key loaded:", bool(settings.gemini_api_key))