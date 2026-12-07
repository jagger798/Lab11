import networkx as nx
from database.dao import DAO
from collections import deque

class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni_map = {} #mappa delle stazioni / dizionario

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear() #pulizia
        self.stazioni_map = {s.id: s for s in DAO.get_all_stazioni()} #trascrizione
        # creazione dell'arco tra i due oggetti del dizionario
        for t in DAO.get_tratte_fino_a(year): #traduzione filtrata per anno
            self.G.add_edge(self.stazioni_map[t.id_stazione1], self.stazioni_map[t.id_stazione2])


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes()) #lista dei nodi

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        return self.G.degree(node) #numero dei vicini

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a=self.get_reachable_bfs_tree(start)
        b=self.get_reachable_iterative(start)
        #print(set(a), set(b))
        return a

    #con il metodo di networkX
    def get_reachable_bfs_tree(self, start):
        albero = nx.bfs_tree(self.G, start)
        nodi = list(albero.nodes())
        nodi.remove(start)
        return nodi

    #con iterazione
    def get_reachable_iterative(self, start):
        visitati = [start]
        da_visitare = deque([start])
        while da_visitare:
            corrente = da_visitare.popleft()
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)
        visitati.remove(start)
        return visitati







