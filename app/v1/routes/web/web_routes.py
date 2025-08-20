import os
from flask import render_template, request, redirect, url_for, flash, current_app, session, jsonify
from flask_login import login_required, login_user
import pandas as pd
from werkzeug.utils import secure_filename
from werkzeug.security import check_password_hash
from app.v1.routes.web import web
from app.v1.models import Company, Farm, Role, User,Location, Asset, AssetType, Material, Content, EventType, DataConnectionType, AssetRelationship, AssetEvents, User, Role
from app.db import db
from datetime import datetime

ALLOWED_EXTENSIONS = {'csv'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_upload_folder():
    # Initialize the upload folder dynamically within an application context
    upload_folder = os.path.join(current_app.root_path, 'static/uploads/farm_layouts')
    os.makedirs(upload_folder, exist_ok=True)  # Ensure the folder exists
    return upload_folder

@web.route('/assetpage')
def assetpage():
    # Assuming you have a function to fetch asset details by ID
    # asset = Asset.query.filter_by(id=AssetId).first()

    return render_template('Asset/AssetDashboard.html')    

@web.route('/etl')
def etl():
    # Assuming you have a function to fetch asset details by ID
    # asset = Asset.query.filter_by(id=AssetId).first()

    return render_template('etl/data_import.html')


@web.route('/save_pdf', methods=['POST'])
def save_pdf():
    if 'pdf' not in request.files:
        return jsonify({'error': 'No PDF file provided'}), 400

    pdf_file = request.files['pdf']
    filename = pdf_file.filename

    if not filename:
        return jsonify({'error': 'Invalid filename'}), 400

    # Get the upload folder dynamically
    upload_folder = get_upload_folder()
    file_path = os.path.join(upload_folder, filename)

    # Save the file, overwriting if it already exists
    pdf_file.save(file_path)

    return jsonify({'message': 'PDF saved successfully!'}), 200


@web.route('/save_svg', methods=['POST'])
def save_svg():
    if 'svg' not in request.files:
        return jsonify({'error': 'No SVG file provided'}), 400

    svg_file = request.files['svg']
    farm_id = os.path.splitext(svg_file.filename)[0]  # Extract farm ID from filename
    save_path = os.path.join('app', 'static', 'uploads', 'farm_layouts', f'{farm_id}.svg')

    try:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        svg_file.save(save_path)
        return jsonify({'message': 'SVG saved successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@web.route('/user-register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Get form data
        company_id = request.form.get('company')
        farm_id = request.form.get('farm')
        role_id = request.form.get('role')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        phone = request.form.get('phone')
        job_title = request.form.get('job_title')

        # Handle profile image upload
        profile_image = request.files.get('profile_image')
        profile_image_path = None
        if profile_image and profile_image.filename != '':
            # Secure the filename and save it to the uploads folder
            filename = secure_filename(profile_image.filename)
            upload_folder = os.path.join(current_app.root_path, 'static/uploads/profile_images')
            os.makedirs(upload_folder, exist_ok=True)  # Ensure the folder exists
            profile_image_path = os.path.join(upload_folder, filename)
            profile_image.save(profile_image_path)

            # Store the relative path to the image
            profile_image_path = f'static/uploads/profile_images/{filename}'

        # Create a new User object
        new_user = User(
            company_id=company_id,
            email=email,
            username=username,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            job_title=job_title,
            role_id=role_id,
            profile_image=profile_image_path
        )
        # Set the password hash
        new_user.set_password(password)

        try:
            # Add the new user to the database
            db.session.add(new_user)
            db.session.commit()
            flash('User successfully created!', 'success')
            return redirect(url_for('web.register'))  # Redirect to prevent resubmission
        except Exception as e:
            db.session.rollback()
            flash(f'Error: {str(e)}', 'danger')

    # Fetch the list of companies, farms, and roles for the form
    companies = Company.query.all()
    farms = Farm.query.all()
    roles = Role.query.all()

    # Render the registration form
    return render_template('user_register.html', companies=companies, farms=farms, roles=roles)

@web.route('/register-farm' , methods=['POST']) 
@login_required
def registerFarm():
    msg=""
    if request.method == 'POST':
        # Get form data
        company_id_ = request.form.get('company__id')
        name_ = request.form.get('farm_name')
        description_ = request.form.get('description')
        created_at_ = request.form.get('created_at')
        location_name = request.form.get('loc_name')
        Address = request.form.get('address')
        City = request.form.get('city')
        Country = request.form.get('country')
        Latitude = request.form.get('latitude')
        Longitude = request.form.get('longitude')
        
        location = Location(
            name=location_name,
            address=Address,
            city=City,
            country=Country,
            latitude=Latitude,
            longitude=Longitude
        )

        print (location.to_dict())
   
        
            
        farm = Farm(
            company_id=company_id_,
            name=name_,
            description=description_,
            status='Active',
           
        ) 
        print (farm.to_dict())
    
    try:
        db.session.add(location)
        db.session.commit()
        id=location.location_id
        farm.location_id = id
        db.session.add(farm)    
        db.session.commit()
        msg='Farm successfully created!', 'success'
    except Exception as e:
        db.session.rollback()
        msg=f'Error: {str(e)}', 'danger'
    print (msg)    
    return render_template('admin_dashboard.html',msg=msg)

@web.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        # Find the user by email
        user = User.query.filter_by(email=email).first()
        session['user_id'] = None  # Initialize user_id in session
        if user and check_password_hash(user.password_hash, password):
            # User authenticated successfully
            login_user(user)  # Mark the user as logged in
            session['user_id'] = user.id
            session['first_name'] = user.first_name
            session['last_name'] = user.last_name
            session['company_id'] = user.company_id
            session['role_name'] = Role.query.get(user.role_id).name
            session['profile_image'] = user.profile_image or 'assets/images/aim_images/avatar.png'
            flash('Welcome, {}!'.format(user.first_name), 'success')
            return redirect(url_for('web.admin_home'))
        else:
            flash('Invalid email or password!', 'danger')

    return render_template('user_login.html')

@web.route('/logout')
def logout():
    # Clear the session
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('web.login'))

@web.route('/farm/<string:farm_Id>/analytics')
def farm_analytics(farm_Id):
    
    return render_template('Farm/farm_analytics.html', farm_id=farm_Id)


@web.route('/company_dashboard')
@login_required
def admin_home():
    # Assuming the company ID is stored in the session
    company_id = session.get('company_id', 'default_company_id')  # Replace with actual logic

    # Fetch company details if needed
    company = Company.query.filter_by(id=company_id).first() if company_id else None
    farms = Farm.query.filter_by(company_id=company_id).all() if company_id != 'default_company_id' else []
   
    # Pass the company ID and details to the template
    return render_template('admin_dashboard.html', company_id=company_id, company=company, farms=farms)


# Example dashboard routes for different roles
# @web.route('/admin-dashboard')
# def admin_dashboard():
#     return render_template('admin_dashboard.html')

@web.route('/manager-dashboard')
def manager_dashboard():
    return render_template('manager_dashboard.html')

@web.route('/user-dashboard')
def user_dashboard():
    return render_template('user_dashboard.html')

@web.route('/dataconnect')
def dataconnect():
    return render_template('dataconnect.html')

@web.route('/farm-dashboard/farm/<string:farmId>/company/<string:companyId>')
@login_required
def getFarmDashboardPage(farmId, companyId):
    return render_template('Farm/farm-dashboard.html', farm_Id=farmId, companyId=companyId)

@web.route('/AssetDashboard/AssetId/<string:AssetId>')
@login_required
def getAssetPage(AssetId):
    return render_template('Asset/AssetDashboard.html', asset_id=AssetId,workorder=True)


@web.route('/edit-company', methods=['GET'])
@login_required
def edit_company():
    return render_template('edit_company.html')


@web.route('/manage-entity')
@login_required
def manage_entity():
  
    company_id = session.get('company_id', 'default_company_id')
    
    # Pass the companies and farms to the template
    return render_template('ManageEntity/manage_entity.html', company_id=company_id)


@web.route('/create-farm-layout')
@login_required
def create_farm_layout():

    return render_template('Farm/create_farm_layout copy.html')




@web.route('/farm-dashboard')
@login_required
def farm_dashboard():
    session['farmID'] = request.args.get('farm_id')
      # Retrieve the farm_id from the session
    farm_id = session.get('farmID')  # Replace 'farmID' with the key used to store the farm_id in the session

    if not farm_id:
        return "Farm ID not found in session", 400  # Handle the case where farm_id is not in the session

    # Use the farm_id for further processing
    farm = Farm.query.filter_by(id=farm_id).first()
    assets = Asset.query.filter_by(farm_id=farm_id).all()
    console.log(farm)
    if not farm:
        return "Farm not found", 404
   

    return render_template('Farm/farm-dashboard.html', company_id=company_id, farm_id=farm_id, farm=farm, assets=assets)

@web.route('/edit-farm')
@login_required
def edit_farm():
    # Get the farm ID from the query parameters
    farm_id = request.args.get('farm_id')

    # Fetch the farm details from the database
    farm = Farm.query.filter_by(id=farm_id).first()
    if not farm:
        flash('Farm not found.', 'danger')
        return redirect(url_for('web.index'))

    # Render the edit_farm.html template with the farm data
    return render_template('edit_farm.html', farm=farm)

@web.route('/manage-users')
@login_required
def manage_users():
   
       return render_template('manage_users.html')


@web.route('/')
def home():
    return render_template('home.html')    

@web.route('/api/get-session-company-id', methods=['GET'])
@login_required
def get_session_company_id():
    company_id = session.get('company_id')  # Assuming company_id is stored in the session
    if (company_id):
        return jsonify({'company_id': company_id})
    else:
        return jsonify({'error': 'Company ID not found'}), 404

@web.route('/manage-companies', methods=['GET', 'POST'])
@login_required
def manage_companies():
    # Fetch all companies
    companies = db.session.query(
        Company.id.label('company_id'),
        Company.company_id.label('companyid'),
        Company.name,
        Company.industry,
        Company.created_at,
        Company.logo
    ).all()

    # Check if an edit request was made
    edit_company = None
    edit_company_id = request.args.get('edit_company_id')
    if edit_company_id:
        edit_company = db.session.query(
            Company.id.label('company_id'),
            Company.name,
            Company.industry,
            Company.logo
        ).filter(Company.id == edit_company_id).first()

    # Pass the companies and the selected company to the template
    return render_template('manage_companies.html', companies=companies, edit_company=edit_company)

@web.route('/update-company', methods=['POST'])
@login_required 
def update_company():
    company_id = request.form.get('company_id')
    name = request.form.get('name')
    industry = request.form.get('industry')
    logo = request.files.get('logo')

    # Fetch the company from the database
    company = Company.query.filter_by(id=company_id).first()
    if not company:
        flash('Company not found.', 'danger')
        return redirect(url_for('web.manage_companies'))

    # Update the company details
    company.name = name
    company.industry = industry

    # Handle logo upload
    if logo:
        upload_folder = os.path.join(current_app.root_path, 'static', 'uploads', 'company_logo')
        os.makedirs(upload_folder, exist_ok=True)
        filename = secure_filename(logo.filename)
        logo_path = os.path.join(upload_folder, filename)
        logo.save(logo_path)

        # Update the logo path in the database
        company.logo = f'uploads/company_logo/{filename}'

    try:
        db.session.commit()
        flash('Company updated successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error updating company: {str(e)}', 'danger')

    return redirect(url_for('web.manage_companies'))

@web.route('/dashboard')
@login_required
def dashboard():
    # Assuming the company ID is stored in the session
    company_id = session.get('company_id', 'default_company_id')  # Replace with actual logic
    print(session.get('company_id'))
    return render_template('admin_dashboard.html', company_id=company_id)



@web.route('/assets-import/farm/<string:farm_id>')
@login_required
def assets_import(farm_id):
    session['farmID'] = farm_id
    print("my farm here")
    print(session.get('farmID'))
    tables = {
        # 'Farm': [column.name for column in Farm.__table__.columns if column.name != 'id'],
        'Asset': [column.name for column in Asset.__table__.columns if column.name != 'id'],
        'Location': [column.name for column in Location.__table__.columns if column.name != 'id'],
        'Material': [column.name for column in Material.__table__.columns if column.name != 'id'],
        'AssetType': [column.name for column in AssetType.__table__.columns if column.name != 'id'],
        'Content': [column.name for column in Content.__table__.columns if column.name != 'id'],
        'AssetEvents': [column.name for column in AssetEvents.__table__.columns if column.name != 'id'],
        # 'EventType': [column.name for column in EventType.__table__.columns if column.name != 'id'],
        # 'DataConnectionType': [column.name for column in DataConnectionType.__table__.columns if column.name != 'id'],
        'AssetRelationship': [column.name for column in AssetRelationship.__table__.columns if column.name != 'id'],
        # 'User': [column.name for column in User.__table__.columns if column.name != 'id'],
        # 'Role': [column.name for column in Role.__table__.columns if column.name != 'id']
    }
    return render_template('upload.html', tables=tables)

  

@web.route('/data-import')

def data_import():
    tables = {
        'Farm': [column.name for column in Farm.__table__.columns if column.name != 'id'],
        'Asset': [column.name for column in Asset.__table__.columns if column.name != 'id'],
        'Location': [column.name for column in Location.__table__.columns if column.name != 'id'],
        'Material': [column.name for column in Material.__table__.columns if column.name != 'id'],
        'AssetType': [column.name for column in AssetType.__table__.columns if column.name != 'id'],
        'Content': [column.name for column in Content.__table__.columns if column.name != 'id'],
        'AssetEvents': [column.name for column in AssetEvents.__table__.columns if column.name != 'id'],
        'EventType': [column.name for column in EventType.__table__.columns if column.name != 'id'],
        'DataConnectionType': [column.name for column in DataConnectionType.__table__.columns if column.name != 'id'],
        'AssetRelationship': [column.name for column in AssetRelationship.__table__.columns if column.name != 'id'],
        'User': [column.name for column in User.__table__.columns if column.name != 'id'],
        'Role': [column.name for column in Role.__table__.columns if column.name != 'id']
    }
    return render_template('upload.html', tables=tables)



@web.route('/update-farm', methods=['POST'])
@login_required
def update_farm():
    farm_id = request.form.get('farm_id')
    name = request.form.get('name')
    layout = request.files.get('layout')
    model = request.files.get('model')

    # Fetch the farm from the database
    farm = Farm.query.filter_by(id=farm_id).first()
    if not farm:
        flash('Farm not found.', 'danger')
        return redirect(url_for('web.index'))

    # Update the farm name
    farm.name = name

    # Save the farm layout (PDF)
    if layout:
        if not layout.filename.endswith('.pdf'):
            flash('Only PDF files are allowed for the layout.', 'danger')
            return redirect(url_for('web.edit_farm', farm_id=farm_id))

        layout_folder = os.path.join(current_app.root_path, 'static', 'uploads', 'farm_layouts')
        os.makedirs(layout_folder, exist_ok=True)
        layout_filename = f"{farm_id}.pdf"
        layout_path = os.path.join(layout_folder, layout_filename)
        layout.save(layout_path)
        farm.layout = f'uploads/farm_layouts/{layout_filename}'

    # Save the farm 3D model (.glb)
    if model:
        if not model.filename.endswith('.glb'):
            flash('Only .glb files are allowed for the 3D model.', 'danger')
            return redirect(url_for('web.edit_farm', farm_id=farm_id))

        model_folder = os.path.join(current_app.root_path, 'static', 'uploads', 'farm_models')
        os.makedirs(model_folder, exist_ok=True)
        model_filename = f"{farm_id}.glb"
        model_path = os.path.join(model_folder, model_filename)
        model.save(model_path)
        farm.model = f'uploads/farm_models/{model_filename}'

    try:
        db.session.commit()
        flash('Farm updated successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error updating farm: {str(e)}', 'danger')

    return redirect(url_for('web.index'))

@web.route('/upload-csv', methods=['GET', 'POST'])
@login_required
def upload_csv():
    columns = None
    sample_data = None
    tables = {
        'Farm': [column.name for column in Farm.__table__.columns if column.name != 'id'],
        'Asset': [column.name for column in Asset.__table__.columns if column.name != 'id'],
        'Location': [column.name for column in Location.__table__.columns if column.name != 'location_id'],
        'Material': [column.name for column in Material.__table__.columns if column.name != 'id'],
        'AssetType': [column.name for column in AssetType.__table__.columns if column.name != 'id'],
        'Content': [column.name for column in Content.__table__.columns if column.name != 'id'],
        'AssetEvents': [column.name for column in AssetEvents.__table__.columns if column.name != 'event_id'],
        'EventType': [column.name for column in EventType.__table__.columns if column.name != 'id'],
        'DataConnectionType': [column.name for column in DataConnectionType.__table__.columns if column.name != 'id'],
        'AssetRelationship': [column.name for column in AssetRelationship.__table__.columns if column.name != 'id'],
        'User': [column.name for column in User.__table__.columns if column.name != 'id'],
        'Role': [column.name for column in Role.__table__.columns if column.name != 'id'],
        

    }
    selected_table = None
    db_columns = []

    if request.method == 'POST':
        # Check if a file is part of the request
        if 'file' not in request.files:
            flash('No file part in the request.', 'danger')
            return redirect(request.url)

        file = request.files['file']

        # Check if a file was selected
        if file.filename == '':
            flash('No file selected.', 'danger')
            return redirect(request.url)

        # Validate the file type
        if file and allowed_file(file.filename):
            try:
                # Secure the filename and save the file
                filename = secure_filename(file.filename)
                upload_folder = os.path.join(current_app.root_path, 'static/uploads/csv_files')
                os.makedirs(upload_folder, exist_ok=True)  # Ensure the upload folder exists
                filepath = os.path.join(upload_folder, filename)
                file.save(filepath)
                session['uploaded_csv_file'] = filename

                # Read the CSV file into a DataFrame
                df = pd.read_csv(filepath)
                columns = df.columns.tolist()  # Extract column names
                sample_data = df.head(5).to_dict('records')  # Extract the first 5 rows as a preview

                # Get the selected table and its columns
                selected_table = request.form.get('table')
                if selected_table:
                    db_columns = tables.get(selected_table, [])

                flash('File uploaded and processed successfully!', 'success')
            except Exception as e:
                flash(f'Error processing the file: {str(e)}', 'danger')
                return redirect(request.url)

        else:
            flash('Invalid file type. Please upload a valid CSV file.', 'danger')
            return redirect(request.url)

    # Render the upload form and preview data (if available)
    return render_template(
        'upload.html',
        columns=columns,
        sample_data=sample_data,
        tables=tables,
        selected_table=selected_table,
        db_columns=db_columns
    )

@web.route('/process-mapping', methods=['POST'])
@login_required
def process_mapping():
    table = request.form.get('table')  # Get the selected table name
    mappings = {key: value for key, value in request.form.items() if key != 'table' and value}  # Get the column mappings

    # Ensure the table and mappings are valid
    if not table or not mappings:
        flash('Invalid table or mappings. Please try again.', 'danger')
        return redirect(url_for('web.upload_csv'))

    # Get the uploaded CSV file path from the session or another mechanism
    upload_folder = os.path.join(current_app.root_path, 'static/uploads/csv_files')
    csv_file_path = os.path.join(upload_folder, session.get('uploaded_csv_file'))

    try:
        # Dynamically get the table model
        table_model = globals().get(table)
        if not table_model:
            flash('Unsupported table selected.', 'danger')
            return redirect(url_for('web.upload_csv'))

        # Get all columns from the table model, excluding specific ones
        excluded_columns = ['id', 'created_at']  # Add any columns you want to exclude
        table_columns = [column.name for column in table_model.__table__.columns if column.name not in excluded_columns]

        # Read the CSV file into a DataFrame
        df = pd.read_csv(csv_file_path)

        # Get the session company_id and farm_id
        session_company_id = session.get('company_id')
        session_farm_id = session.get('farmID')
        print(session.get('company_id'))
        print(session.get('farmID'))
        
        print("MY FARM AND COMPANY ABOVE")

        if not session_company_id or not session_farm_id:
            flash('Session company ID or farm ID is missing.', 'danger')
            return redirect(url_for('web.upload_csv'))

        # Prepare the data for insertion
        data_to_insert = []
        for _, row in df.iterrows():
            row_data = {}
            for db_col in table_columns:
                # Override company_id and farm_id with session values
                if db_col == 'company_id':
                    value = session_company_id
                elif db_col == 'farm_id':
                    value = session_farm_id
                else:
                    csv_col = mappings.get(db_col)  # Get the corresponding CSV column
                    if not csv_col:
                        continue  # Skip if no mapping is provided for this column

                    value = row[csv_col]

                    # Handle null values and set default values
                    if pd.isnull(value):  # Check if the value is null (NaN)
                        if db_col == 'created_at':
                            value = datetime.utcnow()  # Default to current UTC time
                        elif db_col == 'status':
                            value = 'Active'  # Default status
                        elif db_col == 'role_id':
                            value = 1  # Default role ID
                        else:
                            value = None  # Default to None for other columns

                    # Convert date strings to datetime objects for DateTime or Date columns
                    if db_col in ['created_at', 'updated_at', 'last_login']:  # Replace with your DateTime columns
                        if isinstance(value, str):  # Check if the value is a string
                            try:
                                # Convert to datetime object
                                value = datetime.strptime(value, '%Y-%m-%d %H:%M:%S')  # Adjust format as needed
                            except ValueError:
                                value = None  # Handle invalid date formats gracefully

                    # Convert to date object if the column is of type Date
                    if db_col in ['installation_date', 'commission_date', 'decommission_date']:  # Replace with your Date columns
                        if isinstance(value, datetime):
                            value = value.date()  # Convert datetime to date

                row_data[db_col] = value
            data_to_insert.append(row_data)

        # Debug: Print the data to be inserted
        print(f"Data to insert: {data_to_insert}")

        # Insert data into the table
        db.session.bulk_insert_mappings(table_model, data_to_insert)

        # Commit the transaction
        db.session.commit()
        flash(f'Data successfully inserted into the {table} table!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error inserting data: {str(e)}', 'danger')

    return redirect(url_for('web.upload_csv'))

@web.route('/preview_svg/<farm_id>')
def preview_svg(farm_id):
    return render_template('Farm/preview_svg.html', farm_id=farm_id)

@web.route('/api/get-assets', methods=['GET'])
def get_assets():
    farm_id = request.args.get('farm_id')
    if not farm_id:
        return jsonify({'error': 'Farm ID is required'}), 400

    # Fetch assets for the given farm ID
    assets = Asset.query.filter_by(farm_id=farm_id).all()
    asset_list = [{'id': asset.id, 'name': asset.name} for asset in assets]

    return jsonify({'assets': asset_list})

