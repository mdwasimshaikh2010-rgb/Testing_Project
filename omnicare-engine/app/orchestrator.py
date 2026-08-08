import boto3
import os

def generate_response(user_prompt: str, ltm_context: dict, rag_context: str) -> str:
    bedrock = boto3.client('bedrock-runtime', region_name=os.getenv('AWS_REGION', 'us-east-1'))
    
    system_context = f"User Memory (LTM): {ltm_context}\nPolicy Context (RAG): {rag_context}"
    guardrail_id = os.getenv('BEDROCK_GUARDRAIL_ID')
    
    kwargs = {
        "modelId": "anthropic.claude-3-5-sonnet-20240620-v1:0",
        "messages": [{"role": "user", "content": [{"text": user_prompt}]}],
        "system": [{"text": system_context}]
    }
    
    if guardrail_id:
        kwargs["guardrailConfig"] = {
            "guardrailIdentifier": guardrail_id,
            "guardrailVersion": "1"
        }
        
    response = bedrock.converse(**kwargs)
    return response['output']['message']['content'][0]['text']
