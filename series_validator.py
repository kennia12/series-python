import pandas as pd

class ProgresionAritmetica:
    def __init__(self, numeros, nombre="Progresión"):
        self.serie = pd.Series(numeros)
        self.nombre = nombre
        self.razon = self._calcular_razon()

    def _calcular_razon(self):
        if len(self.serie) < 2:
            return 0
        diferencias = self.serie.diff().dropna()
        return diferencias.iloc[0] if diferencias.nunique() == 1 else None

    def es_valida(self):
        return self.razon is not None or len(self.serie) < 2

    def obtener_termino(self, n):
        return self.serie.iloc[0] + (n - 1) * self.razon

    def obtener_siguiente(self):
        return self.serie.iloc[-1] + self.razon

    def extender(self, cantidad):
        return [self.serie.iloc[-1] + (i * self.razon) for i in range(1, cantidad + 1)]

    def suma_primeros(self, n):
        a1 = self.serie.iloc[0]
        return (n / 2) * (2 * a1 + (n - 1) * self.razon)

    def mostrar(self):
        print(f"\n{'='*50}")
        print(f"PROGRESIÓN: {self.nombre}")
        print(f"{'='*50}")
        print(f"Serie: {list(self.serie)}")
        print(f"Razón: {self.razon}")
        print(f"Válida: {'✓' if self.es_valida() else '✗'}")
        print(f"{'='*50}\n")


# Ejemplos de uso
if __name__ == "__main__":
    # Ejemplo 1: Progresión ascendente
    prog1 = ProgresionAritmetica([2, 4, 6, 8, 10], "Números pares")
    prog1.mostrar()

    # Ejemplo 2: Progresión descendente
    prog2 = ProgresionAritmetica([20, 15, 10, 5, 0], "Números descendentes")
    prog2.mostrar()

    # Ejemplo 3: Operaciones
    prog3 = ProgresionAritmetica([3, 6, 9, 12, 15], "Múltiplos de 3")
    print(f"Siguiente término: {prog3.obtener_siguiente()}")
    print(f"Término 10: {prog3.obtener_termino(10)}")
    print(f"Suma de primeros 10: {prog3.suma_primeros(10)}")
    print(f"Próximos 3 términos: {prog3.extender(3)}")

