from flask import jsonify, Blueprint, render_template
from sqlalchemy import func, desc

from app.db import db
from app.v1.routes.api import api
from app.v1.models import (Company, Farm, Asset, AssetRelationship, CompanyContact, Location)

company_api = Blueprint('company_api', __name__)


@company_api.route('/api/company/<string:company_id>/farms/top')
def get_top_farms(company_id):
    # Get top 5 farms with related data
    top_farms = db.session.query(
        Farm,
        func.count(Asset.asset_id).label('asset_count')
    ).outerjoin(
        Asset, 
        (Asset.farm_id == Farm.farm_id) & (Asset.status == "active")
    ).filter(
        Farm.company_id == company_id
    ).group_by(
        Farm.farm_id
    ).order_by(
        desc('asset_count')
    ).options(
        db.joinedload(Farm.location)
    ).limit(1000).all()

    return jsonify([{
        'id': farm.farm_id,
        'name': farm.name,
        'description': farm.description,
        'status': farm.status,
        'location': {
            'id': farm.location.location_id,
            'name': farm.location.name,
            'address': farm.location.address,
            'city': farm.location.city,
            'country': farm.location.country,
            'coordinates': {
                'latitude': farm.location.latitude,
                'longitude': farm.location.longitude
            }
        } if farm.location else None,
        'activeAssets': asset_count
    } for farm, asset_count in top_farms])


@company_api.route('/api/company/<string:company_id>/farms/inactive/top')
def get_top_inactive_farms(company_id):
    # Get top 4 farms with status not equal to 'active'
    top_inactive_farms = db.session.query(
        Farm
    ).filter(
        Farm.company_id == company_id,
        Farm.status != 'active'
    ).order_by(
        desc(Farm.created_at)
    ).limit(20).all()

    return jsonify([{
        'id': farm.farm_id,
        'name': farm.name,
        'description': farm.description,
        'status': farm.status,
        'location': {
            'id': farm.location.location_id,
            'name': farm.location.name,
            'address': farm.location.address,
            'city': farm.location.city,
            'country': farm.location.country,
            'coordinates': {
                'latitude': farm.location.latitude,
                'longitude': farm.location.longitude
            }
        } if farm.location else None
    } for farm in top_inactive_farms])


@company_api.route('/api/company/<string:company_id>/asset/<string:asset_id>')
def get_company_asset_details(company_id, asset_id):
    # Get asset with all related data using eager loading
    asset = Asset.query.filter_by(
        asset_id=asset_id,
        company_id=company_id
    ).options(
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
            'installation': asset.installation_date.strftime('%Y-%m-%d') if asset.installation_date else None,
            'manufactured': asset.manufactured_date.strftime('%Y-%m-%d') if asset.manufactured_date else None,
            'commission': asset.commission_date.strftime('%Y-%m-%d') if asset.commission_date else None,
            'decommission': asset.decommission_date.strftime('%Y-%m-%d') if asset.decommission_date else None,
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
            'start_date': event.start_date.strftime('%Y-%m-%d'),
            'end_date': event.end_date.strftime('%Y-%m-%d'),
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


@company_api.route('/api/company/<string:company_id>')
def get_company_details(company_id):
    company = Company.query.filter_by(company_id=company_id).options(
        db.joinedload(Company.assets)
    ).first_or_404()

    # Get active vs inactive assets count
    active_assets = len([a for a in company.assets if a.status == 'active'])
    inactive_assets = len([a for a in company.assets if a.status != 'active'])

    # Get farms count and status
    farms = Farm.query.filter_by(company_id=company_id).all()
    active_farms = len([f for f in farms if f.status == 'active'])
    inactive_farms = len([f for f in farms if f.status != 'active'])

    # Get company contacts
    contacts = CompanyContact.query.filter_by(company_id=company_id).all()

    return jsonify({
        'id': company.company_id,
        'name': company.name,
        'logo': company.logo,
        'industry': company.industry,
        'established_date': company.established_date.strftime('%Y-%m-%d') if company.established_date else None,
        'created_at': company.created_at.strftime('%Y-%m-%d %H:%M:%S') if company.created_at else None,
        'metrics': {
            'assets': {
                'total': len(company.assets),
                'active': active_assets,
                'inactive': inactive_assets
            },
            'farms': {
                'total': len(farms),
                'active': active_farms,
                'inactive': inactive_farms
            }
        },
        'farms': [{
            'id': farm.farm_id,
            'name': farm.name,
            'description': farm.description,
            'status': farm.status,
            'location': {
                'id': farm.location.location_id,
                'name': farm.location.name,
                'address': farm.location.address,
                'city': farm.location.city,
                'country': farm.location.country,
                'coordinates': {
                    'latitude': farm.location.latitude,
                    'longitude': farm.location.longitude
                }
            } if farm.location else None
        } for farm in farms],
        'contacts': [{
            'name': contact.name,
            'email': contact.email,
            'phone': contact.phone
        } for contact in contacts] if contacts else []
    })


