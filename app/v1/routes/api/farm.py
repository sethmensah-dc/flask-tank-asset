from flask import jsonify, Blueprint, make_response, request
from typing import List
import os
from app.db import db
from app.v1.routes.api import api
from app.v1.models import Farm, Asset, Location, EventType, AssetEvents, AssetRelationship, AssetType, Material, Content, AssetEvents, FarmEnvironmentalCondition 
from app.v1.models.farm_request import Farm_Request
from flask import current_app
from app.v1.models.farm_schema import FarmDetailResponse 
from sqlalchemy.orm import joinedload

farm_api = Blueprint('farm_api', __name__)


@farm_api.route('/farm/<string:farm_id>/assets', methods=['GET'])
def get_farm_assets(farm_id):
    # Query the database for the farm
    farm = Farm.query.filter_by(farm_id=farm_id).first()
    if not farm:
        return jsonify({'error': 'Farm not found'}), 404

    # Query for all assets associated with this farm with eager loading
    assets = Asset.query.filter_by(farm_id=farm_id).options(
        joinedload(Asset.location),
        joinedload(Asset.asset_type),
        joinedload(Asset.material),
        joinedload(Asset.content),
        joinedload(Asset.events)
    ).all()

    # Convert assets to a list of dictionaries with detailed data
    assets_list = []
    for asset in assets:
        assets_list.append({
            'asset_id': asset.asset_id,
            'name': asset.name,
            'latitude': asset.latitude,
            'longitude': asset.longitude,
            'description': asset.description,
            'status': asset.status,
            'type': {
                'id': asset.asset_type_id,
                'name': asset.asset_type.name if asset.asset_type else None,
                'description': asset.asset_type.description if asset.asset_type else None
            },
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
                'installation': asset.installation_date,
                'manufactured': asset.manufactured_date,
                'commission': asset.commission_date,
                'decommission': asset.decommission_date,
                'created': asset.created_at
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
            } for event in asset.events]
            # Optionally include related assets if desired.
        })

        # Construct the PDF file path
        pdf_directory = os.path.join(current_app.static_folder, "uploads", "farm_layouts")
        pdf_file_path = os.path.join(pdf_directory, f"{farm.farm_id}.pdf")
        pdf_url = None

        # Check if the PDF file exists
        if os.path.exists(pdf_file_path):
            pdf_url = f"/static/uploads/farm_layouts/{farm.farm_id}.pdf"

    return jsonify({
        'farm_id': farm.farm_id,
        'farm_name': farm.name,
        'assets_count': len(assets),
        'assets': assets_list,
        'farm_description': farm.description,
        'pdf_url': pdf_url,
        'location': farm.location.to_dict() if farm.location else {}
    })

@farm_api.route('/api/find-farm/<string:farm_id>', methods=['GET'])
def find_farm(farm_id):
    farm = Farm.query.filter_by(farm_id=farm_id).first()
    location = Location.query.filter_by(location_id=farm.location_id).first()
   
    if farm:
        return jsonify({
            'farm_id': farm.farm_id,
            'name': farm.name,
            'location': location.to_dict(),
            'description': farm.description
        })
    else:
        return jsonify({'error': 'Farm not found'}), 404
    

@farm_api.route('/api/update-farm', methods=['POST'])
def update_farm():
    data = request.get_json()
    # print(data)
    if not data:
        return jsonify({"error": "Missing JSON request data"}), 400

    # Extract 'Farm_Request' from the received JSON
    
    farm_request = Farm_Request(**data)
    # print("updating farm..",farm_request.to_location_farm())
    
    try:
        location = Location(**farm_request.get_Location())
        # update location with the new location
        existing_location = Location.query.filter_by(location_id=location.location_id).first()
        if not existing_location:
            return jsonify({"error": "Location not found"}), 404
        # Update the existing location with the new data
        existing_location.name = location.name
        existing_location.address = location.address
        existing_location.city = location.city
        existing_location.country = location.country
        existing_location.latitude = location.latitude
        existing_location.longitude = location.longitude
        farm = Farm(**farm_request.get_farm())
        print(farm.to_dict())
        # Update the farm with the new data
        
        existing_farm = Farm.query.filter_by(farm_id=farm.id).first()
        
        existing_farm.name = farm.name
        existing_farm.description = farm.description
        existing_farm.status = farm.status
        
        db.session.commit()
        
        return "True"

    except Exception as e:
        print(str(e) + " error message ")
        # db.session.rollback()
        return "False"

    
