import json
import logging
from src.utils.logger import get_logger
from src.core.auth import verify_token
from src.core.s3_service import generate_presigned_upload_url

logger = get_logger(__name__)

def generate_upload_link(event, context):
    """
    AWS Lambda handler: POST /upload-link
    Expected body: {"filename": "report.pdf"}
    """
    # Inject request ID into logger for distributed tracing
    req_logger = logging.LoggerAdapter(logger, {"aws_request_id": getattr(context, "aws_request_id", "local")})
    
    try:
        # 1. Authenticate Request
        headers = event.get("headers", {})
        auth_header = headers.get("Authorization") or headers.get("authorization")
        user = verify_token(auth_header)
        user_id = user.get("sub", "anonymous")

        # 2. Parse Body & Validate
        body = json.loads(event.get("body", "{}"))
        filename = body.get("filename")
        if not filename:
            return {"statusCode": 400, "body": json.dumps({"error": "filename is required"})}

        # 3. Process Business Logic
        upload_url = generate_presigned_upload_url(user_id, filename)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Upload link generated successfully",
                "upload_url": upload_url,
                "expires_in": 3600
            })
        }

    except ValueError as ve:
        req_logger.warning(f"Validation error: {str(ve)}")
        return {"statusCode": 400, "body": json.dumps({"error": str(ve)})}
    except Exception as e:
        req_logger.error(f"Internal server error: {str(e)}")
        return {"statusCode": 500, "body": json.dumps({"error": "Internal server error"})}
