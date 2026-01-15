import json
import boto3
import uuid
from datetime import datetime

# json is needed because api gw sends json and lambda returns json

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("OrdersTable")
eventbridge = boto3.client("events")

def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*"
        },
        "body": json.dumps(body)
    }

# uuid generates uique ID's. used to create order id
def lambda_handler(event, context):
    method = event.get("requestContext", {}).get("http", {}).get("method")

    if method != "POST":
        return response(405, {"error": "Method not allowed"})

# json.loads() converts a JSON string into a Python dictionary. json.dumps() from python object to json
# json.load and json.dump deals with json file and python file respectively
# Reason: API Gateway sends json and lambda needs dict to access fields
    body = json.loads(event.get("body", "{}"))

    order_id = str(uuid.uuid4())
    items = body.get("items", [])
    total = body.get("total", 0)
     # Order object, this is the single source of truth. Stored in dynamodb, event bridgeevent and returned partialyto frontend

    order = {
        "orderId": order_id,
        "items": items,
        "total": total,
        "status": "CREATED",
        "createdAt": datetime.utcnow().isoformat()
    }

    # Stored in Dynamo DB. Orderid as parition key
    table.put_item(Item=order)

    # Publish event to event bridge. Event bridge decouples events. Future consumers email,inventory update,analytics
    # AWS event bridge receives events, matches them against rules and sends them to targets
    # AWS event bridge rule can be set to { "source": ["shop.order"],"detail-type": ["OrderPlaced"]}
    eventbridge.put_events(
        Entries=[
            {
                "Source": "shop.order",
                "DetailType": "OrderPlaced",
                "Detail": json.dumps(order)
            }
        ]
    )

    return response(200, {
        "message": "Order placed successfully",
        "orderId": order_id
    })
