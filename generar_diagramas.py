from graphviz import Digraph


def generar_diagrama_estados():
    dot = Digraph("Diagrama_Estados_MTM_Bombe", format="png")
    dot.attr(rankdir="TB", size="10,14", dpi="300", fontname="Arial")
    dot.attr("node", shape="rectangle", style="rounded,filled", fillcolor="#F4F6F9", color="#2C3E50", fontname="Arial", fontsize="10")
    dot.attr("edge", fontname="Arial", fontsize="9", color="#34495E")

    # Nodo inicial y estados terminales
    dot.node("START", "", shape="point", width="0.2", fillcolor="black")
    dot.node("A", "A\n(Aceptación)", shape="doublecircle", fillcolor="#D4EFDF", color="#1E8449", fontweight="bold")
    dot.node("R", "R\n(Rechazo)", shape="doublecircle", fillcolor="#FADBD8", color="#922B21", fontweight="bold")

    # Fase 1: Lectura de configuración (Cinta 1)
    with dot.subgraph(name="cluster_cfg") as c:
        c.attr(label="Fase 1: Lectura y Validación de Configuración (Cinta 1)", style="dashed", color="#5D6D7E")
        c.node("INICIO_CFG", "INICIO_CFG\n(Lee '#')")
        c.node("LEER_CFG", "LEER_R1..R3 → LEER_REFL\n→ LEER_A1..A3 → LEER_P1..P3")
        c.node("VERIF_PC", "VERIFICAR_PUNTO_COMA\n(Lee ';')")

    # Fase 2: Cifrado/Descifrado con Subautómata Enigma (Cintas 1, 2, 3)
    with dot.subgraph(name="cluster_enigma") as c:
        c.attr(label="Fase 2: Procesamiento Letra por Letra (Subautómata Enigma)", style="dashed", color="#2874A6")
        c.node("SIG_LETRA", "SIGUIENTE_LETRA\n(Lee s2 en Cinta 2)")
        c.node("CLAV_IDA", "CLAVIJA_IDA\n(INICIO → A → B → REBOBINAR)")
        c.node("AVANZAR", "AVANZAR_ROTORES\n(Paso + Doble Paso)")
        c.node("ROT_IDA", "ROTORES_IDA\n(DER → CEN → IZQ)")
        c.node("REFL", "PASO_REFLECTOR")
        c.node("ROT_VUELTA", "ROTORES_VUELTA\n(IZQ → CEN → DER)")
        c.node("CLAV_VUELTA", "CLAVIJA_VUELTA\n(INICIO → A → B → REBOBINAR)\nEscribe resultado en Cinta 3")

    # Fase 3: Comparación contra Criba (Cintas 3 y 4)
    with dot.subgraph(name="cluster_criba") as c:
        c.attr(label="Fase 3: Búsqueda de Subcadena / Criba (Cintas 3 y 4)", style="dashed", color="#B9770E")
        c.node("REB_C2_C3", "REBOBINAR_C2_C3\n(Vuelve a '^')")
        c.node("COMP_CRIBA", "COMPARAR_CRIBA\n(Compara s3 == s4)")
        c.node("REB_CRIBA", "REBOBINAR_CRIBA / AVANZAR_CRIBA\n(Desplaza ventana en Cinta 3)")

    # Fase 4: Gestión de Fallo o Éxito (Cintas 1 y 5)
    with dot.subgraph(name="cluster_res") as c:
        c.attr(label="Fase 4: Resolución de Candidata", style="dashed", color="#6C3483")
        c.node("REB_FALLO", "REBOBINAR_FALLO\n→ BUSCAR_SIGUIENTE_CFG")
        c.node("COPIAR_GAN", "BUSCAR_NUMERAL_GANADOR\n→ COPIAR_GANADORA (Cinta 5)")

    # Transiciones principales
    dot.edge("START", "INICIO_CFG", label=" q0")
    dot.edge("INICIO_CFG", "LEER_CFG", label=" s1 == '#'")
    dot.edge("INICIO_CFG", "R", label=" s1 != '#'")
    dot.edge("LEER_CFG", "VERIF_PC", label=" formato válido")
    dot.edge("LEER_CFG", "R", label=" formato inválido")
    dot.edge("VERIF_PC", "SIG_LETRA", label=" s1 == ';'")
    dot.edge("VERIF_PC", "R", label=" s1 != ';'")

    dot.edge("SIG_LETRA", "CLAV_IDA", label=" s2 ∈ Σ")
    dot.edge("CLAV_IDA", "AVANZAR")
    dot.edge("AVANZAR", "ROT_IDA")
    dot.edge("ROT_IDA", "REFL")
    dot.edge("REFL", "ROT_VUELTA")
    dot.edge("ROT_VUELTA", "CLAV_VUELTA")
    dot.edge("CLAV_VUELTA", "SIG_LETRA", label=" siguiente símbolo")

    dot.edge("SIG_LETRA", "REB_C2_C3", label=" s2 ∈ {'_', '$'}")
    dot.edge("REB_C2_C3", "COMP_CRIBA", label=" s2=='^' ∧ s3=='^'")
    dot.edge("COMP_CRIBA", "REB_CRIBA", label=" s3 != s4")
    dot.edge("REB_CRIBA", "COMP_CRIBA", label=" siguiente posición")

    dot.edge("COMP_CRIBA", "COPIAR_GAN", label=" s4 == '_' (Criba hallada)")
    dot.edge("COPIAR_GAN", "A", label=" fin bloque")

    dot.edge("COMP_CRIBA", "REB_FALLO", label=" s3 == '_' (Sin coincidencia)")
    dot.edge("REB_FALLO", "INICIO_CFG", label=" s1 == '#'")
    dot.edge("REB_FALLO", "R", label=" s1 ∈ {'$', '_'}")

    dot.render("diagrama_estados_bombe_mtm", cleanup=True)
    print("Generado: diagrama_estados_bombe_mtm.png")


