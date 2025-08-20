from flask import Blueprint, jsonify, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from flask_login import login_required  # Correct import
import os
import pandas as pd
from app.v1.models import DataConnectionType, Company, Farm, Asset
from app import db

# Define the Blueprint
data_import_api = Blueprint('data_import_api', __name__)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'csv'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def configure_upload_folder():
    """Configure the upload folder within the application context."""
    upload_folder = os.path.join(current_app.root_path, 'static/uploads/data_import')
    os.makedirs(upload_folder, exist_ok=True)
    current_app.config['UPLOAD_FOLDER'] = upload_folder

@data_import_api.before_app_request
def setup_upload_folder():
    configure_upload_folder()

@data_import_api.route('/submit-connection-form', methods=['POST'])
def submit_connection_form():
    connection_type = request.form.get('connection_type')

    if connection_type == 'CSV':
        return url_for('data_source.upload_csvfile')
    elif connection_type == 'Database':
        db_host = request.form.get('dbHost')
        db_name = request.form.get('dbName')
        db_user = request.form.get('dbUser')
        db_password = request.form.get('dbPassword')
        return jsonify({"message": "Database connection details received!"})
    elif connection_type == 'MQTT':
        mqtt_broker = request.form.get('mqttBroker')
        mqtt_topic = request.form.get('mqttTopic')
        return jsonify({"message": "MQTT connection details received!"})
    elif connection_type == 'Other':
        other_details = request.form.get('otherDetails')
        return jsonify({"message": "Other connection details received!"})

    return jsonify({"error": "Invalid connection type!"}), 400

@data_import_api.route('/upload', methods=['POST'])
def upload_csvfile():
    if 'file' not in request.files:
        flash('No file part')
        return redirect(request.url)

    file = request.files['file']
    if file.filename == '':
        flash('No selected file')
        return redirect(request.url)

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        try:
            df = pd.read_csv(filepath)
            columns = df.columns.tolist()
            tables = {
                'Farm': [column.name for column in Farm.__table__.columns if column.name != 'id'],
                'Asset': [column.name for column in Asset.__table__.columns if column.name != 'id']
            }
            return render_template('preview.html',
                                   filename=filename,
                                   columns=columns,
                                   tables=tables,
                                   selected_table=None,
                                   db_columns=[],
                                   sample_data=df.head(5).to_dict('records'))
        except Exception as e:
            flash(f'Error reading file: {str(e)}')
            return render_template('home.html')

@data_import_api.route('/get-connection-types', methods=['GET'])
def get_connection_types():
    # Fetch all connection types from the database
    connection_types = DataConnectionType.query.all()

    # Convert to a list of dictionaries for JSON response
    connection_types_data = [
        {"id": conn.id, "name": conn.name, "description": conn.description}
        for conn in connection_types
    ]

    return jsonify(connection_types_data)



@data_import_api.route('/process', methods=['POST'])
def process_file():
    selected_table = request.form.get('table')
    filename = request.form.get('filename')
    column_mappings = {db_col: request.form.get(db_col) for db_col in request.form if db_col != 'table' and db_col != 'filename'}

    if not selected_table or not filename:
        flash('Missing table selection or file information.')
        return redirect(url_for('home'))

    # Load the CSV file
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    try:
        df = pd.read_csv(filepath)
    except Exception as e:
        flash(f"Error reading CSV file: {str(e)}")
        return redirect(url_for('home'))

    # Map the CSV columns to the database columns
    mapped_data = []
    for _, row in df.iterrows():
        mapped_row = {}
        for db_col, csv_col in column_mappings.items():
            if csv_col:  # Skip unmapped columns
                mapped_row[db_col] = row[csv_col]
        mapped_data.append(mapped_row)

    print("Mapped Data:", mapped_data)

    # Insert data into the selected table
    try:
        if selected_table == 'Customer':
            for data in mapped_data:
                customer = Customer(**data)
                db.session.add(customer)
        elif selected_table == 'Asset':
            for data in mapped_data:
                asset = Asset(**data)
                db.session.add(asset)
        else:
            flash('Invalid table selected.')
            return redirect(url_for('home'))

        db.session.commit()
        flash('Data successfully inserted into the database.')
    except Exception as e:
        db.session.rollback()
        flash(f"Error inserting data into the database: {str(e)}")
        return flash('Failed to insert data.')

    return None  # Redirect or render a success template

@data_import_api.route('/get-database-tables', methods=['GET'])
def get_database_tables():
    tables = db.inspect(db.engine).get_table_names()
    return jsonify([{"name": table} for table in tables])

@data_import_api.route('/get-table-columns', methods=['GET'])
def get_table_columns():
    table_name = request.args.get('table')
    if not table_name:
        return jsonify({"error": "Table name is required"}), 400

    inspector = db.inspect(db.engine)
    columns = [column['name'] for column in inspector.get_columns(table_name)]
    return jsonify(columns)

@data_import_api.route('/insert-data', methods=['POST'])
def insert_data():
    data = request.get_json()
    table_name = data.get('table')
    mappings = data.get('mappings')
    incoming_data = data.get('incoming_data')

    if not table_name or not mappings or not incoming_data:
        return jsonify({"error": "Table name, mappings, and incoming data are required"}), 400

    mapped_data = [
        {db_column: row[incoming_column] for db_column, incoming_column in mappings.items()}
        for row in incoming_data
    ]

    try:
        with db.engine.begin() as connection:
            for row in mapped_data:
                connection.execute(
                    db.text(f"INSERT INTO {table_name} ({', '.join(row.keys())}) VALUES ({', '.join([':' + key for key in row.keys()])})"),
                    **row
                )
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@data_import_api.route('/get-incoming-columns', methods=['GET'])
def get_incoming_columns():
    # Mock incoming data columns (replace with actual logic)
    incoming_columns = ["incoming_col1", "incoming_col2", "incoming_col3"]
    return jsonify(incoming_columns)