from flask import Flask
from flask_talisman import Talisman

from service import config
from service.common import log_handlers

app = Flask(__name__)
app.config.from_object(config)

# Enable HTTPS security headers.
# For local HTTP development, set TALISMAN_FORCE_HTTPS=false in the environment.
force_https = app.config.get("TALISMAN_FORCE_HTTPS", True)

Talisman(
    app,
    force_https=force_https,
    content_security_policy={
        "default-src": ["'self'"],
        "frame-ancestors": ["'self'"],
    },
    strict_transport_security=True,
    strict_transport_security_max_age=31536000,
    strict_transport_security_include_subdomains=True,
    content_type nosniff=True,
)

# Keep the project's route imports below app and Talisman initialization.
from service import routes, models  # noqa: F401 E402
