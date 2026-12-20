import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from datosclaros.core import profile_csv, parse_numero, render_markdown

CSV = "producto,precio,fecha,nota\npan,1.234,56,2026-01-05,ok\nleche,1.50,2026-01-06,\npan,1.234,56,2026-01-05,ok\n"
# nota: precio europeo con coma dentro de CSV sin comillas rompe columnas; usamos comillas
CSV = 'producto,precio,fecha,nota\npan,"1.234,56",2026-01-05,ok\nleche,"1,50",2026-01-06,\nqueso,"9,99",2026-01-07,ok\n'

class TestDatosClaros(unittest.TestCase):
    def setUp(self): self.p = profile_csv(CSV)
    def test_filas(self): self.assertEqual(self.p["filas"], 3)
    def test_tipos(self):
        t = {c["nombre"]: c["tipo"] for c in self.p["columnas"]}
        self.assertEqual(t, {"producto": "texto", "precio": "numero", "fecha": "fecha", "nota": "texto"})
    def test_nulos(self):
        nota = [c for c in self.p["columnas"] if c["nombre"] == "nota"][0]
        self.assertEqual(nota["nulos"], 1)
    def test_rango_europeo(self):
        precio = [c for c in self.p["columnas"] if c["nombre"] == "precio"][0]
        self.assertEqual(precio["max"], 1234.56); self.assertEqual(precio["min"], 1.5)
    def test_duplicados(self):
        self.assertEqual(profile_csv("a,b\n1,2\n1,2\n3,4\n")["duplicados"], 1)
    def test_outliers(self):
        csv = "x\n" + "\n".join(str(v) for v in [10,11,10,12,11,10,999]) + "\n"
        col = profile_csv(csv)["columnas"][0]
        self.assertIn(999.0, col["outliers"])
    def test_vacio(self): self.assertEqual(profile_csv("")["filas"], 0)
    def test_parse_numero(self):
        self.assertEqual(parse_numero("1.234,56"), 1234.56)
        self.assertIsNone(parse_numero("hola"))
    def test_render(self): self.assertIn("Perfil del CSV", render_markdown(self.p))
    def test_mas_comun(self):
        nota = [c for c in self.p["columnas"] if c["nombre"] == "nota"][0]
        self.assertEqual(nota["mas_comun"], "ok")

if __name__ == "__main__": unittest.main()
