import json
import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from config.manejador_config import inicializar_config, merge_dicts
import core.carga_ldr as carga_ldr
import core.carga_pir as carga_pir
import core.carga_th as carga_th
import core.cargar_mq7 as cargar_mq7
from database.constructor_db import inicializar_db
import database.db as db_mod
from database.ldr import insertar_datos_LDR
from database.mq7 import insertar_datos_MQ7
from database.pir import insertar_datos_PIR
from database.temperaturahumedad import (
    insertar_datos_TH,
    limpiar_tabla_TH,
    obtener_datos_TH,
)


class TestConfig(unittest.TestCase):
    def test_merge_dicts_agrega_claves_faltantes_sin_pisar_existentes(self):
        ejemplo = {"arduino": {"puerto": "", "baudrate": 9600}, "nuevo": True}
        actual = {"arduino": {"puerto": "/dev/ttyUSB0"}}

        actualizado = merge_dicts(ejemplo, actual)

        self.assertTrue(actualizado)
        self.assertEqual(actual["arduino"]["puerto"], "/dev/ttyUSB0")
        self.assertEqual(actual["arduino"]["baudrate"], 9600)
        self.assertTrue(actual["nuevo"])

    def test_inicializar_config_crea_archivo_desde_ejemplo(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ejemplo_path = os.path.join(tmpdir, "config.example.json")
            config_path = os.path.join(tmpdir, "config.json")
            with open(ejemplo_path, "w", encoding="utf-8") as archivo:
                json.dump({"entorno": {"sin_conexion": True}}, archivo)

            resultado = inicializar_config(
                path_config=config_path,
                path_ejemplo=ejemplo_path,
            )

            self.assertTrue(os.path.exists(config_path))
            self.assertTrue(resultado["entorno"]["sin_conexion"])


class TestDatabaseYCore(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmpdir.name, "test_austro.db")
        self.db_patcher = patch.object(db_mod, "NOMBRE_DB", self.db_path)
        self.db_patcher.start()
        inicializar_db()
        carga_pir.acumulador_valores.clear()

    def tearDown(self):
        carga_pir.acumulador_valores.clear()
        self.db_patcher.stop()
        self.tmpdir.cleanup()

    def test_insercion_y_limpieza_tabla_th(self):
        insertar_datos_TH(1, 22.5, 55.0)
        filas = obtener_datos_TH()
        self.assertEqual(len(filas), 1)
        self.assertEqual(filas[0][0], 1)
        self.assertAlmostEqual(filas[0][1], 22.5)
        self.assertAlmostEqual(filas[0][2], 55.0)

        limpiar_tabla_TH()
        self.assertEqual(obtener_datos_TH(), [])

    def test_reintentos_cuando_db_bloqueada(self):
        llamadas = {"n": 0}
        conectar_real = db_mod.conectar

        def conectar_con_bloqueo(timeout=5):
            llamadas["n"] += 1
            if llamadas["n"] == 1:
                raise sqlite3.OperationalError("database is locked")
            return conectar_real(timeout=timeout)

        with patch.object(db_mod, "conectar", side_effect=conectar_con_bloqueo):
            insertar_datos_MQ7(4, 123.0, reintentos=3, espera=0)

        self.assertEqual(llamadas["n"], 2)

    def test_cargas_sensores_con_trama_valida(self):
        trama = ["45.0", "21.5", "50.0", "22.5", "55.0", "23.5", "300", "1", "750"]
        with patch("core.lector_sensores.dato.leer_datos", return_value=trama):
            self.assertTrue(carga_th.cargar_datos_TH(max_reintentos=1, espera=0))
            self.assertTrue(cargar_mq7.cargar_datos_MQ7(max_reintentos=1, espera=0))
            self.assertTrue(carga_ldr.cargar_datos_LDR(max_reintentos=1, espera=0))
            self.assertTrue(carga_pir.promedio_pir(max_reintentos=1, espera=0))

        promedio, cantidad = carga_pir.insertar_promedio()
        self.assertEqual(cantidad, 1)
        self.assertAlmostEqual(promedio, 1.0)
        self.assertEqual(len(obtener_datos_TH()), 3)

    def test_cargas_reintentan_y_fallan_con_trama_incompleta(self):
        with patch("core.lector_sensores.dato.leer_datos", return_value=["1", "2"]):
            self.assertFalse(carga_th.cargar_datos_TH(max_reintentos=2, espera=0))
            self.assertFalse(cargar_mq7.cargar_datos_MQ7(max_reintentos=2, espera=0))
            self.assertFalse(carga_ldr.cargar_datos_LDR(max_reintentos=2, espera=0))
            self.assertFalse(carga_pir.promedio_pir(max_reintentos=2, espera=0))

    def test_insertar_datos_pir_y_ldr_directos(self):
        insertar_datos_PIR(5, 0.5)
        insertar_datos_LDR(6, 512.0)
        with sqlite3.connect(self.db_path) as conn:
            pir_rows = conn.execute("SELECT idSensor, movimiento FROM PIR").fetchall()
            ldr_rows = conn.execute("SELECT idSensor, luminosidad FROM LDR").fetchall()
        self.assertEqual(pir_rows, [(5, 0.5)])
        self.assertEqual(ldr_rows, [(6, 512.0)])


if __name__ == "__main__":
    unittest.main()
