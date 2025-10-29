from langchain_openai import OpenAI
import os
import json

from prompt_engineering.templates import build_pre_internet_template

os.environ["OPENAI_API_KEY"] = "OPENAI_KEY"

llm = OpenAI()

def better_query_call(nlp_query : str):

    full_query = build_pre_internet_template(nlp_query)
    print(full_query)
    llm_call = llm.invoke(full_query)
    print(llm_call)
    return json.loads(llm_call)
