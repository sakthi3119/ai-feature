#!/usr/bin/env python3
"""
Quick start script for SynergySphere with Offline AI
Starts both backend and provides instructions for frontend
"""

import os
import sys
import subprocess
import time
import threading
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    # Check Python packages
    required_packages = ['fastapi', 'uvicorn', 'transformers', 'sklearn', 'nltk', 'sumy']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package}")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r backend/requirements.txt")
        return False
    
    return True

def setup_offline_ai():
    """Setup offline AI if not already done"""
    print("\n🤖 Setting up Offline AI...")
    
    backend_dir = Path("backend")
    setup_script = backend_dir / "setup_offline_ai.py"
    
    if setup_script.exists():
        try:
            result = subprocess.run([sys.executable, str(setup_script)], 
                                  capture_output=True, text=True, cwd=backend_dir)
            if result.returncode == 0:
                print("✅ Offline AI setup completed")
                return True
            else:
                print(f"❌ Setup failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Setup error: {e}")
            return False
    else:
        print("⚠️  Setup script not found, skipping...")
        return True

def test_offline_ai():
    """Test offline AI functionality"""
    print("\n🧪 Testing Offline AI...")
    
    backend_dir = Path("backend")
    test_script = backend_dir / "test_offline_ai.py"
    
    if test_script.exists():
        try:
            result = subprocess.run([sys.executable, str(test_script)], 
                                  capture_output=True, text=True, cwd=backend_dir)
            if result.returncode == 0:
                print("✅ Offline AI tests passed")
                return True
            else:
                print(f"❌ Tests failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"❌ Test error: {e}")
            return False
    else:
        print("⚠️  Test script not found, skipping...")
        return True

def start_backend():
    """Start the FastAPI backend server"""
    print("\n🚀 Starting Backend Server...")
    
    backend_dir = Path("backend")
    main_script = backend_dir / "main.py"
    
    if not main_script.exists():
        print(f"❌ Backend script not found: {main_script}")
        return False
    
    try:
        # Start the server
        process = subprocess.Popen([sys.executable, str(main_script)], 
                                 cwd=backend_dir,
                                 stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE)
        
        # Wait a moment for server to start
        time.sleep(3)
        
        if process.poll() is None:
            print("✅ Backend server started successfully")
            print("   URL: http://localhost:8000")
            print("   API Docs: http://localhost:8000/docs")
            return process
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Backend server failed to start: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False

def check_frontend():
    """Check if frontend is ready"""
    print("\n📱 Checking Frontend...")
    
    frontend_dir = Path("frontend")
    package_json = frontend_dir / "package.json"
    
    if not package_json.exists():
        print("❌ Frontend package.json not found")
        return False
    
    node_modules = frontend_dir / "node_modules"
    if not node_modules.exists():
        print("⚠️  Frontend dependencies not installed")
        print("   Run: cd frontend && npm install")
        return False
    
    print("✅ Frontend appears ready")
    return True

def main():
    """Main startup function"""
    print("🌟 SynergySphere Offline AI - Quick Start")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("backend").exists() or not Path("frontend").exists():
        print("❌ Please run this script from the SynergySphere root directory")
        print("   Expected structure:")
        print("   ├── backend/")
        print("   ├── frontend/")
        print("   └── start_offline_ai.py")
        sys.exit(1)
    
    # Step 1: Check dependencies
    if not check_dependencies():
        print("\n❌ Dependencies check failed. Please install missing packages.")
        sys.exit(1)
    
    # Step 2: Setup offline AI
    if not setup_offline_ai():
        print("\n❌ Offline AI setup failed.")
        sys.exit(1)
    
    # Step 3: Test offline AI
    if not test_offline_ai():
        print("\n❌ Offline AI tests failed.")
        sys.exit(1)
    
    # Step 4: Check frontend
    frontend_ready = check_frontend()
    
    # Step 5: Start backend
    backend_process = start_backend()
    if not backend_process:
        print("\n❌ Failed to start backend server.")
        sys.exit(1)
    
    # Step 6: Provide instructions
    print("\n" + "=" * 50)
    print("🎉 SynergySphere Offline AI is ready!")
    print("\n📋 Next Steps:")
    print("1. Backend is running at: http://localhost:8000")
    print("2. API documentation: http://localhost:8000/docs")
    print("3. Health check: http://localhost:8000/api/health")
    
    if frontend_ready:
        print("\n4. Start frontend:")
        print("   cd frontend")
        print("   npm start")
        print("\n5. Open browser to: http://localhost:3000")
    else:
        print("\n4. Install frontend dependencies:")
        print("   cd frontend")
        print("   npm install")
        print("   npm start")
    
    print("\n🤖 AI Features Available:")
    print("   • Smart deadline risk alerts")
    print("   • Task priority classification")
    print("   • Text summarization")
    print("   • Comprehensive AI insights")
    print("   • All features work offline!")
    
    print("\n📚 Documentation:")
    print("   • Backend: backend/OFFLINE_AI_README.md")
    print("   • API: http://localhost:8000/docs")
    
    print("\n🛑 To stop the backend server, press Ctrl+C")
    
    try:
        # Keep the script running
        backend_process.wait()
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down...")
        backend_process.terminate()
        print("✅ Backend server stopped")

if __name__ == "__main__":
    main()
