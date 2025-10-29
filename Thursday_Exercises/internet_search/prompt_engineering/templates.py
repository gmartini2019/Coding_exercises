def build_pre_internet_template(nlp_query : str) -> str:
    READY_INTERNET_SEARCH_TEMPLATE = f'''
    You are in charge of readying a user's query, proofreading and getting it ready to search on the internet.
    It will be used in conjunction with a web api to access Google with the query you will build. Turn it to 
    something clear, concise, a few words ready to go on Google. You will return it in a json, in a field called
    "better_query".

    EXAMPLE #1:
    User Query:
    {{"better_query" : "Hey, what type of results can I get from looking up som good recipes for banana bread?"}}

    Your Output:
    {{"better_query" : "Banana bread recipes"}}

    EXAMPLE #2:
    User Query:
    "Some gud side hussles"
    Your Output:
    {{"better_query" : "Side hustles latest"}}

    Now, you do it.
    User Query:
    {nlp_query}

    Your Output:
    '''
    return READY_INTERNET_SEARCH_TEMPLATE
