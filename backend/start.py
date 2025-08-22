#!/usr/bin/env python3
"""
Elite HomeCare Blog Management Backend
Startup script for the Flask application
"""

import os
import sys
from app import app

def main():
    """Main startup function"""
    print("🚀 Starting Elite HomeCare Blog Management Backend...")
    print("📍 Backend URL: http://localhost:5000")
    print("📚 Admin Panel: http://localhost:5000/admin.html")
    print("🔌 API Base: http://localhost:5000/api")
    print("📁 Upload Directory: static/uploads")
    print("=" * 50)
    
    # Ensure upload directory exists
    upload_dir = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
    os.makedirs(upload_dir, exist_ok=True)
    print(f"✅ Upload directory ready: {upload_dir}")
    
    # Check if blogs.json exists, create if not
    blogs_file = os.path.join(os.path.dirname(__file__), 'blogs.json')
    if not os.path.exists(blogs_file):
        with open(blogs_file, 'w', encoding='utf-8') as f:
            import json
            json.dump([], f)
        print("✅ Created blogs.json file")
    
    print("🎯 Starting Flask server...")
    print("💡 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
