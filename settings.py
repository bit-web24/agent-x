from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    """
    Provides structured access to API keys, database config, and other agent-level settings.
    """

    # --- API Keys ---
    GEMINI_API_KEY: str = Field(..., description="Google Gemini API Key")

    # --- Database Config ---
    CHECKPOINT: str = Field(..., description="Checkpointer")

    # --- Agent Config ---
    DEBUG: bool = Field(False, description="Run in debug mode")
    AGENT_NAME: str = Field("AgentX", description="Name of the AI Agent")
    DEFAULT_MODEL: str = Field("gemini-1.5-flash", description="Default LLM model to use")

    # --- Pydantic Settings Config ---
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
