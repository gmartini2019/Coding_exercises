import difflib
def fuzzy_keyword_search(inv_index : dict, query : str, threshold=0.8):

    keywords = query.lower().split()

    matching_documents = set()  
    matched_terms = set()

    for keyword in keywords:
        possible_matches = difflib.get_close_matches(keyword, inv_index.keys(), cutoff=threshold)
        matched_terms.update(possible_matches)

        for match in possible_matches:
            matching_documents.update(inv_index[match])

    result = {}
    result["matching_document"] = matching_documents
    result["matched_terms"] = matched_terms

    return result