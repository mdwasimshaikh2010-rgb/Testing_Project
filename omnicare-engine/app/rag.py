from opensearchpy import OpenSearch
import os

def retrieve_policy_context(query: str) -> str:
    host = os.getenv('OPENSEARCH_HOST')
    if not host:
        return "Standard 30-day return policy applies."
    
    client = OpenSearch(hosts=[{'host': host, 'port': 443}], use_ssl=True)
    search_query = {"size": 1, "query": {"match": {"text": query}}}
    try:
        res = client.search(body=search_query, index="policies")
        return res['hits']['hits'][0]['_source']['text']
    except Exception:
        return "Standard policy document context."
