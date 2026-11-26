from dataclasses import dataclass


@dataclass
class Collegamento:
    id_1 : int
    id_2 : int
    somma_totale : float
    num_bonifici : float

    def __eq__(self, other):
        return isinstance(other, Collegamento) and self.id_1 == other.id_1 and self.id_2 == other.id_2

    def __str__(self):
        return f" Importo medio per bonifico : €{self.somma_totale/self.num_bonifici:.2f})"

    def __repr__(self):
        return f" Importo medio per bonifico : €{self.somma_totale / self.num_bonifici:.2f})"

    def __hash__(self):
        return hash(self.id_1) , hash(self.id_2)