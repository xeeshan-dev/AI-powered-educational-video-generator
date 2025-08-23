#!/usr/bin/env python3
"""
Command Line Interface for AI Educational Video Generator
"""

import argparse
import sys
import os
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig


def main():
    parser = argparse.ArgumentParser(
        description="Generate educational videos with AI-powered animations and narration",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py "Pythagoras theorem" --difficulty intermediate
  python cli.py "Newton's laws" --no-narration --quality high
  python cli.py "Derivatives" --output-dir my_videos --save-scripts
  python cli.py --list-topics
  python cli.py --examples
        """
    )
    
    # Topic argument
    parser.add_argument(
        "topic",
        nargs="?",
        help="Educational topic to explain (e.g., 'Pythagoras theorem')"
    )
    
    # Output options
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Output directory for generated files (default: output)"
    )
    
    # Video options
    parser.add_argument(
        "--difficulty",
        choices=["beginner", "intermediate", "advanced"],
        default="intermediate",
        help="Difficulty level (default: intermediate)"
    )
    
    parser.add_argument(
        "--quality",
        choices=["low", "medium", "high"],
        default="medium",
        help="Video quality (default: medium)"
    )
    
    parser.add_argument(
        "--no-narration",
        action="store_true",
        help="Disable text-to-speech narration"
    )
    
    parser.add_argument(
        "--no-music",
        action="store_true",
        help="Disable background music"
    )
    
    parser.add_argument(
        "--no-subtitles",
        action="store_true",
        help="Disable subtitles"
    )
    
    # Additional options
    parser.add_argument(
        "--save-scripts",
        action="store_true",
        help="Save Manim scripts to files"
    )
    
    parser.add_argument(
        "--save-report",
        action="store_true",
        help="Save detailed breakdown report"
    )
    
    parser.add_argument(
        "--background-music",
        help="Path to background music file (MP3/WAV)"
    )
    
    # Utility commands
    parser.add_argument(
        "--list-topics",
        action="store_true",
        help="List supported educational topics"
    )
    
    parser.add_argument(
        "--examples",
        action="store_true",
        help="Generate example videos for common topics"
    )
    
    parser.add_argument(
        "--validate",
        help="Validate if a topic is supported"
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Initialize video generator
    generator = EducationalVideoGenerator(output_dir=args.output_dir)
    
    try:
        # Handle utility commands
        if args.list_topics:
            print("📚 Supported Educational Topics:")
            print("=" * 40)
            topics = generator.get_supported_topics()
            for i, topic in enumerate(topics, 1):
                print(f"{i:2d}. {topic}")
            return
        
        if args.validate:
            validation = generator.validate_topic(args.validate)
            print(f"Topic: {args.validate}")
            print(f"Supported: {validation['supported']}")
            print(f"Confidence: {validation['confidence']}")
            if validation['suggestions']:
                print(f"Suggestions: {', '.join(validation['suggestions'])}")
            return
        
        if args.examples:
            print("🎯 Generating example videos...")
            results = generator.create_example_videos()
            
            successful = [r for r in results if r.success]
            failed = [r for r in results if not r.success]
            
            print(f"\n✅ Successfully generated {len(successful)} videos:")
            for result in successful:
                print(f"   • {result.topic} ({result.final_video.duration:.1f}s)")
            
            if failed:
                print(f"\n❌ Failed to generate {len(failed)} videos:")
                for result in failed:
                    print(f"   • {result.topic}: {result.error_message}")
            
            return
        
        # Check if topic is provided
        if not args.topic:
            parser.error("Topic is required unless using --list-topics, --examples, or --validate")
        
        # Generate video
        print(f"🎓 Generating educational video: {args.topic}")
        print("=" * 50)
        
        # Configuration
        config = VideoGenerationConfig(
            topic=args.topic,
            difficulty=args.difficulty,
            include_narration=not args.no_narration,
            include_background_music=not args.no_music,
            include_subtitles=not args.no_subtitles,
            video_quality=args.quality,
            background_music_file=args.background_music
        )
        
        # Show configuration
        print(f"Topic: {config.topic}")
        print(f"Difficulty: {config.difficulty}")
        print(f"Narration: {config.include_narration}")
        print(f"Background Music: {config.include_background_music}")
        print(f"Subtitles: {config.include_subtitles}")
        print(f"Quality: {config.video_quality}")
        print(f"Output Directory: {args.output_dir}")
        print()
        
        # Generate video
        print("🚀 Starting video generation...")
        result = generator.generate_video(config)
        
        if result.success:
            print("✅ Video generated successfully!")
            print(f"📁 Output file: {result.final_video.video_file}")
            print(f"⏱️  Duration: {result.final_video.duration:.1f} seconds")
            print(f"📊 Generation time: {result.generation_time:.1f} seconds")
            
            # Save additional files if requested
            if args.save_scripts:
                print("\n📝 Saving Manim scripts...")
                generator.save_manim_scripts(result.animations, config.topic)
            
            if args.save_report:
                print("📊 Saving breakdown report...")
                generator.save_breakdown_report(result.breakdown, config.topic)
            
            print("🎉 Video generation complete!")
            
        else:
            print(f"❌ Video generation failed: {result.error_message}")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n⚠️  Video generation interrupted by user")
        sys.exit(1)
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)
    
    finally:
        # Cleanup
        generator.cleanup()


if __name__ == "__main__":
    main()