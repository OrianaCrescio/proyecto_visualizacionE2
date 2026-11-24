import unittest

import cv2
import numpy as np

from servidor import detectar_ids_aruco


class DetectorArucoTests(unittest.TestCase):
    def test_detecta_los_ids_de_los_marcadores_entregados(self):
        diccionario = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_1000)

        for marker_id in range(5):
            with self.subTest(marker_id=marker_id):
                marcador = cv2.aruco.generateImageMarker(diccionario, marker_id, 240)
                imagen = np.full((320, 320), 255, dtype=np.uint8)
                imagen[40:280, 40:280] = marcador
                codificado, buffer = cv2.imencode(".jpg", imagen)
                self.assertTrue(codificado)

                self.assertEqual(detectar_ids_aruco(buffer.tobytes()), [marker_id])

    def test_rechaza_imagen_invalida(self):
        with self.assertRaisesRegex(ValueError, "JPEG válido"):
            detectar_ids_aruco(b"no es una imagen")


if __name__ == "__main__":
    unittest.main()
