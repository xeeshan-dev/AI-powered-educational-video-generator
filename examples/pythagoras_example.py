"""
Example: Generate a Pythagoras Theorem Educational Video
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig


def main():
    print("🎓 Generating Pythagoras Theorem Educational Video")
    print("=" * 50)
    
    # Initialize the video generator
    generator = EducationalVideoGenerator(output_dir="examples/output")
    
    # Configuration
    config = VideoGenerationConfig(
        topic="Pythagoras theorem",
        difficulty="intermediate",
        include_narration=True,
        include_background_music=True,
        include_subtitles=True,
        video_quality="medium"
    )
    
    print(f"Topic: {config.topic}")
    print(f"Difficulty: {config.difficulty}")
    print(f"Narration: {config.include_narration}")
    print(f"Background Music: {config.include_background_music}")
    print(f"Subtitles: {config.include_subtitles}")
    print(f"Quality: {config.video_quality}")
    print()
    
    # Generate the video
    print("🚀 Starting video generation...")
    result = generator.generate_video(config)
    
    if result.success:
        print("✅ Video generated successfully!")
        print(f"📁 Output file: {result.final_video.video_file}")
        print(f"⏱️  Duration: {result.final_video.duration:.1f} seconds")
        print(f"📊 Generation time: {result.generation_time:.1f} seconds")
        
        # Save additional files
        print("\n📝 Saving additional files...")
        generator.save_manim_scripts(result.animations, config.topic)
        generator.save_breakdown_report(result.breakdown, config.topic)
        
        print("🎉 All files saved successfully!")
        
    else:
        print(f"❌ Video generation failed: {result.error_message}")
    
    # Cleanup
    generator.cleanup()


if __name__ == "__main__":
    main()