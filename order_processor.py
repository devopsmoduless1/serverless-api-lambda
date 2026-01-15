import json
# Lambda must allow EventBridge to invoke it.
def lambda_handler(event, context):
    print("Received OrderPlaced event:")
    print(json.dumps(event, indent=2))
