from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    telegram_bot_token: str
    admin_chat_id: int
    invite_code: str

    database_url: str
    db_port: int
    app_port: int
    webhook_url: str

    class Config:
        env_file= ".env"




settings= Settings()