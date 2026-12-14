if self.path == "/manifest.json":
    manifest = {
        "name": "WORM GPT",
        "short_name": "WORM GPT",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#1a0000",
        "theme_color": "#dc2626",
        "icons": [{"src": "/icon.png", "sizes": "192x192", "type": "image/png"}]
    }
    body = json.dumps(manifest).encode()
    self.send_response(200)
    self.send_header("Content-Type", "application/manifest+json")
    self.send_header("Content-Length", str(len(body)))
    self.end_headers()
    self.wfile.write(body)
    return
