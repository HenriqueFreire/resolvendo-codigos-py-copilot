import unittest

from concat_dados import concatenar_dados
from media_notas import calcular_media
from ope_mat import calcular_operacao
from palindromo import eh_palindromo
from par_impar import verificar_par_ou_impar
from repet_txt import repetir_texto


class TestAlgoritmos(unittest.TestCase):
    def test_concatenar_dados(self) -> None:
        self.assertEqual(concatenar_dados("Olá", "Mundo"), "Olá Mundo")
        self.assertEqual(concatenar_dados("GitHub", "Copilot"), "GitHub Copilot")

    def test_repetir_texto(self) -> None:
        self.assertEqual(repetir_texto("sol", 3), "sol sol sol")
        self.assertEqual(repetir_texto("lua", 1), "lua")
        self.assertEqual(repetir_texto("oi", 0), "")
        self.assertEqual(repetir_texto("oi", -2), "")

    def test_calcular_operacao(self) -> None:
        self.assertEqual(calcular_operacao(2, 5, "+"), 7)
        self.assertEqual(calcular_operacao(2, 5, "-"), 3)
        self.assertEqual(calcular_operacao(5, 2, "-"), 3)
        self.assertEqual(calcular_operacao(2, 5, "*"), 10)
        self.assertEqual(calcular_operacao(10, 2, "/"), 5.0)
        with self.assertRaises(ValueError):
            calcular_operacao(10, 0, "/")
        with self.assertRaises(ValueError):
            calcular_operacao(2, 5, "%")

    def test_verificar_par_ou_impar(self) -> None:
        self.assertEqual(verificar_par_ou_impar(0), "par")
        self.assertEqual(verificar_par_ou_impar(4), "par")
        self.assertEqual(verificar_par_ou_impar(-6), "par")
        self.assertEqual(verificar_par_ou_impar(3), "ímpar")
        self.assertEqual(verificar_par_ou_impar(-5), "ímpar")

    def test_calcular_media(self) -> None:
        self.assertAlmostEqual(calcular_media(7.0, 8.0, 9.0), 8.0)
        self.assertAlmostEqual(calcular_media(10.0, 5.0, 6.0), 7.0)
        self.assertAlmostEqual(calcular_media(0.0, 0.0, 0.0), 0.0)

    def test_eh_palindromo(self) -> None:
        self.assertTrue(eh_palindromo("arara"))
        self.assertTrue(eh_palindromo("Arara"))
        self.assertTrue(eh_palindromo("Socorram me subi no onibus em Marrocos"))
        self.assertFalse(eh_palindromo("python"))
        self.assertFalse(eh_palindromo(""))


if __name__ == "__main__":
    unittest.main()
