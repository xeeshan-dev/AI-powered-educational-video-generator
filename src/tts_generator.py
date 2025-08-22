"""
Text-to-Speech Generator - Creates narration audio for educational videos.
"""

import os
import tempfile
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from gtts import gTTS
from pydub import AudioSegment
import numpy as np


@dataclass
class NarrationSegment:
    """Represents a single narration segment with timing."""
    text: str
    start_time: float
    end_time: float
    audio_file: str


@dataclass
class NarrationScript:
    """Complete narration script for an educational video."""
    topic: str
    segments: List[NarrationSegment]
    total_duration: float
    output_file: str


class TTSGenerator:
    """Generates text-to-speech narration for educational videos."""
    
    def __init__(self, output_dir: str = "output/audio"):
        self.output_dir = output_dir
        self.voice_settings = {
            "language": "en",
            "slow": False,
            "tld": "com"
        }
        
        # Create output directory if it doesn't exist
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_narration(self, topic: str, steps: List[Dict[str, Any]]) -> NarrationScript:
        """Generates complete narration for a video."""
        
        segments = []
        current_time = 0.0
        
        for i, step in enumerate(steps):
            # Split narration into sentences for better timing
            sentences = self._split_into_sentences(step['narration'])
            
            # Calculate timing for each sentence
            step_duration = step['duration']
            sentence_duration = step_duration / len(sentences)
            
            for j, sentence in enumerate(sentences):
                start_time = current_time + (j * sentence_duration)
                end_time = start_time + sentence_duration
                
                # Generate audio for this sentence
                audio_file = self._generate_audio_segment(
                    sentence, 
                    topic, 
                    i + 1, 
                    j + 1
                )
                
                segment = NarrationSegment(
                    text=sentence,
                    start_time=start_time,
                    end_time=end_time,
                    audio_file=audio_file
                )
                segments.append(segment)
            
            current_time += step_duration
        
        # Combine all audio segments
        combined_audio = self._combine_audio_segments(segments, topic)
        
        return NarrationScript(
            topic=topic,
            segments=segments,
            total_duration=current_time,
            output_file=combined_audio
        )
    
    def _split_into_sentences(self, text: str) -> List[str]:
        """Splits text into sentences for better timing control."""
        # Simple sentence splitting - can be improved with NLP
        sentences = []
        current_sentence = ""
        
        for char in text:
            current_sentence += char
            if char in '.!?':
                sentences.append(current_sentence.strip())
                current_sentence = ""
        
        # Add any remaining text
        if current_sentence.strip():
            sentences.append(current_sentence.strip())
        
        return sentences
    
    def _generate_audio_segment(self, text: str, topic: str, step_num: int, sentence_num: int) -> str:
        """Generates audio for a single text segment."""
        
        # Create filename
        filename = f"{topic.replace(' ', '_')}_step_{step_num}_sentence_{sentence_num}.mp3"
        filepath = os.path.join(self.output_dir, filename)
        
        # Generate TTS
        try:
            tts = gTTS(text=text, **self.voice_settings)
            tts.save(filepath)
            return filepath
        except Exception as e:
            print(f"Error generating TTS for '{text}': {e}")
            # Return a silent audio file as fallback
            return self._create_silent_audio(filepath, 1.0)
    
    def _create_silent_audio(self, filepath: str, duration: float) -> str:
        """Creates a silent audio file as fallback."""
        # Create 1 second of silence
        silence = AudioSegment.silent(duration=int(duration * 1000))
        silence.export(filepath, format="mp3")
        return filepath
    
    def _combine_audio_segments(self, segments: List[NarrationSegment], topic: str) -> str:
        """Combines all audio segments into a single file."""
        
        combined_filename = f"{topic.replace(' ', '_')}_complete_narration.mp3"
        combined_filepath = os.path.join(self.output_dir, combined_filename)
        
        # Load and combine audio segments
        combined_audio = AudioSegment.empty()
        
        for segment in segments:
            try:
                audio = AudioSegment.from_mp3(segment.audio_file)
                combined_audio += audio
            except Exception as e:
                print(f"Error loading audio file {segment.audio_file}: {e}")
                # Add silence as fallback
                silence = AudioSegment.silent(duration=int((segment.end_time - segment.start_time) * 1000))
                combined_audio += silence
        
        # Export combined audio
        combined_audio.export(combined_filepath, format="mp3")
        return combined_filepath
    
    def generate_narration_with_timing(self, topic: str, steps: List[Dict[str, Any]], 
                                     narration_timing: List[List[float]]) -> NarrationScript:
        """Generates narration with specific timing for each step."""
        
        segments = []
        current_time = 0.0
        
        for i, (step, timing) in enumerate(zip(steps, narration_timing)):
            sentences = self._split_into_sentences(step['narration'])
            
            # Use provided timing or fall back to even distribution
            if len(timing) >= len(sentences):
                step_timing = timing[:len(sentences)]
            else:
                # Evenly distribute timing
                step_timing = np.linspace(0, step['duration'], len(sentences) + 1)[:-1]
            
            for j, (sentence, start_offset) in enumerate(zip(sentences, step_timing)):
                start_time = current_time + start_offset
                
                # Estimate end time (can be improved with actual audio duration)
                estimated_duration = len(sentence.split()) * 0.5  # Rough estimate: 0.5s per word
                end_time = start_time + estimated_duration
                
                # Generate audio for this sentence
                audio_file = self._generate_audio_segment(
                    sentence, 
                    topic, 
                    i + 1, 
                    j + 1
                )
                
                segment = NarrationSegment(
                    text=sentence,
                    start_time=start_time,
                    end_time=end_time,
                    audio_file=audio_file
                )
                segments.append(segment)
            
            current_time += step['duration']
        
        # Combine all audio segments
        combined_audio = self._combine_audio_segments(segments, topic)
        
        return NarrationScript(
            topic=topic,
            segments=segments,
            total_duration=current_time,
            output_file=combined_audio
        )
    
    def adjust_audio_timing(self, narration_script: NarrationScript, 
                          target_durations: List[float]) -> NarrationScript:
        """Adjusts audio timing to match target durations."""
        
        # This is a simplified version - in practice, you'd want to use
        # audio processing to speed up/slow down audio without pitch changes
        
        adjusted_segments = []
        current_time = 0.0
        
        for i, (segment, target_duration) in enumerate(zip(narration_script.segments, target_durations)):
            # Load audio and adjust duration
            try:
                audio = AudioSegment.from_mp3(segment.audio_file)
                
                # Calculate speed factor
                original_duration = len(audio) / 1000.0  # Convert to seconds
                speed_factor = original_duration / target_duration
                
                # Adjust speed (this is a simple approach - for better quality,
                # you'd want to use more sophisticated audio processing)
                if speed_factor != 1.0:
                    # Simple speed adjustment (affects pitch)
                    adjusted_audio = audio._spawn(audio.raw_data, overrides={
                        "frame_rate": int(audio.frame_rate * speed_factor)
                    })
                    adjusted_audio = adjusted_audio.set_frame_rate(audio.frame_rate)
                else:
                    adjusted_audio = audio
                
                # Save adjusted audio
                adjusted_filename = f"adjusted_{os.path.basename(segment.audio_file)}"
                adjusted_filepath = os.path.join(self.output_dir, adjusted_filename)
                adjusted_audio.export(adjusted_filepath, format="mp3")
                
                adjusted_segment = NarrationSegment(
                    text=segment.text,
                    start_time=current_time,
                    end_time=current_time + target_duration,
                    audio_file=adjusted_filepath
                )
                adjusted_segments.append(adjusted_segment)
                
                current_time += target_duration
                
            except Exception as e:
                print(f"Error adjusting audio timing: {e}")
                # Keep original segment
                adjusted_segments.append(segment)
                current_time += (segment.end_time - segment.start_time)
        
        # Recombine adjusted audio
        combined_audio = self._combine_audio_segments(adjusted_segments, narration_script.topic)
        
        return NarrationScript(
            topic=narration_script.topic,
            segments=adjusted_segments,
            total_duration=current_time,
            output_file=combined_audio
        )
    
    def add_background_music(self, narration_file: str, music_file: Optional[str] = None) -> str:
        """Adds background music to the narration."""
        
        if music_file is None:
            # Create a simple background track
            music_file = self._create_simple_background_music()
        
        # Load audio files
        narration = AudioSegment.from_mp3(narration_file)
        music = AudioSegment.from_mp3(music_file)
        
        # Loop music to match narration duration
        music_duration = len(music)
        narration_duration = len(narration)
        
        if music_duration < narration_duration:
            # Loop music
            loops_needed = int(narration_duration / music_duration) + 1
            music = music * loops_needed
        
        # Trim music to match narration
        music = music[:narration_duration]
        
        # Lower music volume
        music = music - 20  # Reduce volume by 20dB
        
        # Mix narration and music
        mixed_audio = narration.overlay(music)
        
        # Save mixed audio
        mixed_filename = narration_file.replace('.mp3', '_with_music.mp3')
        mixed_audio.export(mixed_filename, format="mp3")
        
        return mixed_filename
    
    def _create_simple_background_music(self) -> str:
        """Creates a simple background music track."""
        
        # This is a placeholder - in practice, you'd want to use
        # a proper music generation library or pre-recorded tracks
        
        music_filename = os.path.join(self.output_dir, "background_music.mp3")
        
        # Create a simple tone as placeholder
        sample_rate = 44100
        duration = 10  # 10 seconds
        frequency = 440  # A4 note
        
        # Generate a simple sine wave
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        tone = np.sin(2 * np.pi * frequency * t) * 0.1  # Low volume
        
        # Convert to audio segment
        audio = AudioSegment(
            tone.tobytes(), 
            frame_rate=sample_rate,
            sample_width=2, 
            channels=1
        )
        
        audio.export(music_filename, format="mp3")
        return music_filename