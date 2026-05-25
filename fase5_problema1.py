# =====================================================================
# Curso: Fundamentos de Programación - UNAD
# Fase 5: Evaluación Final POA
# Problema 1: Evaluación de Compromiso de Sesiones de Clientes
# Paradigma: Programación Estructurada
# =====================================================================

# --- MÓDULOS / FUNCIONES ---
def calcular_compromiso(duracion, clics):
    """
    Función (módulo) que calcula la clasificación de compromiso de una sesión
    basándose en su duración (segundos) y la cantidad de clics.
    
    Lógica de negocio:
    - Alto: Duración > 180s Y Clics > 8
    - Bajo: Duración < 60s O Clics < 3
    - Medio: Todos los demás casos
    """
    # Condición para nivel Alto: ambas deben ser verdaderas (operador and)
    if duracion > 180 and clics > 8:
        return "Alto"
    
    # Condición para nivel Bajo: basta con que una sea verdadera (operador or)
    elif duracion < 60 or clics < 3:
        return "Bajo"
    
    # Nivel Medio: se asigna por descarte en cualquier otro caso
    else:
        return "Medio"


# --- PROGRAMA PRINCIPAL (MAIN) ---
def main():
    print("==================================================")
    print("          INFORME DE COMPROMISO DE CLIENTES       ")
    print("==================================================")
    
    # 1. DATOS INICIALES: Matriz con 6 filas de datos de prueba (Mínimo se piden 5)
    # Estructura: [ID Cliente, Duración (segundos), Eventos Clics]
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Duración > 180 y Clics > 8 -> ALTO
        ["CLI-002", 45, 5],    # Duración < 60               -> BAJO
        ["CLI-003", 120, 6],   # No cumple Alto ni Bajo      -> MEDIO
        ["CLI-004", 200, 2],    # Clics < 3                   -> BAJO
        ["CLI-005", 150, 9],   # No cumple Alto ni Bajo      -> MEDIO
        ["CLI-006", 300, 15]   # Duración > 180 y Clics > 8 -> ALTO
    ]
    
    # Encabezados del informe impreso con formato de alineación
    print(f"{'ID Cliente':<15} | {'Clasificación Final':<20}")
    print("--------------------------------------------------")
    
    # 2. PROCESAMIENTO: Recorremos la matriz fila por fila usando un ciclo 'for'
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        # Llamado al módulo externo para procesar las variables de la sesión
        clasificacion_final = calcular_compromiso(duracion, clics)
        
        # Impresión de la fila formateada
        print(f"{id_cliente:<15} | {clasificacion_final:<20}")
        
    print("==================================================")


# Punto de entrada estándar para ejecutar el script de forma ordenada
if __name__ == "__main__":
    main()