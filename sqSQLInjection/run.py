from wsgi import app

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    from waitress import serve
    print(f"[*] CyberVault: The Broken Archive running at http://localhost:{port}")
    serve(app, host=host, port=port, threads=8)
