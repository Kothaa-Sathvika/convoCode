#!/usr/bin/env python
"""
Django Chat App Setup Script
Automates the setup process for the Django real-time chat application.
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and print status"""
    print(f"➤ {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"  ✓ Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Failed: {e.stderr}")
        return False

def main():
    print("=== Django Chat App Setup ===\n")
    
    # Check if Python is available
    try:
        python_version = subprocess.check_output([sys.executable, "--version"], text=True).strip()
        print(f"✓ Python found: {python_version}")
    except:
        print("✗ Python not found!")
        return
    
    # Check if we're in a virtual environment
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✓ Virtual environment detected")
    else:
        print("⚠ Warning: Not in a virtual environment")
        
    # Install requirements
    if not run_command(f"{sys.executable} -m pip install Django djangorestframework channels channels-redis redis requests", 
                      "Installing Python dependencies"):
        return
    
    # Run migrations
    if not run_command(f"{sys.executable} manage.py makemigrations", 
                      "Creating database migrations"):
        return
        
    if not run_command(f"{sys.executable} manage.py migrate", 
                      "Applying database migrations"):
        return
    
    # Create superuser (optional)
    print("\n➤ Creating superuser (optional)")
    create_superuser = input("  Create a superuser account? (y/n): ").lower().strip()
    if create_superuser == 'y':
        run_command(f"{sys.executable} manage.py createsuperuser", 
                   "Creating superuser")
    
    print("\n=== Setup Complete! ===")
    print("\nTo start the development server:")
    print(f"  {sys.executable} manage.py runserver")
    print("\nThe server will be available at: http://127.0.0.1:8000/")
    print("Admin interface: http://127.0.0.1:8000/admin/")
    print("Test page: Open test_chat.html in your browser")
    
    # Ask if user wants to start the server
    start_server = input("\nStart the development server now? (y/n): ").lower().strip()
    if start_server == 'y':
        print("\nStarting server... (Press Ctrl+C to stop)")
        subprocess.run([sys.executable, "manage.py", "runserver"])

if __name__ == "__main__":
    main()
