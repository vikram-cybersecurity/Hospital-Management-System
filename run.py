#!/usr/bin/env python3
"""
Run script for the Hospital Management System
"""
import os
import sys
from app import create_app, db

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created!")
    
    # Run the application
    app.run(debug=True, host='0.0.0.0', port=5000)