@farm_api.route('/api/save-farm', methods=['POST'])
def save_farm():
    data = request.get_json()
    print("checking data", data)
    if not data:
        return jsonify({"error": "Missing JSON request data"}), 400

    # Parse incoming data into a Farm_Request object
    farm_request = Farm_Request(**data)

    try:
        # Create new Location from request
        location_data = farm_request.get_Location_save()
        location = Location(**location_data)
        
        # Add location to the session
        db.session.add(location)
        db.session.flush()  # This assigns a location_id before committing

        # Create new Farm with the generated location_id
        farm_data = farm_request.get_farm_save()
        farm = Farm(**farm_data)
        farm.location_id = location.location_id  # Associate with new location
        
        # Add farm to the session
        db.session.add(farm)

        # Commit both new records to the database
        db.session.commit()
        print(farm.to_dict())
        response = make_response(jsonify({
         "status": "success",
         "message": "Farm created"
        }), 201)
        response.headers["Content-Type"] = "application/json"
        return response  # 200 is HTTP OK

    except Exception as e:
        db.session.rollback()
        print(str(e) + " error message ")
        response = make_response(jsonify({
         "status": "success",
         "message": "Farm created"
        }), 500)
        response.headers["Content-Type"] = "application/json"
        return response  # 200 is HTTP OK
@farm_api.route('/farm/<string:farm_id>/event-types', methods=['GET'])
def get_event_types_for_farm(farm_id):
    maintenance_map = db.session.query(
    EventType.name.label('maintenance_type'),
    db.func.count(AssetEvents.asset_id).label('asset_count')
    ).join(AssetEvents, AssetEvents.event_type_id == EventType.id) \
   .join(Asset, AssetEvents.asset_id == Asset.asset_id) \
   .filter(Asset.farm_id == farm_id) \
   .group_by(EventType.name) \
   .all()

    # Convert the results to a list of dictionaries
    maintenance_map_list = [
    {'maintenance_type': row.maintenance_type, 'asset_count': row.asset_count}
    for row in maintenance_map ]

    return jsonify(maintenance_map_list)
@farm_api.route('/farm/<string:farm_id>/report-data', methods=['GET'])
def get_farm_report_data(farm_id):
    events = db.session.query(
        AssetEvents.event_id,
        AssetEvents.asset_id,
        AssetEvents.title,
        AssetEvents.start_date,
        AssetEvents.end_date,
        AssetEvents.event_status,
        AssetEvents.description,
        AssetEvents.performed_by,
        AssetEvents.cost,
        EventType.name.label('event_type_name')  # Access EventType.name via the relationship
    ).join(EventType, AssetEvents.event_type_id == EventType.id).filter(
        AssetEvents.asset_id.in_(
            db.session.query(Asset.asset_id).filter(Asset.farm_id == farm_id)
        )
    ).all()

    # Process and return the events
    return jsonify([{
        'event_id': event.event_id,
        'asset_id': event.asset_id,
        'title': event.title,
        'start_date': event.start_date,
        'end_date': event.end_date,
        'event_status': event.event_status,
        'description': event.description,
        'performed_by': event.performed_by,
        'cost': event.cost,
        'event_type_name': event.event_type_name  # Include the event type name
    } for event in events])

#farm summary report 
#offset-1

@farm_api.route('/farm/<string:farm_id>/summary-report', methods=['GET'])
def get_farm_summary_report(farm_id):
    # Query to get farm details
    farm = db.session.query(
        Farm.name.label('farm_name'),
        Farm.description.label('farm_description'),
        Location.city.label('farm_city'),
        Location.country.label('farm_country')
    ).join(Location, Farm.location_id == Location.location_id) \
     .filter(Farm.farm_id == farm_id) \
     .first()

    if not farm:
        return jsonify({'error': 'Farm not found'}), 404

    # Query to summarize tank statuses grouped by event_status
    tank_status_summary = db.session.query(
        AssetEvents.event_status.label('status'),
        db.func.count(AssetEvents.asset_id).label('asset_count')
    ).join(Asset, AssetEvents.asset_id == Asset.asset_id) \
     .filter(Asset.farm_id == farm_id) \
     .group_by(AssetEvents.event_status) \
     .all()

    # Convert the tank status summary to a list of dictionaries
    tank_status_list = [
        {
            'status': row.status,
            'asset_count': row.asset_count
        }
        for row in tank_status_summary
    ]

    # Combine all the data into a single response
    response = {
        'farm_details': {
            'name': farm.farm_name,
            'description': farm.farm_description,
            'location': f"{farm.farm_city}, {farm.farm_country}"
        },
        'tank_status_summary': tank_status_list
    }

    return jsonify(response)
  # Define your response schema here





