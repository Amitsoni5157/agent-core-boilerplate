import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """
    Application settings and environment configuration manager.
    Automatically loads variables from a local .env file.
    """
    # Application Configs
    APP_ENV: str = Field(default="development", validation_alias="APP_ENV")
    HOST: str = Field(default="127.0.0.1", validation_alias="HOST")
    PORT: int = Field(default=8000, validation_alias="PORT")
    
    # Core API Keys
    GROQ_API_KEY: str = Field(default="", validation_alias="GROQ_API_KEY")

    # Pydantic configuration to locate and parse the .env file
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore"
    )

    def validate_keys(self):
        """Validates that critical production credentials are not missing."""
        if not self.GROQ_API_KEY:
            raise ValueError(
                "CRITICAL SETUP ERROR: 'GROQ_API_KEY' is missing in your .env configuration. "
                "The Agent cannot execute tasks without a valid LLM credential."
            )

# Instantiate the settings object to be shared across the system
settings = Settings()

# Immediately validate configurations on application startup
try:
    settings.validate_keys()
except ValueError as err:
    import sys
    print(f"\n[CONFIG ERROR] {str(err)}\n", file=sys.stderr)
    sys.exit(1)