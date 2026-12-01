from typing import Dict


class Cinta:
    def __init__(self, contenido_inicial: str = "") -> None:
        self.celdas: Dict[int, str] = {}
        for indice, simbolo in enumerate(contenido_inicial):
            self.celdas[indice] = simbolo
        self.cabezal: int = 0

    def leer(self) -> str:
        return self.celdas.get(self.cabezal, "_")

    def escribir(self, simbolo: str) -> None:
        if simbolo == "_":
            self.celdas.pop(self.cabezal, None)
        else:
            self.celdas[self.cabezal] = simbolo

    def mover(self, direccion: str) -> None:
        if direccion == "R":
            self.cabezal += 1
        elif direccion == "L":
            self.cabezal -= 1
        elif direccion != "S":
            raise ValueError(f"Dirección inválida: {direccion}")

    def contenido(self) -> str:
        if not self.celdas:
            return ""
        inicio, fin = min(self.celdas), max(self.celdas)
        return "".join(self.celdas.get(i, "_") for i in range(inicio, fin + 1)).strip("_")
