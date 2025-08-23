#!/usr/bin/env python3
"""
Demo script for AI Educational Video Generator
Shows the complete workflow from concept to final video
"""

import sys
import os
import time
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig
from src.concept_analyzer import ConceptAnalyzer


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"🎓 {title}")
    print("=" * 60)


def print_step(step_num, title, description=""):
    """Print a formatted step."""
    print(f"\n{step_num}. {title}")
    if description:
        print(f"   {description}")


def demo_concept_analysis():
    """Demonstrate concept analysis."""
    print_header("Concept Analysis Demo")
    
    analyzer = ConceptAnalyzer()
    
    # Test topics
    topics = [
        "Pythagoras theorem",
        "Newton's laws of motion",
        "Derivatives in calculus"
    ]
    
    for topic in topics:
        print(f"\n📚 Analyzing: {topic}")
        
        breakdown = analyzer.analyze_concept(topic, "intermediate")
        
        print(f"   • Difficulty: {breakdown.difficulty_level}")
        print(f"   • Duration: {breakdown.total_duration:.1f} seconds")
        print(f"   • Steps: {len(breakdown.steps)}")
        print(f"   • Prerequisites: {len(breakdown.prerequisites)}")
        print(f"   • Learning Objectives: {len(breakdown.learning_objectives)}")
        
        print("   • Teaching Steps:")
        for step in breakdown.steps:
            print(f"     - {step.step_number}. {step.title} ({step.duration:.1f}s)")


def demo_animation_generation():
    """Demonstrate animation generation."""
    print_header("Animation Generation Demo")
    
    from src.animation_generator import AnimationGenerator
    
    analyzer = ConceptAnalyzer()
    animator = AnimationGenerator()
    
    topic = "Pythagoras theorem"
    breakdown = analyzer.analyze_concept(topic, "intermediate")
    animations = animator.generate_animations(breakdown)
    
    print(f"🎬 Generated {len(animations)} animations for: {topic}")
    
    for i, animation in enumerate(animations, 1):
        print(f"\n   Animation {i}: {animation.scene_name}")
        print(f"   • Duration: {animation.duration:.1f} seconds")
        print(f"   • Output: {animation.output_file}")
        print(f"   • Narration timing points: {len(animation.narration_timing)}")
        
        # Show a snippet of the Manim code
        code_lines = animation.manim_code.strip().split('\n')
        print(f"   • Code preview:")
        for line in code_lines[:5]:  # Show first 5 lines
            print(f"     {line}")
        if len(code_lines) > 5:
            print(f"     ... ({len(code_lines) - 5} more lines)")


def demo_tts_generation():
    """Demonstrate TTS generation."""
    print_header("Text-to-Speech Generation Demo")
    
    from src.tts_generator import TTSGenerator
    
    tts = TTSGenerator(output_dir="demo_output")
    
    # Test sentences
    test_sentences = [
        "Welcome to our lesson on the Pythagorean theorem.",
        "This fundamental relationship connects the sides of right triangles.",
        "Let's explore how this theorem applies in the real world."
    ]
    
    print("🗣️ Testing TTS generation...")
    
    for i, sentence in enumerate(test_sentences, 1):
        print(f"\n   Sentence {i}: {sentence}")
        
        try:
            audio_file = tts._generate_audio_segment(sentence, "demo", 1, i)
            if os.path.exists(audio_file):
                print(f"   ✅ Audio generated: {os.path.basename(audio_file)}")
            else:
                print(f"   ❌ Audio generation failed")
        except Exception as e:
            print(f"   ❌ Error: {e}")


def demo_video_assembly():
    """Demonstrate video assembly process."""
    print_header("Video Assembly Demo")
    
    print("🎥 Video assembly process:")
    print("   1. Render Manim animations to video files")
    print("   2. Generate text-to-speech narration")
    print("   3. Mix audio (narration + background music)")
    print("   4. Combine video and audio streams")
    print("   5. Add subtitles and finalize")
    print("   6. Optimize for target quality/size")
    
    print("\n📊 Expected output:")
    print("   • Video file: MP4 format, H.264 codec")
    print("   • Resolution: 1920x1080 (Full HD)")
    print("   • Audio: AAC codec, 128kbps")
    print("   • Duration: 30-60 seconds (typical)")
    print("   • File size: 15-50 MB (medium quality)")


