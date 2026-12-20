import unittest
from math import comb
from antiloop import paso,trayectoria,distancia_observada2,distancia_estado2,clasificar,resumen,casos


class TestAntiLoop(unittest.TestCase):
    def test_rotacion_exacta(self):
        self.assertEqual(trayectoria(5),[(0,1),(1,0),(0,-1),(-1,0),(0,1)])

    def test_energia_conservada(self):
        for inicial in [(0,1),(2,-3),(1,1),(0,0)]:
            e=sum(x*x for x in inicial)
            self.assertTrue(all(x*x+v*v==e for x,v in trayectoria(13,inicial)))

    def test_colision_de_proyeccion(self):
        a,b=(0,1),(0,-1)
        self.assertEqual(distancia_observada2(a,b),0)
        self.assertEqual(distancia_estado2(a,b),4)
        self.assertEqual(clasificar(a,b),"colision_proyeccion")
        self.assertNotEqual(paso(a)[0],paso(b)[0])

    def test_periodicidad_real(self):
        z=trayectoria(9)
        self.assertEqual(z[0],z[4])
        self.assertEqual(clasificar(z[0],z[4]),"recurrencia_estado")
        self.assertEqual(distancia_estado2(z[0],z[4]),0)

    def test_futuro_determinista(self):
        self.assertEqual(trayectoria(9,(0,1)),trayectoria(9,trayectoria(5)[4]))

    def test_recuento_pares_disjunto(self):
        z=trayectoria()
        r=resumen(z)
        self.assertEqual(sum(r.values()),comb(len(z),2))
        self.assertEqual(r,{"recurrencia_estado":6,"colision_proyeccion":6,"observacion_distinta":24})

    def test_muestrear_cada_periodo(self):
        a=trayectoria(4,stride=4)
        self.assertEqual(a,[(0,1)]*4)
        self.assertEqual(resumen(a)["recurrencia_estado"],6)
        self.assertNotEqual(trayectoria(4),a)

    def test_control_equilibrio(self):
        a=trayectoria(4,inicial=(0,0))
        self.assertEqual(a,[(0,0)]*4)
        self.assertEqual(resumen(a)["colision_proyeccion"],0)

    def test_casos_exportables(self):
        r=casos()
        self.assertEqual(r["colision"]["distancia_estado_cuadrada"],4)
        self.assertEqual(r["recurrencia_real"]["distancia_estado_cuadrada"],0)
        self.assertEqual(r["control_muestreo"]["recuento_pares"]["recurrencia_estado"],6)

    def test_argumentos_invalidos(self):
        for kw in ({"n":0},{"stride":0},{"inicial":(0,)},{"inicial":(0,.1)}):
            with self.assertRaises(ValueError): trayectoria(**kw)

if __name__=="__main__":
    unittest.main()
