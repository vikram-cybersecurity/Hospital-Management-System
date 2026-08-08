from flask import Blueprint, jsonify, request, render_template, session, g
from app import db
from app.models import Medicine, Supplier, PurchaseOrder, PurchaseOrderItem, Prescription, PrescriptionItem, Dispense, DispenseItem, Patient, Bill, BillItem, Payment, User, Role
from datetime import datetime, date
import json
from functools import wraps

main = Blueprint('main', __name__)

# RBAC Decorators
def login_required(f):
    """Decorator to require user login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'message': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

def role_required(*allowed_roles):
    """Decorator to require specific role(s)"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return jsonify({'message': 'Authentication required'}), 401
            
            user = User.query.get(session['user_id'])
            if not user:
                return jsonify({'message': 'User not found'}), 401
            
            user_roles = [role.name for role in user.roles]
            if not any(role in user_roles for role in allowed_roles):
                return jsonify({'message': 'Insufficient permissions'}), 403
            
            g.current_user = user
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def admin_required(f):
    """Decorator to require admin role"""
    return role_required('admin')(f)

def pharmacist_required(f):
    """Decorator to require pharmacist role"""
    return role_required('pharmacist', 'admin')(f)

def billing_required(f):
    """Decorator to require billing role"""
    return role_required('billing', 'admin')(f)

def doctor_required(f):
    """Decorator to require doctor role"""
    return role_required('doctor', 'admin')(f)

# Helper function to serialize model objects
def serialize_model(obj):
    """Convert SQLAlchemy model object to dictionary."""
    if hasattr(obj, '__table__'):
        return {c.name: getattr(obj, c.name) for c in obj.__table__.columns}
    return obj

# Dashboard page
@main.route('/')
def index():
    return render_template('dashboard.html')

@main.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

# Medicine management page
@main.route('/medicines')
def manage_medicines():
    return render_template('medicine.html')


# Patient management page
@main.route('/patients')
def manage_patients():
    return render_template('patients.html')


# Supplier management page
@main.route('/suppliers')
def manage_suppliers():
    return render_template('suppliers.html')


# Billing management page
@main.route('/billing')
def manage_billing():
    return render_template('billing.html')


# Prescription management page
@main.route('/prescriptions')
def manage_prescriptions():
    return render_template('prescriptions.html')


# Dispensing management page
@main.route('/dispenses')
def manage_dispenses():
    return render_template('dispenses.html')


# Purchase Orders management page
@main.route('/purchase-orders')
def manage_purchase_orders():
    return render_template('purchase_orders.html')


# Medicine APIs
@main.route('/api/medicines', methods=['GET'])
def get_medicines():
    medicines = Medicine.query.all()
    return jsonify([serialize_model(m) for m in medicines])

@main.route('/api/medicines', methods=['POST'])
def create_medicine():
    data = request.get_json()
    
    # Parse date if provided
    expiry_date = data.get('expiry_date')
    if expiry_date:
        if isinstance(expiry_date, str):
            try:
                expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
            except ValueError:
                try:
                    expiry_date = datetime.fromisoformat(expiry_date).date()
                except ValueError:
                    return jsonify({'message': 'Invalid date format. Use YYYY-MM-DD'}), 400
        elif isinstance(expiry_date, datetime):
            expiry_date = expiry_date.date()
    
    medicine = Medicine(
        name=data['name'],
        description=data.get('description'),
        batch_number=data.get('batch_number'),
        expiry_date=expiry_date,
        quantity_in_stock=data.get('quantity_in_stock', 0),
        unit_price=data.get('unit_price'),
        supplier_id=data.get('supplier_id')
    )
    db.session.add(medicine)
    db.session.commit()
    return jsonify(serialize_model(medicine)), 201

@main.route('/api/medicines/<int:id>', methods=['GET'])
def get_medicine(id):
    medicine = Medicine.query.get_or_404(id)
    return jsonify(serialize_model(medicine))

