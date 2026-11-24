#!/usr/bin/env python3
"""Servidor local para la visualización y su sincronización en tiempo real."""

import argparse
import ipaddress
import json
import re
import socket
import ssl
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


HOST = "0.0.0.0"
PORT = 8000
MAX_FRAME_BYTES = 512 * 1024
ROOM_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,32}$")
salas = {}
salas_lock = threading.Lock()
PROTOCOLO = "http"


def ip_local():
    """Obtiene la dirección IPv4 que otros equipos de la red pueden alcanzar."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        sock.connect(("192.0.2.1", 80))
        ip = sock.getsockname()[0]
        if ipaddress.ip_address(ip).is_private:
            return ip
    except OSError:
        pass
    finally:
        sock.close()
    return "127.0.0.1"


def detectar_ids_aruco(imagen_bytes):
    """Detecta IDs DICT_4X4_1000 en una imagen JPEG recibida del teléfono."""
    try:
        import cv2
        import numpy as np
    except ImportError as error:
        raise RuntimeError(
            "El lector ArUco requiere opencv-contrib-python-headless. "
            "Instálalo con: pip install -r requirements-servidor.txt"
        ) from error

    imagen = cv2.imdecode(np.frombuffer(imagen_bytes, dtype=np.uint8), cv2.IMREAD_GRAYSCALE)
    if imagen is None:
        raise ValueError("La imagen recibida no es un JPEG válido.")

    diccionario = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_1000)
    detector = cv2.aruco.ArucoDetector(diccionario, cv2.aruco.DetectorParameters())
    _, ids, _ = detector.detectMarkers(imagen)
    return ids.flatten().tolist() if ids is not None else []


class Manejador(SimpleHTTPRequestHandler):
    def responder_json(self, status, contenido):
        body = json.dumps(contenido).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def room_desde_url(self):
        room = parse_qs(urlsplit(self.path).query).get("room", ["sala"])[0]
        if not ROOM_PATTERN.fullmatch(room):
            raise ValueError("Identificador de sala inválido.")
        return room

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/info":
            self.responder_json(200, {"ip": ip_local(), "port": PORT, "scheme": PROTOCOLO})
            return
        if path == "/api/state":
            try:
                room = self.room_desde_url()
            except ValueError as error:
                self.responder_json(400, {"error": str(error)})
                return
            with salas_lock:
                state = salas.get(room, {"revision": 0, "selection": None})
            self.responder_json(200, state)
            return
        super().do_GET()

    def do_POST(self):
        path = urlsplit(self.path).path
        if path == "/api/detect":
            self.detectar_marcadores()
            return
        if path != "/api/state":
            self.responder_json(404, {"error": "Ruta no encontrada."})
            return

        try:
            room = self.room_desde_url()
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 8192:
                raise ValueError("Tamaño de solicitud inválido.")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("El contenido debe ser un objeto JSON.")
            selection = payload.get("selection")
            if selection is not None:
                if not isinstance(selection, dict):
                    raise ValueError("Selección inválida.")
                kind = selection.get("type")
                if not isinstance(kind, str) or kind not in {"area", "career", "region"}:
                    raise ValueError("Selección inválida.")
                fields = {
                    "area": ("area",),
                    "career": ("area", "career"),
                    "region": ("region",),
                }[kind]
                if any(not isinstance(selection.get(field), str) or not selection[field] for field in fields):
                    raise ValueError("Faltan datos de la selección.")
        except (ValueError, json.JSONDecodeError) as error:
            self.responder_json(400, {"error": str(error)})
            return

        with salas_lock:
            current = salas.get(room, {"revision": 0})
            state = {"revision": current["revision"] + 1, "selection": selection}
            salas[room] = state
        self.responder_json(200, state)

    def detectar_marcadores(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > MAX_FRAME_BYTES:
                raise ValueError("Tamaño de imagen inválido.")
            if self.headers.get_content_type() != "image/jpeg":
                raise ValueError("El contenido debe ser una imagen JPEG.")
            ids = detectar_ids_aruco(self.rfile.read(length))
        except ValueError as error:
            self.responder_json(400, {"error": str(error)})
            return
        except RuntimeError as error:
            self.responder_json(503, {"error": str(error)})
            return

        self.responder_json(200, {"ids": ids})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Servidor local de la visualización y el lector ArUco.")
    parser.add_argument("--cert", type=Path, help="Certificado TLS (activa HTTPS)")
    parser.add_argument("--key", type=Path, help="Clave privada del certificado TLS")
    argumentos = parser.parse_args()
    if (argumentos.cert is None) != (argumentos.key is None):
        parser.error("--cert y --key se deben indicar juntos.")

    contexto_tls = None
    if argumentos.cert:
        contexto_tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        contexto_tls.load_cert_chain(argumentos.cert, argumentos.key)

    PROTOCOLO = "https" if contexto_tls else "http"
    servidor = ThreadingHTTPServer((HOST, PORT), Manejador)
    if contexto_tls:
        servidor.socket = contexto_tls.wrap_socket(servidor.socket, server_side=True)

    print(f"Visualización disponible en {PROTOCOLO}://localhost:{PORT}/pagina/")
    print(f"Para otros dispositivos de la red: {PROTOCOLO}://{ip_local()}:{PORT}/pagina/")
    print("Mantén esta terminal abierta mientras uses la visualización. Ctrl+C para detener.")
    try:
        servidor.serve_forever()
    finally:
        servidor.server_close()
