# Online Complaint Management System Using AWS

## Project Overview

The Online Complaint Management System is a cloud-based web application developed using AWS services. It allows users to register complaints online and track their complaint status using a unique Complaint ID.

The main objective of this project is to make complaint registration and tracking simple, fast, and accessible.

## Objectives

- Allow users to submit complaints online.
- Generate a unique Complaint ID.
- Store complaint details securely in AWS DynamoDB.
- Allow users to track complaint status.
- Process requests using AWS Lambda.
- Connect frontend and backend using API Gateway.

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Host the HTML website |
| Amazon CloudFront | Deliver website content |
| Amazon API Gateway | Connect frontend and backend |
| AWS Lambda | Execute Python backend code |
| Amazon DynamoDB | Store complaint details |
| Amazon SNS | Email notifications (optional extension) |
| Amazon CloudWatch | Monitor application logs |
| AWS IAM | Manage permissions |

## Architecture

The project follows a three-tier architecture.

**1. Presentation Tier**
- HTML
- CSS
- JavaScript
- Amazon S3
- Amazon CloudFront

**2. Application Tier**
- Amazon API Gateway
- AWS Lambda
- Python

**3. Database Tier**
- Amazon DynamoDB

## Project Folder Structure

```text
online-complaint-system/
│
├── index.html
├── lambda_function.py
├── README.md
└── .gitignore
```

## Application Features

1. User complaint registration.
2. Complaint category selection.
3. Unique complaint ID generation.
4. Complaint status tracking.
5. DynamoDB database integration.
6. Serverless backend processing.

## How It Works

1. The user opens the complaint management website.
2. The user enters their name, email, category and complaint description.
3. The website sends the information to API Gateway.
4. AWS Lambda processes the request.
5. Complaint details are stored in DynamoDB.
6. A unique Complaint ID is generated.
7. The user can track the complaint using that ID.

## Installation and Deployment

### Step 1: Create DynamoDB Table

- Open Amazon DynamoDB.
- Create a table named `Complaints`.
- Set partition key as `complaintId`.
- Select String as the data type.

### Step 2: Create IAM Role

Create an IAM role for Lambda with permissions for:
- DynamoDB PutItem
- DynamoDB GetItem
- CloudWatch Logs

### Step 3: Create Lambda Function

- Open AWS Lambda.
- Create a Python function named `ComplaintFunction`.
- Upload or paste `lambda_function.py`.
- Deploy the function.
- Add environment variable:

```text
TABLE_NAME = Complaints
```

### Step 4: Configure API Gateway

- Create a REST API named `ComplaintAPI`.
- Configure POST and GET methods.
- Integrate both methods with Lambda.
- Configure CORS.
- Deploy the API.

### Step 5: Connect Frontend

Update the API URL in `index.html`:

```javascript
const API_URL = "YOUR_API_GATEWAY_URL";
```

Replace it with your deployed API Gateway Invoke URL.

### Step 6: Host Website

- Create an Amazon S3 bucket.
- Upload `index.html`.
- Configure website hosting or use CloudFront with a private S3 origin.
- Open the website using the hosting URL.

## Testing

1. Open the website.
2. Enter user details.
3. Submit a complaint.
4. Copy the generated Complaint ID.
5. Enter the ID in the tracking section.
6. Verify the complaint status.
7. Check the record in DynamoDB.

## Future Enhancements

- Admin login and authentication.
- Admin dashboard.
- Update complaint status.
- Email notifications using Amazon SNS.
- Complaint search and filtering.
- User complaint history.

## Security Notes

- Never upload AWS access keys or passwords to GitHub.
- Use IAM roles with least-privilege permissions.
- Protect administrative operations with authentication.
- Avoid exposing personal information through public tracking APIs.
- Configure HTTPS and appropriate CORS restrictions.

## Learning Outcomes

Through this project, I learned:

- AWS cloud computing fundamentals.
- Three-tier architecture.
- Serverless application development.
- AWS Lambda and API Gateway integration.
- DynamoDB database operations.
- Static website hosting using Amazon S3.

## Author

**Name:** H.Parvin Banu

**Project:** Online Complaint Management System Using AWS

**Technology:** HTML, CSS, JavaScript, Python and AWS Cloud Services
