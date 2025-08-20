import xml.etree.ElementTree as ET
from xml.dom import minidom
from pathlib import Path

# Define the tables and their fields
tables = {
    "User": ["id", "username", "email", "hashed_password", "company_id"],
    "Role": ["id", "name", "permissions"],
    "UserRole": ["user_id", "role_id"],
    "Company": ["id", "name"],
    "TankFarm": ["id", "name", "company_id"],
    "Asset": ["id", "name", "status", "lifecycle_stage", "tank_farm_id", "company_id"],
    "WorkOrder": ["id", "asset_id", "status", "created_by", "due_date"],
    "Checklist": ["id", "work_order_id", "description", "is_done"],
    "Compliance": ["id", "asset_id", "score", "description"],
    "Notification": ["id", "message", "user_id", "is_read"],
    "AuditLog": ["id", "user_id", "timestamp", "action", "object_type", "object_id", "ip_address"]
}

# Draw.io XML base
root = ET.Element("mxfile", host="app.diagrams.net")
diagram = ET.SubElement(root, "diagram", name="AIM Database Schema")
mxGraphModel = ET.SubElement(diagram, "mxGraphModel")
root_elem = ET.SubElement(mxGraphModel, "root")
ET.SubElement(root_elem, "mxCell", id="0")
ET.SubElement(root_elem, "mxCell", id="1", parent="0")

# Positioning logic
x, y = 40, 40
cell_id = 2

for table, fields in tables.items():
    value = f"<b>{table}</b><br>" + "<br>".join(fields)
    style = "shape=swimlane;childLayout=stackLayout;startSize=20;fontSize=11;"
    
    cell = ET.SubElement(root_elem, "mxCell", id=str(cell_id), value=value, style=style,
                         vertex="1", parent="1")
    
    geo = ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width="160", height=str(max(80, len(fields)*18)))
    geo.set("as", "geometry")
    
    x += 180
    if x > 900:
        x = 40
        y += 200
    cell_id += 1

# Save the formatted XML
drawio_xml = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
output_path = Path("aim_database_schema.drawio")
with open(output_path, "w") as f:
    f.write(drawio_xml)

print(f"✅ Draw.io diagram saved as: {output_path.resolve()}")
