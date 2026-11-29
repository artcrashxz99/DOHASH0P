#!/usr/bin/env python3
"""Servidor local do site DOHASHOP - sem cache, para sempre mostrar a versao atual."""
import http.server, socketserver, os, sys, functools
raiz = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dohashop-limpo")
porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache"); self.send_header("Expires", "0")
        super().end_headers()
socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("", porta), functools.partial(H, directory=raiz)) as s:
    print(f"Servindo {raiz}\nAbra: http://localhost:{porta}   (Ctrl+C para parar)")
    s.serve_forever()
