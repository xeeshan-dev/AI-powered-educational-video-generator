"""
Streamlit Web Interface for AI Educational Video Generator
"""

import streamlit as st
import os
import sys
from pathlib import Path
import time
import json

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig
from src.concept_analyzer import ConceptAnalyzer


def main():
    st.set_page_config(
        page_title="AI Educational Video Generator",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🎓 AI Educational Video Generator")
    st.markdown("Create engaging educational videos with AI-powered animations and narration")
    
    # Initialize the video generator
    if 'video_generator' not in st.session_state:
        st.session_state.video_generator = EducationalVideoGenerator()
    
    # Sidebar
    with st.sidebar:
        st.header("Settings")
        
        # Topic input
        topic = st.text_input(
            "Educational Topic",
            placeholder="e.g., Pythagoras theorem, Newton's laws, Derivatives",
            help="Enter the educational concept you want to explain"
        )
        
        # Difficulty level
        difficulty = st.selectbox(
            "Difficulty Level",
            ["beginner", "intermediate", "advanced"],
            index=1
        )
        
        # Video options
        st.subheader("Video Options")
        include_narration = st.checkbox("Include Narration", value=True)
        include_background_music = st.checkbox("Include Background Music", value=True)
        include_subtitles = st.checkbox("Include Subtitles", value=True)
        
        # Video quality
        video_quality = st.selectbox(
            "Video Quality",
            ["low", "medium", "high"],
            index=1,
            help="Lower quality = smaller file size"
        )
        
        # Background music file
        background_music_file = st.file_uploader(
            "Background Music (Optional)",
            type=['mp3', 'wav'],
            help="Upload your own background music file"
        )
        
        # Generate button
        generate_button = st.button(
            "🎬 Generate Video",
            type="primary",
            use_container_width=True
        )
        
        # Example topics
        st.subheader("Example Topics")
        example_topics = st.session_state.video_generator.get_supported_topics()
        for example in example_topics:
            if st.button(example, key=f"example_{example}"):
                st.session_state.topic = example
                st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("Video Generation")
        
        if topic:
            # Validate topic
            validation = st.session_state.video_generator.validate_topic(topic)
            
            if validation['supported']:
                st.success(f"✅ Topic supported (confidence: {validation['confidence']})")
                if validation['suggestions']:
                    st.info(f"💡 Suggestions: {', '.join(validation['suggestions'])}")
            else:
                st.warning("⚠️ Topic may not be fully supported")
                st.info(f"💡 Try these topics: {', '.join(validation['suggestions'][:3])}")
            
            # Show topic details
            with st.expander("Topic Analysis", expanded=True):
                concept_analyzer = ConceptAnalyzer()
                breakdown = concept_analyzer.analyze_concept(topic, difficulty)
                
                st.write(f"**Topic:** {breakdown.topic}")
                st.write(f"**Difficulty:** {breakdown.difficulty_level}")
                st.write(f"**Target Audience:** {breakdown.target_audience}")
                st.write(f"**Estimated Duration:** {breakdown.total_duration:.1f} seconds")
                
                st.write("**Learning Objectives:**")
                for objective in breakdown.learning_objectives:
                    st.write(f"• {objective}")
                
                st.write("**Prerequisites:**")
                for prereq in breakdown.prerequisites:
                    st.write(f"• {prereq}")
                
                st.write("**Teaching Steps:**")
                for step in breakdown.steps:
                    st.write(f"**{step.step_number}. {step.title}** ({step.duration}s)")
                    st.write(f"   {step.description}")
        
        # Generate video
        if generate_button and topic:
            with st.spinner("Generating educational video..."):
                # Create progress bar
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Configuration
                config = VideoGenerationConfig(
                    topic=topic,
                    difficulty=difficulty,
                    include_narration=include_narration,
                    include_background_music=include_background_music,
                    include_subtitles=include_subtitles,
                    video_quality=video_quality,
                    background_music_file=background_music_file.name if background_music_file else None
                )
                
                # Update progress
                progress_bar.progress(10)
                status_text.text("Analyzing concept...")
                
                # Generate video
                result = st.session_state.video_generator.generate_video(config)
                
                progress_bar.progress(100)
                status_text.text("Video generation complete!")
                
                if result.success:
                    st.success("✅ Video generated successfully!")
                    
                    # Display video
                    if os.path.exists(result.final_video.video_file):
                        st.video(result.final_video.video_file)
                        
                        # Download button
                        with open(result.final_video.video_file, "rb") as file:
                            st.download_button(
                                label="📥 Download Video",
                                data=file.read(),
                                file_name=f"{topic.replace(' ', '_')}_educational_video.mp4",
                                mime="video/mp4"
                            )
                    
                    # Show generation details
                    with st.expander("Generation Details"):
                        st.write(f"**Generation Time:** {result.generation_time:.1f} seconds")
                        st.write(f"**Video Duration:** {result.final_video.duration:.1f} seconds")
                        st.write(f"**Resolution:** {result.final_video.resolution}")
                        st.write(f"**Format:** {result.final_video.format}")
                        
                        if result.narration:
                            st.write(f"**Narration File:** {result.narration.output_file}")
                        
                        st.write(f"**Output Directory:** {st.session_state.video_generator.output_dir}")
                else:
                    st.error(f"❌ Video generation failed: {result.error_message}")
    
    with col2:
        st.header("Quick Actions")
        
        # Generate example videos
        if st.button("🎯 Generate Example Videos", use_container_width=True):
            with st.spinner("Generating example videos..."):
                results = st.session_state.video_generator.create_example_videos()
                
                st.success(f"Generated {len([r for r in results if r.success])} example videos")
                
                for result in results:
                    if result.success:
                        st.write(f"✅ {result.topic}")
                    else:
                        st.write(f"❌ {result.topic}: {result.error_message}")
        
        # Save Manim scripts
        if st.button("📝 Save Manim Scripts", use_container_width=True):
            if 'breakdown' in locals():
                animations = st.session_state.video_generator.animation_generator.generate_animations(breakdown)
                st.session_state.video_generator.save_manim_scripts(animations, topic)
                st.success("Manim scripts saved!")
        
        # Save breakdown report
        if st.button("📊 Save Breakdown Report", use_container_width=True):
            if 'breakdown' in locals():
                st.session_state.video_generator.save_breakdown_report(breakdown, topic)
                st.success("Breakdown report saved!")
        
        st.header("Help")
        
        with st.expander("How to use"):
            st.markdown("""
            1. **Enter a topic** - Type an educational concept you want to explain
            2. **Choose settings** - Adjust difficulty, quality, and options
            3. **Generate video** - Click the generate button to create your video
            4. **Download** - Save your educational video for use
            
            **Supported topics include:**
            - Mathematics (Pythagoras theorem, derivatives, algebra)
            - Physics (Newton's laws, forces, motion)
            - Statistics (data analysis, distributions)
            - And more!
            """)
        
        with st.expander("Technical Details"):
            st.markdown("""
            **Technologies used:**
            - **Manim** - Mathematical animations
            - **gTTS** - Text-to-speech narration
            - **FFmpeg** - Video processing
            - **Streamlit** - Web interface
            
            **Output files:**
            - MP4 video files
            - Audio narration files
            - Manim Python scripts
            - Detailed breakdown reports
            """)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "Built with ❤️ using Manim, Streamlit, and AI | "
        "[GitHub](https://github.com/your-repo) | "
        "[Documentation](https://docs.example.com)"
    )


if __name__ == "__main__":
    main()