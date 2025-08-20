import os
from flask import jsonify, send_file, Blueprint, send_from_directory, abort

from app.db import db
from app.v1.models import Asset, AssetType,farm,location

api = Blueprint('api', __name__)


@api.route('/api/tank-assets/<string:farm_id>', methods=['GET'])
def get_tank_assets(farm_id):
    query = Asset.query.filter(Asset.asset_type.has(AssetType.name.ilike('tank')))
    
    if farm_id:
        query = query.filter(Asset.farm_id == farm_id)  # Filter by farm_id if provided
    
    tank_assets = query.all()
    tank_assets = [{
        "asset_id": asset.asset_id,
        "name": asset.name,
        "description": asset.description,
        "status": asset.status,
        "asset_type": asset.asset_type.name if asset.asset_type else None,
        "capacity": asset.capacity,
        "current_volume": asset.current_volume,
        "diameter": asset.diameter,
        "height": asset.height
    } for asset in tank_assets]
    
    return jsonify({"count": len(tank_assets), "assets": tank_assets})


@api.route('/api/docs/site-layout', methods=['GET'])
def get_site_layout_pdf():
    """Serve the site layout PDF document."""
    try:
        pdf_path = os.path.join(
            'static', 
            'assets', 
            'images', 
            'aim_docs', 
            'Asset_docs', 
            'site_layout.pdf'
        )
        
        return send_file(
            pdf_path,
            mimetype='application/pdf',
            as_attachment=False,
            download_name='site_layout.pdf'
        )
    except FileNotFoundError:
        return jsonify({
            'error': 'PDF file not found',
            'path': pdf_path
        }), 404



# farm_models_api = Blueprint('farm_models_api', __name__)

@api.route('/api/farm-model/<string:farm_id>', methods=['GET'])
def get_farm_model(farm_id):
    # Define the directory where the .glb files are stored
    models_directory = os.path.join(
        os.getcwd(),
        'app',
        'static',
        'uploads',
        'farm_models'
    )

    # Construct the filename
    filename = f"{farm_id}.glb"

    # Check if the file exists
    if not os.path.exists(os.path.join(models_directory, filename)):
        abort(404, description="Model not found")

    # Serve the file
    return send_from_directory(models_directory, filename, as_attachment=False)        


@api.route('/api/asset-model/<string:asset_type>', methods=['GET'])
def get_asset_type_model(asset_type):
    # Define the directory where the .glb files are stored
    models_directory = os.path.join(
        os.getcwd(),
        'app',
        'static',
        'uploads',
        'model_categories'
    )

    # Construct the filename
    filename = f"{asset_type}.glb"

    # Check if the file exists
    if not os.path.exists(os.path.join(models_directory, filename)):
        abort(404, description="Asset Model not found")

    # Serve the file
    return send_from_directory(models_directory, filename, as_attachment=False)            
