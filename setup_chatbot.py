#!/usr/bin/env python3
"""
AdmitWise AI Chatbot Setup Script
This script helps set up the floating chatbot with hybrid RAG approach.
"""

import os
import sys
import subprocess

def print_banner():
    print("=" * 60)
    print("🤖 AdmitWise AI - Floating Chatbot Setup")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ is required. Current version:", sys.version)
        return False
    print("✅ Python version:", sys.version.split()[0])
    return True

def install_backend_dependencies():
    """Install backend Python dependencies."""
    print("\n📦 Installing backend dependencies...")
    try:
        # Get the current working directory (should be project root)
        project_root = os.getcwd()
        backend_dir = os.path.join(project_root, 'backend')
        
        print(f"   Looking for backend directory at: {backend_dir}")
        
        if os.path.exists(backend_dir):
            # Change to backend directory
            original_dir = os.getcwd()
            os.chdir(backend_dir)
            
            # Install requirements
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
            print("✅ Backend dependencies installed successfully")
            
            # Return to original directory
            os.chdir(original_dir)
            return True
        else:
            print("❌ Backend directory not found")
            print(f"   Expected location: {backend_dir}")
            print(f"   Current directory contents: {os.listdir(project_root)}")
            return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing backend dependencies: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def install_frontend_dependencies():
    """Install frontend Node.js dependencies."""
    print("\n📦 Installing frontend dependencies...")
    try:
        # Get the current working directory (should be project root)
        project_root = os.getcwd()
        frontend_dir = os.path.join(project_root, 'frontend')
        
        print(f"   Looking for frontend directory at: {frontend_dir}")
        
        if os.path.exists(frontend_dir):
            # Change to frontend directory
            original_dir = os.getcwd()
            os.chdir(frontend_dir)
            
            # Try multiple npm paths
            npm_paths = ['npm', r'C:\Program Files\nodejs\npm.cmd', r'C:\Program Files\nodejs\npm']
            npm_installed = False
            
            for npm_path in npm_paths:
                try:
                    subprocess.run([npm_path, 'install'], check=True)
                    print("✅ Frontend dependencies installed successfully")
                    npm_installed = True
                    break
                except (FileNotFoundError, subprocess.CalledProcessError):
                    continue
            
            # Return to original directory
            os.chdir(original_dir)
            
            if not npm_installed:
                print("❌ Could not find npm to install frontend dependencies")
                print("   Please add C:\\Program Files\\nodejs to your PATH")
                return False
            
            return True
        else:
            print("❌ Frontend directory not found")
            print(f"   Expected location: {frontend_dir}")
            print(f"   Current directory contents: {os.listdir(project_root)}")
            return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def create_env_template():
    """Create .env template file."""
    print("\n🔧 Creating environment template...")
    try:
        # Get the current working directory (should be project root)
        project_root = os.getcwd()
        backend_dir = os.path.join(project_root, 'backend')
        env_template = os.path.join(backend_dir, '.env.template')
        
        print(f"   Creating template at: {env_template}")
        
        env_content = """# AdmitWise AI Environment Configuration
# Copy this file to .env and update with your actual values

# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password_here
DB_NAME=cutoff_db
DB_PORT=3306

# Gemini AI Configuration
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=your_gemini_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
"""
        
        with open(env_template, 'w') as f:
            f.write(env_content)
        
        print("✅ Environment template created at backend/.env.template")
        print("   Please copy it to .env and update with your actual values")
        return True
    except Exception as e:
        print(f"❌ Error creating environment template: {e}")
        print(f"   Backend directory: {backend_dir}")
        print(f"   Template path: {env_template}")
        return False

def check_requirements():
    """Check if required tools are installed."""
    print("\n🔍 Checking system requirements...")
    
    # Check Node.js
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js: {result.stdout.strip()}")
        else:
            print("❌ Node.js not found")
            return False
    except FileNotFoundError:
        print("❌ Node.js not found")
        return False
    
    # Check npm (try multiple paths)
    npm_paths = ['npm', r'C:\Program Files\nodejs\npm.cmd', r'C:\Program Files\nodejs\npm']
    npm_found = False
    
    for npm_path in npm_paths:
        try:
            result = subprocess.run([npm_path, '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ npm: {result.stdout.strip()} (found at {npm_path})")
                npm_found = True
                break
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    
    if not npm_found:
        print("❌ npm not found in PATH or at standard locations")
        print("   Try adding C:\\Program Files\\nodejs to your system PATH")
        return False
    
    return True

def print_next_steps():
    """Print next steps for the user."""
    print("\n" + "=" * 60)
    print("🎉 Setup Complete! Next Steps:")
    print("=" * 60)
    print()
    print("1. 📝 Configure Environment:")
    print("   - Copy backend/.env.template to backend/.env")
    print("   - Update database credentials")
    print("   - Add your Gemini API key")
    print()
    print("2. 🗄️  Database Setup:")
    print("   - Ensure MySQL is running")
    print("   - Verify cutoff tables exist")
    print("   - Check table structure matches expected format")
    print()
    print("3. 🚀 Start the Application:")
    print("   # Terminal 1 - Backend")
    print("   cd backend && python app.py")
    print()
    print("   # Terminal 2 - Frontend")
    print("   cd frontend && npm start")
    print()
    print("4. 💬 Test the Chatbot:")
    print("   - Open http://localhost:3000")
    print("   - Click the floating chat button (bottom-right)")
    print("   - Try asking: 'Show me VNIT Nagpur CSE cutoff'")
    print()
    print("📚 Documentation: CHATBOT_SETUP.md")
    print("🐛 Issues? Check console logs and documentation")
    print()

def main():
    """Main setup function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check system requirements
    if not check_requirements():
        print("\n❌ System requirements not met. Please install Node.js and npm.")
        sys.exit(1)
    
    # Install dependencies
    success = True
    
    if not install_backend_dependencies():
        success = False
    
    if not install_frontend_dependencies():
        success = False
    
    # Create environment template
    if not create_env_template():
        success = False
    
    if success:
        print_next_steps()
    else:
        print("\n❌ Setup completed with some errors. Please check the output above.")
        sys.exit(1)

if __name__ == "__main__":
    main()
