def add_single_document(inv_ind : dict, result : dict):
    _, url, content, _, _ = result.values()
    min_content = content.lower()
    min_content = min_content.split(" ")
    term_frequency = {}
    for word in min_content:
        term_frequency[word] = term_frequency.get(word, 0) + 1
    
    for word, tf in term_frequency.items():
        if word in inv_ind:
            doc_exists = False

            for i, (existing_doc_id, existing_tf) in enumerate(inv_ind[word]):
                if existing_doc_id == url:
                    inv_ind[word][i] = (url, tf)
                    doc_exists = True
                    break
            if not doc_exists:
                inv_ind[word].append((url, tf))

        else:
            inv_ind[word] = [(url, tf)]

def update_inverted_index(inv_ind : dict, results : list):
    for result in results:
        add_single_document(inv_ind, result)
    return inv_ind