def demo_complete_workflow():
    """Demonstrate the complete workflow."""
    print_header("Complete Workflow Demo")
    
    generator = EducationalVideoGenerator(output_dir="demo_output")
    
    # Configuration
    config = VideoGenerationConfig(
        topic="Pythagoras theorem",
        difficulty="intermediate",
        include_narration=True,
        include_background_music=True,
        include_subtitles=True,
        video_quality="low"  # Use low quality for demo
    )
    
    print(f"🎯 Generating video for: {config.topic}")
    print(f"📋 Configuration:")
    print(f"   • Difficulty: {config.difficulty}")
    print(f"   • Narration: {config.include_narration}")
    print(f"   • Background Music: {config.include_background_music}")
    print(f"   • Subtitles: {config.include_subtitles}")
    print(f"   • Quality: {config.video_quality}")
    
    print(f"\n⏱️  Starting generation...")
    start_time = time.time()
    
    try:
        result = generator.generate_video(config)
        generation_time = time.time() - start_time
        
        if result.success:
            print(f"✅ Video generated successfully!")
            print(f"📁 Output file: {result.final_video.video_file}")
            print(f"⏱️  Duration: {result.final_video.duration:.1f} seconds")
            print(f"📊 Generation time: {generation_time:.1f} seconds")
            print(f"🎬 Resolution: {result.final_video.resolution}")
            print(f"📦 Format: {result.final_video.format}")
            
            # Save additional files
            print(f"\n📝 Saving additional files...")
            generator.save_manim_scripts(result.animations, config.topic)
            generator.save_breakdown_report(result.breakdown, config.topic)
            
            print(f"🎉 Demo completed successfully!")
            
        else:
            print(f"❌ Video generation failed: {result.error_message}")
            
    except Exception as e:
        print(f"❌ Demo failed with error: {e}")
    
    finally:
        # Cleanup
        generator.cleanup()


def demo_cli_usage():
    """Demonstrate CLI usage."""
    print_header("Command Line Interface Demo")
    
    print("💻 CLI Usage Examples:")
    print()
    
    commands = [
        ("Basic usage", "python cli.py 'Pythagoras theorem'"),
        ("With options", "python cli.py 'Newton\\'s laws' --difficulty advanced --quality high"),
        ("No narration", "python cli.py 'Derivatives' --no-narration --no-music"),
        ("Save scripts", "python cli.py 'Statistics' --save-scripts --save-report"),
        ("List topics", "python cli.py --list-topics"),
        ("Generate examples", "python cli.py --examples"),
        ("Validate topic", "python cli.py --validate 'Quantum physics'")
    ]
    
    for description, command in commands:
        print(f"   {description}:")
        print(f"   $ {command}")
        print()


def demo_web_interface():
    """Demonstrate web interface."""
    print_header("Web Interface Demo")
    
    print("🌐 Streamlit Web Interface:")
    print()
    print("   To start the web interface:")
    print("   $ streamlit run app.py")
    print()
    print("   Features:")
    print("   • Interactive topic input")
    print("   • Real-time topic validation")
    print("   • Visual configuration options")
    print("   • Progress tracking")
    print("   • Video preview and download")
    print("   • Detailed breakdown reports")
    print()
    print("   Access at: http://localhost:8501")


def main():
    """Run the complete demo."""
    print("🎓 AI Educational Video Generator - Complete Demo")
    print("=" * 60)
    print("This demo showcases all features of the educational video generator.")
    print("=" * 60)
    
    demos = [
        ("Concept Analysis", demo_concept_analysis),
        ("Animation Generation", demo_animation_generation),
        ("TTS Generation", demo_tts_generation),
        ("Video Assembly", demo_video_assembly),
        ("CLI Usage", demo_cli_usage),
        ("Web Interface", demo_web_interface)
    ]
    
    print("\nChoose a demo to run:")
    for i, (name, _) in enumerate(demos, 1):
        print(f"   {i}. {name}")
    print(f"   {len(demos) + 1}. Complete Workflow (generates actual video)")
    print(f"   {len(demos) + 2}. Run all demos")
    
    try:
        choice = input(f"\nEnter your choice (1-{len(demos) + 2}): ").strip()
        choice = int(choice)
        
        if choice == len(demos) + 1:
            # Complete workflow
            demo_complete_workflow()
        elif choice == len(demos) + 2:
            # Run all demos
            for name, demo_func in demos:
                try:
                    demo_func()
                except Exception as e:
                    print(f"❌ {name} demo failed: {e}")
        elif 1 <= choice <= len(demos):
            # Run specific demo
            name, demo_func = demos[choice - 1]
            demo_func()
        else:
            print("❌ Invalid choice")
            
    except (ValueError, KeyboardInterrupt):
        print("\n👋 Demo cancelled")
    
    print("\n🎉 Demo completed!")
    print("\n📚 Next steps:")
    print("   • Read the README.md for detailed documentation")
    print("   • Try the web interface: streamlit run app.py")
    print("   • Use the CLI: python cli.py --help")
    print("   • Run tests: python test_installation.py")


if __name__ == "__main__":
    main()