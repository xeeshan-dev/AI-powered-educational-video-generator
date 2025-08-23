"""
Setup script for AI Educational Video Generator
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="ai-educational-video-generator",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="AI-powered educational video generator using Manim animations and TTS",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/ai-educational-video-generator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Education",
        "Topic :: Multimedia :: Video",
        "Topic :: Scientific/Engineering :: Visualization",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
            "mypy>=0.800",
            "pre-commit>=2.0",
        ],
        "web": [
            "streamlit>=1.25.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "educational-video-generator=cli:main",
            "evg=cli:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.json"],
    },
    keywords="education video animation manim tts ai machine-learning",
    project_urls={
        "Bug Reports": "https://github.com/your-username/ai-educational-video-generator/issues",
        "Source": "https://github.com/your-username/ai-educational-video-generator",
        "Documentation": "https://github.com/your-username/ai-educational-video-generator/wiki",
    },
)