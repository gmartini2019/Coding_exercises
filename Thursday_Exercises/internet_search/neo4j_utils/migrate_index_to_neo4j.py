from py2neo import Graph, Node, Relationship

from neo4j_utils.cypher_queries.cypher_query_builder import add_term_query, add_document_query, link_term_to_document

def migrate_index(graph, inverted_index):
    for term, doc_list in inverted_index.items():
        new_term_query = add_term_query(term)
        graph.run(new_term_query)
        for doc, appearences in doc_list:
            new_doc_query = add_document_query(doc)
            new_link_query = link_term_to_document(term, doc, appearences)

            graph.run(new_doc_query)
            graph.run(new_link_query)


