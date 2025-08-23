#!/usr/bin/env python3
"""
Test script to verify AI Educational Video Generator installation
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test if all modules can be imported."""
    print("🔍 Testing module imports...")
    
    try:
        # Add src to path
        sys.path.append(str(Path(__file__).parent / "src"))
        
        # Test imports
        from src.concept_analyzer import ConceptAnalyzer
        from src.animation_generator import AnimationGenerator
        from src.tts_generator import TTSGenerator
        from src.video_assembler import VideoAssembler
        from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig
        
        print("✅ All modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_concept_analyzer():
    """Test concept analyzer functionality."""
    print("\n🧠 Testing concept analyzer...")
    
    try:
        from src.concept_analyzer import ConceptAnalyzer
        
        analyzer = ConceptAnalyzer()
        breakdown = analyzer.analyze_concept("Pythagoras theorem", "intermediate")
        
        print(f"✅ Concept analyzed: {breakdown.topic}")
        print(f"   Steps: {len(breakdown.steps)}")
        print(f"   Duration: {breakdown.total_duration:.1f}s")
        
        return True
    except Exception as e:
        print(f"❌ Concept analyzer error: {e}")
        return False

def test_animation_generator():
    """Test animation generator functionality."""
    print("\n🎬 Testing animation generator...")
    
    try:
        from src.concept_analyzer import ConceptAnalyzer
        from src.animation_generator import AnimationGenerator
        
        analyzer = ConceptAnalyzer()
        animator = AnimationGenerator()
        
        breakdown = analyzer.analyze_concept("Pythagoras theorem", "intermediate")
        animations = animator.generate_animations(breakdown)
        
        print(f"✅ Animations generated: {len(animations)}")
        for i, anim in enumerate(animations, 1):
            print(f"   Step {i}: {anim.scene_name} ({anim.duration:.1f}s)")
        
        return True
    except Exception as e:
        print(f"❌ Animation generator error: {e}")
        return False

def test_tts_generator():
    """Test TTS generator functionality."""
    print("\n🗣️ Testing TTS generator...")
    
    try:
        from src.tts_generator import TTSGenerator
        
        tts = TTSGenerator(output_dir="test_output")
        
        # Test simple TTS
        test_text = "This is a test of the text-to-speech system."
        audio_file = tts._generate_audio_segment(test_text, "test", 1, 1)
        
        if os.path.exists(audio_file):
            print(f"✅ TTS test successful: {audio_file}")
            # Clean up
            os.remove(audio_file)
            return True
        else:
            print("❌ TTS file not created")
            return False
    except Exception as e:
        print(f"❌ TTS generator error: {e}")
        return False

def test_video_generator():
    """Test main video generator functionality."""
    print("\n🎥 Testing video generator...")
    
    try:
        from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig
        
        generator = EducationalVideoGenerator(output_dir="test_output")
        
        # Test topic validation
        validation = generator.validate_topic("Pythagoras theorem")
        print(f"✅ Topic validation: {validation['supported']}")
        
        # Test supported topics
        topics = generator.get_supported_topics()
        print(f"✅ Supported topics: {len(topics)}")
        
        return True
    except Exception as e:
        print(f"❌ Video generator error: {e}")
        return False

def test_dependencies():
    """Test if all required dependencies are available."""
    print("\n📦 Testing dependencies...")
    
    dependencies = [
        ("manim", "Manim"),
        ("matplotlib", "Matplotlib"),
        ("numpy", "NumPy"),
        ("streamlit", "Streamlit"),
        ("gtts", "gTTS"),
        ("pydub", "Pydub"),
        ("ffmpeg-python", "FFmpeg Python"),
        ("plotly", "Plotly"),
        ("pillow", "Pillow"),
        ("scipy", "SciPy"),
        ("sympy", "SymPy")
    ]
    
    all_good = True
    
    for module_name, display_name in dependencies:
        try:
            __import__(module_name)
            print(f"✅ {display_name}")
        except ImportError:
            print(f"❌ {display_name} not found")
            all_good = False
    
    return all_good

def test_system_tools():
    """Test if system tools are available."""
    print("\n🔧 Testing system tools...")
    
    import subprocess
    
    tools = [
        ("ffmpeg", "FFmpeg"),
        ("ffprobe", "FFprobe")
    ]
    
    all_good = True
    
    for tool_name, display_name in tools:
        try:
            result = subprocess.run([tool_name, "-version"], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                print(f"✅ {display_name}")
            else:
                print(f"❌ {display_name} not working")
                all_good = False
        except (subprocess.TimeoutExpired, FileNotFoundError):
            print(f"❌ {display_name} not found")
            all_good = False
    
    return all_good

def main():
    """Run all tests."""
    print("🎓 AI Educational Video Generator - Installation Test")
    print("=" * 55)
    
    tests = [
        ("Dependencies", test_dependencies),
        ("System Tools", test_system_tools),
        ("Module Imports", test_imports),
        ("Concept Analyzer", test_concept_analyzer),
        ("Animation Generator", test_animation_generator),
        ("TTS Generator", test_tts_generator),
        ("Video Generator", test_video_generator)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 55)
    print("📊 Test Results Summary")
    print("=" * 55)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:20} {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Installation is working correctly.")
        print("\n🚀 You can now:")
        print("   • Run the web interface: streamlit run app.py")
        print("   • Use the CLI: python cli.py --help")
        print("   • Try an example: python cli.py 'Pythagoras theorem'")
    else:
        print("⚠️  Some tests failed. Please check the installation.")
        print("\n💡 Troubleshooting tips:")
        print("   • Install missing dependencies: pip install -r requirements.txt")
        print("   • Install FFmpeg: sudo apt install ffmpeg (Ubuntu) or brew install ffmpeg (macOS)")
        print("   • Check Python version: python --version (should be 3.8+)")
    
    # Cleanup test output directory
    if os.path.exists("test_output"):
        import shutil
        shutil.rmtree("test_output")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)