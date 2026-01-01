import json
from loadenv import load_env, validate_env

def lambda_handler(event, context):
    validate_env()  

    env = load_env()
    print(env["DB_ENV"])

    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }
