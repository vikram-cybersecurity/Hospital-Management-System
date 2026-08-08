#!/usr/bin/env python3
"""
Generate comprehensive PDF documentation for Hospital Management System
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, 
    PageBreak, KeepTogether, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from datetime import datetime
import os

def generate_documentation():
    """Generate complete project documentation PDF"""
    
    output_path = "D:/Vikram/hospital_management_system/Hospital_Management_System_Documentation.pdf"
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1e3c72'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#666666'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading1_style = ParagraphStyle(
        'Heading1Custom',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1e3c72'),
        spaceBefore=20,
        spaceAfter=10,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c5f8a'),
        spaceBefore=14,
        spaceAfter=8,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'Heading3Custom',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#3a7ab5'),
        spaceBefore=10,
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        leading=14
    )
    
    code_style = ParagraphStyle(
        'CodeCustom',
        parent=styles['Code'],
        fontSize=9,
        textColor=colors.HexColor('#2d2d2d'),
        fontName='Courier',
        backColor=colors.HexColor('#f5f5f5'),
        borderPadding=8,
        spaceAfter=8,
        leftIndent=20
    )
    
    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#333333'),
        spaceAfter=4,
        leftIndent=20,
        bulletIndent=10,
        leading=14
    )
    
    # ============================================================
    # COVER PAGE
    # ============================================================
    elements.append(Spacer(1, 100))
    elements.append(Paragraph("HOSPITAL MANAGEMENT SYSTEM", title_style))
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Complete Technical Documentation", subtitle_style))
    elements.append(Spacer(1, 40))
    
    # Project info table
    info_data = [
        ['Project:', 'Hospital Management System (HMS)'],
        ['Version:', '1.0.0'],
        ['Generated:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
        ['Technology Stack:', 'Flask 3.1, SQLAlchemy 2.0, SQLite/PostgreSQL, Tailwind CSS'],
        ['Architecture:', 'RESTful API + Server-Side Rendered Frontend'],
        ['Documentation:', 'Auto-generated with ReportLab'],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#333333')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f9f9f9')),
    ]))
    elements.append(info_table)
    elements.append(PageBreak())
    
    # ============================================================
    # TABLE OF CONTENTS
    # ============================================================
    elements.append(Paragraph("TABLE OF CONTENTS", heading1_style))
    elements.append(Spacer(1, 20))
    
    toc_items = [
        ("1.", "System Overview", "3"),
        ("2.", "Architecture & Design", "4"),
        ("3.", "Database Schema", "5"),
        ("4.", "API Endpoints Reference", "8"),
        ("5.", "Authentication & RBAC", "14"),
        ("6.", "Frontend Pages", "16"),
        ("7.", "Key Workflows", "18"),
        ("8.", "PDF Invoice Generation", "20"),
        ("9.", "Installation & Deployment", "21"),
        ("10.", "Testing & Validation", "22"),
        ("11.", "API Quick Reference", "23"),
    ]
    
    for num, title, page in toc_items:
        toc_text = f"<b>{num}</b>  {title}"
        elements.append(Paragraph(toc_text, body_style))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 1. SYSTEM OVERVIEW
    # ============================================================
    elements.append(Paragraph("1. SYSTEM OVERVIEW", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(
        "The Hospital Management System (HMS) is a comprehensive web-based application designed "
        "to manage all aspects of hospital operations including medicine inventory, patient records, "
        "prescriptions, dispensing, billing, and purchase orders. The system implements role-based "
        "access control (RBAC) to ensure data security and operational integrity.",
        body_style
    ))
    
    elements.append(Paragraph("1.1 Key Features", heading2_style))
    features = [
        "Medicine Inventory Management - CRUD operations with stock tracking, expiry alerts, and low-stock notifications",
        "Supplier Management - Complete supplier database with contact information",
        "Patient Records - Comprehensive patient demographics and history",
        "Prescription Management - Doctor prescriptions with medication items and dosage instructions",
        "Pharmacy Dispensing - Pharmacist workflow with real-time stock verification and deduction",
        "Billing & Invoicing - Multi-item bills with tax calculation, payment tracking, and PDF invoice generation",
        "Purchase Orders - Supplier orders with automatic stock replenishment on receipt",
        "Role-Based Access Control - Admin, Pharmacist, Billing, Doctor, and Patient roles",
        "Dashboard Analytics - Real-time statistics and alerts",
        "Professional UI - Glassmorphism design with Tailwind CSS, responsive layout"
    ]
    for feature in features:
        elements.append(Paragraph(f"• {feature}", bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("1.2 Technology Stack", heading2_style))
    
    tech_data = [
        ['Layer', 'Technology', 'Version', 'Purpose'],
        ['Backend Framework', 'Flask', '3.1.3', 'REST API & Template Rendering'],
        ['ORM', 'SQLAlchemy', '2.0.30', 'Database Abstraction'],
        ['Database', 'SQLite / PostgreSQL', '3.x / 15+', 'Data Persistence'],
        ['Migration', 'Flask-Migrate', '4.1.0', 'Schema Version Control'],
        ['Authentication', 'Flask Session + Werkzeug', '3.1.8', 'Password Hashing & Sessions'],
        ['Frontend CSS', 'Tailwind CSS', '3.x (CDN)', 'Utility-First Styling'],
        ['PDF Generation', 'ReportLab', '4.5.1', 'Invoice PDF Creation'],
        ['Environment', 'python-dotenv', '1.2.2', 'Configuration Management'],
    ]
    
    tech_table = Table(tech_data, colWidths=[1.3*inch, 1.3*inch, 1*inch, 2.4*inch])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
    ]))
    elements.append(tech_table)
    
    elements.append(PageBreak())
    
    # ============================================================
    # 2. ARCHITECTURE & DESIGN
    # ============================================================
    elements.append(Paragraph("2. ARCHITECTURE & DESIGN", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("2.1 System Architecture", heading2_style))
    elements.append(Paragraph(
        "The HMS follows a layered architecture pattern with clear separation of concerns:",
        body_style
    ))
    
    arch_items = [
        "Presentation Layer: Jinja2 templates with Tailwind CSS for responsive UI",
        "Application Layer: Flask Blueprints organizing routes by domain (medicines, patients, billing, etc.)",
        "Business Logic Layer: Route handlers with validation, date parsing, and workflow logic",
        "Data Access Layer: SQLAlchemy ORM models with relationships and cascading deletes",
        "Database Layer: SQLite (development) / PostgreSQL (production) with Flask-Migrate"
    ]
    for item in arch_items:
        elements.append(Paragraph(f"• {item}", bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("2.2 Design Patterns", heading2_style))
    
    patterns = [
        ("Blueprint Pattern", "Modular route organization using Flask Blueprints"),
        ("Repository Pattern", "SQLAlchemy models encapsulate data access"),
        ("Decorator Pattern", "RBAC decorators (@admin_required, @pharmacist_required) for authorization"),
        ("Factory Pattern", "create_app() factory for application instantiation"),
        ("Observer Pattern", "Automatic stock updates on dispense/receive via model relationships")
    ]
    
    for name, desc in patterns:
        elements.append(Paragraph(f"<b>{name}:</b> {desc}", bullet_style))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 3. DATABASE SCHEMA
    # ============================================================
    elements.append(Paragraph("3. DATABASE SCHEMA", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(
        "The database schema consists of 14 tables covering all hospital operations. "
        "Key relationships include: Users↔Roles (many-to-many), Patient→Prescriptions (1-to-many), "
        "Prescription→PrescriptionItems (1-to-many), Prescription→Dispense (1-to-many), "
        "Dispense→DispenseItems (1-to-many), Bill→BillItems/Payments (1-to-many), "
        "PurchaseOrder→PurchaseOrderItems (1-to-many), Medicine→Supplier (many-to-1).",
        body_style
    ))
    
    elements.append(Paragraph("3.1 Core Tables", heading2_style))
    
    tables = [
        ("user", "System users (doctors, pharmacists, admins, billing staff)", 
         "id, username, email, password_hash, created_at"),
        ("role", "RBAC roles", "id, name, description"),
        ("roles_users", "Many-to-many user-role association", "user_id, role_id"),
        ("patient", "Patient demographics", "id, first_name, last_name, dob, gender, phone, email, address"),
        ("medicine", "Medicine inventory", "id, name, description, batch_number, expiry_date, quantity_in_stock, unit_price, supplier_id"),
        ("supplier", "Medicine suppliers", "id, name, contact_person, phone, email, address"),
        ("prescription", "Doctor prescriptions", "id, prescription_number, patient_id, doctor_id, date_issued, status"),
        ("prescription_item", "Medications in prescription", "id, prescription_id, medicine_id, quantity, dosage_instructions"),
        ("dispense", "Pharmacy dispensing records", "id, dispense_number, prescription_id, pharmacist_id, dispense_date, total_amount"),
        ("dispense_item", "Medications dispensed", "id, dispense_id, medicine_id, quantity, unit_price, total_price"),
        ("bill", "Patient billing", "id, bill_number, patient_id, bill_date, due_date, status, subtotal, tax_amount, total_amount, amount_paid"),
        ("bill_item", "Bill line items", "id, bill_id, description, quantity, unit_price, total_price"),
        ("payment", "Payment records", "id, bill_id, payment_date, amount, payment_method, transaction_id"),
        ("purchase_order", "Supplier orders", "id, order_number, supplier_id, order_date, expected_delivery_date, status, total_amount"),
        ("purchase_order_item", "Order line items", "id, purchase_order_id, medicine_id, quantity, unit_price, total_price"),
    ]
    
    table_data = [['Table', 'Purpose', 'Key Columns']]
    for name, purpose, cols in tables:
        table_data.append([name, purpose, cols])
    
    schema_table = Table(table_data, colWidths=[1.2*inch, 2*inch, 2.8*inch])
    schema_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
    ]))
    elements.append(schema_table)
    
    elements.append(PageBreak())
    
    # ============================================================
    # 4. API ENDPOINTS REFERENCE
    # ============================================================
    elements.append(Paragraph("4. API ENDPOINTS REFERENCE", heading1_style))
    elements.append(Spacer(1, 10))
    
    # Group by domain
    api_sections = [
        ("4.1 Authentication", [
            ("POST", "/api/login", "User login with username/password, returns session"),
            ("POST", "/api/logout", "Clear session"),
            ("GET", "/api/me", "Get current user profile (requires auth)"),
        ]),
        ("4.2 Dashboard", [
            ("GET", "/api/dashboard/stats", "Basic statistics (medicines, patients, bills, low stock)"),
            ("GET", "/api/dashboard/enhanced-stats", "Extended stats (revenue, pending orders, active prescriptions, expiring soon)"),
        ]),
        ("4.3 Medicines", [
            ("GET", "/api/medicines", "List all medicines"),
            ("POST", "/api/medicines", "Create medicine (name, description, batch_number, expiry_date, quantity, unit_price, supplier_id)"),
            ("GET", "/api/medicines/<id>", "Get single medicine"),
            ("PUT", "/api/medicines/<id>", "Update medicine"),
            ("DELETE", "/api/medicines/<id>", "Delete medicine"),
        ]),
        ("4.4 Suppliers", [
            ("GET", "/api/suppliers", "List all suppliers"),
            ("POST", "/api/suppliers", "Create supplier"),
            ("PUT", "/api/suppliers/<id>", "Update supplier"),
            ("DELETE", "/api/suppliers/<id>", "Delete supplier"),
        ]),
        ("4.5 Patients", [
            ("GET", "/api/patients", "List all patients"),
            ("POST", "/api/patients", "Create patient"),
            ("GET", "/api/patients/<id>", "Get single patient"),
            ("PUT", "/api/patients/<id>", "Update patient"),
            ("DELETE", "/api/patients/<id>", "Delete patient"),
        ]),
        ("4.6 Purchase Orders", [
            ("GET", "/api/purchase-orders", "List all purchase orders"),
            ("POST", "/api/purchase-orders", "Create PO with optional items"),
            ("GET", "/api/purchase-orders/<id>", "Get PO with items"),
            ("PUT", "/api/purchase-orders/<id>", "Update PO (status='Received' triggers stock update)"),
            ("DELETE", "/api/purchase-orders/<id>", "Delete PO"),
            ("POST", "/api/purchase-orders/<id>/items", "Add item to PO"),
            ("DELETE", "/api/purchase-order-items/<id>", "Remove item from PO"),
        ]),
        ("4.7 Prescriptions", [
            ("GET", "/api/prescriptions", "List all prescriptions"),
            ("POST", "/api/prescriptions", "Create prescription with items"),
            ("GET", "/api/prescriptions/<id>", "Get prescription with items"),
            ("PUT", "/api/prescriptions/<id>", "Update prescription"),
            ("DELETE", "/api/prescriptions/<id>", "Delete prescription"),
            ("POST", "/api/prescriptions/<id>/items", "Add medication to prescription"),
            ("DELETE", "/api/prescription-items/<id>", "Remove medication"),
        ]),
        ("4.8 Dispensing", [
            ("GET", "/api/dispenses", "List all dispenses"),
            ("POST", "/api/dispenses", "Create dispense from active prescription with stock verification"),
            ("GET", "/api/dispenses/<id>", "Get dispense with items"),
            ("DELETE", "/api/dispenses/<id>", "Delete dispense (restores stock, resets prescription)"),
            ("POST", "/api/dispenses/<id>/items", "Add item to dispense"),
            ("DELETE", "/api/dispense-items/<id>", "Remove dispensed item (restores stock)"),
        ]),
        ("4.9 Billing", [
            ("GET", "/api/bills", "List all bills"),
            ("POST", "/api/bills", "Create bill"),
            ("GET", "/api/bills/<id>", "Get bill"),
            ("PUT", "/api/bills/<id>", "Update bill"),
            ("DELETE", "/api/bills/<id>", "Delete bill"),
            ("GET", "/api/bills/<id>/items", "List bill items"),
            ("POST", "/api/bills/<id>/items", "Add bill item"),
            ("DELETE", "/api/bill-items/<id>", "Remove bill item"),
            ("GET", "/api/bills/<id>/payments", "List payments"),
            ("POST", "/api/bills/<id>/payments", "Record payment (auto-updates bill status)"),
            ("DELETE", "/api/payments/<id>", "Remove payment"),
            ("GET", "/api/bills/<id>/invoice", "Download PDF invoice"),
        ]),
    ]
    
    for section_title, endpoints in api_sections:
        elements.append(Paragraph(section_title, heading2_style))
        
        ep_data = [['Method', 'Endpoint', 'Description']]
        for method, endpoint, desc in endpoints:
            ep_data.append([method, endpoint, desc])
        
        ep_table = Table(ep_data, colWidths=[0.8*inch, 2.2*inch, 3*inch])
        ep_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTNAME', (0, 1), (0, -1), 'Courier-Bold'),
            ('TEXTCOLOR', (0, 1), (0, -1), colors.HexColor('#1e3c72')),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('TOPPADDING', (0, 0), (-1, -1), 4),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
        ]))
        elements.append(ep_table)
        elements.append(Spacer(1, 8))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 5. AUTHENTICATION & RBAC
    # ============================================================
    elements.append(Paragraph("5. AUTHENTICATION & RBAC", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("5.1 Authentication Flow", heading2_style))
    elements.append(Paragraph(
        "The system uses Flask session-based authentication. On successful login, the server sets "
        "session cookies with user_id, username, and roles. Subsequent requests automatically include "
        "the session cookie for authorization checks.",
        body_style
    ))
    
    auth_steps = [
        "Client POSTs credentials to /api/login",
        "Server validates username/password using Werkzeug check_password_hash",
        "On success: session['user_id'], session['username'], session['roles'] set",
        "Server returns JSON with user_id, username, roles",
        "Client includes session cookie in subsequent requests",
        "RBAC decorators validate session and role membership"
    ]
    for i, step in enumerate(auth_steps, 1):
        elements.append(Paragraph(f"{i}. {step}", bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("5.2 Role Definitions", heading2_style))
    
    role_data = [
        ['Role', 'Permissions', 'Typical Users'],
        ['admin', 'Full system access: all CRUD, user management, system config', 'System Administrator'],
        ['pharmacist', 'Medicines CRUD, prescriptions view, dispensing CRUD, stock management', 'Pharmacy Staff'],
        ['billing', 'Patients CRUD, bills CRUD, payments CRUD, invoice generation', 'Billing Executive'],
        ['doctor', 'Patients view, prescriptions CRUD, medicines view', 'Medical Doctor'],
        ['patient', 'Own records view (future portal)', 'Patient Portal User'],
    ]
    
    role_table = Table(role_data, colWidths=[1*inch, 3*inch, 2*inch])
    role_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
    ]))
    elements.append(role_table)
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("5.3 RBAC Decorators", heading2_style))
    
    decorators = [
        "@login_required - Requires authenticated session",
        "@role_required(*roles) - Requires any of specified roles",
        "@admin_required - Shortcut for @role_required('admin')",
        "@pharmacist_required - Shortcut for @role_required('pharmacist', 'admin')",
        "@billing_required - Shortcut for @role_required('billing', 'admin')",
        "@doctor_required - Shortcut for @role_required('doctor', 'admin')",
    ]
    for dec in decorators:
        elements.append(Paragraph(f"<font face='Courier'>{dec}</font>", code_style))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 6. FRONTEND PAGES
    # ============================================================
    elements.append(Paragraph("6. FRONTEND PAGES", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(
        "The frontend uses server-side rendered Jinja2 templates with Tailwind CSS via CDN. "
        "Each management page follows a consistent pattern: data table with modal forms for "
        "create/edit operations, real-time validation, and toast notifications.",
        body_style
    ))
    
    pages = [
        ("Dashboard", "/", "Overview statistics, low-stock medicine alerts, quick navigation"),
        ("Medicines", "/medicines", "Full CRUD with supplier dropdown, stock/expiry tracking, search"),
        ("Patients", "/patients", "Patient demographics management with full CRUD"),
        ("Suppliers", "/suppliers", "Supplier contact and address management"),
        ("Billing", "/billing", "Bill creation, item management, payment recording, PDF invoice download"),
        ("Prescriptions", "/prescriptions", "Prescription management with medication items and dosage"),
        ("Dispensing", "/dispenses", "Pharmacist workflow: select prescription, dispense meds, stock auto-deduction"),
        ("Purchase Orders", "/purchase-orders", "Supplier orders with receive workflow triggering stock replenishment"),
    ]
    
    page_data = [['Page', 'URL', 'Key Features']]
    for name, url, features in pages:
        page_data.append([name, url, features])
    
    page_table = Table(page_data, colWidths=[1.5*inch, 1.5*inch, 3*inch])
    page_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
    ]))
    elements.append(page_table)
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("6.1 UI Components", heading2_style))
    ui_components = [
        "Glassmorphism Cards: Backdrop blur, semi-transparent backgrounds, subtle borders",
        "Neon Buttons: Gradient backgrounds with glow effects on hover",
        "Status Badges: Color-coded (green=active/paid, yellow=pending, red=cancelled/overdue)",
        "Modal Forms: Centered overlays with validation and keyboard accessibility",
        "Responsive Tables: Horizontal scroll on mobile, fixed headers",
        "Toast Notifications: Auto-dismissing success/error messages top-right",
    ]
    for comp in ui_components:
        elements.append(Paragraph(f"• {comp}", bullet_style))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 7. KEY WORKFLOWS
    # ============================================================
    elements.append(Paragraph("7. KEY WORKFLOWS", heading1_style))
    elements.append(Spacer(1, 10))
    
    workflows = [
        ("7.1 Prescription to Dispensing", [
            "1. Doctor creates prescription via /prescriptions with medication items",
            "2. Prescription status = 'Active'",
            "3. Pharmacist opens /dispenses, selects active prescription",
            "4. Pharmacist adds dispense items - system verifies stock availability",
            "5. On submit: medicine.quantity_in_stock reduced, prescription status → 'Dispensed'",
            "6. Dispense record created with total amount",
            "7. Bill can be generated from dispense total"
        ]),
        ("7.2 Purchase Order to Stock Replenishment", [
            "1. Staff creates purchase order via /purchase-orders with items",
            "2. PO status = 'Pending'",
            "3. When order arrives, staff updates PO status to 'Received'",
            "4. System automatically increments medicine.quantity_in_stock for each item",
            "5. PO total_amount calculated from items"
        ]),
        ("7.3 Billing & Payment Cycle", [
            "1. Create bill via /billing with patient, due date, amounts",
            "2. Add bill items (services, medications, consultations)",
            "3. Bill subtotal/tax/total calculated automatically",
            "4. Record payments via payment modal - multiple methods supported",
            "5. Bill status auto-updates: Pending → Partial → Paid",
            "6. Generate professional PDF invoice for patient/records"
        ]),
        ("7.4 Low Stock Management", [
            "1. Dashboard shows low-stock count (< 10 units)",
            "2. Medicines page highlights low-stock items",
            "3. Create purchase order for replenishment",
            "4. On receipt, stock automatically updated",
            "5. Expiry alerts shown in enhanced dashboard stats"
        ]),
    ]
    
    for title, steps in workflows:
        elements.append(Paragraph(title, heading2_style))
        for step in steps:
            elements.append(Paragraph(step, bullet_style))
        elements.append(Spacer(1, 6))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 8. PDF INVOICE GENERATION
    # ============================================================
    elements.append(Paragraph("8. PDF INVOICE GENERATION", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(
        "The system generates professional medical invoices using ReportLab. "
        "The endpoint GET /api/bills/<id>/invoice returns a downloadable PDF with:"
    , body_style))
    
    invoice_features = [
        "Hospital branded header with system name",
        "Bill metadata: invoice number, date, due date, status",
        "Patient information: name, ID, contact details",
        "Itemized table: description, quantity, unit price, line total",
        "Financial summary: subtotal, tax, total, amount paid, balance due",
        "Payment history table (if payments exist)",
        "Professional styling with hospital color scheme",
        "Generated timestamp in footer"
    ]
    for feat in invoice_features:
        elements.append(Paragraph(f"• {feat}", bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("8.1 Implementation Details", heading2_style))
    impl_details = [
        "Uses ReportLab Platypus (SimpleDocTemplate, Table, Paragraph, Spacer)",
        "In-memory BytesIO buffer - no temporary files",
        "Custom ParagraphStyles for titles, headings, body text",
        "TableStyle for professional formatting (headers, alternating rows, totals)",
        "Hex color palette matching UI theme (#1e3c72 primary)",
        "Flask send_file with as_attachment=True for download",
        "Filename format: invoice_<bill_number>.pdf"
    ]
    for detail in impl_details:
        elements.append(Paragraph(f"• {detail}", bullet_style))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 9. INSTALLATION & DEPLOYMENT
    # ============================================================
    elements.append(Paragraph("9. INSTALLATION & DEPLOYMENT", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("9.1 Prerequisites", heading2_style))
    prereqs = [
        "Python 3.11+",
        "PostgreSQL 15+ (production) or SQLite (development)",
        "Redis (optional, for session scaling)",
        "Docker & Docker Compose (containerized deployment)"
    ]
    for p in prereqs:
        elements.append(Paragraph(f"• {p}", bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("9.2 Local Development Setup", heading2_style))
    
    setup_steps = [
        "1. Clone repository and navigate to backend/",
        "2. Create virtual environment: python -m venv venv",
        "3. Activate: source venv/bin/activate (Linux/Mac) or venv\\Scripts\\activate (Windows)",
        "4. Install dependencies: pip install -r requirements.txt",
        "5. Configure .env with SECRET_KEY, DATABASE_URL",
        "6. Initialize database: python -c \"from app import create_app, db; app=create_app(); app.app_context().push(); db.create_all()\"",
        "7. Seed sample data: python seed_data.py",
        "8. Run server: python run.py (starts on http://localhost:5000)",
        "9. Default login: admin/admin123, pharmacist/pharma123"
    ]
    for step in setup_steps:
        elements.append(Paragraph(step, bullet_style))
    
    elements.append(Spacer(1, 10))
    elements.append(Paragraph("9.3 Environment Variables", heading2_style))
    
    env_data = [
        ['Variable', 'Required', 'Default', 'Description'],
        ['SECRET_KEY', 'Yes', 'dev-secret-key', 'Flask session signing key'],
        ['DATABASE_URL', 'No', 'sqlite:///app.db', 'SQLAlchemy database URI'],
        ['FLASK_ENV', 'No', 'development', 'Flask environment'],
    ]
    
    env_table = Table(env_data, colWidths=[1.5*inch, 0.8*inch, 1.5*inch, 2.2*inch])
    env_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
    ]))
    elements.append(env_table)
    
    elements.append(PageBreak())
    
    # ============================================================
    # 10. TESTING & VALIDATION
    # ============================================================
    elements.append(Paragraph("10. TESTING & VALIDATION", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph("10.1 Manual Testing Checklist", heading2_style))
    
    tests = [
        ("Authentication", [
            "Admin login with admin/admin123",
            "Pharmacist login with pharmacist/pharma123",
            "Invalid credentials rejected",
            "Session persistence across requests",
            "Logout clears session"
        ]),
        ("Medicine Management", [
            "Create medicine with all fields including expiry date",
            "Edit medicine - verify date parsing works",
            "Delete medicine",
            "Low stock indicator on dashboard (< 10)",
            "Expiry date validation"
        ]),
        ("Purchase Order Workflow", [
            "Create PO with multiple items",
            "Verify PO total calculates correctly",
            "Receive PO - verify medicine stock increments",
            "Verify PO status updates to 'Received'"
        ]),
        ("Prescription & Dispensing", [
            "Create prescription with medications",
            "Verify prescription status = 'Active'",
            "Dispense from prescription - verify stock decrements",
            "Verify prescription status → 'Dispensed'",
            "Attempt over-dispense - verify rejection"
        ]),
        ("Billing & Invoicing", [
            "Create bill with patient, items, tax",
            "Add/edit/delete bill items",
            "Record multiple payments",
            "Verify bill status: Pending → Partial → Paid",
            "Download PDF invoice - verify content",
            "Verify invoice includes payments table"
        ]),
        ("RBAC", [
            "Verify role-based access (test with different users)",
            "API endpoints return 401/403 appropriately",
            "Frontend navigation respects roles"
        ]),
    ]
    
    for category, items in tests:
        elements.append(Paragraph(f"<b>{category}</b>", heading3_style))
        for item in items:
            elements.append(Paragraph(f"☐ {item}", bullet_style))
        elements.append(Spacer(1, 4))
    
    elements.append(PageBreak())
    
    # ============================================================
    # 11. API QUICK REFERENCE
    # ============================================================
    elements.append(Paragraph("11. API QUICK REFERENCE", heading1_style))
    elements.append(Spacer(1, 10))
    
    elements.append(Paragraph(
        "Complete endpoint summary for quick lookup. All endpoints require authentication "
        "unless noted. Date formats: YYYY-MM-DD for dates, ISO 8601 for datetimes.",
        body_style
    ))
    
    quick_ref = [
        ("Authentication", [
            ("POST", "/api/login", "Public - Login"),
            ("POST", "/api/logout", "Auth - Logout"),
            ("GET", "/api/me", "Auth - Current user"),
        ]),
        ("Dashboard", [
            ("GET", "/api/dashboard/stats", "Auth - Basic stats"),
            ("GET", "/api/dashboard/enhanced-stats", "Auth - Extended stats"),
        ]),
        ("Medicines", [
            ("GET", "/api/medicines", "Auth - List"),
            ("POST", "/api/medicines", "Pharmacist/Admin - Create"),
            ("GET", "/api/medicines/<id>", "Auth - Get one"),
            ("PUT", "/api/medicines/<id>", "Pharmacist/Admin - Update"),
            ("DELETE", "/api/medicines/<id>", "Admin - Delete"),
        ]),
        ("Suppliers", [
            ("GET", "/api/suppliers", "Auth - List"),
            ("POST", "/api/suppliers", "Admin - Create"),
            ("PUT", "/api/suppliers/<id>", "Admin - Update"),
            ("DELETE", "/api/suppliers/<id>", "Admin - Delete"),
        ]),
        ("Patients", [
            ("GET", "/api/patients", "Auth - List"),
            ("POST", "/api/patients", "Billing/Admin - Create"),
            ("GET", "/api/patients/<id>", "Auth - Get one"),
            ("PUT", "/api/patients/<id>", "Billing/Admin - Update"),
            ("DELETE", "/api/patients/<id>", "Admin - Delete"),
        ]),
        ("Purchase Orders", [
            ("GET", "/api/purchase-orders", "Auth - List"),
            ("POST", "/api/purchase-orders", "Admin - Create"),
            ("GET", "/api/purchase-orders/<id>", "Auth - Get with items"),
            ("PUT", "/api/purchase-orders/<id>", "Admin - Update (receive)"),
            ("DELETE", "/api/purchase-orders/<id>", "Admin - Delete"),
            ("POST", "/api/purchase-orders/<id>/items", "Admin - Add item"),
            ("DELETE", "/api/purchase-order-items/<id>", "Admin - Remove item"),
        ]),
        ("Prescriptions", [
            ("GET", "/api/prescriptions", "Auth - List"),
            ("POST", "/api/prescriptions", "Doctor/Admin - Create"),
            ("GET", "/api/prescriptions/<id>", "Auth - Get with items"),
            ("PUT", "/api/prescriptions/<id>", "Doctor/Admin - Update"),
            ("DELETE", "/api/prescriptions/<id>", "Admin - Delete"),
            ("POST", "/api/prescriptions/<id>/items", "Doctor/Admin - Add med"),
            ("DELETE", "/api/prescription-items/<id>", "Doctor/Admin - Remove med"),
        ]),
        ("Dispensing", [
            ("GET", "/api/dispenses", "Auth - List"),
            ("POST", "/api/dispenses", "Pharmacist/Admin - Create"),
            ("GET", "/api/dispenses/<id>", "Auth - Get with items"),
            ("DELETE", "/api/dispenses/<id>", "Pharmacist/Admin - Delete"),
            ("POST", "/api/dispenses/<id>/items", "Pharmacist/Admin - Add item"),
            ("DELETE", "/api/dispense-items/<id>", "Pharmacist/Admin - Remove"),
        ]),
        ("Billing", [
            ("GET", "/api/bills", "Auth - List"),
            ("POST", "/api/bills", "Billing/Admin - Create"),
            ("GET", "/api/bills/<id>", "Auth - Get one"),
            ("PUT", "/api/bills/<id>", "Billing/Admin - Update"),
            ("DELETE", "/api/bills/<id>", "Admin - Delete"),
            ("GET", "/api/bills/<id>/items", "Auth - List items"),
            ("POST", "/api/bills/<id>/items", "Billing/Admin - Add item"),
            ("DELETE", "/api/bill-items/<id>", "Billing/Admin - Remove item"),
            ("GET", "/api/bills/<id>/payments", "Auth - List payments"),
            ("POST", "/api/bills/<id>/payments", "Billing/Admin - Record payment"),
            ("DELETE", "/api/payments/<id>", "Billing/Admin - Remove payment"),
            ("GET", "/api/bills/<id>/invoice", "Auth - Download PDF"),
        ]),
    ]
    
    for category, endpoints in quick_ref:
        elements.append(Paragraph(category, heading3_style))
        ep_data = [['Method', 'Endpoint', 'Access']]
        for method, endpoint, access in endpoints:
            ep_data.append([method, endpoint, access])
        
        ep_table = Table(ep_data, colWidths=[0.8*inch, 2.8*inch, 2.4*inch])
        ep_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5f8a')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTNAME', (0, 1), (0, -1), 'Courier-Bold'),
            ('TEXTCOLOR', (0, 1), (0, -1), colors.HexColor('#1e3c72')),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 3),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')]),
        ]))
        elements.append(ep_table)
        elements.append(Spacer(1, 6))
    
    # Footer note
    elements.append(Spacer(1, 30))
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#999999'),
        alignment=TA_CENTER
    )
    elements.append(Paragraph(
        f"Hospital Management System Documentation v1.0 | Generated {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | "
        "Built with Flask, SQLAlchemy, ReportLab, and Tailwind CSS",
        footer_style
    ))
    
    # Build PDF
    doc.build(elements)
    print(f"Documentation generated: {output_path}")
    return output_path

if __name__ == '__main__':
    generate_documentation()