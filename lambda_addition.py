def lambda_handler(event, context):
    a = int(event.get("a", 0))
    b = int(event.get("b", 0))

    result = a + b

    return {
        "statusCode": 200,
        "body": {
            "message": "Addition successful",
            "a": a,
            "b": b,
            "result": result
        }
    }