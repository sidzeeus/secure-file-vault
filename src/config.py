import os

class Settings:
    S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME", "secure-file-vault-uploads")
    JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-key")
    URL_EXPIRATION_SECONDS = int(os.getenv("URL_EXPIRATION_SECONDS", 3600))
    ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "csv"}

settings = Settings()