@main.route('/api/medicines/<int:id>', methods=['PUT'])
def update_medicine(id):
    medicine = Medicine.query.get_or_404(id)
    data = request.get_json()
    
    # Parse date if provided
    if 'expiry_date' in data:
        expiry_date = data['expiry_date']
        if expiry_date:
            if isinstance(expiry_date, str):
                try:
                    expiry_date = datetime.strptime(expiry_date, '%Y-%m-%d').date()
                except ValueError:
                    try:
                        expiry_date = datetime.fromisoformat(expiry_date).date()
                    except ValueError:
                        return jsonify({'message': 'Invalid date format. Use YYYY-MM-DD'}), 400
            elif isinstance(expiry_date, datetime):
                expiry_date = expiry_date.date()
            data['expiry_date'] = expiry_date
        else:
            data['expiry_date'] = None
    
    for key, value in data.items():
        if hasattr(medicine, key):
            setattr(medicine, key, value)
    db.session.commit()
    return jsonify(serialize_model(medicine))

@main.route('/api/medicines/<int:id>', methods=['DELETE'])
def delete_medicine(id):
    medicine = Medicine.query.get_or_404(id)
    db.session.delete(medicine)
    db.session.commit()
    return '', 204

# Supplier APIs
@main.route('/api/suppliers', methods=['GET'])
def get_suppliers():
    suppliers = Supplier.query.all()
    return jsonify([serialize_model(s) for s in suppliers])

@main.route('/api/suppliers', methods=['POST'])
def create_supplier():
    data = request.get_json()
    supplier = Supplier(
        name=data['name'],
        contact_person=data.get('contact_person'),
        phone=data.get('phone'),
        email=data.get('email'),
        address=data.get('address')
    )
    db.session.add(supplier)
    db.session.commit()
    return jsonify(serialize_model(supplier)), 201

# Patient APIs
@main.route('/api/patients', methods=['GET'])
def get_patients():
    patients = Patient.query.all()
    return jsonify([serialize_model(p) for p in patients])

@main.route('/api/patients', methods=['POST'])
def create_patient():
    data = request.get_json()
    patient = Patient(
        first_name=data['first_name'],
        last_name=data['last_name'],
        date_of_birth=data.get('date_of_birth'),
        gender=data.get('gender'),
        phone=data.get('phone'),
        email=data.get('email'),
        address=data.get('address')
    )
    db.session.add(patient)
    db.session.commit()
    return jsonify(serialize_model(patient)), 201


@main.route('/api/patients/<int:id>', methods=['GET'])
def get_patient(id):
    patient = Patient.query.get_or_404(id)
    return jsonify(serialize_model(patient))


@main.route('/api/patients/<int:id>', methods=['PUT'])
def update_patient(id):
    patient = Patient.query.get_or_404(id)
    data = request.get_json()
    
    # Parse date_of_birth if provided
    if 'date_of_birth' in data and data['date_of_birth'] and isinstance(data['date_of_birth'], str):
        try:
            data['date_of_birth'] = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'message': 'Invalid date_of_birth format. Use YYYY-MM-DD'}), 400
    
    for key, value in data.items():
        if hasattr(patient, key):
            setattr(patient, key, value)
    db.session.commit()
    return jsonify(serialize_model(patient))


