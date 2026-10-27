import os
from app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    print(f"[*] Starting CyberVault on http://{host}:{port}")
    try:
        from waitress import serve
        print("[*] Production WSGI server (waitress) active.")
        serve(app, host=host, port=port, threads=16, clear_untrusted_proxy_headers=False)
    except ImportError:
        print("[!] Waitress not found, using Flask development server.")
        app.run(host=host, port=port, debug=False)
