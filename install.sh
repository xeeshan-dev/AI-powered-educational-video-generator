#!/bin/bash

# AI Educational Video Generator Installation Script
# This script installs all dependencies and sets up the environment

set -e  # Exit on any error

echo "🎓 AI Educational Video Generator - Installation Script"
echo "======================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Python is installed
check_python() {
    print_status "Checking Python installation..."
    
    if command -v python3 &> /dev/null; then
        PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
        print_success "Python $PYTHON_VERSION found"
    elif command -v python &> /dev/null; then
        PYTHON_VERSION=$(python --version 2>&1 | awk '{print $2}')
        print_success "Python $PYTHON_VERSION found"
    else
        print_error "Python not found. Please install Python 3.8 or higher."
        exit 1
    fi
}

# Check if pip is installed
check_pip() {
    print_status "Checking pip installation..."
    
    if command -v pip3 &> /dev/null; then
        print_success "pip3 found"
        PIP_CMD="pip3"
    elif command -v pip &> /dev/null; then
        print_success "pip found"
        PIP_CMD="pip"
    else
        print_error "pip not found. Please install pip."
        exit 1
    fi
}

# Install system dependencies
install_system_deps() {
    print_status "Installing system dependencies..."
    
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        # Linux
        if command -v apt-get &> /dev/null; then
            # Ubuntu/Debian
            print_status "Installing dependencies for Ubuntu/Debian..."
            sudo apt-get update
            sudo apt-get install -y ffmpeg python3-dev python3-pip python3-venv
        elif command -v yum &> /dev/null; then
            # CentOS/RHEL
            print_status "Installing dependencies for CentOS/RHEL..."
            sudo yum install -y ffmpeg python3-devel python3-pip
        elif command -v dnf &> /dev/null; then
            # Fedora
            print_status "Installing dependencies for Fedora..."
            sudo dnf install -y ffmpeg python3-devel python3-pip
        else
            print_warning "Unsupported Linux distribution. Please install ffmpeg manually."
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        # macOS
        print_status "Installing dependencies for macOS..."
        if command -v brew &> /dev/null; then
            brew install ffmpeg python3
        else
            print_warning "Homebrew not found. Please install Homebrew and ffmpeg manually."
        fi
    else
        print_warning "Unsupported operating system. Please install dependencies manually."
    fi
}

# Create virtual environment
create_venv() {
    print_status "Creating virtual environment..."
    
    if [ -d "venv" ]; then
        print_warning "Virtual environment already exists. Removing..."
        rm -rf venv
    fi
    
    python3 -m venv venv
    print_success "Virtual environment created"
}

# Activate virtual environment
activate_venv() {
    print_status "Activating virtual environment..."
    source venv/bin/activate
    print_success "Virtual environment activated"
}

# Install Python dependencies
install_python_deps() {
    print_status "Installing Python dependencies..."
    
    # Upgrade pip
    $PIP_CMD install --upgrade pip
    
    # Install requirements
    $PIP_CMD install -r requirements.txt
    
    print_success "Python dependencies installed"
}

# Install the package in development mode
install_package() {
    print_status "Installing package in development mode..."
    
    $PIP_CMD install -e .
    
    print_success "Package installed"
}

# Test installation
test_installation() {
    print_status "Testing installation..."
    
    # Test imports
    python3 -c "
import sys
sys.path.append('src')
try:
    from src.video_generator import EducationalVideoGenerator
    from src.concept_analyzer import ConceptAnalyzer
    from src.animation_generator import AnimationGenerator
    from src.tts_generator import TTSGenerator
    from src.video_assembler import VideoAssembler
    print('✅ All modules imported successfully')
except ImportError as e:
    print(f'❌ Import error: {e}')
    sys.exit(1)
"
    
    # Test CLI
    if command -v educational-video-generator &> /dev/null; then
        print_success "CLI command available"
    else
        print_warning "CLI command not available (try: python cli.py --help)"
    fi
}

# Create output directories
create_directories() {
    print_status "Creating output directories..."
    
    mkdir -p output/audio
    mkdir -p output/videos
    mkdir -p output/manim_scripts
    mkdir -p examples/output
    
    print_success "Output directories created"
}

# Main installation function
main() {
    echo "Starting installation..."
    echo
    
    check_python
    check_pip
    install_system_deps
    create_venv
    activate_venv
    install_python_deps
    install_package
    create_directories
    test_installation
    
    echo
    print_success "Installation completed successfully!"
    echo
    echo "🎉 Next steps:"
    echo "1. Activate the virtual environment: source venv/bin/activate"
    echo "2. Run the web interface: streamlit run app.py"
    echo "3. Or use the CLI: python cli.py --help"
    echo "4. Try an example: python cli.py 'Pythagoras theorem'"
    echo
    echo "📚 Documentation: README.md"
    echo "🐛 Issues: https://github.com/your-username/ai-educational-video-generator/issues"
}

# Run main function
main "$@"