@farm_api.route("/farm/<string:farm_id>/full_report")
def get_farms_with_assets(farm_id):
    if not farm_id:
        return jsonify({"error": "Farm ID is required"}), 400

    # Query the farm with the given farm_id
    farms = db.session.query(Farm).filter(Farm.farm_id == farm_id).all()
    farm_condition = db.session.query(FarmEnvironmentalCondition).filter(FarmEnvironmentalCondition.farm_id == farm_id).all()
    if not farms:
        return jsonify({"error": "Farm not found"}), 404

    farm_details = []
    for farm in farms:
        # Query assets associated with the farm
        farm_assets = db.session.query(Asset).filter(Asset.farm_id == farm.farm_id).all()
        assets_info = [
            {
                "asset_id": asset.asset_id,
                "name": asset.name,
                "type": asset.asset_type.name if asset.asset_type else None,
                "capacity": asset.capacity,
                "diameter": asset.diameter,
                "height": asset.height,
                "material": asset.material.name if asset.material else None,
                "content": asset.content.name if asset.content else None,
                "location": asset.location.name if asset.location else None,
                "installation_date": asset.installation_date,
                "manufactured_date": asset.manufactured_date,
                "status": asset.status,
                "latitude": asset.latitude,
                "longitude": asset.longitude,
                "current_volume": asset.current_volume,
                "health": asset.health,
                "events": [
                    {
                        "event_id": event.event_id,
                        "title": event.title,
                        "type": event.event_type.name if event.event_type else None,
                        "status": event.event_status,
                        "start_date": event.start_date,
                        "end_date": event.end_date,
                        "description": event.description,
                        "performed_by": event.performed_by,
                        "cost": event.cost,
                        "created_at": event.created_at
                    }
                    for event in asset.events
                ] if asset.events else []
            }
            for asset in farm_assets
        ]

        # Count the number of assets in the farm
        asset_count = len(farm_assets)

        # Count event statuses for events within the current farm
        event_status_count = db.session.query(
            AssetEvents.event_status,
            db.func.count(AssetEvents.event_id).label('event_count')
        ).join(Asset, AssetEvents.asset_id == Asset.asset_id) \
         .filter(Asset.farm_id == farm.farm_id) \
         .group_by(AssetEvents.event_status) \
         .all()

        event_status_summary = [
            {
                'status': row.event_status,
                'event_count': row.event_count
            }
            for row in event_status_count
        ]

        # Count asset statuses for assets within the current farm
        asset_status_count = db.session.query(
            Asset.status,
            db.func.count(Asset.asset_id).label('asset_count')
        ).filter(Asset.farm_id == farm.farm_id) \
         .group_by(Asset.status) \
         .all()

        asset_status_summary = [
            {
                'status': row.status,
                'asset_count': row.asset_count
            }
            for row in asset_status_count
        ]

        # Construct the PDF file path
        pdf_directory = os.path.join(current_app.static_folder, "uploads", "farm_layouts")
        pdf_file_path = os.path.join(pdf_directory, f"{farm.farm_id}.pdf")
        pdf_url = None

        # Check if the PDF file exists
        if os.path.exists(pdf_file_path):
            pdf_url = f"/static/uploads/farm_layouts/{farm.farm_id}.pdf"

        # Append farm details
        farm_details.append({
            "farm_id": farm.farm_id,
            "name": farm.name,
            "status": farm.status,
            "description": farm.description,
            "location": farm.location.name if farm.location else None,
            "city": farm.location.city if farm.location else None,
            "country": farm.location.country if farm.location else None,
            "latitude": farm.location.latitude if farm.location else None,
            "longitude": farm.location.longitude if farm.location else None,
            "created_at": farm.created_at,
            # "updated_at": farm.updated_at,
            "assets": assets_info,
            "asset_count": asset_count,  # Include the count of assets
            "asset_status_summary": asset_status_summary,  # Include the asset status summary
            "event_status_summary": event_status_summary,  # Include the event status summary
            "environmental_conditions": [
                {
                    "timestamp": condition.timestamp,
                    "temperature": condition.temperature,
                    "humidity": condition.humidity,
                    "soil_moisture": condition.soil_moisture,
                    "air_quality": condition.air_quality,
                    "wind_speed": condition.wind_speed,
                    "rainfall": condition.rainfall,
                    "light_intensity": condition.light_intensity,
                    "sensor_status": condition.sensor_status
                }
                for condition in farm_condition
            ] if farm_condition else []
        })

    return jsonify(farm_details)