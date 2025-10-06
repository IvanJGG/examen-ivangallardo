import numpy as np


def _leer_numero_positivo(mensaje: str) -> float:
	"""Lee del teclado un número real positivo. Repite hasta obtener un valor válido."""
	while True:
		try:
			valor = float(input(mensaje))
		except ValueError:
			print("Valor no válido. Introduce un número (ej: 3.5).")
			continue
		if valor <= 0:
			print("Introduce un número mayor que 0.")
			continue
		return valor


class Triangulo:
	"""Representa un triángulo y permite leer sus datos, calcular su área y mostrar el resultado."""

	def __init__(self, base: float = 0.0, altura: float = 0.0) -> None:
		self.base = base
		self.altura = altura

	def leer(self) -> None:
		"""Lee la base y la altura desde el teclado (valores positivos)."""
		print("--- Triángulo ---")
		self.base = _leer_numero_positivo("Base: ")
		self.altura = _leer_numero_positivo("Altura: ")

	def area(self) -> float:
		"""Devuelve el área del triángulo: (base * altura) / 2."""
		return (self.base * self.altura) / 2

	def mostrar(self) -> None:
		"""Muestra por pantalla los datos y el área calculada."""
		a = self.area()
		print(f"Triángulo -> base={self.base}, altura={self.altura}, área={a}")


class Rectangulo:
	"""Representa un rectángulo y permite leer sus datos, calcular su área y mostrar el resultado."""

	def __init__(self, base: float = 0.0, altura: float = 0.0) -> None:
		self.base = base
		self.altura = altura

	def leer(self) -> None:
		"""Lee la base y la altura desde el teclado (valores positivos)."""
		print("--- Rectángulo ---")
		self.base = _leer_numero_positivo("Base: ")
		self.altura = _leer_numero_positivo("Altura: ")

	def area(self) -> float:
		"""Devuelve el área del rectángulo: base * altura."""
		return self.base * self.altura

	def mostrar(self) -> None:
		"""Muestra por pantalla los datos y el área calculada."""
		a = self.area()
		print(f"Rectángulo -> base={self.base}, altura={self.altura}, área={a}")


class Circulo:
	"""Representa un círculo y permite leer su radio, calcular su área y mostrar el resultado."""

	def __init__(self, radio: float = 0.0) -> None:
		self.radio = radio

	def leer(self) -> None:
		"""Lee el radio del círculo desde el teclado (valor positivo)."""
		print("--- Círculo ---")
		self.radio = _leer_numero_positivo("Radio: ")

	def area(self) -> float:
		"""Devuelve el área del círculo: π * radio² usando NumPy."""
		return np.pi * np.power(self.radio, 2)

	def mostrar(self) -> None:
		"""Muestra por pantalla los datos y el área calculada."""
		a = self.area()
		print(f"Círculo -> radio={self.radio}, área={a}")


def ejecutar_menu() -> None:
	"""Muestra un pequeño menú interactivo para calcular áreas desde la línea de comandos."""
	opciones = {
		"1": ("Triángulo", Triangulo),
		"2": ("Rectángulo", Rectangulo),
		"3": ("Círculo", Circulo),
	}

	print("Calculadora de áreas")
	for k, v in opciones.items():
		print(f"{k}. {v[0]}")

	elec = input("Elige una figura (1/2/3): ").strip()
	if elec in opciones:
		_, Clase = opciones[elec]
		figura = Clase()
		figura.leer()
		figura.mostrar()
	else:
		print("Opción no válida. Saliendo.")


if __name__ == "__main__":
	ejecutar_menu()

