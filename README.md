# 🎓 AI-Powered Educational Video Generator

An AI-driven system that automatically creates engaging educational videos using Manim animations, text-to-speech narration, and intelligent concept breakdown.

## ✨ Features

- **🤖 AI Concept Analysis** - Automatically breaks down educational topics into teachable steps
- **🎬 Manim Animations** - Creates beautiful mathematical and scientific animations
- **🗣️ Text-to-Speech Narration** - Generates natural-sounding educational narration
- **🎵 Background Music** - Adds optional background music to videos
- **📝 Subtitles** - Automatically adds synchronized subtitles
- **🌐 Web Interface** - User-friendly Streamlit web app
- **💻 Command Line** - Powerful CLI for batch processing
- **📊 Detailed Reports** - Generates comprehensive breakdown reports

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone https://github.com/your-username/ai-educational-video-generator.git
cd ai-educational-video-generator

# Install dependencies
pip install -r requirements.txt

# Install FFmpeg (required for video processing)
# Ubuntu/Debian:
sudo apt update && sudo apt install ffmpeg

# macOS:
brew install ffmpeg

# Windows:
# Download from https://ffmpeg.org/download.html
```

### 2. Generate Your First Video

#### Using the Web Interface
```bash
streamlit run app.py
```
Then open your browser to `http://localhost:8501`

#### Using the Command Line
```bash
# Generate a Pythagoras theorem video
python cli.py "Pythagoras theorem" --difficulty intermediate

# Generate with custom settings
python cli.py "Newton's laws" --quality high --no-music --save-scripts

# List supported topics
python cli.py --list-topics

# Generate example videos
python cli.py --examples
```

#### Using Python Code
```python
from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig

# Initialize generator
generator = EducationalVideoGenerator()

# Configure video generation
config = VideoGenerationConfig(
    topic="Pythagoras theorem",
    difficulty="intermediate",
    include_narration=True,
    include_background_music=True,
    include_subtitles=True
)

# Generate video
result = generator.generate_video(config)

if result.success:
    print(f"Video saved to: {result.final_video.video_file}")
```

## 📚 Supported Topics

### Mathematics
- **Pythagoras Theorem** - Right triangles and the relationship a² + b² = c²
- **Derivatives** - Understanding rates of change and tangent lines
- **Algebraic Equations** - Solving linear and quadratic equations
- **Geometric Shapes** - Properties of circles, squares, triangles

### Physics
- **Newton's Laws** - Three laws of motion with force diagrams
- **Forces and Motion** - Vector analysis and motion visualization
- **Energy and Work** - Kinetic and potential energy concepts

### Statistics
- **Basic Statistics** - Mean, median, mode, and data distributions
- **Data Visualization** - Charts, graphs, and statistical plots
- **Probability** - Basic probability concepts and distributions

## 🛠️ Architecture

```
src/
├── concept_analyzer.py      # AI concept breakdown and analysis
├── animation_generator.py   # Manim animation creation
├── tts_generator.py        # Text-to-speech narration
├── video_assembler.py      # Video assembly and processing
└── video_generator.py      # Main orchestration class

app.py                      # Streamlit web interface
cli.py                      # Command-line interface
examples/                   # Example scripts and demos
```

## 🎯 How It Works

### 1. Concept Analysis
The system analyzes your educational topic and breaks it down into:
- **Learning Objectives** - What students should understand
- **Prerequisites** - Required background knowledge
- **Teaching Steps** - Sequential learning progression
- **Visual Elements** - What animations to create
- **Narration Script** - Educational explanations

### 2. Animation Generation
Creates Manim animations for each teaching step:
- **Geometry** - Shapes, measurements, and proofs
- **Physics** - Forces, motion, and vector diagrams
- **Calculus** - Functions, derivatives, and graphs
- **Statistics** - Data visualization and analysis

### 3. Narration Creation
Generates synchronized audio narration:
- **Text-to-Speech** - Natural-sounding educational voice
- **Timing Control** - Matches animation timing
- **Sentence Splitting** - Optimized for comprehension

### 4. Video Assembly
Combines all elements into final video:
- **Animation Rendering** - High-quality Manim output
- **Audio Mixing** - Narration + background music
- **Subtitle Generation** - Synchronized text overlay
- **Video Optimization** - Size and quality optimization

## 📖 Usage Examples

### Web Interface
1. Open the Streamlit app
2. Enter your educational topic
3. Choose difficulty and options
4. Click "Generate Video"
5. Download your completed video

