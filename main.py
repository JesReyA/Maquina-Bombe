import unicodedata
from enigma import ALFABETO
from bombe_mtm import MaquinaBombeMTM


def normalizar_mensaje(texto: str) -> str:
    sin_acentos = "".join(
        caracter for caracter in unicodedata.normalize("NFD", texto.upper())
        if unicodedata.category(caracter) != "Mn"
    )
    return "".join(caracter for caracter in sin_acentos if caracter in ALFABETO)


def cifrar_con_mtm(mensaje_plano: str, llave_unica: str) -> str:
    limpio = normalizar_mensaje(mensaje_plano)
    maquina = MaquinaBombeMTM(
        cinta1_configuraciones=llave_unica,
        cinta2_cifrado=limpio,
        cinta4_criba="",
    )
    if maquina.ejecutar() != "A":
        raise ValueError("Llave inválida: la MTM terminó en estado de rechazo (R).")
    return maquina.cintas[2].contenido().lstrip("^")


def buscar_con_bombe(llaves_cinta1: str, texto_cifrado: str, criba: str) -> None:
    maquina = MaquinaBombeMTM(
        llaves_cinta1,
        normalizar_mensaje(texto_cifrado),
        normalizar_mensaje(criba),
    )
    veredicto = maquina.ejecutar()
    print(f"Veredicto MTM: {veredicto} | Pasos ejecutados: {maquina.pasos}")
    if veredicto == "A":
        print("Texto descifrado (Cinta 3):", maquina.cintas[2].contenido().lstrip("^"))
        print("Llave ganadora   (Cinta 5):", maquina.cintas[4].contenido())
    else:
        print("Ninguna configuración en Cinta 1 produjo la criba esperada.")


if __name__ == "__main__":
    mensaje = "PROYECTO DE AUTOMATAS MAQUINA BOMBE"
    llave_secreta = "#415BMEXICO;SOLARZ$"

    cifrado = cifrar_con_mtm(mensaje, llave_secreta)
    descifrado = cifrar_con_mtm(cifrado, llave_secreta)
    print("Mensaje original  :", normalizar_mensaje(mensaje))
    print("Mensaje cifrado   :", cifrado)
    print("Mensaje descifrado:", descifrado)

    cinta1_candidatas = (
        "#123BAAAAAA;AB"
        "#324BKNGOPM;CD"
        "#415BMEXICO;SOLARZ"
        "#543CZZZZZZ;QW$"
    )
    buscar_con_bombe(cinta1_candidatas, cifrado, criba="AUTOMATAS")
