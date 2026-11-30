# Investigación de Operaciones · IO2 · Caminos más cortos, flujo máximo y árbol de expansión
#
# EXPLICADO FÁCIL:
# Redes: ciudades y caminos, tuberías, redes de datos. Preguntas típicas: ¿cuál es la
# ruta más corta? ¿cuánto pasa como máximo?
#
# FÓRMULAS / SINTAXIS:
#   Dijkstra
#   flujo máximo = corte mínimo
#   Kruskal/Prim
#   CPM
#   PERT t=(a+4m+b)/6

import networkx as nx
G = nx.Graph()
G.add_weighted_edges_from([("A","B",4),("A","C",2),("B","C",1),("B","D",5),("C","D",8),("D","E",3)])
print("ruta más corta A→E:", nx.shortest_path(G,"A","E",weight="weight"), "distancia", nx.shortest_path_length(G,"A","E",weight="weight"))
T_ = nx.minimum_spanning_tree(G)
print("árbol de expansión mínima:", sorted(T_.edges(data="weight")), "costo", T_.size(weight="weight"))
D = nx.DiGraph()
D.add_edge("s","a",capacity=10); D.add_edge("s","b",capacity=5); D.add_edge("a","b",capacity=15); D.add_edge("a","t",capacity=5); D.add_edge("b","t",capacity=10)
print("flujo máximo:", nx.maximum_flow_value(D,"s","t"))

# --- RESULTADO ESPERADO ---
# ruta más corta A→E: ['A', 'C', 'B', 'D', 'E'] distancia 11
# árbol de expansión mínima: [('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5), ('D', 'E', 3)] costo 11.0
# flujo máximo: 15
