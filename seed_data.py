from app import create_app, db
from app.models import User, Role, Medicine, Supplier, Patient
from datetime import date

def create_sample_data():
    app = create_app()
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Create roles if they don't exist
        roles_data = [
            {'name': 'admin', 'description': 'System Administrator'},
            {'name': 'pharmacist', 'description': 'Pharmacy Staff'},
            {'name': 'billing', 'description': 'Billing Executive'},
            {'name': 'doctor', 'description': 'Doctor'},
            {'name': 'patient', 'description': 'Patient Portal User'}
        ]
        
        for role_data in roles_data:
            if not Role.query.filter_by(name=role_data['name']).first():
                role = Role(**role_data)
                db.session.add(role)
        
        db.session.commit()
        print("Roles created successfully!")
        
        # Create sample users if they don't exist
        if not User.query.filter_by(username='admin').first():
            admin_user = User(
                username='admin',
                email='admin@hospital.com',
            )
            admin_user.set_password('admin123')
            admin_role = Role.query.filter_by(name='admin').first()
            if admin_role:
                admin_user.roles.append(admin_role)
            db.session.add(admin_user)
        
        if not User.query.filter_by(username='pharmacist').first():
            pharmacist_user = User(
                username='pharmacist',
                email='pharmacist@hospital.com',
            )
            pharmacist_user.set_password('pharma123')
            pharmacist_role = Role.query.filter_by(name='pharmacist').first()
            if pharmacist_role:
                pharmacist_user.roles.append(pharmacist_role)
            db.session.add(pharmacist_user)
        
        # Create sample suppliers
        if Supplier.query.count() == 0:
            suppliers = [
                Supplier(name='MediSupply Inc.', contact_person='John Doe', phone='555-0101', email='info@medisupply.com', address='123 Medical Ave, Health City'),
                Supplier(name='PharmaCorp Ltd.', contact_person='Jane Smith', phone='555-0102', email='contact@pharmacorp.com', address='456 Pharma St, Med Town'),
                Supplier(name='Global Med Distributors', contact_person='Bob Johnson', phone='555-0103', email='info@gmd.com', address='789 Global Blvd, Wellness City')
            ]
            for supplier in suppliers:
                db.session.add(supplier)
            db.session.commit()
            print("Sample suppliers created!")
        
        # Create sample medicines
        if Medicine.query.count() == 0:
            # Get supplier IDs
            supplier1 = Supplier.query.filter_by(name='MediSupply Inc.').first()
            supplier2 = Supplier.query.filter_by(name='PharmaCorp Ltd.').first()
            
            medicines = [
                Medicine(name='Paracetamol 500mg', description='Pain reliever and fever reducer', batch_number='PAR001', expiry_date=date(2025, 12, 31), quantity_in_stock=150, unit_price=0.50, supplier_id=supplier1.id if supplier1 else 1),
                Medicine(name='Amoxicillin 250mg', description='Antibiotic for bacterial infections', batch_number='AMX002', expiry_date=date(2025, 6, 30), quantity_in_stock=80, unit_price=1.20, supplier_id=supplier2.id if supplier2 else 1),
                Medicine(name='Atorvastatin 10mg', description='Cholesterol lowering medication', batch_number='ATO003', expiry_date=date(2026, 3, 15), quantity_in_stock=45, unit_price=2.50, supplier_id=supplier1.id if supplier1 else 1),
                Medicine(name='Omeprazole 20mg', description='Acid reflux treatment', batch_number='OME004', expiry_date=date(2025, 9, 30), quantity_in_stock=120, unit_price=0.80, supplier_id=supplier2.id if supplier2 else 1),
                Medicine(name='Insulin Glargine 100IU/ml', description='Long-acting insulin for diabetes', batch_number='INS005', expiry_date=date(2025, 11, 30), quantity_in_stock=25, unit_price=15.00, supplier_id=supplier1.id if supplier1 else 1)
            ]
            for medicine in medicines:
                db.session.add(medicine)
            db.session.commit()
            print("Sample medicines created!")
        
        # Create sample patients
        if Patient.query.count() == 0:
            patients = [
                Patient(first_name='John', last_name='Doe', date_of_birth=date(1980, 5, 15), gender='Male', phone='555-0100', email='john.doe@email.com', address='123 Main St, Anytown'),
                Patient(first_name='Jane', last_name='Smith', date_of_birth=date(1992, 8, 22), gender='Female', phone='555-0101', email='jane.smith@email.com', address='456 Oak Ave, Somewhere'),
                Patient(first_name='Robert', last_name='Johnson', date_of_birth=date(1975, 12, 3), gender='Male', phone='555-0102', email='robert.j@email.com', address='789 Pine Rd, Elsewhere')
            ]
            for patient in patients:
                db.session.add(patient)
            db.session.commit()
            print("Sample patients created!")
        
        print("Sample data created successfully!")

if __name__ == '__main__':
    create_sample_data()
