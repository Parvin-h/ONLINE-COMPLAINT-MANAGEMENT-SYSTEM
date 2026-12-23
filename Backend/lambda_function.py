
import json
import boto3
import uuid
import os
from datetime import datetime, timezone
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table(os.environ["Complaints"])

def lambda_handler(event, context):

    method = event.get("httpMethod", "")

    headers = {
        "Content-Type": "application/json",
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Headers": "Content-Type",
        "Access-Control-Allow-Methods": "GET,POST,OPTIONS"
    }

    if method == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": headers,
            "body": ""
        }

    try:

        # Register complaint
        if method == "POST":

            data = json.loads(event.get("body") or "{}")

            required = ["name", "email", "category", "description"]

            if any(not str(data.get(k, "")).strip() for k in required):
                return {
                    "statusCode": 400,
                    "headers": headers,
                    "body": json.dumps({
                        "message": "All fields are required"
                    })
                }

            complaint_id = str(uuid.uuid4())

            item = {
                "complaintId": complaint_id,
                "name": data["name"].strip(),
                "email": data["email"].strip(),
                "category": data["category"],
                "description": data["description"].strip(),
                "status": "Pending",
                "createdAt": datetime.now(timezone.utc).isoformat()
            }

            table.put_item(Item=item)

            return {
                "statusCode": 201,
                "headers": headers,
                "body": json.dumps({
                    "message": "Complaint submitted successfully",
                    "complaintId": complaint_id
                })
            }

        # Track complaint
        elif method == "GET":

            params = event.get("queryStringParameters") or {}
            complaint_id = params.get("id")

            if not complaint_id:
                return {
                    "statusCode": 400,
                    "headers": headers,
                    "body": json.dumps({
                        "message": "Complaint ID is required"
                    })
                }

            result = table.get_item(
                Key={"complaintId": complaint_id}
            )

            item = result.get("Item")

            if not item:
                return {
                    "statusCode": 404,
                    "headers": headers,
                    "body": json.dumps({
                        "message": "Complaint not found"
                    })
                }

            return {
                "statusCode": 200,
                "headers": headers,
                "body": json.dumps(item)
            }

        else:
            return {
                "statusCode": 405,
                "headers": headers,
                "body": json.dumps({
                    "message": "Method not allowed"
                })
            }

    except Exception as error:

        print("Error:", str(error))

        return {
            "statusCode": 500,
            "headers": headers,
            "body": json.dumps({
                "message": "Internal server error"
            })
        }

