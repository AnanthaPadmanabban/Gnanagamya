"""Setup script for the Gnanagamya package."""

from setuptools import setup, find_packages

setup(
    name="Gnanagamya",
    version="1.0.0",
    description="AI-Powered Interactive Robot Assistant with Plugin Architecture",
    author="Gnanagamya Team",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "opencv-python>=4.8.0",
        "pyttsx3>=2.90",
        "SpeechRecognition>=3.10.0",
        "transformers>=4.35.0",
        "torch>=2.0.0",
        "ultralytics>=8.0.0",
        "PyYAML>=6.0",
    ],
    entry_points={
        "console_scripts": [
            "gnanagamya=Main:Main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
