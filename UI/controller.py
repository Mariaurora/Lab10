import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        self._view.lista_visualizzazione.controls.clear()

        valore = self._view.importo_medio_minimo.value
        if  valore is None or not valore.isdigit() :
            self._view.show_alert('VALORE NON VALIDO--> Inserire un valore numerico')
            return
        counter =0
        self._model.costruisci_grafo(valore)
        num_filiali = self._model.get_num_nodes()
        num_collegamenti = self._model.get_num_edges()
        lista_collegamenti = self._model.get_all_edges()
        self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di filiali : {num_filiali}'))
        self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di collegamenti : {num_collegamenti}'))
        for u,v,data in lista_collegamenti:
            counter += 1
            self._view.lista_visualizzazione.controls.append(ft.Text(f"{counter}) {u} - {v} - {data['peso']}"))

        self._view.lista_visualizzazione.update()
        self._view.update()


