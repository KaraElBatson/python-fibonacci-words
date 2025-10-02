from setuptools import setup, find_packages

setup(
    name="fibonacci-words-art-music",
    version="1.0.0",
    description="Exploring Fibonacci words in visual art and music",
    author="",
    packages=find_packages(),
    install_requires=[
        "numpy>=1.21.0",
        "matplotlib>=3.5.0",
        "Pillow>=9.0.0",
        "midiutil>=1.2.1",
        "scipy>=1.7.0"
    ],
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)