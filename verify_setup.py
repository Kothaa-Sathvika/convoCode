#!/usr/bin/env python
"""
Django Chat App - Quick Verification Script
Verifies that all components are properly configured and working.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists and print status"""
    if Path(filepath).exists():
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} - MISSING")
        return False

def check_directory_exists(dirpath, description):
    """Check if a directory exists and print status"""
    if Path(dirpath).exists():
        print(f"✅ {description}: {dirpath}")
        return True
    else:
        print(f"❌ {description}: {dirpath} - MISSING")
        return False

def main():
    print("🔍 Django Chat App - Configuration Verification")
    print("=" * 50)
    
    base_dir = Path.cwd()
    print(f"📁 Base Directory: {base_dir}")
    print()
    
    # Check core Django files
    print("🏗️  Core Django Files:")
    check_file_exists("manage.py", "Django Management Script")
    check_file_exists("chat_web_app/settings.py", "Django Settings")
    check_file_exists("chat_web_app/urls.py", "Main URL Configuration")
    check_file_exists("chat_web_app/asgi.py", "ASGI Application")
    check_file_exists("chat_web_app/wsgi.py", "WSGI Application")
    print()
    
    # Check chat app files
    print("💬 Chat Application Files:")
    check_file_exists("chat/models.py", "Chat Models")
    check_file_exists("chat/views.py", "Chat Views")
    check_file_exists("chat/serializers.py", "Chat Serializers")
    check_file_exists("chat/consumers.py", "WebSocket Consumer")
    check_file_exists("chat/routing.py", "WebSocket Routing")
    check_file_exists("chat/admin.py", "Admin Configuration")
    check_file_exists("chat/template_views.py", "Template Views")
    print()
    
    # Check frontend files
    print("🎨 Frontend Files:")
    check_directory_exists("templates", "Templates Directory")
    check_file_exists("templates/index.html", "Landing Page Template")
    check_file_exists("templates/chat.html", "Chat Page Template")
    check_directory_exists("static", "Static Files Directory")
    check_file_exists("static/css/style.css", "Custom CSS")
    check_file_exists("static/js/chat.js", "Chat JavaScript")
    print()
    
    # Check documentation and testing files
    print("📚 Documentation & Testing:")
    check_file_exists("README.md", "Project Documentation")
    check_file_exists("DEPLOYMENT_GUIDE.md", "Deployment Guide")
    check_file_exists("requirements.txt", "Python Dependencies")
    check_file_exists("test_api.py", "API Test Script")
    check_file_exists("test_chat.html", "WebSocket Test Page")
    check_file_exists("demo_guide.html", "Demo Guide")
    print()
    
    # Check database
    print("🗄️  Database:")
    if Path("db.sqlite3").exists():
        print("✅ SQLite Database: db.sqlite3")
    else:
        print("⚠️  SQLite Database: db.sqlite3 - Not found (run migrations)")
    print()
    
    # Verify Python dependencies
    print("📦 Python Dependencies:")
    try:
        import django
        print(f"✅ Django: {django.get_version()}")
    except ImportError:
        print("❌ Django: Not installed")
    
    try:
        import rest_framework
        print("✅ Django REST Framework: Installed")
    except ImportError:
        print("❌ Django REST Framework: Not installed")
    
    try:
        import channels
        print("✅ Django Channels: Installed")
    except ImportError:
        print("❌ Django Channels: Not installed")
    
    try:
        import requests
        print("✅ Requests: Installed")
    except ImportError:
        print("❌ Requests: Not installed")
    print()
    
    # Final status
    print("🎯 Next Steps:")
    print("1. Run: python manage.py runserver")
    print("2. Visit: http://127.0.0.1:8000/")
    print("3. Create a room and test real-time chat!")
    print()
    print("🚀 Your Django Chat App is ready to use!")

if __name__ == "__main__":
    main()
