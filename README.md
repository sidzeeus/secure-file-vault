# Secure File Vault API
A serverless implementation for secure, authenticated, and direct-to-S3 file uploads.

## Architecture
Clients request a secure upload link via API Gateway. The Lambda function authenticates the user using a JWT, validates the file constraints, and returns a time-bound S3 pre-signed URL. The client then uploads the payload directly to S3.

## API Endpoints
`POST /upload-link`
**Headers:** `Authorization: Bearer <JWT>`
**Request:**
```json
{ "filename": "financial_report.pdf" }
```
**Response (200):**
```json
{
  "message": "Upload link generated successfully",
  "upload_url": "https://secure-file-vault-uploads.s3.amazonaws.com/...",
  "expires_in": 3600
}
```

## Setup & Deployment
1. Set up an AWS IAM Role for Lambda with `s3:PutObject` permissions.
2. Create an S3 Bucket and enable CORS for client-side uploads.
3. Deploy the code via AWS SAM or Serverless Framework.
4. Set environment variables: `S3_BUCKET_NAME`, `JWT_SECRET`.
