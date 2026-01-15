import json
import boto3

def lambda_handler(event, context):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('learner')

    try:
        response = table.update_item(
            Key={'learner_id': event['learner_id']},
            UpdateExpression='SET #n = :name, email = :email',
            ExpressionAttributeNames={'#n': 'name'},
            ExpressionAttributeValues={
                ':name': event['name'],
                ':email': event['email']
            },
            ReturnValues='UPDATED_NEW'
        )
        return {
            'statusCode': 200,
            'body': json.dumps(response['Attributes'])
        }
    except Exception as e:
        return {
            'statusCode': 400,
            'body': json.dumps(str(e))
        }
