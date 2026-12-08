"""Windows production server (gunicorn does not run on Windows).

Runs the app with Waitress, using BIND and THREADS from .env.
Started by PM2 through deploy/windows/ecosystem.config.js:

    pm2 start deploy\\windows\\ecosystem.config.js
"""
import os

from waitress import serve

from wsgi import app

if __name__ == "__main__":
    host, _, port = os.getenv("BIND", "127.0.0.1:8010").rpartition(":")
    serve(
        app,
        host=host or "127.0.0.1",
        port=int(port),
        threads=int(os.getenv("THREADS", "8")),
        max_request_body_size=int(os.getenv("MAX_BODY_MB", "25")) * 1024 * 1024,
        ident="bull-assessment",
    )