### Command Line
```bash
# Basic usage
python cli.py "Pythagoras theorem"

# Advanced options
python cli.py "Derivatives" \
    --difficulty advanced \
    --quality high \
    --no-music \
    --save-scripts \
    --save-report \
    --output-dir my_videos

# Batch processing
for topic in "Pythagoras theorem" "Newton's laws" "Derivatives"; do
    python cli.py "$topic" --quality medium
done
```

### Python API
```python
from src.video_generator import EducationalVideoGenerator, VideoGenerationConfig

generator = EducationalVideoGenerator()

# Generate multiple videos
topics = ["Pythagoras theorem", "Newton's laws", "Derivatives"]
for topic in topics:
    config = VideoGenerationConfig(topic=topic)
    result = generator.generate_video(config)
    
    if result.success:
        print(f"✅ {topic}: {result.final_video.video_file}")
    else:
        print(f"❌ {topic}: {result.error_message}")
```

## 🔧 Configuration

### Video Generation Options
- **Difficulty**: `beginner`, `intermediate`, `advanced`
- **Quality**: `low` (smaller files), `medium`, `high` (best quality)
- **Narration**: Enable/disable text-to-speech
- **Background Music**: Enable/disable or use custom file
- **Subtitles**: Enable/disable synchronized subtitles

### Output Formats
- **Video**: MP4 (H.264 codec)
- **Audio**: MP3 (narration and music)
- **Scripts**: Python (Manim code)
- **Reports**: JSON (detailed breakdown)

## 🎨 Customization

### Adding New Topics
1. Extend `ConceptAnalyzer` with new topic patterns
2. Add animation templates in `AnimationGenerator`
3. Create custom Manim scenes for your topic
4. Update narration templates

### Custom Animations
```python
# Create custom Manim scene
class CustomScene(m.Scene):
    def construct(self):
        # Your custom animation code
        pass

# Add to animation generator
def _create_custom_scene(self, step, topic):
    return '''
import manim as m
class CustomScene(m.Scene):
    def construct(self):
        # Your animation code here
    '''
```

### Custom Narration
```python
# Modify narration templates
def _generate_custom_narration(self, topic):
    return [
        "Welcome to our lesson on...",
        "Let's start by understanding...",
        "Now, let's explore...",
        "Finally, let's apply this knowledge..."
    ]
```

## 📊 Performance

### Generation Times
- **Simple topics**: 2-5 minutes
- **Complex topics**: 5-15 minutes
- **High quality**: 10-30 minutes

### File Sizes
- **Low quality**: 5-15 MB
- **Medium quality**: 15-50 MB
- **High quality**: 50-200 MB

### System Requirements
- **CPU**: Multi-core recommended
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 1GB free space per video
- **GPU**: Optional (accelerates Manim rendering)

## 🐛 Troubleshooting

### Common Issues

**FFmpeg not found**
```bash
# Install FFmpeg
sudo apt install ffmpeg  # Ubuntu/Debian
brew install ffmpeg      # macOS
```

**Manim rendering fails**
```bash
# Check Manim installation
manim --version

# Reinstall Manim
pip uninstall manim
pip install manim==0.18.0
```

**Audio generation fails**
```bash
# Check gTTS installation
pip install --upgrade gtts

# Test TTS
python -c "from gtts import gTTS; gTTS('test').save('test.mp3')"
```

**Memory issues**
```bash
# Reduce video quality
python cli.py "topic" --quality low

# Use smaller animations
# Modify animation complexity in code
```

### Debug Mode
```bash
# Enable verbose output
python cli.py "topic" --verbose

# Save intermediate files
python cli.py "topic" --save-scripts --save-report
```

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch
3. **Add** your improvements
4. **Test** thoroughly
5. **Submit** a pull request

### Development Setup
```bash
# Clone and setup
git clone https://github.com/your-username/ai-educational-video-generator.git
cd ai-educational-video-generator

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Run linting
flake8 src/
black src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Manim Community** - Mathematical animation library
- **gTTS** - Google Text-to-Speech integration
- **FFmpeg** - Video processing capabilities
- **Streamlit** - Web interface framework

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/your-username/ai-educational-video-generator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/ai-educational-video-generator/discussions)
- **Documentation**: [Wiki](https://github.com/your-username/ai-educational-video-generator/wiki)

## 🚀 Roadmap

### Version 1.1
- [ ] More educational topics
- [ ] Interactive animations
- [ ] Multiple voice options
- [ ] Custom animation templates

### Version 1.2
- [ ] Real-time collaboration
- [ ] YouTube integration
- [ ] Advanced video effects
- [ ] Mobile app

### Version 2.0
- [ ] AI-powered script writing
- [ ] Multi-language support
- [ ] VR/AR animations
- [ ] Learning analytics

---

**Made with ❤️ for education**
