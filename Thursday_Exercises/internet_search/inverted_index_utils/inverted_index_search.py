import difflib
from collections import defaultdict

def inverted_index_search(inv_ind, nlp_query, threshold=0.3):
    print(inv_ind)
    query = nlp_query.lower()
    possible_matches = difflib.get_close_matches(query, inv_ind.keys(), cutoff=threshold)
    matching_documents = set()  
    for match in possible_matches:
        matching_documents.update(inv_ind[match])  
    
    result = {}
    result["matching_document"] = matching_documents
    result["possible_matches"] = possible_matches

    return result
