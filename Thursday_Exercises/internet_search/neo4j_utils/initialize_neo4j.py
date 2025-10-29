from py2neo import Graph, Node, Relationship
def initiate_neo4j_graph(graph, username, password):
    graph = Graph("bolt://localhost:7687", auth=(username, password))
    return graph