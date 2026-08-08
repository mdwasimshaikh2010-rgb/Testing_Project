import boto3
import os

def get_user_ltm(user_id: str) -> dict:
    dynamodb = boto3.resource('dynamodb', region_name=os.getenv('AWS_REGION', 'us-east-1'))
    table = dynamodb.Table('OmniCare_UserMemory')
    try:
        response = table.get_item(Key={'userId': user_id})
        return response.get('Item', {'preferred_color': 'Blue', 'vip_status': True})
    except Exception:
        return {'preferred_color': 'Unknown', 'vip_status': False}
