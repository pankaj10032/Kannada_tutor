"""
Setup script for Kannada Learning Platform
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a shell command"""
    print(f"\n{'='*50}")
    print(f"Running: {description}")
    print(f"Command: {command}")
    print(f"{'='*50}\n")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return False
    
    print(result.stdout)
    return True

def setup_backend():
    """Setup Python backend"""
    print("\n🔧 Setting up Python backend...")
    
    # Create virtual environment if it doesn't exist
    if not os.path.exists('venv'):
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            return False
    
    # Determine activation script
    if sys.platform == 'win32':
        activate_script = 'venv\\Scripts\\activate'
        pip_command = 'venv\\Scripts\\pip'
    else:
        activate_script = 'source venv/bin/activate'
        pip_command = 'venv/bin/pip'
    
    # Install requirements
    if not run_command(f"{pip_command} install -r requirements.txt", "Installing Python dependencies"):
        return False
    
    print("✅ Backend setup complete!")
    return True

def setup_frontend():
    """Setup Node.js frontend"""
    print("\n🔧 Setting up Node.js frontend...")
    
    os.chdir('frontend')
    
    # Install npm dependencies
    if not run_command("npm install", "Installing Node.js dependencies"):
        os.chdir('..')
        return False
    
    os.chdir('..')
    print("✅ Frontend setup complete!")
    return True

def check_environment():
    """Check if required environment variables are set"""
    print("\n🔍 Checking environment variables...")
    
    required_vars = ['GOOGLE_API_KEY']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"⚠️  Missing environment variables: {', '.join(missing_vars)}")
        print("Please create a .env file with the following variables:")
        for var in missing_vars:
            print(f"  {var}=your_value_here")
        return False
    
    print("✅ All required environment variables are set!")
    return True

def main():
    """Main setup function"""
    print("="*60)
    print("Kannada Learning Platform - Setup")
    print("="*60)
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        return
    
    # Setup backend
    if not setup_backend():
        print("❌ Backend setup failed!")
        return
    
    # Setup frontend
    if not setup_frontend():
        print("❌ Frontend setup failed!")
        return
    
    # Check environment
    check_environment()
    
    print("\n" + "="*60)
    print("✅ Setup complete!")
    print("="*60)
    print("\nTo start the application:")
    print("1. Backend: python app.py")
    print("2. Frontend: cd frontend && npm run dev")
    print("\nMake sure to set up your .env file with GOOGLE_API_KEY")

if __name__ == '__main__':
    main()

