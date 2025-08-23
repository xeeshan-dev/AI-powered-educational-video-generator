"""
Video Assembler - Combines Manim animations with narration using FFmpeg.
"""

import os
import subprocess
import tempfile
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
import ffmpeg
from .concept_analyzer import ConceptBreakdown
from .animation_generator import AnimationScene
from .tts_generator import NarrationScript


@dataclass
class VideoSegment:
    """Represents a video segment with timing."""
    video_file: str
    audio_file: str
    start_time: float
    end_time: float
    duration: float


@dataclass
class FinalVideo:
    """Represents the final assembled video."""
    topic: str
    video_file: str
    duration: float
    resolution: str
    format: str


class VideoAssembler:
    """Assembles final educational videos from animations and narration."""
    
    def __init__(self, output_dir: str = "output/videos"):
        self.output_dir = output_dir
        self.temp_dir = tempfile.mkdtemp()
        
        # Create output directory
        os.makedirs(self.output_dir, exist_ok=True)
    
    def assemble_video(self, breakdown: ConceptBreakdown, 
                      animations: List[AnimationScene], 
                      narration: NarrationScript,
                      background_music: Optional[str] = None) -> FinalVideo:
        """Assembles a complete educational video."""
        
        # Step 1: Render Manim animations
        video_segments = self._render_animations(breakdown, animations)
        
        # Step 2: Combine video segments
        combined_video = self._combine_video_segments(video_segments, breakdown.topic)
        
        # Step 3: Add narration and background music
        final_video = self._add_audio_to_video(
            combined_video, 
            narration.output_file, 
            background_music,
            breakdown.topic
        )
        
        return FinalVideo(
            topic=breakdown.topic,
            video_file=final_video,
            duration=breakdown.total_duration,
            resolution="1920x1080",
            format="mp4"
        )
    
    def _render_animations(self, breakdown: ConceptBreakdown, 
                         animations: List[AnimationScene]) -> List[VideoSegment]:
        """Renders Manim animations to video files."""
        
        video_segments = []
        current_time = 0.0
        
        for i, animation in enumerate(animations):
            # Create temporary Python file for Manim
            temp_py_file = os.path.join(self.temp_dir, f"scene_{i}.py")
            
            with open(temp_py_file, 'w') as f:
                f.write(animation.manim_code)
            
            # Render the animation
            video_file = self._render_manim_scene(temp_py_file, animation.scene_name)
            
            # Create video segment
            segment = VideoSegment(
                video_file=video_file,
                audio_file="",  # Will be added later
                start_time=current_time,
                end_time=current_time + animation.duration,
                duration=animation.duration
            )
            video_segments.append(segment)
            
            current_time += animation.duration
        
        return video_segments
    
    def _render_manim_scene(self, py_file: str, scene_name: str) -> str:
        """Renders a single Manim scene."""
        
        output_file = os.path.join(self.output_dir, f"{scene_name}.mp4")
        
        # Manim command
        cmd = [
            "manim",
            "-pql",  # Preview, quality low, render last scene
            py_file,
            scene_name
        ]
        
        try:
            # Run Manim
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.temp_dir)
            
            if result.returncode != 0:
                print(f"Manim rendering failed: {result.stderr}")
                # Create a placeholder video
                return self._create_placeholder_video(output_file, 10.0)
            
            # Find the output file
            media_dir = os.path.join(self.temp_dir, "media", "videos")
            if os.path.exists(media_dir):
                for root, dirs, files in os.walk(media_dir):
                    for file in files:
                        if file.endswith(".mp4") and scene_name in file:
                            source_file = os.path.join(root, file)
                            # Copy to output directory
                            import shutil
                            shutil.copy2(source_file, output_file)
                            return output_file
            
            # If no file found, create placeholder
            return self._create_placeholder_video(output_file, 10.0)
            
        except Exception as e:
            print(f"Error rendering Manim scene: {e}")
            return self._create_placeholder_video(output_file, 10.0)
    
    def _create_placeholder_video(self, output_file: str, duration: float) -> str:
        """Creates a placeholder video when rendering fails."""
        
        # Create a simple colored video using FFmpeg
        cmd = [
            "ffmpeg",
            "-f", "lavfi",
            "-i", f"color=c=blue:size=1920x1080:duration={duration}",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            output_file,
            "-y"  # Overwrite output file
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return output_file
        except subprocess.CalledProcessError:
            # If FFmpeg fails, return empty string
            return ""
    
    def _combine_video_segments(self, segments: List[VideoSegment], topic: str) -> str:
        """Combines multiple video segments into one."""
        
        if not segments:
            return ""
        
        if len(segments) == 1:
            return segments[0].video_file
        
        # Create a file list for FFmpeg
        file_list = os.path.join(self.temp_dir, "file_list.txt")
        
        with open(file_list, 'w') as f:
            for segment in segments:
                if os.path.exists(segment.video_file):
                    f.write(f"file '{segment.video_file}'\n")
        
        # Output file
        combined_file = os.path.join(self.output_dir, f"{topic.replace(' ', '_')}_combined.mp4")
        
        # FFmpeg command to concatenate videos
        cmd = [
            "ffmpeg",
            "-f", "concat",
            "-safe", "0",
            "-i", file_list,
            "-c", "copy",
            combined_file,
            "-y"
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return combined_file
        except subprocess.CalledProcessError as e:
            print(f"Error combining video segments: {e}")
            # Return the first segment if combination fails
            return segments[0].video_file if segments else ""
    
    def _add_audio_to_video(self, video_file: str, audio_file: str, 
                           background_music: Optional[str], topic: str) -> str:
        """Adds narration and background music to the video."""
        
        if not os.path.exists(video_file) or not os.path.exists(audio_file):
            print("Video or audio file not found")
            return video_file
        
        # Final output file
        final_file = os.path.join(self.output_dir, f"{topic.replace(' ', '_')}_final.mp4")
        
        if background_music and os.path.exists(background_music):
            # Mix audio files first
            mixed_audio = self._mix_audio_files(audio_file, background_music)
            audio_input = mixed_audio
        else:
            audio_input = audio_file
        
        # FFmpeg command to add audio to video
        cmd = [
            "ffmpeg",
            "-i", video_file,
            "-i", audio_input,
            "-c:v", "copy",
            "-c:a", "aac",
            "-shortest",  # End when shortest input ends
            final_file,
            "-y"
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return final_file
        except subprocess.CalledProcessError as e:
            print(f"Error adding audio to video: {e}")
            return video_file
    
    def _mix_audio_files(self, narration_file: str, music_file: str) -> str:
        """Mixes narration and background music."""
        
        mixed_file = os.path.join(self.temp_dir, "mixed_audio.mp3")
        
        # FFmpeg command to mix audio files
        cmd = [
            "ffmpeg",
            "-i", narration_file,
            "-i", music_file,
            "-filter_complex", "[0:a]volume=1.0[narration];[1:a]volume=0.3[music];[narration][music]amix=inputs=2:duration=longest",
            "-c:a", "mp3",
            mixed_file,
            "-y"
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return mixed_file
        except subprocess.CalledProcessError as e:
            print(f"Error mixing audio files: {e}")
            return narration_file
    
    def create_video_with_transitions(self, breakdown: ConceptBreakdown,
                                    animations: List[AnimationScene],
                                    narration: NarrationScript,
                                    transition_duration: float = 1.0) -> FinalVideo:
        """Creates a video with smooth transitions between segments."""
        
        # This is a more advanced version that adds transitions
        # For now, we'll use the basic assembly method
        return self.assemble_video(breakdown, animations, narration)
    
    def optimize_video(self, video_file: str, target_size_mb: int = 50) -> str:
        """Optimizes video file size."""
        
        if not os.path.exists(video_file):
            return video_file
        
        # Get video duration
        probe_cmd = [
            "ffprobe",
            "-v", "quiet",
            "-show_entries", "format=duration",
            "-of", "csv=p=0",
            video_file
        ]
        
        try:
            result = subprocess.run(probe_cmd, capture_output=True, text=True, check=True)
            duration = float(result.stdout.strip())
        except:
            duration = 60.0  # Default duration
        
        # Calculate target bitrate
        target_size_bits = target_size_mb * 8 * 1024 * 1024
        target_bitrate = int(target_size_bits / duration)
        
        # Optimized output file
        optimized_file = video_file.replace('.mp4', '_optimized.mp4')
        
        # FFmpeg optimization command
        cmd = [
            "ffmpeg",
            "-i", video_file,
            "-c:v", "libx264",
            "-preset", "medium",
            "-crf", "23",
            "-b:v", str(target_bitrate),
            "-maxrate", str(target_bitrate * 2),
            "-bufsize", str(target_bitrate * 4),
            "-c:a", "aac",
            "-b:a", "128k",
            optimized_file,
            "-y"
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return optimized_file
        except subprocess.CalledProcessError as e:
            print(f"Error optimizing video: {e}")
            return video_file
    
    def add_subtitles(self, video_file: str, narration: NarrationScript) -> str:
        """Adds subtitles to the video."""
        
        if not os.path.exists(video_file):
            return video_file
        
        # Create subtitle file
        subtitle_file = os.path.join(self.temp_dir, "subtitles.srt")
        
        with open(subtitle_file, 'w', encoding='utf-8') as f:
            for i, segment in enumerate(narration.segments):
                # Convert times to SRT format (HH:MM:SS,mmm)
                start_time = self._seconds_to_srt_time(segment.start_time)
                end_time = self._seconds_to_srt_time(segment.end_time)
                
                f.write(f"{i+1}\n")
                f.write(f"{start_time} --> {end_time}\n")
                f.write(f"{segment.text}\n\n")
        
        # Output file with subtitles
        subtitled_file = video_file.replace('.mp4', '_subtitled.mp4')
        
        # FFmpeg command to add subtitles
        cmd = [
            "ffmpeg",
            "-i", video_file,
            "-vf", f"subtitles={subtitle_file}:force_style='FontSize=24,PrimaryColour=&Hffffff&,OutlineColour=&H000000&,BorderStyle=3'",
            "-c:a", "copy",
            subtitled_file,
            "-y"
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            return subtitled_file
        except subprocess.CalledProcessError as e:
            print(f"Error adding subtitles: {e}")
            return video_file
    
    def _seconds_to_srt_time(self, seconds: float) -> str:
        """Converts seconds to SRT time format."""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millisecs = int((seconds % 1) * 1000)
        
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millisecs:03d}"
    
    def cleanup_temp_files(self):
        """Cleans up temporary files."""
        import shutil
        try:
            shutil.rmtree(self.temp_dir)
        except Exception as e:
            print(f"Error cleaning up temp files: {e}")
    
    def __del__(self):
        """Cleanup when object is destroyed."""
        self.cleanup_temp_files()