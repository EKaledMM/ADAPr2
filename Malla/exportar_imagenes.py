import os
import networkx as nx
import matplotlib.pyplot as plt


def gexf_a_imagen(archivo):
    """
    Convierte un archivo .gexf a imagen .png con el mismo nombre
    """

    # Leer grafo desde archivo
    G = nx.read_gexf(archivo)

    # Crear figura
    plt.figure()

    # Layout automático (mejor que random)
    pos = nx.spring_layout(G, seed=42)

    # Dibujar grafo
    nx.draw(
    G,
    pos,
    node_size=80,
    node_color="red",
    edge_color="gray",
    with_labels=False

    )

    # Nombre de salida
    nombre_salida = archivo.replace(".gexf", ".png")

    # Guardar imagen
    plt.savefig(nombre_salida, dpi=300)
    plt.close()

    print(f"✔ Imagen generada: {nombre_salida}")


# --------------------------------------------------
# PROCESAR TODOS LOS .gexf EN LA CARPETA
# --------------------------------------------------
for archivo in os.listdir():
    if archivo.endswith(".gexf"):
        gexf_a_imagen(archivo)