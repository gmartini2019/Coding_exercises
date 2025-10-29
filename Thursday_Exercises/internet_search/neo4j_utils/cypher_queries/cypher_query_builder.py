def add_term_query(term : str):
    term_query = f'MERGE (t:Term {{value :"{term}"}})'
    return term_query

def add_document_query(url : str) : 
    document_query = f'MERGE (d:Document {{url : "{url}"}})'
    return document_query

def link_term_to_document(term : str, url : str, appearances : int):
    link_query = (
        f'MATCH (d:Document {{url: "{url}"}}) '
        f'MATCH (t:Term {{value: "{term}"}}) '
        f'MERGE (d)-[r:CONTAINS]->(t) '
        f'ON CREATE SET r.tf = {appearances}'
    )
    return link_query