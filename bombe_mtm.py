from typing import Tuple
from cinta import Cinta
from enigma import ALFABETO, ROTORES, REFLECTORES, SubautomataEnigma


class MaquinaBombeMTM:
    def __init__(
        self,
        cinta1_configuraciones: str,
        cinta2_cifrado: str,
        cinta4_criba: str,
    ) -> None:
        self.cintas: Tuple[Cinta, Cinta, Cinta, Cinta, Cinta] = (
            Cinta(cinta1_configuraciones),
            Cinta("^" + cinta2_cifrado),
            Cinta("^"),
            Cinta("^" + cinta4_criba),
            Cinta(""),
        )
        self.estado: Tuple = ("INICIO_CFG",)
        self.pasos: int = 0

    def delta(
        self,
        estado: Tuple,
        simbolos: Tuple[str, str, str, str, str],
    ) -> Tuple[Tuple, Tuple[str, str, str, str, str], Tuple[str, str, str, str, str]]:
        s1, s2, s3, s4, s5 = simbolos
        escrituras = [s1, s2, s3, s4, s5]
        movimientos = ["S", "S", "S", "S", "S"]
        etiqueta = estado[0]

        if etiqueta == "INICIO_CFG":
            if s1 == "#":
                movimientos[0] = "R"
                return ("LEER_R1",), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_R1":
            if s1 in ROTORES:
                movimientos[0] = "R"
                return ("LEER_R2", s1), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_R2":
            if s1 in ROTORES:
                movimientos[0] = "R"
                return ("LEER_R3", estado[1], s1), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_R3":
            if s1 in ROTORES:
                movimientos[0] = "R"
                return ("LEER_REFL", (estado[1], estado[2], s1)), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_REFL":
            if s1 in REFLECTORES:
                movimientos[0] = "R"
                return ("LEER_A1", estado[1], s1), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_A1":
            if s1 in ALFABETO:
                movimientos[0] = "R"
                return ("LEER_A2", estado[1], estado[2], ord(s1) - 65), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_A2":
            if s1 in ALFABETO:
                movimientos[0] = "R"
                return ("LEER_A3", estado[1], estado[2], estado[3], ord(s1) - 65), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_A3":
            if s1 in ALFABETO:
                anillos = (estado[3], estado[4], ord(s1) - 65)
                movimientos[0] = "R"
                return ("LEER_P1", estado[1], estado[2], anillos), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_P1":
            if s1 in ALFABETO:
                movimientos[0] = "R"
                return ("LEER_P2", estado[1], estado[2], estado[3], ord(s1) - 65), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_P2":
            if s1 in ALFABETO:
                movimientos[0] = "R"
                return ("LEER_P3", estado[1], estado[2], estado[3], estado[4], ord(s1) - 65), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "LEER_P3":
            if s1 in ALFABETO:
                posiciones = (estado[4], estado[5], ord(s1) - 65)
                configuracion = (estado[1], estado[2], estado[3], posiciones)
                movimientos[0] = "R"
                return ("VERIFICAR_PUNTO_COMA", configuracion), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "VERIFICAR_PUNTO_COMA":
            if s1 == ";":
                movimientos[1] = "R"
                movimientos[2] = "R"
                return ("SIGUIENTE_LETRA", estado[1]), tuple(escrituras), tuple(movimientos)
            return ("R",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "SIGUIENTE_LETRA":
            configuracion = estado[1]
            if s2 in ("_", "$"):
                escrituras[2] = "_"
                movimientos[1] = "L"
                movimientos[2] = "L"
                return ("REBOBINAR_C2_C3",), tuple(escrituras), tuple(movimientos)
            if s2 not in ALFABETO:
                return ("R",), tuple(escrituras), tuple(movimientos)
            return ("CLAVIJA_IDA_INICIO", configuracion, s2), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_IDA_INICIO":
            _, configuracion, letra = estado
            movimientos[0] = "R"
            return ("CLAVIJA_IDA_A", configuracion, letra), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_IDA_A":
            _, configuracion, letra = estado
            if s1 in ("#", "$", "_"):
                movimientos[0] = "L"
                return ("CLAVIJA_IDA_REBOBINAR", configuracion, letra), tuple(escrituras), tuple(movimientos)
            if s1 not in ALFABETO:
                return ("R",), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "R"
            return ("CLAVIJA_IDA_B", configuracion, letra, s1), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_IDA_B":
            _, configuracion, letra, letra_a = estado
            if s1 not in ALFABETO:
                return ("R",), tuple(escrituras), tuple(movimientos)
            letra_b = s1
            if letra == letra_a:
                movimientos[0] = "L"
                return ("CLAVIJA_IDA_REBOBINAR", configuracion, letra_b), tuple(escrituras), tuple(movimientos)
            if letra == letra_b:
                movimientos[0] = "L"
                return ("CLAVIJA_IDA_REBOBINAR", configuracion, letra_a), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "R"
            return ("CLAVIJA_IDA_A", configuracion, letra), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_IDA_REBOBINAR":
            _, configuracion, letra = estado
            if s1 == ";":
                return ("AVANZAR_ROTORES", configuracion, letra), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "AVANZAR_ROTORES":
            _, configuracion, letra = estado
            rotores, reflector, anillos, posiciones = configuracion
            nuevas_posiciones = SubautomataEnigma.avanzar_rotores(rotores, posiciones)
            siguiente_configuracion = (rotores, reflector, anillos, nuevas_posiciones)
            return ("ROTOR_IDA_DER", siguiente_configuracion, ord(letra) - 65), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_IDA_DER":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_ida(rotores[2], indice_actual, posiciones[2], anillos[2])
            return ("ROTOR_IDA_CEN", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_IDA_CEN":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_ida(rotores[1], indice_actual, posiciones[1], anillos[1])
            return ("ROTOR_IDA_IZQ", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_IDA_IZQ":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_ida(rotores[0], indice_actual, posiciones[0], anillos[0])
            return ("PASO_REFLECTOR", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "PASO_REFLECTOR":
            _, configuracion, indice_actual = estado
            reflector = configuracion[1]
            siguiente_indice = SubautomataEnigma.reflejar(reflector, indice_actual)
            return ("ROTOR_VUELTA_IZQ", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_VUELTA_IZQ":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_vuelta(rotores[0], indice_actual, posiciones[0], anillos[0])
            return ("ROTOR_VUELTA_CEN", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_VUELTA_CEN":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_vuelta(rotores[1], indice_actual, posiciones[1], anillos[1])
            return ("ROTOR_VUELTA_DER", configuracion, siguiente_indice), tuple(escrituras), tuple(movimientos)

        if etiqueta == "ROTOR_VUELTA_DER":
            _, configuracion, indice_actual = estado
            rotores, _, anillos, posiciones = configuracion
            siguiente_indice = SubautomataEnigma.rotor_vuelta(rotores[2], indice_actual, posiciones[2], anillos[2])
            return ("CLAVIJA_VUELTA_INICIO", configuracion, chr(siguiente_indice + 65)), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_VUELTA_INICIO":
            _, configuracion, letra = estado
            movimientos[0] = "R"
            return ("CLAVIJA_VUELTA_A", configuracion, letra), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_VUELTA_A":
            _, configuracion, letra = estado
            if s1 in ("#", "$", "_"):
                movimientos[0] = "L"
                return ("CLAVIJA_VUELTA_REBOBINAR", configuracion, letra), tuple(escrituras), tuple(movimientos)
            if s1 not in ALFABETO:
                return ("R",), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "R"
            return ("CLAVIJA_VUELTA_B", configuracion, letra, s1), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_VUELTA_B":
            _, configuracion, letra, letra_a = estado
            if s1 not in ALFABETO:
                return ("R",), tuple(escrituras), tuple(movimientos)
            letra_b = s1
            if letra == letra_a:
                movimientos[0] = "L"
                return ("CLAVIJA_VUELTA_REBOBINAR", configuracion, letra_b), tuple(escrituras), tuple(movimientos)
            if letra == letra_b:
                movimientos[0] = "L"
                return ("CLAVIJA_VUELTA_REBOBINAR", configuracion, letra_a), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "R"
            return ("CLAVIJA_VUELTA_A", configuracion, letra), tuple(escrituras), tuple(movimientos)

        if etiqueta == "CLAVIJA_VUELTA_REBOBINAR":
            _, configuracion, letra = estado
            if s1 == ";":
                escrituras[2] = letra
                movimientos[1] = "R"
                movimientos[2] = "R"
                return ("SIGUIENTE_LETRA", configuracion), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "REBOBINAR_C2_C3":
            if s2 == "^" and s3 == "^":
                movimientos[2] = "R"
                movimientos[3] = "R"
                return ("COMPARAR_CRIBA",), tuple(escrituras), tuple(movimientos)
            movimientos[1] = "S" if s2 == "^" else "L"
            movimientos[2] = "S" if s3 == "^" else "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "COMPARAR_CRIBA":
            if s4 == "_":
                return ("BUSCAR_NUMERAL_GANADOR",), tuple(escrituras), tuple(movimientos)
            if s3 == "_":
                return ("REBOBINAR_FALLO",), tuple(escrituras), tuple(movimientos)
            if s3 == s4:
                movimientos[2] = "R"
                movimientos[3] = "R"
                return estado, tuple(escrituras), tuple(movimientos)
            movimientos[2] = "L"
            movimientos[3] = "L"
            return ("REBOBINAR_CRIBA",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "REBOBINAR_CRIBA":
            if s4 == "^":
                movimientos[2] = "R"
                movimientos[3] = "R"
                return ("AVANZAR_CRIBA",), tuple(escrituras), tuple(movimientos)
            movimientos[2] = "L"
            movimientos[3] = "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "AVANZAR_CRIBA":
            movimientos[2] = "R"
            return ("COMPARAR_CRIBA",), tuple(escrituras), tuple(movimientos)

        if etiqueta == "REBOBINAR_FALLO":
            if s3 == "^" and s4 == "^":
                movimientos[0] = "R"
                return ("BUSCAR_SIGUIENTE_CFG",), tuple(escrituras), tuple(movimientos)
            movimientos[2] = "S" if s3 == "^" else "L"
            movimientos[3] = "S" if s4 == "^" else "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "BUSCAR_SIGUIENTE_CFG":
            if s1 == "#":
                return ("INICIO_CFG",), tuple(escrituras), tuple(movimientos)
            if s1 in ("$", "_"):
                return ("R",), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "R"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "BUSCAR_NUMERAL_GANADOR":
            if s1 == "#":
                movimientos[0] = "R"
                return ("COPIAR_GANADORA",), tuple(escrituras), tuple(movimientos)
            movimientos[0] = "L"
            return estado, tuple(escrituras), tuple(movimientos)

        if etiqueta == "COPIAR_GANADORA":
            if s1 in ("#", "$", "_"):
                return ("A",), tuple(escrituras), tuple(movimientos)
            escrituras[4] = s1
            movimientos[0] = "R"
            movimientos[4] = "R"
            return estado, tuple(escrituras), tuple(movimientos)

        raise RuntimeError(f"Estado no manejado: {estado}")

    def ejecutar(self, max_pasos: int = 10_000_000) -> str:
        while self.estado[0] not in ("A", "R"):
            if self.pasos >= max_pasos:
                raise RuntimeError("Límite de pasos alcanzado sin detenerse.")
            simbolos = tuple(cinta.leer() for cinta in self.cintas)
            siguiente_estado, escrituras, movimientos = self.delta(self.estado, simbolos)
            for cinta, escritura, movimiento in zip(self.cintas, escrituras, movimientos):
                cinta.escribir(escritura)
                cinta.mover(movimiento)
            self.estado = siguiente_estado
            self.pasos += 1
        return self.estado[0]
