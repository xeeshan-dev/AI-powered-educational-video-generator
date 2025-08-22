"""
Main Video Generator - Orchestrates the entire educational video creation process.
"""

import os
import json
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, asdict
from .concept_analyzer import ConceptAnalyzer, ConceptBreakdown
from .animation_generator import AnimationGenerator, AnimationScene
from .tts_generator import TTSGenerator, NarrationScript
from .video_assembler import VideoAssembler, FinalVideo


@dataclass
class VideoGenerationConfig:
    """Configuration for video generation."""
    topic: str
    difficulty: str = "intermediate"
    include_narration: bool = True
    include_background_music: bool = True
    include_subtitles: bool = True
    video_quality: str = "medium"  # low, medium, high
    output_format: str = "mp4"
    target_duration: Optional[float] = None
    background_music_file: Optional[str] = None


@dataclass
class VideoGenerationResult:
    """Result of video generation process."""
    success: bool
    topic: str
    final_video: Optional[FinalVideo]
    breakdown: Optional[ConceptBreakdown]
    animations: List[AnimationScene]
    narration: Optional[NarrationScript]
    error_message: Optional[str] = None
    generation_time: float = 0.0


class EducationalVideoGenerator:
    """Main class that orchestrates educational video generation."""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        self.concept_analyzer = ConceptAnalyzer()
        self.animation_generator = AnimationGenerator()
        self.tts_generator = TTSGenerator(os.path.join(output_dir, "audio"))
        self.video_assembler = VideoAssembler(os.path.join(output_dir, "videos"))
        
        # Create output directories
        os.makedirs(output_dir, exist_ok=True)
        os.makedirs(os.path.join(output_dir, "audio"), exist_ok=True)
        os.makedirs(os.path.join(output_dir, "videos"), exist_ok=True)
        os.makedirs(os.path.join(output_dir, "manim_scripts"), exist_ok=True)
    
    def generate_video(self, config: VideoGenerationConfig) -> VideoGenerationResult:
        """Generates a complete educational video."""
        
        import time
        start_time = time.time()
        
        try:
            # Step 1: Analyze the concept
            print(f"Analyzing concept: {config.topic}")
            breakdown = self.concept_analyzer.analyze_concept(
                config.topic, 
                config.difficulty
            )
            
            # Step 2: Generate animations
            print("Generating animations...")
            animations = self.animation_generator.generate_animations(breakdown)
            
            # Step 3: Generate narration
            narration = None
            if config.include_narration:
                print("Generating narration...")
                narration = self._generate_narration(breakdown, animations)
            
            # Step 4: Assemble the video
            print("Assembling video...")
            final_video = self._assemble_video(
                breakdown, 
                animations, 
                narration, 
                config
            )
            
            # Step 5: Add subtitles if requested
            if config.include_subtitles and narration:
                print("Adding subtitles...")
                final_video.video_file = self.video_assembler.add_subtitles(
                    final_video.video_file, 
                    narration
                )
            
            # Step 6: Optimize video if needed
            if config.video_quality == "low":
                print("Optimizing video...")
                final_video.video_file = self.video_assembler.optimize_video(
                    final_video.video_file, 
                    target_size_mb=25
                )
            
            generation_time = time.time() - start_time
            
            return VideoGenerationResult(
                success=True,
                topic=config.topic,
                final_video=final_video,
                breakdown=breakdown,
                animations=animations,
                narration=narration,
                generation_time=generation_time
            )
            
        except Exception as e:
            generation_time = time.time() - start_time
            return VideoGenerationResult(
                success=False,
                topic=config.topic,
                final_video=None,
                breakdown=None,
                animations=[],
                narration=None,
                error_message=str(e),
                generation_time=generation_time
            )
    
    def _generate_narration(self, breakdown: ConceptBreakdown, 
                          animations: List[AnimationScene]) -> NarrationScript:
        """Generates narration for the video."""
        
        # Convert steps to the format expected by TTS generator
        steps_data = []
        for step in breakdown.steps:
            steps_data.append({
                'narration': step.narration,
                'duration': step.duration
            })
        
        # Generate narration with timing
        narration_timing = [animation.narration_timing for animation in animations]
        return self.tts_generator.generate_narration_with_timing(
            breakdown.topic, 
            steps_data, 
            narration_timing
        )
    
    def _assemble_video(self, breakdown: ConceptBreakdown, 
                       animations: List[AnimationScene], 
                       narration: Optional[NarrationScript],
                       config: VideoGenerationConfig) -> FinalVideo:
        """Assembles the final video."""
        
        background_music = None
        if config.include_background_music:
            if config.background_music_file and os.path.exists(config.background_music_file):
                background_music = config.background_music_file
            else:
                # Generate simple background music
                background_music = self.tts_generator._create_simple_background_music()
        
        return self.video_assembler.assemble_video(
            breakdown, 
            animations, 
            narration, 
            background_music
        )
    
    def generate_from_text(self, topic: str, difficulty: str = "intermediate", 
                          **kwargs) -> VideoGenerationResult:
        """Convenience method to generate video from just a topic string."""
        
        config = VideoGenerationConfig(
            topic=topic,
            difficulty=difficulty,
            **kwargs
        )
        
        return self.generate_video(config)
    
    def save_manim_scripts(self, animations: List[AnimationScene], topic: str):
        """Saves Manim scripts to files for manual editing."""
        
        scripts_dir = os.path.join(self.output_dir, "manim_scripts", topic.replace(" ", "_"))
        os.makedirs(scripts_dir, exist_ok=True)
        
        for i, animation in enumerate(animations):
            script_file = os.path.join(scripts_dir, f"step_{i+1}.py")
            with open(script_file, 'w') as f:
                f.write(animation.manim_code)
        
        print(f"Manim scripts saved to: {scripts_dir}")
    
    def save_breakdown_report(self, breakdown: ConceptBreakdown, topic: str):
        """Saves a detailed breakdown report."""
        
        report_file = os.path.join(self.output_dir, f"{topic.replace(' ', '_')}_breakdown.json")
        
        # Convert breakdown to dictionary
        breakdown_dict = {
            'topic': breakdown.topic,
            'difficulty_level': breakdown.difficulty_level,
            'target_audience': breakdown.target_audience,
            'total_duration': breakdown.total_duration,
            'prerequisites': breakdown.prerequisites,
            'learning_objectives': breakdown.learning_objectives,
            'steps': []
        }
        
        for step in breakdown.steps:
            step_dict = {
                'step_number': step.step_number,
                'title': step.title,
                'description': step.description,
                'animation_type': step.animation_type,
                'duration': step.duration,
                'narration': step.narration,
                'visual_elements': step.visual_elements,
                'code_requirements': step.code_requirements
            }
            breakdown_dict['steps'].append(step_dict)
        
        with open(report_file, 'w') as f:
            json.dump(breakdown_dict, f, indent=2)
        
        print(f"Breakdown report saved to: {report_file}")
    
    def create_example_videos(self):
        """Creates example videos for common educational topics."""
        
        example_topics = [
            "Pythagoras theorem",
            "Newton's laws of motion",
            "Derivatives in calculus",
            "Basic statistics"
        ]
        
        results = []
        
        for topic in example_topics:
            print(f"\nGenerating example video: {topic}")
            result = self.generate_from_text(topic, difficulty="intermediate")
            results.append(result)
            
            if result.success:
                print(f"✓ Successfully generated video: {result.final_video.video_file}")
            else:
                print(f"✗ Failed to generate video: {result.error_message}")
        
        return results
    
    def get_supported_topics(self) -> List[str]:
        """Returns a list of supported educational topics."""
        
        return [
            "Pythagoras theorem",
            "Newton's laws of motion", 
            "Derivatives in calculus",
            "Basic statistics",
            "Algebraic equations",
            "Geometric shapes",
            "Physics forces",
            "Data visualization"
        ]
    
    def validate_topic(self, topic: str) -> Dict[str, Any]:
        """Validates if a topic is supported and provides suggestions."""
        
        topic_lower = topic.lower()
        supported_topics = [t.lower() for t in self.get_supported_topics()]
        
        # Check for exact matches
        if topic_lower in supported_topics:
            return {
                'supported': True,
                'confidence': 'high',
                'suggestions': []
            }
        
        # Check for partial matches
        suggestions = []
        for supported_topic in supported_topics:
            if any(word in topic_lower for word in supported_topic.split()):
                suggestions.append(supported_topic)
        
        if suggestions:
            return {
                'supported': True,
                'confidence': 'medium',
                'suggestions': suggestions
            }
        
        # Check for concept type
        concept_types = {
            'geometry': ['triangle', 'circle', 'square', 'shape', 'area', 'perimeter'],
            'physics': ['force', 'motion', 'energy', 'velocity', 'acceleration'],
            'calculus': ['derivative', 'integral', 'slope', 'function', 'limit'],
            'statistics': ['mean', 'median', 'data', 'graph', 'distribution'],
            'algebra': ['equation', 'variable', 'solve', 'polynomial']
        }
        
        detected_type = None
        for concept_type, keywords in concept_types.items():
            if any(keyword in topic_lower for keyword in keywords):
                detected_type = concept_type
                break
        
        if detected_type:
            return {
                'supported': True,
                'confidence': 'low',
                'suggestions': [f"Similar {detected_type} topics"],
                'concept_type': detected_type
            }
        
        return {
            'supported': False,
            'confidence': 'none',
            'suggestions': self.get_supported_topics()
        }
    
    def cleanup(self):
        """Cleans up temporary files and resources."""
        self.video_assembler.cleanup_temp_files()
    
    def __del__(self):
        """Cleanup when object is destroyed."""
        self.cleanup()