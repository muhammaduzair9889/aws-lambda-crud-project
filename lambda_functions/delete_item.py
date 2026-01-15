import json
import boto3

def lambda_handler(event, context):

    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('learner')

    key_to_delete = {
        'learner_id': event["learner_id"]
    }

    try:
        response = table.delete_item(Key=key_to_delete)
        return {
            'statusCode': 200,
            'body': json.dumps('Item deleted Successfully')
        }
    except Exception as e:
        return {
            'statusCode': 400,
            'body': json.dumps(str(e))
        }