def generar_diagrama_arquitectura():
    dot = Digraph("Arquitectura_5_Cintas_Enigma", format="png")
    dot.attr(rankdir="LR", size="12,8", dpi="300", fontname="Arial")
    dot.attr("node", shape="record", style="filled", fontname="Arial", fontsize="10")
    dot.attr("edge", fontname="Arial", fontsize="9")

    # Unidad de control MTM (llaves matemáticas escapadas con \{ y \})
    dot.node(
        "CONTROL",
        "{Unidad de Control Finito (MaquinaBombeMTM)|δ : (Q - \\{A, R\\}) × Γ⁵ → Q × Γ⁵ × \\{L, R, S\\}⁵|Estados: q₀, Lectura, Cifrado, Criba, A, R}",
        fillcolor="#D6EAF8",
        color="#1B4F72",
    )

    # Las 5 cintas
    with dot.subgraph(name="cluster_cintas") as c:
        c.attr(label="Memoria Multicinta (5 Cintas Semiinfinitas)", style="rounded", color="#2C3E50")
        c.node("C1", "{Cinta 1: Configuraciones|# | 4 | 1 | 5 | B | M | E | X | I | C | O | ; | S | O | ... | $}", fillcolor="#FCF3CF")
        c.node("C2", "{Cinta 2: Texto Cifrado|^ | X | T | S | Y | N | W | A | E | U | ... | _}", fillcolor="#EBF5FB")
        c.node("C3", "{Cinta 3: Resultado Tentativo|^ | H | E | L | L | O | C | Y | B | E | ... | _}", fillcolor="#E8F8F5")
        c.node("C4", "{Cinta 4: Criba (Patrón)|^ | D | O | C | U | M | E | N | T | A | T | I | O | N | _}", fillcolor="#FEF9E7")
        c.node("C5", "{Cinta 5: Registro Ganador|4 | 1 | 5 | B | M | E | X | I | C | O | ; | S | O | ... | _}", fillcolor="#EAFAF1")

    # Subautómata Enigma
    with dot.subgraph(name="cluster_subautomata") as c:
        c.attr(label="Subautómata Enigma (Transformación Algebraica en Z₂₆)", style="rounded,filled", fillcolor="#F8F9F9", color="#566573")
        c.node("PB_IDA", "Plugboard\n(Ida)", shape="box", fillcolor="#EBDEF0")
        c.node("R_DER_I", "Rotor Der\n(Ida)", shape="box", fillcolor="#D4E6F1")
        c.node("R_CEN_I", "Rotor Cen\n(Ida)", shape="box", fillcolor="#D4E6F1")
        c.node("R_IZQ_I", "Rotor Izq\n(Ida)", shape="box", fillcolor="#D4E6F1")
        c.node("REFL", "Reflector\n(Involutivo)", shape="box", fillcolor="#FADBD8")
        c.node("R_IZQ_V", "Rotor Izq\n(Vuelta)", shape="box", fillcolor="#D1F2EB")
        c.node("R_CEN_V", "Rotor Cen\n(Vuelta)", shape="box", fillcolor="#D1F2EB")
        c.node("R_DER_V", "Rotor Der\n(Vuelta)", shape="box", fillcolor="#D1F2EB")
        c.node("PB_VUELTA", "Plugboard\n(Vuelta)", shape="box", fillcolor="#EBDEF0")

        c.edge("PB_IDA", "R_DER_I")
        c.edge("R_DER_I", "R_CEN_I")
        c.edge("R_CEN_I", "R_IZQ_I")
        c.edge("R_IZQ_I", "REFL")
        c.edge("REFL", "R_IZQ_V")
        c.edge("R_IZQ_V", "R_CEN_V")
        c.edge("R_CEN_V", "R_DER_V")
        c.edge("R_DER_V", "PB_VUELTA")

    # Conexiones Control <-> Cintas
    dot.edge("C1", "CONTROL", label=" Lee cfg / pares")
    dot.edge("C2", "CONTROL", label=" Lee cifrado")
    dot.edge("CONTROL", "C3", label=" Escribe descifrado")
    dot.edge("C4", "CONTROL", label=" Lee criba")
    dot.edge("CONTROL", "C5", label=" Registra ganadora")

    # Conexiones Control <-> Subautómata Enigma
    dot.edge("CONTROL", "PB_IDA", label=" Carácter + estado rotores")
    dot.edge("PB_VUELTA", "CONTROL", label=" Carácter transformado")

    dot.render("diagrama_arquitectura_mtm_enigma", cleanup=True)
    print("Generado: diagrama_arquitectura_mtm_enigma.png")


if __name__ == "__main__":
    generar_diagrama_estados()
    generar_diagrama_arquitectura()