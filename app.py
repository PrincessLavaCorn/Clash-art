"""
Lightweight Clash of Clans Wall & Base Crafter Server.
Runs locally using Python standard library + Pillow.
Serves interactive UI and base generation API.
"""

import os
import sys
import json
import mimetypes
import webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, unquote

from core.th_data import get_th_info
from core.text_engine import generate_wall_art, get_available_fonts, FONTS_DIR
from core.builder_engine import place_buildings_progress_style

WEB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "web")
PORT = 5000


class ClashAppHandler(BaseHTTPRequestHandler):
    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # 1. API Fonts list
        if path == "/api/fonts":
            fonts = get_available_fonts()
            self.send_json(fonts)
            return

        # 2. Font file serving
        if path.startswith("/api/fonts/"):
            fname = os.path.basename(unquote(path[len("/api/fonts/"):]))
            fpath = os.path.join(FONTS_DIR, fname)
            if os.path.exists(fpath):
                try:
                    with open(fpath, "rb") as f:
                        data = f.read()
                    self.send_response(200)
                    self.send_header("Content-Type", "font/ttf")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                    return
                except Exception as e:
                    self.send_error(500, str(e))
                    return
            else:
                self.send_error(404, "Font not found")
                return

        # 3. Static Web Files
        rel_path = path.lstrip("/")
        if not rel_path:
            rel_path = "index.html"

        file_path = os.path.join(WEB_DIR, rel_path)
        if os.path.exists(file_path) and os.path.isfile(file_path):
            mime_type, _ = mimetypes.guess_type(file_path)
            if not mime_type:
                if file_path.endswith(".js"):
                    mime_type = "application/javascript"
                elif file_path.endswith(".css"):
                    mime_type = "text/css"
                elif file_path.endswith(".ttf"):
                    mime_type = "font/ttf"
                else:
                    mime_type = "text/plain"

            try:
                with open(file_path, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", mime_type)
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return
            except Exception as e:
                self.send_error(500, str(e))
                return
        else:
            self.send_error(404, f"File {rel_path} not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        # 1. Base Generation Endpoint
        if path == "/api/generate":
            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode("utf-8")
            try:
                payload = json.loads(body)
            except Exception:
                payload = {}

            text = payload.get("text", "COC")
            th_level = int(payload.get("th_level", 17))
            font = payload.get("font", "Supercell-Magic.ttf")
            angle = float(payload.get("angle", 45.0))

            # Retrieve Town Hall Info
            th_info = get_th_info(th_level)
            target_walls = th_info["max_walls"]

            # Generate Wall Art (utilizing all walls)
            wall_art = generate_wall_art(
                text=text,
                target_walls=target_walls,
                font_id_or_path=font,
                angle=angle,
                fill_gap=True
            )

            # Generate Option A Building Placement (scattered above & below text)
            building_layout = place_buildings_progress_style(
                th_level=th_level,
                walls=wall_art["walls"],
                angle=angle,
                wall_buffer=1
            )

            response_data = {
                "text": wall_art["text"],
                "th_level": th_level,
                "target_walls": target_walls,
                "wall_count": wall_art["wall_count"],
                "bounding_box": wall_art["bounding_box"],
                "walls": wall_art["walls"],
                "total_required_buildings": building_layout["total_required"],
                "building_count": building_layout["placed_count"],
                "unplaced_count": building_layout["unplaced_count"],
                "buildings": building_layout["buildings"],
            }
            self.send_json(response_data)
            return

        # 2. Font Upload Endpoint
        if path == "/api/upload_font":
            try:
                content_length = int(self.headers.get("Content-Length", 0))
                content_type = self.headers.get("Content-Type", "")
                
                # Simple extraction of uploaded binary font data
                boundary = content_type.split("boundary=")[-1].encode("utf-8")
                raw_body = self.rfile.read(content_length)
                
                # Split multipart chunks
                parts = raw_body.split(b"--" + boundary)
                saved_filename = None
                for part in parts:
                    if b"filename=" in part:
                        headers, file_data = part.split(b"\r\n\r\n", 1)
                        # Strip trailing \r\n
                        if file_data.endswith(b"\r\n"):
                            file_data = file_data[:-2]
                        # Extract filename
                        header_str = headers.decode("utf-8", errors="ignore")
                        for line in header_str.split("\r\n"):
                            if "filename=" in line:
                                fname = line.split("filename=")[-1].strip('"\r\n')
                                fname = os.path.basename(fname)
                                if fname.lower().endswith((".ttf", ".otf")):
                                    out_path = os.path.join(FONTS_DIR, fname)
                                    with open(out_path, "wb") as out_f:
                                        out_f.write(file_data)
                                    saved_filename = fname
                                    break
                if saved_filename:
                    self.send_json({"success": True, "font_id": saved_filename})
                else:
                    self.send_json({"success": False, "error": "No valid .ttf/.otf file detected"}, 400)
            except Exception as e:
                self.send_json({"success": False, "error": str(e)}, 500)
            return

        self.send_error(404, "Unknown endpoint")


def run_server(port=PORT, auto_open=True):
    server_address = ("127.0.0.1", port)
    httpd = ThreadingHTTPServer(server_address, ClashAppHandler)
    url = f"http://127.0.0.1:{port}"
    print(f"=======================================================")
    print(f" Clash of Clans Wall & Base Crafter Server Active!")
    print(f" Web UI running at: {url}")
    print(f" Press Ctrl+C in terminal to stop.")
    print(f"=======================================================")
    
    if auto_open:
        try:
            webbrowser.open(url)
        except Exception:
            pass

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server gracefully...")
        httpd.server_close()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    auto_open = "--no-browser" not in sys.argv
    run_server(port=port, auto_open=auto_open)
