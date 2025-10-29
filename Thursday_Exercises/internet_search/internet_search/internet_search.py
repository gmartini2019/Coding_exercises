from tavily import TavilyClient

from llm_call.gpt_call import better_query_call

TAVILY_API = "TAVILY API"
client = TavilyClient(api_key=TAVILY_API)

def internet_search(nlp_query : str):

    better_query = better_query_call(nlp_query)
    print("this is the better query")
    print(better_query)
    response = client.search(better_query["better_query"])

    return response["results"]