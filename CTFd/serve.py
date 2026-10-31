import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--port", help="Port for debug server to listen on", default=4000)
parser.add_argument(
    "--profile", help="Enable flask_profiler profiling", action="store_true"
)
parser.add_argument(
    "--disable-gevent",
    help="Disable importing gevent and monkey patching",
    action="store_false",
)
args = parser.parse_args()
if args.disable_gevent:
    print(" * Importing gevent and monkey patching. Use --disable-gevent to disable.")
    from gevent import monkey

    monkey.patch_all()

# Compatibility Shims
import flask
import urllib.parse
try:
    from werkzeug.local import LocalStack
    from werkzeug.utils import cached_property
    import werkzeug.urls
    if not hasattr(flask, "_app_ctx_stack"): flask._app_ctx_stack = LocalStack()
    if not hasattr(flask, "_request_ctx_stack"): flask._request_ctx_stack = LocalStack()
    if hasattr(flask, "helpers") and not hasattr(flask.helpers, "locked_cached_property"):
        flask.helpers.locked_cached_property = cached_property
    if not hasattr(werkzeug.urls, "url_quote"): werkzeug.urls.url_quote = urllib.parse.quote
    if not hasattr(werkzeug.urls, "url_unquote"): werkzeug.urls.url_unquote = urllib.parse.unquote
    if not hasattr(werkzeug.urls, "url_encode"): werkzeug.urls.url_encode = urllib.parse.urlencode
    if not hasattr(werkzeug.urls, "url_decode"): werkzeug.urls.url_decode = urllib.parse.parse_qs
except Exception:
    pass

# Import not at top of file to allow gevent to monkey patch uninterrupted
from CTFd import create_app

app = create_app()

if args.profile:
    from flask_debugtoolbar import DebugToolbarExtension
    import flask_profiler

    app.config["flask_profiler"] = {
        "enabled": app.config["DEBUG"],
        "storage": {"engine": "sqlite"},
        "basicAuth": {"enabled": False},
        "ignore": ["^/themes/.*", "^/events"],
    }
    flask_profiler.init_app(app)
    app.config["DEBUG_TB_PROFILER_ENABLED"] = True
    app.config["DEBUG_TB_INTERCEPT_REDIRECTS"] = False

    toolbar = DebugToolbarExtension()
    toolbar.init_app(app)
    print(" * Flask profiling running at http://127.0.0.1:4000/flask-profiler/")

app.run(debug=True, threaded=True, host="0.0.0.0", port=args.port)
