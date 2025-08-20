import random
import uuid
from datetime import datetime, timedelta
from faker import Faker
from app.db import db
from app.app import create_app
from app.v1.models import (
    Asset, AssetEvents, AssetRelationship, Company, Farm, User, CompanyContact, Location,
    Material, Content, AssetType, EventType, Role, DataConnectionType, AssetSensorData, FarmEnvironmentalCondition
)

app = create_app(config_name='development')
fake = Faker()

DEFAULT_PASSWORD = "Password@123"

def create_tables():
    """Create all database tables."""
    with app.app_context():
        db.create_all()

def generate_realistic_company_names():
    """Generate realistic oil/gas/chemical company names."""
    prefixes = ['Global', 'National', 'Pacific', 'Atlantic', 'Gulf', 'Midwest', 'Continental']
    mid_words = ['Petro', 'Energy', 'Chem', 'Oil', 'Gas', 'Refining', 'Pipeline', 'Storage']
    suffixes = ['Solutions', 'Services', 'Partners', 'Systems', 'Holdings', 'Group', 'Inc']
    
    names = set()
    while len(names) < 10:
        name = f"{random.choice(prefixes)} {random.choice(mid_words)}{random.choice(['', ' ' + random.choice(mid_words)])} {random.choice(suffixes)}"
        names.add(name)
    return list(names)

def generate_realistic_locations():
    """Generate realistic industrial locations in the US."""
    locations = []
    oil_gas_hubs = [
        ('Houston', 'TX', 29.7604, -95.3698),
        ('Baton Rouge', 'LA', 30.4515, -91.1871),
        ('Port Arthur', 'TX', 29.8849, -93.9399),
        ('Lake Charles', 'LA', 30.2266, -93.2174),
        ('Corpus Christi', 'TX', 27.8006, -97.3964),
        ('Beaumont', 'TX', 30.0802, -94.1266),
        ('Pasadena', 'TX', 29.6911, -95.2091),
        ('Baytown', 'TX', 29.7355, -94.9774),
        ('Freeport', 'TX', 28.9541, -95.3597),
        ('Deer Park', 'TX', 29.6898, -95.1158)
    ]
    
    for city, state, lat, lon in oil_gas_hubs:
        for i in range(1, random.randint(2, 4)):
            locations.append({
                'name': f"{city} {random.choice(['Terminal', 'Complex', 'Facility', 'Plant'])} {i}",
                'address': f"{random.randint(1000, 9999)} {random.choice(['Industrial', 'Refinery', 'Pipeline', 'Terminal'])} Rd",
                'city': city,
                'state': state,
                'country': 'USA',
                'latitude': lat + random.uniform(-0.1, 0.1),
                'longitude': lon + random.uniform(-0.1, 0.1)
            })
    return locations

def generate_farm_environmental_conditions(farm):
    """Generate random environmental condition data for a farm."""
    conditions = []
    for _ in range(100):  # Generate 100 data points
        timestamp = datetime.utcnow() - timedelta(days=random.randint(0, 30))
        conditions.append(FarmEnvironmentalCondition(
            farm_id=farm.farm_id,
            timestamp=timestamp,
            temperature=round(random.uniform(-10, 40), 2),  # Temperature in Celsius
            humidity=round(random.uniform(20, 90), 2),  # Humidity percentage
            soil_moisture=round(random.uniform(10, 50), 2),  # Soil moisture percentage
            air_quality=round(random.uniform(50, 150), 2),  # Air quality index
            wind_speed=round(random.uniform(0, 15), 2),  # Wind speed in m/s
            rainfall=round(random.uniform(0, 50), 2),  # Rainfall in mm
            light_intensity=round(random.uniform(100, 1000), 2),  # Light intensity in lux
            sensor_status=random.choice(['Active', 'Inactive'])
        ))
    return conditions

def generate_asset_events(asset):
    """Generate realistic maintenance events for assets."""
    events = []

    # Ensure installation_date is a datetime.date object
    if isinstance(asset.installation_date, str):
        event_date = datetime.strptime(asset.installation_date, "%Y-%m-%d").date()
    else:
        event_date = asset.installation_date

    # Generate initial commissioning event
    events.append({
        'title': f"{asset.name} Commissioning",
        'event_type': 'Maintenance',
        'start_date': event_date,
        'end_date': event_date + timedelta(days=1),
        'status': 'completed',
        'description': f"Initial commissioning and calibration of {asset.name}"
    })

    # Generate periodic events
    while event_date < datetime.now().date():
        interval = random.choice([30, 60, 90, 180, 365])
        event_date += timedelta(days=interval)

        event_type = random.choice(['Maintenance', 'Inspection', 'Repair', 'Alteration'])
        events.append({
            'title': f"{asset.name} {event_type}",
            'event_type': event_type,
            'start_date': event_date,
            'end_date': event_date + timedelta(days=random.randint(1, 3)),
            'status': random.choice(['completed', 'in_progress', 'scheduled']),
            'description': f"{event_type} for {asset.name}"
        })

    return events[:10]  # Limit to 10 events per asset

