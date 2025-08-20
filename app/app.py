import threading
import os  

from flask import Flask, request
from sqlalchemy import func, desc
from flask_cors import CORS
import paho.mqtt.client as mqtt
from flask_login import LoginManager
from app.v1.models import User
from app.db import db
from config import Config, DevelopmentConfig, ProductionConfig


# Store MQTT messages
mqtt_messages = []

# MQTT Client (initially None)
mqtt_client = None

# Background MQTT thread
mqtt_thread = None


def on_connect(client, userdata, flags, rc):
    """Callback when connected to MQTT broker."""
    if rc == 0:
        print("✅ Connected to MQTT broker!")
    else:
        print(f"❌ Connection failed with error code {rc}")


def on_message(client, userdata, msg):
    """Callback when a message is received."""
    message = {"topic": msg.topic, "message": msg.payload.decode()}
    mqtt_messages.append(message)
    print(f"📩 Received | Topic: {msg.topic} | Message: {msg.payload.decode()}")


def connect_mqtt(broker, topic):
    """Connect to an MQTT broker and subscribe to a topic."""
    global mqtt_client, mqtt_thread

    if mqtt_client:
        mqtt_client.disconnect()  # Disconnect previous connection

    mqtt_client = mqtt.Client()
    mqtt_client.on_connect = on_connect
    mqtt_client.on_message = on_message

    try:
        mqtt_client.connect(broker, 1883, 60)
        mqtt_client.subscribe(topic)
        print(f"📡 Subscribed to: {topic}")

        def mqtt_loop():
            mqtt_client.loop_forever()

        mqtt_thread = threading.Thread(target=mqtt_loop, daemon=True)
        mqtt_thread.start()

        return {"success": True, "message": f"Connected to {broker} and subscribed to {topic}"}
    except Exception as e:
        return {"success": False, "error": str(e)}

#Define the path to the PDF file
PDF_PATH = os.path.join('static', 'assets', 'images', 'aim_docs', 'Asset_docs', 'site_layout.pdf')


def create_app(config_name='development'):
    app = Flask(__name__)

    # Set the secret key for session management
    app.secret_key = os.urandom(24)  # Generates a random 24-byte key
    
    # Configure CORS properly
    CORS(app, resources={
        r"/api/*": {
            "origins": [
                "http://localhost:3000",
                "http://127.0.0.1:3000",
                "https://project-viewer-bay.vercel.app"
            ],
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
            "allow_headers": [
                "Content-Type",
                "Authorization",
                "Access-Control-Allow-Headers",
                "Access-Control-Allow-Origin",
                "Access-Control-Allow-Methods",
                "X-Requested-With",
                "Accept"
            ],
            "expose_headers": [
                "Content-Range",
                "X-Total-Count",
                "Content-Disposition"
            ],
            "supports_credentials": True,
            "max_age": 600  # Cache preflight requests for 10 minutes
        }
    })

    # Enable CORS for the entire application
    CORS(app, origins=["https://project-viewer-bay.vercel.app"])

    # Add security headers
    @app.after_request
    def add_security_headers(response):
        response.headers['Access-Control-Allow-Origin'] = request.origin
        response.headers['Access-Control-Allow-Credentials'] = 'true'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'ALLOW-FROM https://project-viewer-bay.vercel.app'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Content-Security-Policy'] = "frame-ancestors 'self' https://project-viewer-bay.vercel.app http://localhost:3000 http://127.0.0.1:3000 http://localhost:8000 http://127.0.0.1:8000"
        return response

    # Load configuration
    if config_name == 'production':
        app.config.from_object(ProductionConfig)
    else:
        app.config.from_object(DevelopmentConfig)
    
    # Configure database
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///asset_warehouse.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    
    # Initialize login manager
    login_manager = LoginManager()
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))  # Replace with your user loading logic
    
    # Register blueprints
    from app.v1.routes.api import (api, farm_api, company_api, asset_api, )
    from app.v1.routes.web.web_routes import web

    app.register_blueprint(web)

    ## register api endpoints
    for endpoint in (api, farm_api, company_api, asset_api):
        app.register_blueprint(endpoint)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=8000)
