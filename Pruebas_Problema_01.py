# Universidad Nacional Abierta y a Distancia (UNAD)
# Curso: Fundamentos de Programación (213022)
# Fase 5: Evaluación Final POA - Problema 1
# Pruebas automatizadas del nivel de compromiso de clientes

import unittest
from contextlib import redirect_stdout
from io import StringIO

from Problema_01 import clasificar_compromiso, main


class PruebasCompromiso(unittest.TestCase):
    """Verifica las reglas de negocio y el informe del programa."""

    def test_01_compromiso_alto(self):
        self.assertEqual(clasificar_compromiso(240, 12), "Alto")

    def test_02_compromiso_medio(self):
        self.assertEqual(clasificar_compromiso(120, 5), "Medio")

    def test_03_bajo_ambas_condiciones(self):
        self.assertEqual(clasificar_compromiso(45, 2), "Bajo")

    def test_04_bajo_solo_duracion(self):
        self.assertEqual(clasificar_compromiso(59, 10), "Bajo")

    def test_05_bajo_solo_clics(self):
        self.assertEqual(clasificar_compromiso(200, 2), "Bajo")

    def test_06_limite_duracion_superior(self):
        self.assertEqual(clasificar_compromiso(180, 9), "Medio")
        self.assertEqual(clasificar_compromiso(181, 9), "Alto")

    def test_07_limite_clics_superior(self):
        self.assertEqual(clasificar_compromiso(200, 8), "Medio")
        self.assertEqual(clasificar_compromiso(200, 9), "Alto")

    def test_08_limite_duracion_inferior(self):
        self.assertEqual(clasificar_compromiso(59, 5), "Bajo")
        self.assertEqual(clasificar_compromiso(60, 5), "Medio")

    def test_09_limite_clics_inferior(self):
        self.assertEqual(clasificar_compromiso(120, 2), "Bajo")
        self.assertEqual(clasificar_compromiso(120, 3), "Medio")

    def test_10_combinaciones_de_limites(self):
        # Resultados esperados definidos a partir del enunciado,
        # sin reutilizar la lógica de la función que se está probando.
        # Columnas: clics = 2, 3, 8, 9.
        clics_limite = [2, 3, 8, 9]
        casos = [
            [59,  ["Bajo", "Bajo", "Bajo", "Bajo"]],
            [60,  ["Bajo", "Medio", "Medio", "Medio"]],
            [180, ["Bajo", "Medio", "Medio", "Medio"]],
            [181, ["Bajo", "Medio", "Medio", "Alto"]]
        ]
        for duracion, esperados in casos:
            for clics, esperado in zip(clics_limite, esperados):
                with self.subTest(duracion=duracion, clics=clics):
                    self.assertEqual(
                        clasificar_compromiso(duracion, clics), esperado
                    )

    def test_11_sesion_sin_actividad(self):
        self.assertEqual(clasificar_compromiso(0, 0), "Bajo")

    def test_12_informe_completo(self):
        # Capturar la salida real de main() sin imprimirla en la terminal.
        salida = StringIO()
        with redirect_stdout(salida):
            main()

        # Comparar el informe completo, incluyendo orden y formato.
        esperado = "\n".join([
            "====================================",
            "  INFORME DE COMPROMISO DE CLIENTES",
            "====================================",
            "",
            "ID CLIENTE       CLASIFICACION",
            "------------------------------------",
            "CLI001           Alto",
            "CLI002           Medio",
            "CLI003           Bajo",
            "CLI004           Alto",
            "CLI005           Bajo",
            "CLI006           Medio",
            "CLI007           Alto",
            "CLI008           Medio",
            "CLI009           Bajo",
            "CLI010           Medio",
            "------------------------------------",
            "Fin del informe",
            ""
        ])
        self.assertEqual(salida.getvalue(), esperado)


if __name__ == "__main__":
    unittest.main(verbosity=2)