def generate_sensor_data(asset):
    """Generate realistic sensor data for assets."""
    data = []
    sensor_types = [
        ('temperature', '°C', -10, 50),
        ('pressure', 'kPa', 0, 500),
        ('vibration', 'mm/s', 0, 10)
    ]

    for sensor, unit, min_val, max_val in sensor_types:
        for _ in range(50):  # Generate 50 data points per sensor
            timestamp = datetime.utcnow() - timedelta(days=random.randint(0, 30))
            value = round(random.uniform(min_val, max_val), 2)
            data.append({
                'asset_id': asset.asset_id,
                'sensor_type': sensor,
                'value': value,
                'unit': unit,
                'last_updated': timestamp
            })

    return data

def generate_dummy_data():
    """Generate realistic dummy data for all tables."""
    with app.app_context():
        # Clear existing data
        db.session.query(AssetEvents).delete()
        db.session.query(AssetRelationship).delete()
        db.session.query(AssetSensorData).delete()
        db.session.query(FarmEnvironmentalCondition).delete()
        db.session.query(Asset).delete()
        db.session.query(Farm).delete()
        db.session.query(User).delete()
        db.session.query(CompanyContact).delete()
        db.session.query(Company).delete()
        db.session.query(Location).delete()
        db.session.query(Material).delete()
        db.session.query(Content).delete()
        db.session.query(AssetType).delete()
        db.session.query(EventType).delete()
        db.session.query(Role).delete()
        db.session.query(DataConnectionType).delete()

        # Create companies
        companies = []
        company_names = generate_realistic_company_names()
        for name in company_names:
            company = Company(
                name=name,
                industry=random.choice(['Oil & Gas', 'Petrochemical', 'Refining', 'Midstream', 'Terminals']),
                established_date=datetime.now().date() - timedelta(days=random.randint(365*5, 365*50)),
                logo=f'logos/{name.lower().replace(" ", "_")}.png'
            )
            db.session.add(company)
            companies.append(company)

        db.session.flush()

        # Create locations
        locations = []
        location_data = generate_realistic_locations()
        for loc in location_data:
            location = Location(
                name=loc['name'],
                address=loc['address'],
                city=loc['city'],
                state=loc['state'],
                country=loc['country'],
                latitude=loc['latitude'],
                longitude=loc['longitude']
            )
            db.session.add(location)
            locations.append(location)

        db.session.flush()

        # Create materials
        materials = [
            Material(name='Carbon Steel A516 Gr70', description='Pressure vessel quality carbon steel'),
            Material(name='Stainless Steel 304', description='General purpose stainless steel'),
            Material(name='Stainless Steel 316', description='Chloride-resistant stainless steel'),
            Material(name='Duplex 2205', description='High strength duplex stainless steel'),
            Material(name='HDPE', description='High density polyethylene for liners'),
            Material(name='Fiberglass', description='FRP for corrosion resistant applications')
        ]
        db.session.add_all(materials)
        db.session.flush()

        # Create roles
        roles = [
            Role(name="Admin", description="Full system administrator access"),
            Role(name="Tank Farm Manager", description="Oversees all tank farm operations"),
            Role(name="Maintenance Supervisor", description="Supervises maintenance activities"),
            Role(name="Process Engineer", description="Process optimization and troubleshooting"),
            Role(name="Inspection Engineer", description="Plans and executes asset inspections"),
            Role(name="Operations Technician", description="Day-to-day operations staff"),
            Role(name="HSE Officer", description="Health, Safety and Environment compliance"),
            Role(name="Reliability Engineer", description="Asset reliability and life cycle management"),
            Role(name="Integrity Engineer", description="Asset integrity management"),
            Role(name="View Only", description="Read-only access for auditors and visitors")
        ]
        db.session.add_all(roles)
        db.session.flush()

        # Create users for each role
        for role in roles:
            assigned_company = random.choice(companies)
            user = User(
                email=f"{role.name.lower().replace(' ', '_')}@example.com",
                username=role.name.lower().replace(' ', '_'),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                job_title=role.description,
                phone=fake.phone_number(),
                is_active=True,
                role_id=role.id,
                company_id=assigned_company.company_id
            )
            user.set_password(DEFAULT_PASSWORD)
            db.session.add(user)

        db.session.flush()

        # Create farms
        farms = []
        for company in companies:
            company_locations = random.sample(locations, random.randint(3, 5))
            for location in company_locations:
                farm = Farm(
                    company_id=company.company_id,
                    location_id=location.location_id,
                    name=f"{location.city} {random.choice(['Terminal', 'Tank Farm', 'Storage Facility'])}",
                    description=f"{company.name} storage facility in {location.city}",
                    status=random.choices(['active', 'inactive', 'under_construction'], weights=[0.85, 0.1, 0.05])[0],
                    operational_since=datetime.now().date() - timedelta(days=random.randint(365, 365*10))
                )
                db.session.add(farm)
                farms.append(farm)

        db.session.flush()

        # Generate environmental conditions for farms
        for farm in farms:
            conditions = generate_farm_environmental_conditions(farm)
            db.session.add_all(conditions)

        db.session.flush()

        # Create assets
        asset_types = [
            AssetType(name='Fixed Roof Tank', description='Atmospheric storage tank with fixed roof', code='FRT'),
            AssetType(name='Floating Roof Tank', description='Storage tank with floating roof to minimize emissions', code='FRO'),
            AssetType(name='Spherical Tank', description='Pressurized storage vessel for LPG and other gases', code='SPH'),
            AssetType(name='Process Pump', description='Centrifugal pump for fluid transfer', code='PMP'),
            AssetType(name='Control Valve', description='Globe valve for flow control', code='CV'),
            AssetType(name='Pipeline', description='Carbon steel pipeline for product transfer', code='PL'),
            AssetType(name='Heat Exchanger', description='Shell and tube heat exchanger', code='HX'),
            AssetType(name='Compressor', description='Reciprocating compressor for gas transfer', code='CMP')
        ]
        db.session.add_all(asset_types)
        db.session.flush()

        # Add content types to Content table
        contents = [
            Content(name='Crude Oil', description='Unrefined petroleum'),
            Content(name='Diesel', description='Refined petroleum product used as fuel'),
            Content(name='Gasoline', description='Refined petroleum product used as fuel for vehicles'),
            Content(name='Natural Gas', description='Gaseous fossil fuel'),
            Content(name='LPG', description='Liquefied petroleum gas'),
            Content(name='Jet Fuel', description='Aviation fuel'),
            Content(name='Chemicals', description='Various industrial chemicals'),
            Content(name='Water', description='Used for industrial processes')
        ]
        db.session.add_all(contents)
        db.session.flush()

        # Add event types to EventType table
        event_types = [
            EventType(name='Maintenance', description='Routine or corrective maintenance activities'),
            EventType(name='Inspection', description='Inspection of assets for compliance or condition assessment'),
            EventType(name='Repair', description='Repair of damaged or malfunctioning assets'),
            EventType(name='Alteration', description='Modification or alteration of assets')
        ]
        db.session.add_all(event_types)
        db.session.flush()

        total_assets = 0
        for farm in farms:
            for asset_type in asset_types:
                if total_assets >= 300:
                    break
                for _ in range(random.randint(5, 10)):
                    if total_assets >= 300:
                        break
                    asset = Asset(
                        company_id=farm.company_id,
                        location_id=farm.location_id,
                        farm_id=farm.farm_id,
                        name=f"{asset_type.name[:3].upper()}-{uuid.uuid4().hex[:6].upper()}",
                        asset_type_id=asset_type.id,
                        description=f"{asset_type.name} at {farm.name}",
                        installation_date=farm.operational_since + timedelta(days=random.randint(0, 365 * 3)),
                        status=random.choices(['active', 'maintenance', 'out_of_service'], weights=[0.9, 0.07, 0.03])[0]
                    )
                    db.session.add(asset)
                    total_assets += 1

        db.session.flush()

        # Generate events and sensor data for assets
        assets = Asset.query.all()
        for asset in assets:
            # Generate events
            events = generate_asset_events(asset)
            for event in events:
                event_type = EventType.query.filter_by(name=event['event_type']).first()
                db_event = AssetEvents(
                    event_id=str(uuid.uuid4())[:30],
                    asset_id=asset.asset_id,
                    title=event['title'],
                    event_type_id=event_type.id if event_type else None,
                    start_date=event['start_date'],
                    end_date=event['end_date'],
                    event_status=event['status'],
                    description=event['description'],
                    performed_by=random.choice(['Internal Team', 'Contractor', 'Vendor']),
                    cost=round(random.uniform(500, 5000), 2) if event['status'] == 'completed' else None
                )
                db.session.add(db_event)

            # Generate sensor data
            sensor_data = generate_sensor_data(asset)
            for data in sensor_data:
                db.session.add(AssetSensorData(**data))

        db.session.commit()

        print("Dummy data generated successfully!")

def main():
    create_tables()
    generate_dummy_data()
    print("Database setup complete with realistic data!")

if __name__ == "__main__":
    main()