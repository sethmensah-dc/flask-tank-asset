from flask import Blueprint, jsonify, send_from_directory, abort
import os

farm_models_api = Blueprint('farm_models_api', __name__)

@farm_models_api.route('/api/farm-model/<string:model_id>', methods=['GET'])
def get_farm_model(model_id):
    # Define the directory where the .glb files are stored
    models_directory = os.path.join(
        os.getcwd(),
        'app',
        'static',
        'uploads',
        'farm_models'
    )

    # Construct the filename
    filename = f"{model_id}.glb"

    # Check if the file exists
    if not os.path.exists(os.path.join(models_directory, filename)):
        abort(404, description="Model not found")

    # Serve the file
    return send_from_directory(models_directory, filename, as_attachment=False)
