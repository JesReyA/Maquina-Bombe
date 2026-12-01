from typing import Dict, Tuple

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

ROTORES: Dict[str, Tuple[str, str]] = {
    "1": ("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q"),
    "2": ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E"),
    "3": ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V"),
    "4": ("ESOVPZJAYQUIRHXLNFTGKDCMWB", "J"),
    "5": ("VZBRGITYUPSDNHLXAWMJQOFECK", "Z"),
}

ROTORES_INV: Dict[str, str] = {}
for id_rotor, (cableado, _) in ROTORES.items():
    inverso = [""] * 26
    for indice, letra in enumerate(cableado):
        inverso[ord(letra) - 65] = chr(indice + 65)
    ROTORES_INV[id_rotor] = "".join(inverso)

REFLECTORES: Dict[str, str] = {
    "A": "EJMZALYXVBWFCRQUONTSPIKHGD",
    "B": "YRUHQSLDPXNGOKMIEBFZCWVJAT",
    "C": "FVPJIAOYEDRZXWGCTKUQSBNMHL",
}


class SubautomataEnigma:
    @staticmethod
    def avanzar_rotores(
        rotores: Tuple[str, str, str],
        posiciones: Tuple[int, int, int],
    ) -> Tuple[int, int, int]:
        pos_izq, pos_cen, pos_der = posiciones
        muesca_cen = ord(ROTORES[rotores[1]][1]) - 65
        muesca_der = ord(ROTORES[rotores[2]][1]) - 65
        if pos_cen == muesca_cen:
            pos_izq = (pos_izq + 1) % 26
            pos_cen = (pos_cen + 1) % 26
        elif pos_der == muesca_der:
            pos_cen = (pos_cen + 1) % 26
        pos_der = (pos_der + 1) % 26
        return (pos_izq, pos_cen, pos_der)

    @staticmethod
    def rotor_ida(id_rotor: str, indice_letra: int, posicion: int, anillo: int) -> int:
        desplazamiento = (posicion - anillo) % 26
        cableado = ROTORES[id_rotor][0]
        entrada = (indice_letra + desplazamiento) % 26
        cableada = ord(cableado[entrada]) - 65
        return (cableada - desplazamiento) % 26

    @staticmethod
    def rotor_vuelta(id_rotor: str, indice_letra: int, posicion: int, anillo: int) -> int:
        desplazamiento = (posicion - anillo) % 26
        cableado_inv = ROTORES_INV[id_rotor]
        entrada = (indice_letra + desplazamiento) % 26
        cableada = ord(cableado_inv[entrada]) - 65
        return (cableada - desplazamiento) % 26

    @staticmethod
    def reflejar(id_reflector: str, indice_letra: int) -> int:
        return ord(REFLECTORES[id_reflector][indice_letra]) - 65
