import boto3
from botocore.exceptions import ClientError
from src.utils.logger import get_logger
from src.config import settings

logger = get_logger(__name__)
s3_client = boto3.client('s3')

def generate_presigned_upload_url(user_id: str, filename: str) -> str:
    """Generates a secure, temporary URL for direct S3 uploads."""
    ext = filename.split('.')[-1].lower()
    if ext not in settings.ALLOWED_EXTENSIONS:
        raise ValueError(f"File type '{ext}' is not allowed.")

    object_key = f"uploads/{user_id}/{filename}"
    
    try:
        url = s3_client.generate_presigned_url(
            ClientMethod='put_object',
            Params={
                'Bucket': settings.S3_BUCKET_NAME,
                'Key': object_key,
                'ContentType': 'application/octet-stream'
            },
            ExpiresIn=settings.URL_EXPIRATION_SECONDS
        )
        logger.info(f"Generated presigned URL for key: {object_key}")
        return url
    except ClientError as e:
        logger.error(f"S3 Error generating presigned URL: {str(e)}")
        raise Exception("Could not generate upload URL")
