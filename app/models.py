from . import db
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

# Association table for many-to-many relationship between User and Role
roles_users = db.Table('roles_users',
    db.Column('user_id', db.Integer(), db.ForeignKey('user.id')),
    db.Column('role_id', db.Integer(), db.ForeignKey('role.id'))
)

class Role(db.Model):
    __tablename__ = 'role'
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))

    def __repr__(self):
        return f'<Role {self.name}>'

class User(db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    roles = db.relationship('Role', secondary=roles_users,
                            backref=db.backref('users', lazy='dynamic'))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def has_role(self, role_name):
        return any(role.name == role_name for role in self.roles)

    def __repr__(self):
        return f'<User {self.username}>'

class Medicine(db.Model):
    __tablename__ = 'medicine'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    batch_number = db.Column(db.String(50))
    expiry_date = db.Column(db.Date)
    quantity_in_stock = db.Column(db.Integer, default=0)
    unit_price = db.Column(db.Float)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    supplier = db.relationship('Supplier', backref=db.backref('medicines', lazy=True))

    def __repr__(self):
        return f'<Medicine {self.name}>'

class Supplier(db.Model):
    __tablename__ = 'supplier'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    contact_person = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.Text)

    def __repr__(self):
        return f'<Supplier {self.name}>'

class PurchaseOrder(db.Model):
    __tablename__ = 'purchase_order'
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(50), unique=True)
    supplier_id = db.Column(db.Integer, db.ForeignKey('supplier.id'))
    order_date = db.Column(db.DateTime, default=datetime.utcnow)
    expected_delivery_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='Pending')  # Pending, Received, Cancelled
    total_amount = db.Column(db.Float)

    supplier = db.relationship('Supplier', backref=db.backref('purchase_orders', lazy=True))
    items = db.relationship('PurchaseOrderItem', backref='purchase_order', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<PurchaseOrder {self.order_number}>'

class PurchaseOrderItem(db.Model):
    __tablename__ = 'purchase_order_item'
    id = db.Column(db.Integer, primary_key=True)
    purchase_order_id = db.Column(db.Integer, db.ForeignKey('purchase_order.id'))
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicine.id'))
    quantity = db.Column(db.Integer)
    unit_price = db.Column(db.Float)
    total_price = db.Column(db.Float)

    medicine = db.relationship('Medicine', backref=db.backref('purchase_order_items', lazy=True))

    def __repr__(self):
        return f'<PurchaseOrderItem {self.id}>'

class Prescription(db.Model):
    __tablename__ = 'prescription'
    id = db.Column(db.Integer, primary_key=True)
    prescription_number = db.Column(db.String(50), unique=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    doctor_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # Assuming doctor is a User
    date_issued = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='Active')  # Active, Dispensed, Cancelled

    patient = db.relationship('Patient', backref=db.backref('prescriptions', lazy=True))
    doctor = db.relationship('User', foreign_keys=[doctor_id], backref=db.backref('prescriptions_written', lazy=True))
    items = db.relationship('PrescriptionItem', backref='prescription', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Prescription {self.prescription_number}>'

class PrescriptionItem(db.Model):
    __tablename__ = 'prescription_item'
    id = db.Column(db.Integer, primary_key=True)
    prescription_id = db.Column(db.Integer, db.ForeignKey('prescription.id'))
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicine.id'))
    quantity = db.Column(db.Integer)
    dosage_instructions = db.Column(db.String(200))

    medicine = db.relationship('Medicine', backref=db.backref('prescription_items', lazy=True))

    def __repr__(self):
        return f'<PrescriptionItem {self.id}>'

class Dispense(db.Model):
    __tablename__ = 'dispense'
    id = db.Column(db.Integer, primary_key=True)
    dispense_number = db.Column(db.String(50), unique=True)
    prescription_id = db.Column(db.Integer, db.ForeignKey('prescription.id'))
    pharmacist_id = db.Column(db.Integer, db.ForeignKey('user.id'))  # Pharmacist is a User
    dispense_date = db.Column(db.DateTime, default=datetime.utcnow)
    total_amount = db.Column(db.Float)

    prescription = db.relationship('Prescription', backref=db.backref('dispenses', lazy=True))
    pharmacist = db.relationship('User', foreign_keys=[pharmacist_id], backref=db.backref('dispenses_made', lazy=True))
    items = db.relationship('DispenseItem', backref='dispense', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Dispense {self.dispense_number}>'

class DispenseItem(db.Model):
    __tablename__ = 'dispense_item'
    id = db.Column(db.Integer, primary_key=True)
    dispense_id = db.Column(db.Integer, db.ForeignKey('dispense.id'))
    medicine_id = db.Column(db.Integer, db.ForeignKey('medicine.id'))
    quantity = db.Column(db.Integer)
    unit_price = db.Column(db.Float)
    total_price = db.Column(db.Float)

    medicine = db.relationship('Medicine', backref=db.backref('dispense_items', lazy=True))

    def __repr__(self):
        return f'<DispenseItem {self.id}>'

class Patient(db.Model):
    __tablename__ = 'patient'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.String(10))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    address = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Patient {self.first_name} {self.last_name}>'

class Bill(db.Model):
    __tablename__ = 'bill'
    id = db.Column(db.Integer, primary_key=True)
    bill_number = db.Column(db.String(50), unique=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'))
    bill_date = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='Pending')  # Pending, Paid, Overdue, Cancelled
    subtotal = db.Column(db.Float)
    tax_amount = db.Column(db.Float)
    total_amount = db.Column(db.Float)
    amount_paid = db.Column(db.Float, default=0.0)

    patient = db.relationship('Patient', backref=db.backref('bills', lazy=True))
    items = db.relationship('BillItem', backref='bill', lazy=True, cascade='all, delete-orphan')
    payments = db.relationship('Payment', backref='bill', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Bill {self.bill_number}>'

class BillItem(db.Model):
    __tablename__ = 'bill_item'
    id = db.Column(db.Integer, primary_key=True)
    bill_id = db.Column(db.Integer, db.ForeignKey('bill.id'))
    description = db.Column(db.String(200))
    quantity = db.Column(db.Integer)
    unit_price = db.Column(db.Float)
    total_price = db.Column(db.Float)

    def __repr__(self):
        return f'<BillItem {self.id}>'

class Payment(db.Model):
    __tablename__ = 'payment'
    id = db.Column(db.Integer, primary_key=True)
    bill_id = db.Column(db.Integer, db.ForeignKey('bill.id'))
    payment_date = db.Column(db.DateTime, default=datetime.utcnow)
    amount = db.Column(db.Float)
    payment_method = db.Column(db.String(50))  # Cash, Card, Insurance, etc.
    transaction_id = db.Column(db.String(100))

    def __repr__(self):
        return f'<Payment {self.id}>'