@main.route('/api/patients/<int:id>', methods=['DELETE'])
def delete_patient(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    return '', 204


@main.route('/api/bills', methods=['GET'])
def get_bills():
    bills = Bill.query.all()
    return jsonify([serialize_model(b) for b in bills])

@main.route('/api/bills', methods=['POST'])
def create_bill():
    data = request.get_json()
    
    # Parse due_date if provided
    due_date = data.get('due_date')
    if due_date and isinstance(due_date, str):
        try:
            due_date = datetime.strptime(due_date, '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'message': 'Invalid due_date format. Use YYYY-MM-DD'}), 400
    
    bill = Bill(
        bill_number=data['bill_number'],
        patient_id=data['patient_id'],
        due_date=due_date,
        status=data.get('status', 'Pending'),
        subtotal=data.get('subtotal', 0.0),
        tax_amount=data.get('tax_amount', 0.0),
        total_amount=data.get('total_amount', 0.0),
        amount_paid=data.get('amount_paid', 0.0)
    )
    db.session.add(bill)
    db.session.commit()
    return jsonify(serialize_model(bill)), 201

@main.route('/api/bills/<int:id>', methods=['GET'])
def get_bill(id):
    bill = Bill.query.get_or_404(id)
    return jsonify(serialize_model(bill))

# User and Role APIs (for RBAC)
@main.route('/api/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([serialize_model(u) for u in users])

@main.route('/api/roles', methods=['GET'])
def get_roles():
    roles = Role.query.all()
    return jsonify([serialize_model(r) for r in roles])

# Authentication (simplified - in production use proper auth)
@main.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()
    if user and user.check_password(data['password']):
        # Set session
        session['user_id'] = user.id
        session['username'] = user.username
        user_roles = [role.name for role in user.roles]
        session['roles'] = user_roles
        return jsonify({'message': 'Login successful', 'user_id': user.id, 'username': user.username, 'roles': user_roles})
    return jsonify({'message': 'Invalid credentials'}), 401


@main.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logged out successfully'})


@main.route('/api/me', methods=['GET'])
@login_required
def get_current_user():
    user = User.query.get(session['user_id'])
    if not user:
        return jsonify({'message': 'User not found'}), 404
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'roles': [role.name for role in user.roles]
    })


# Dashboard statistics
@main.route('/api/dashboard/stats', methods=['GET'])
def dashboard_stats():
    stats = {
        'total_medicines': Medicine.query.count(),
        'total_suppliers': Supplier.query.count(),
        'total_patients': Patient.query.count(),
        'total_bills': Bill.query.count(),
        'low_stock_medicines': Medicine.query.filter(Medicine.quantity_in_stock < 10).count()
    }
    return jsonify(stats)


# Purchase Order APIs
@main.route('/api/purchase-orders', methods=['GET'])
def get_purchase_orders():
    orders = PurchaseOrder.query.all()
    return jsonify([serialize_model(o) for o in orders])


@main.route('/api/purchase-orders', methods=['POST'])
def create_purchase_order():
    data = request.get_json()
    
    # Parse dates
    order_date = data.get('order_date')
    if order_date and isinstance(order_date, str):
        try:
            order_date = datetime.fromisoformat(order_date)
        except ValueError:
            return jsonify({'message': 'Invalid order_date format. Use ISO format'}), 400
    
    expected_delivery_date = data.get('expected_delivery_date')
    if expected_delivery_date and isinstance(expected_delivery_date, str):
        try:
            expected_delivery_date = datetime.strptime(expected_delivery_date, '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'message': 'Invalid expected_delivery_date format. Use YYYY-MM-DD'}), 400
    
    order = PurchaseOrder(
        order_number=data['order_number'],
        supplier_id=data['supplier_id'],
        order_date=order_date,
        expected_delivery_date=expected_delivery_date,
        status=data.get('status', 'Pending'),
        total_amount=data.get('total_amount', 0.0)
    )
    db.session.add(order)
    db.session.commit()
    
    # Add items if provided
    items = data.get('items', [])
    for item_data in items:
        item = PurchaseOrderItem(
            purchase_order_id=order.id,
            medicine_id=item_data['medicine_id'],
            quantity=item_data['quantity'],
            unit_price=item_data['unit_price'],
            total_price=item_data['quantity'] * item_data['unit_price']
        )
        db.session.add(item)
        # Update order total
        order.total_amount += item.total_price
    
    db.session.commit()
    return jsonify(serialize_model(order)), 201


@main.route('/api/purchase-orders/<int:id>', methods=['GET'])
def get_purchase_order(id):
    order = PurchaseOrder.query.get_or_404(id)
    result = serialize_model(order)
    result['items'] = [serialize_model(item) for item in order.items]
    return jsonify(result)


@main.route('/api/purchase-orders/<int:id>', methods=['PUT'])
def update_purchase_order(id):
    order = PurchaseOrder.query.get_or_404(id)
    data = request.get_json()
    
    if 'status' in data and data['status'] == 'Received':
        # When order is received, update medicine stock
        for item in order.items:
            medicine = Medicine.query.get(item.medicine_id)
            if medicine:
                medicine.quantity_in_stock += item.quantity
    
    for key, value in data.items():
        if hasattr(order, key):
            if key in ['order_date', 'expected_delivery_date'] and value and isinstance(value, str):
                if key == 'order_date':
                    value = datetime.fromisoformat(value)
                else:
                    value = datetime.strptime(value, '%Y-%m-%d').date()
            setattr(order, key, value)
    db.session.commit()
    return jsonify(serialize_model(order))


@main.route('/api/purchase-orders/<int:id>', methods=['DELETE'])
def delete_purchase_order(id):
    order = PurchaseOrder.query.get_or_404(id)
    db.session.delete(order)
    db.session.commit()
    return '', 204


# Purchase Order Item APIs
@main.route('/api/purchase-orders/<int:order_id>/items', methods=['POST'])
def add_purchase_order_item(order_id):
    order = PurchaseOrder.query.get_or_404(order_id)
    data = request.get_json()
    item = PurchaseOrderItem(
        purchase_order_id=order_id,
        medicine_id=data['medicine_id'],
        quantity=data['quantity'],
        unit_price=data['unit_price'],
        total_price=data['quantity'] * data['unit_price']
    )
    db.session.add(item)
    order.total_amount += item.total_price
    db.session.commit()
    return jsonify(serialize_model(item)), 201


@main.route('/api/purchase-order-items/<int:id>', methods=['DELETE'])
def delete_purchase_order_item(id):
    item = PurchaseOrderItem.query.get_or_404(id)
    order = item.purchase_order
    order.total_amount -= item.total_price
    db.session.delete(item)
    db.session.commit()
    return '', 204


# Prescription APIs
@main.route('/api/prescriptions', methods=['GET'])
def get_prescriptions():
    prescriptions = Prescription.query.all()
    return jsonify([serialize_model(p) for p in prescriptions])


@main.route('/api/prescriptions', methods=['POST'])
def create_prescription():
    data = request.get_json()
    
    # Parse date
    date_issued = data.get('date_issued')
    if date_issued and isinstance(date_issued, str):
        try:
            date_issued = datetime.fromisoformat(date_issued)
        except ValueError:
            return jsonify({'message': 'Invalid date_issued format. Use ISO format'}), 400
    
    prescription = Prescription(
        prescription_number=data['prescription_number'],
        patient_id=data['patient_id'],
        doctor_id=data['doctor_id'],
        date_issued=date_issued,
        status=data.get('status', 'Active')
    )
    db.session.add(prescription)
    db.session.commit()
    
    # Add items
    items = data.get('items', [])
    for item_data in items:
        item = PrescriptionItem(
            prescription_id=prescription.id,
            medicine_id=item_data['medicine_id'],
            quantity=item_data['quantity'],
            dosage_instructions=item_data.get('dosage_instructions')
        )
        db.session.add(item)
    
    db.session.commit()
    return jsonify(serialize_model(prescription)), 201


@main.route('/api/prescriptions/<int:id>', methods=['GET'])
def get_prescription(id):
    prescription = Prescription.query.get_or_404(id)
    result = serialize_model(prescription)
    result['items'] = [serialize_model(item) for item in prescription.items]
    return jsonify(result)


@main.route('/api/prescriptions/<int:id>', methods=['PUT'])
def update_prescription(id):
    prescription = Prescription.query.get_or_404(id)
    data = request.get_json()
    
    for key, value in data.items():
        if hasattr(prescription, key):
            if key == 'date_issued' and value and isinstance(value, str):
                value = datetime.fromisoformat(value)
            setattr(prescription, key, value)
    db.session.commit()
    return jsonify(serialize_model(prescription))


@main.route('/api/prescriptions/<int:id>', methods=['DELETE'])
def delete_prescription(id):
    prescription = Prescription.query.get_or_404(id)
    db.session.delete(prescription)
    db.session.commit()
    return '', 204


# Prescription Item APIs
@main.route('/api/prescriptions/<int:prescription_id>/items', methods=['POST'])
def add_prescription_item(prescription_id):
    prescription = Prescription.query.get_or_404(prescription_id)
    data = request.get_json()
    item = PrescriptionItem(
        prescription_id=prescription_id,
        medicine_id=data['medicine_id'],
        quantity=data['quantity'],
        dosage_instructions=data.get('dosage_instructions')
    )
    db.session.add(item)
    db.session.commit()
    return jsonify(serialize_model(item)), 201


@main.route('/api/prescription-items/<int:id>', methods=['DELETE'])
def delete_prescription_item(id):
    item = PrescriptionItem.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return '', 204


# Dispense APIs
@main.route('/api/dispenses', methods=['GET'])
def get_dispenses():
    dispenses = Dispense.query.all()
    return jsonify([serialize_model(d) for d in dispenses])


@main.route('/api/dispenses', methods=['POST'])
def create_dispense():
    data = request.get_json()
    
    # Parse date
    dispense_date = data.get('dispense_date')
    if dispense_date and isinstance(dispense_date, str):
        try:
            dispense_date = datetime.fromisoformat(dispense_date)
        except ValueError:
            return jsonify({'message': 'Invalid dispense_date format. Use ISO format'}), 400
    
    # Verify prescription exists and is active
    prescription = Prescription.query.get_or_404(data['prescription_id'])
    if prescription.status != 'Active':
        return jsonify({'message': 'Prescription is not active'}), 400
    
    dispense = Dispense(
        dispense_number=data['dispense_number'],
        prescription_id=data['prescription_id'],
        pharmacist_id=data['pharmacist_id'],
        dispense_date=dispense_date,
        total_amount=0.0
    )
    db.session.add(dispense)
    db.session.commit()
    
    # Add items and verify stock
    items = data.get('items', [])
    total = 0.0
    for item_data in items:
        medicine = Medicine.query.get_or_404(item_data['medicine_id'])
        if medicine.quantity_in_stock < item_data['quantity']:
            return jsonify({'message': f'Insufficient stock for {medicine.name}'}), 400
        
        item = DispenseItem(
            dispense_id=dispense.id,
            medicine_id=item_data['medicine_id'],
            quantity=item_data['quantity'],
            unit_price=item_data.get('unit_price', medicine.unit_price),
            total_price=item_data['quantity'] * item_data.get('unit_price', medicine.unit_price)
        )
        db.session.add(item)
        
        # Reduce stock
        medicine.quantity_in_stock -= item_data['quantity']
        total += item.total_price
    
    dispense.total_amount = total
    prescription.status = 'Dispensed'
    db.session.commit()
    return jsonify(serialize_model(dispense)), 201


@main.route('/api/dispenses/<int:id>', methods=['GET'])
def get_dispense(id):
    dispense = Dispense.query.get_or_404(id)
    result = serialize_model(dispense)
    result['items'] = [serialize_model(item) for item in dispense.items]
    return jsonify(result)


@main.route('/api/dispenses/<int:id>', methods=['DELETE'])
def delete_dispense(id):
    dispense = Dispense.query.get_or_404(id)
    
    # Restore stock
    for item in dispense.items:
        medicine = Medicine.query.get(item.medicine_id)
        if medicine:
            medicine.quantity_in_stock += item.quantity
    
    # Reset prescription status
    if dispense.prescription:
        dispense.prescription.status = 'Active'
    
    db.session.delete(dispense)
    db.session.commit()
    return '', 204


# Dispense Item APIs
@main.route('/api/dispenses/<int:dispense_id>/items', methods=['POST'])
def add_dispense_item(dispense_id):
    dispense = Dispense.query.get_or_404(dispense_id)
    data = request.get_json()
    
    medicine = Medicine.query.get_or_404(data['medicine_id'])
    if medicine.quantity_in_stock < data['quantity']:
        return jsonify({'message': f'Insufficient stock for {medicine.name}'}), 400
    
    unit_price = data.get('unit_price', medicine.unit_price)
    item = DispenseItem(
        dispense_id=dispense_id,
        medicine_id=data['medicine_id'],
        quantity=data['quantity'],
        unit_price=unit_price,
        total_price=data['quantity'] * unit_price
    )
    db.session.add(item)
    
    medicine.quantity_in_stock -= data['quantity']
    dispense.total_amount += item.total_price
    db.session.commit()
    return jsonify(serialize_model(item)), 201


@main.route('/api/dispense-items/<int:id>', methods=['DELETE'])
def delete_dispense_item(id):
    item = DispenseItem.query.get_or_404(id)
    dispense = item.dispense
    medicine = Medicine.query.get(item.medicine_id)
    if medicine:
        medicine.quantity_in_stock += item.quantity
    dispense.total_amount -= item.total_price
    db.session.delete(item)
    db.session.commit()
    return '', 204


# Bill APIs (enhanced)
@main.route('/api/bills/<int:id>', methods=['PUT'])
def update_bill(id):
    bill = Bill.query.get_or_404(id)
    data = request.get_json()
    
    if 'due_date' in data and data['due_date'] and isinstance(data['due_date'], str):
        data['due_date'] = datetime.strptime(data['due_date'], '%Y-%m-%d').date()
    
    for key, value in data.items():
        if hasattr(bill, key):
            setattr(bill, key, value)
    db.session.commit()
    return jsonify(serialize_model(bill))


@main.route('/api/bills/<int:id>', methods=['DELETE'])
def delete_bill(id):
    bill = Bill.query.get_or_404(id)
    db.session.delete(bill)
    db.session.commit()
    return '', 204


# Bill Item APIs
@main.route('/api/bills/<int:bill_id>/items', methods=['GET'])
def get_bill_items(bill_id):
    items = BillItem.query.filter_by(bill_id=bill_id).all()
    return jsonify([serialize_model(item) for item in items])


@main.route('/api/bills/<int:bill_id>/items', methods=['POST'])
def add_bill_item(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    data = request.get_json()
    item = BillItem(
        bill_id=bill_id,
        description=data['description'],
        quantity=data['quantity'],
        unit_price=data['unit_price'],
        total_price=data['quantity'] * data['unit_price']
    )
    db.session.add(item)
    bill.subtotal += item.total_price
    bill.total_amount = bill.subtotal + bill.tax_amount
    db.session.commit()
    return jsonify(serialize_model(item)), 201


@main.route('/api/bill-items/<int:id>', methods=['DELETE'])
def delete_bill_item(id):
    item = BillItem.query.get_or_404(id)
    bill = item.bill
    bill.subtotal -= item.total_price
    bill.total_amount = bill.subtotal + bill.tax_amount
    db.session.delete(item)
    db.session.commit()
    return '', 204


# Payment APIs
@main.route('/api/bills/<int:bill_id>/payments', methods=['GET'])
def get_payments(bill_id):
    payments = Payment.query.filter_by(bill_id=bill_id).all()
    return jsonify([serialize_model(p) for p in payments])


@main.route('/api/bills/<int:bill_id>/payments', methods=['POST'])
def add_payment(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    data = request.get_json()
    
    payment = Payment(
        bill_id=bill_id,
        amount=data['amount'],
        payment_method=data['payment_method'],
        transaction_id=data.get('transaction_id')
    )
    db.session.add(payment)
    
    bill.amount_paid += data['amount']
    if bill.amount_paid >= bill.total_amount:
        bill.status = 'Paid'
    elif bill.amount_paid > 0:
        bill.status = 'Partial'
    db.session.commit()
    return jsonify(serialize_model(payment)), 201


@main.route('/api/payments/<int:id>', methods=['DELETE'])
def delete_payment(id):
    payment = Payment.query.get_or_404(id)
    bill = payment.bill
    bill.amount_paid -= payment.amount
    if bill.amount_paid <= 0:
        bill.status = 'Pending'
    elif bill.amount_paid < bill.total_amount:
        bill.status = 'Partial'
    db.session.delete(payment)
    db.session.commit()
    return '', 204


# Enhanced Dashboard Stats
@main.route('/api/dashboard/enhanced-stats', methods=['GET'])
def enhanced_dashboard_stats():
    from sqlalchemy import func
    stats = {
        'total_medicines': Medicine.query.count(),
        'total_suppliers': Supplier.query.count(),
        'total_patients': Patient.query.count(),
        'total_bills': Bill.query.count(),
        'low_stock_medicines': Medicine.query.filter(Medicine.quantity_in_stock < 10).count(),
        'pending_orders': PurchaseOrder.query.filter_by(status='Pending').count(),
        'active_prescriptions': Prescription.query.filter_by(status='Active').count(),
        'total_revenue': db.session.query(func.sum(Bill.total_amount)).scalar() or 0,
        'total_paid': db.session.query(func.sum(Bill.amount_paid)).scalar() or 0,
        'expiring_soon': Medicine.query.filter(Medicine.expiry_date <= date.today()).count()
    }
    return jsonify(stats)


# PDF Invoice Generation
@main.route('/api/bills/<int:id>/invoice', methods=['GET'])
def generate_invoice(id):
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
    from io import BytesIO
    from flask import send_file
    
    bill = Bill.query.get_or_404(id)
    patient = bill.patient
    items = bill.items
    payments = bill.payments
    
    # Create PDF in memory
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=50)
    elements = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3c72'),
        spaceAfter=6,
        alignment=TA_CENTER
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#666666'),
        spaceAfter=20,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'Heading2Custom',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#1e3c72'),
        spaceBefore=12,
        spaceAfter=6
    )
    
    normal_style = ParagraphStyle(
        'NormalCustom',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=4
    )
    
    # Hospital Header
    elements.append(Paragraph("HOSPITAL MANAGEMENT SYSTEM", title_style))
    elements.append(Paragraph("Medical Invoice", subtitle_style))
    elements.append(Spacer(1, 20))
    
    # Bill Info Table
    bill_info = [
        ['Invoice Number:', bill.bill_number, 'Date:', bill.bill_date.strftime('%Y-%m-%d') if bill.bill_date else 'N/A'],
        ['Patient:', f"{patient.first_name} {patient.last_name}" if patient else 'N/A', 'Due Date:', bill.due_date.strftime('%Y-%m-%d') if bill.due_date else 'N/A'],
        ['Patient ID:', str(patient.id) if patient else 'N/A', 'Status:', bill.status],
        ['Phone:', patient.phone if patient else 'N/A', 'Email:', patient.email if patient else 'N/A'],
    ]
    
    bill_table = Table(bill_info, colWidths=[1.2*inch, 2.3*inch, 1*inch, 1.5*inch])
    bill_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#333333')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f9f9f9')),
    ]))
    elements.append(bill_table)
    elements.append(Spacer(1, 20))
    
    # Items Table
    elements.append(Paragraph("Invoice Items", heading_style))
    
    item_data = [['#', 'Description', 'Qty', 'Unit Price', 'Total']]
    for idx, item in enumerate(items, 1):
        item_data.append([
            str(idx),
            item.description,
            str(item.quantity),
            f"${item.unit_price:.2f}",
            f"${item.total_price:.2f}"
        ])
    
    # Add totals rows
    item_data.append(['', '', '', 'Subtotal:', f"${bill.subtotal:.2f}"])
    item_data.append(['', '', '', f'Tax ({bill.tax_amount/bill.subtotal*100:.0f}%):' if bill.subtotal > 0 else 'Tax:', f"${bill.tax_amount:.2f}"])
    item_data.append(['', '', '', 'Total:', f"${bill.total_amount:.2f}"])
    item_data.append(['', '', '', 'Amount Paid:', f"${bill.amount_paid:.2f}"])
    item_data.append(['', '', '', 'Balance Due:', f"${max(0, bill.total_amount - bill.amount_paid):.2f}"])
    
    items_table = Table(item_data, colWidths=[0.4*inch, 2.5*inch, 0.6*inch, 1.2*inch, 1.3*inch])
    items_table.setStyle(TableStyle([
        # Header
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        # Body
        ('FONTNAME', (0, 1), (-1, -7), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -7), 9),
        ('ALIGN', (2, 1), (2, -7), 'CENTER'),
        ('ALIGN', (3, 1), (4, -7), 'RIGHT'),
        ('TEXTCOLOR', (0, 1), (-1, -7), colors.HexColor('#333333')),
        # Grid
        ('GRID', (0, 0), (-1, -7), 0.5, colors.HexColor('#dddddd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        # Totals section
        ('FONTNAME', (3, -6), (4, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (3, -6), (4, -1), 10),
        ('ALIGN', (3, -6), (4, -1), 'RIGHT'),
        ('BACKGROUND', (3, -1), (4, -1), colors.HexColor('#1e3c72')),
        ('TEXTCOLOR', (3, -1), (4, -1), colors.white),
        ('BACKGROUND', (3, -6), (4, -6), colors.HexColor('#f0f0f0')),
        ('LINEABOVE', (3, -6), (4, -6), 1, colors.HexColor('#1e3c72')),
        ('LINEBELOW', (3, -1), (4, -1), 1, colors.HexColor('#1e3c72')),
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 20))
    
    # Payments Table
    if payments:
        elements.append(Paragraph("Payments Received", heading_style))
        pay_data = [['Date', 'Method', 'Transaction ID', 'Amount']]
        for pay in payments:
            pay_data.append([
                pay.payment_date.strftime('%Y-%m-%d %H:%M') if pay.payment_date else 'N/A',
                pay.payment_method,
                pay.transaction_id or 'N/A',
                f"${pay.amount:.2f}"
            ])
        
        pay_table = Table(pay_data, colWidths=[1.5*inch, 1.5*inch, 2*inch, 1*inch])
        pay_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3c72')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ALIGN', (3, 1), (3, -1), 'RIGHT'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#dddddd')),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(pay_table)
        elements.append(Spacer(1, 20))
    
    # Footer
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#999999'),
        alignment=TA_CENTER,
        spaceBefore=20
    )
    elements.append(Paragraph("Thank you for choosing Hospital Management System", footer_style))
    elements.append(Paragraph(f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", footer_style))
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    
    return send_file(
        buffer,
        mimetype='application/pdf',
        as_attachment=True,
        download_name=f'invoice_{bill.bill_number}.pdf'
    )
