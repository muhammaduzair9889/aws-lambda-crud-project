import json
import boto3

def lambda_handler(event, context):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('learner')

    try:
        response = table.get_item(Key={'learner_id': event['learner_id']})
        if 'Item' in response:
            return {
                'statusCode': 200,
                'body': json.dumps(response['Item'])
            }
        else:
            return {
                'statusCode': 404,
                'body': json.dumps('Item not found')
            }
    except Exception as e:
        return {
            'statusCode': 400,
            'body': json.dumps(str(e))
        }
