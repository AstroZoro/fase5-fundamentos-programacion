# Nombre del estudiante: David Campos García
# Curso: Fundamentos de Programación
# Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 5

UMBRAL_HORAS = 40


def calcular_jornada(horas):
    """
    Calcula el total de horas trabajadas durante la semana
    y clasifica la jornada laboral.

    Parámetros:
        horas (list): lista con las horas trabajadas de lunes a viernes.

    Retorna:
        tuple: contiene el total de horas trabajadas (float)
        y la clasificación de la jornada (str).
    """

    total_horas = 0

    for hora in horas:
        total_horas = total_horas + hora

    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def main():

    trabajadores = [
        ["Ana", 8, 8, 8, 8, 8],
        ["Carlos", 9, 8, 9, 8, 9],
        ["Laura", 7, 8, 7, 8, 7],
        ["Pedro", 10, 9, 8, 9, 8]
    ]

    print("INFORME DE HORAS TRABAJADAS")
    print("-" * 50)

    for trabajador in trabajadores:

        nombre = trabajador[0]
        horas = trabajador[1:]

        total_horas, clasificacion = calcular_jornada(horas)

        print("Nombre:", nombre)
        print("Total de horas:", total_horas)
        print("Clasificación:", clasificacion)
        print("-" * 50)


if __name__ == "__main__":
    main()