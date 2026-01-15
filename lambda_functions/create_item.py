import json
import boto3

def lambda_handler(event, context):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('learner')

    item_to_insert = {
        'learner_id': event['learner_id'],
        'name': event['name'],
        'email': event['email']
    }

    try:
        table.put_item(
            Item=item_to_insert,
            ConditionExpression='attribute_not_exists(learner_id)'
        )
        return {
            'statusCode': 201,
            'body': json.dumps('Item created successfully')
        }
    except Exception as e:
        return {
            'statusCode': 400,
            'body': json.dumps(str(e))
        }
