from model.model import Model
m=Model()
m.costruisci_grafo(300)

print("Nodi:", m.get_num_nodes())
print("Archi:", m.get_num_edges())
print("Collegamenti:", list(m.get_all_edges()))