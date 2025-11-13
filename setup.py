from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="easygame-trainer",
    version="1.0.0",
    author="DevInstudio404",
    description="A modular game trainer framework for memory manipulation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/devinstudio404-crypto/EasyGame-Trainer",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pymem>=1.13.0",
        "psutil>=5.9.0",
        "colorama>=0.4.6",
    ],
    entry_points={
        "console_scripts": [
            "easygame-trainer=easygame_trainer.cli:main",
        ],
    },
)
