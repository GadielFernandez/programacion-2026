
import matplotlib.pyplot as plt
from analisis import filtrar_periodo

def graficar_tendencia(datos, archivo):
    ejes = datos.plot(x="Año", y=["Nacimientos", "Defunciones"],
                      kind="line",
                      title="Nacimientos y Defunciones",
                      xlabel="Año",
                      ylabel="Cantidad de personas")

    plt.tight_layout()
    plt.savefig(archivo)

    return ejes
  
def graficar_periodo(datos, inicio, fin, archivo): 

    periodo = filtrar_periodo(datos, inicio, fin)

    ejes = periodo.plot(x="Año", y=["Nacimientos", "Defunciones"],
                        kind="line",
                        title=f"Nacimientos y Defunciones {inicio}-{fin}",
                        xlabel="Año",
                        ylabel="Cantidad de personas")

    plt.tight_layout()
    plt.savefig(archivo)

    return ejes


def graficar_saldo(datos, inicio, fin, archivo):
    periodo = filtrar_periodo(datos, inicio, fin)

    ejes = periodo.plot(x="Año", y="Saldo",
                        kind="bar",
                        legend=False,
                        title=f"Saldo entre {inicio} y {fin}",
                        xlabel="Año",
                        ylabel="Cantidad de personas")

    plt.tight_layout()
    plt.savefig(archivo)

    return ejes


if __name__ == "__main__":
    from datos import preparar_datos

    tabla = preparar_datos()

    if tabla is not None:
        graficar_tendencia(tabla, "grafico.png")
        graficar_periodo(tabla, 1950, 2000, "grafico_periodo.png")
        graficar_saldo(tabla, 1950, 2000, "grafico_saldo.png")

        plt.show()


  
  
