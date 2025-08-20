from fpdf import FPDF
import re

# Define the updated specifications with Agentic AI
updated_frameworks_ai = {
    "Digital Twin Framework with Agentic AI Integration": """
Objective
To deliver an interactive 3D twin of tank assets, enriched with metadata, contextual documentation, and autonomous agents for real-time asset intelligence and anomaly detection.

Enhancements with Agentic AI
- Autonomous Monitoring Agents:
  Agents continuously analyze sensor data and visual inputs to detect anomalies (e.g., corrosion, thermal hotspots), triggering alerts or inspection tasks.

- Context-Aware Assistants:
  Users can ask questions (e.g., “Show me last year’s inspection history”) and receive guided navigation within the 3D interface.

- Smart Document Linking:
  AI maps PDF contents to specific model zones (e.g., a weld record linked to a highlighted seam) with real-time updates from external systems.

Core Components
- 3D model viewer with interactive metadata tags
- Agent runtime layer for decision support and anomaly detection
- Real-time API sync with sensor and asset data
- Integration with AI-powered PDF parser for smart documentation overlays
""",
    "IMR Workflow Framework with Agentic AI Integration": """
Objective
To automate and optimize Inspection, Maintenance, and Repair activities using AI agents that plan, assign, and escalate tasks intelligently based on context and risk.

Enhancements with Agentic AI
- AI Scheduling Agents:
  Dynamically prioritize and schedule IMR tasks based on real-time asset health, risk scores, and resource availability.

- Field Companion Agents:
  Mobile assistants guide technicians step-by-step during inspections, validate inputs, and offer suggestions based on historical data.

- Auto-Generated Work Orders:
  Agents create work orders from detected issues, auto-fill relevant fields, and recommend resolution paths.

Core Components
- Rule-based and agent-driven workflow engine
- Mobile-optimized interface with AI field guidance
- Historical data lake + AI reasoning layer
- Escalation logic embedded in agent decision trees
""",
    "Compliance & Risk Management Framework with Agentic AI Integration": """
Objective
To enforce regulatory compliance and mitigate risk using intelligent agents that proactively manage checklists, analyze trends, and support audits.

Enhancements with Agentic AI
- Risk Scoring Agents:
  Automatically calculate risk scores per asset, predict future risk trends, and recommend mitigation actions.

- Compliance Monitoring Agents:
  Continuously scan asset data, documents, and inspection results to ensure adherence to standards (API 653, ISO 55000, etc.).

- AI Audit Assistant:
  Prepares audit packets, flags inconsistencies, and summarizes compliance gaps for review with a single click.

Core Components
- Smart checklist generator with logic-based task dependencies
- Risk matrix powered by live scoring agents
- Unified dashboard with explainable AI alerts
- Document validation and trend reporting modules
"""
}

# Create PDF
class AIFrameworkPDF(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.set_text_color(40, 40, 40)
        self.cell(0, 10, "Tank Integrity Platform - AI-Enhanced Frameworks", ln=True, align="C")
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(128)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

    def add_framework_page(self, title, content):
        self.add_page()
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, title, ln=True)
        self.ln(5)
        self.set_font("Arial", "", 11)
        sanitized = re.sub(r"[^\x00-\xFF]", "", content)  # Ensure no encoding issues
        self.multi_cell(0, 8, sanitized)

pdf = AIFrameworkPDF()
pdf.set_auto_page_break(auto=True, margin=15)

for title, content in updated_frameworks_ai.items():
    pdf.add_framework_page(title, content)

pdf_path = r"C:\Users\fortr\OneDrive\Documents\FG\Projects\Asset_Integrity_3D\main_app\Tank_Integrity_AI_Frameworks.pdf"
pdf.output(pdf_path)

print(pdf_path)
