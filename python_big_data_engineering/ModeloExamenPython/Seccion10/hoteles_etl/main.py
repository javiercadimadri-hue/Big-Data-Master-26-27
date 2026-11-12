from etl import ejecutar_pipeline, exportar_csv

DATOS_DIA = """id,cliente,hotel,tipo,noches,precio_noche,estado
R001, Carmen Vidal ,costa azul,socio,3,95.00,confirmada
R002,Andrés Molina,SIERRA NEVADA,general,2,120.00,anulada
R003,Lucía Ferrer,Costa Azul,general,5,95.00,confirmada
R004,Raúl Ortega,centro histórico,socio,,80.00,confirmada
R005,Nuria Campos,Sierra Nevada,general,4,120.00,check-out
R006,Tomás Reyes,centro histórico,general,1,8O.00,confirmada
R007,Irene Navarro,Centro Histórico,socio,2,80.00,confirmada
R008,Óscar Prieto,sierra nevada,socio,3,120.00,ANULADA
R009,Paula Serrano,Sierra Nevada,general,2,135.50,confirmada"""


def mostrar_informe(resultado):
    informe = resultado["informe"]
    validas = resultado["leidas"] - len(resultado["errores"]) - len(resultado["anuladas"])

    print(f"Reservas leídas: {resultado['leidas']}")
    print(f"Reservas con errores: {resultado['errores']}")
    print(f"Reservas anuladas: {resultado['anuladas']}")
    print(f"Reservas válidas: {validas}")
    print("Informe de ingresos por hotel:")

    for hotel, (noches, ingresos) in informe.por_hotel().items():
        media = ingresos / noches
        print(f"  {hotel:<17}{noches:>3} noches {ingresos:>9.2f} €   media/noche {media:>7.2f} €")

    total_noches, total_ingresos = informe.total()
    print(f"  {'TOTAL':<17}{total_noches:>3} noches {total_ingresos:>9.2f} €")


def main():
    resultado = ejecutar_pipeline(DATOS_DIA)
    mostrar_informe(resultado)
    ruta_csv = exportar_csv(resultado["informe"])
    print(f"Informe guardado en {ruta_csv}")


if __name__ == "__main__":
    main()