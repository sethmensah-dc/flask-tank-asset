from flask import jsonify, Blueprint

from app.db import db
from app.v1.models import Asset, AssetRelationship, AssetSensorData


asset_api = Blueprint('asset_api', __name__)


@asset_api.route('/api/mokodel/<string:model_id>', methods=['GET'])
def get_asset_details_(model_id):
    # Get asset with all related data using eager loading
    asset = Asset.query.filter_by(model_id=model_id).options(
        db.joinedload(Asset.location),
        db.joinedload(Asset.asset_type),
        db.joinedload(Asset.material),
        db.joinedload(Asset.content),
        db.joinedload(Asset.events)
    ).first_or_404()

    # Get related assets (if any)
    related_assets = db.session.query(Asset).join(
        AssetRelationship,
        (AssetRelationship.connected_asset_id == Asset.asset_id) &
        (AssetRelationship.parent_asset_id == model_id)
    ).all()

    return jsonify({
        'id': asset.asset_id,
        'name': asset.name,
        'type': {
            'id': asset.asset_type_id,
            'name': asset.asset_type.name if asset.asset_type else None,
            'description': asset.asset_type.description if asset.asset_type else None
        },
        'description': asset.description,
        'status': asset.status,
        'model_id': asset.model_id,
        'farm': {
            'id': asset.farm_id,
            'name': asset.farm.name if asset.farm else None
        } if asset.farm_id else None,
        'location': {
            'id': asset.location_id,
            'name': asset.location.name if asset.location else None,
            'address': asset.location.address if asset.location else None,
            'city': asset.location.city if asset.location else None,
            'country': asset.location.country if asset.location else None,
            'coordinates': {
                'latitude': asset.location.latitude if asset.location else None,
                'longitude': asset.location.longitude if asset.location else None
            }
        } if asset.location_id else None,
        'dates': {
            'installation': asset.installation_date if asset.installation_date else None,
            'manufactured': asset.manufactured_date if asset.manufactured_date else None,
            'commission': asset.commission_date if asset.commission_date else None,
            'decommission': asset.decommission_date if asset.decommission_date else None,
            'created': asset.created_at.strftime('%Y-%m-%d %H:%M:%S') if asset.created_at else None
        },
        'specifications': {
            'capacity': asset.capacity,
            'current_volume': asset.current_volume,
            'diameter': asset.diameter,
            'height': asset.height,
            'material': asset.material.name if asset.material else None,
            'content': asset.content.name if asset.content else None
        },
        'events': [{
            'id': event.event_id,
            'type_id': event.event_type_id,
            'status': event.event_status,
            'start_date': event.start_date,
            'end_date': event.end_date,
            'description': event.description,
            'performed_by': event.performed_by,
            'created_at': event.created_at.strftime('%Y-%m-%d %H:%M:%S')
        } for event in asset.events],
        'related_assets': [{
            'id': related.asset_id,
            'name': related.name,
            'type': related.asset_type.name if related.asset_type else None,
            'status': related.status
        } for related in related_assets]
    })

@asset_api.route('/api/asset/<string:asset_id>', methods=['GET'])
def get_asset_details(asset_id):

    # Get asset with all related data using eager loading
    asset = Asset.query.filter_by(asset_id=asset_id).options(
        db.joinedload(Asset.location),
        db.joinedload(Asset.asset_type),
        db.joinedload(Asset.material),
        db.joinedload(Asset.content),
        db.joinedload(Asset.events)
    ).first_or_404()

    # Get related assets (if any)
    related_assets = db.session.query(Asset).join(
        AssetRelationship,
        (AssetRelationship.connected_asset_id == Asset.asset_id) &
        (AssetRelationship.parent_asset_id == asset_id)
    ).all()

    return jsonify({
        'id': asset.asset_id,
        'name': asset.name,
        'latitude': asset.latitude,
        'longitude': asset.longitude,
        "health": asset.health,
        'type': {
            'id': asset.asset_type_id,
            'name': asset.asset_type.name if asset.asset_type else None,
            'description': asset.asset_type.description if asset.asset_type else None
        },
        'description': asset.description,
        'status': asset.status,
        'model_id': asset.model_id,
        'farm': {
            'id': asset.farm_id,
            'name': asset.farm.name if asset.farm else None
        } if asset.farm_id else None,
        'location': {
            'id': asset.location_id,
            'name': asset.location.name if asset.location else None,
            'address': asset.location.address if asset.location else None,
            'city': asset.location.city if asset.location else None,
            'country': asset.location.country if asset.location else None,
            'coordinates': {
                'latitude': asset.location.latitude if asset.location else None,
                'longitude': asset.location.longitude if asset.location else None
            }
        } if asset.location_id else None,
        'dates': {
            'installation': asset.installation_date if asset.installation_date else None,
            'manufactured': asset.manufactured_date if asset.manufactured_date else None,
            'commission': asset.commission_date if asset.commission_date else None,
            'decommission': asset.decommission_date if asset.decommission_date else None,
            'created': asset.created_at if asset.created_at else None
        },
        'specifications': {
            'capacity': asset.capacity,
            'current_volume': asset.current_volume,
            'diameter': asset.diameter,
            'height': asset.height,
            'material': asset.material.name if asset.material else None,
            'content': asset.content.name if asset.content else None
        },
        'events': [{
            'id': event.event_id,
            'type_id': event.event_type_id,
            'status': event.event_status,
            'start_date': event.start_date,
            'end_date': event.end_date,
            'description': event.description,
            'performed_by': event.performed_by,
            'created_at': event.created_at
        } for event in asset.events],
        'related_assets': [{
            'id': related.asset_id,
            'name': related.name,
            'type': related.asset_type.name if related.asset_type else None,
            'status': related.status
        } for related in related_assets]
    })