from setuptools import setup, find_packages
from snapdelay._version import __version__


with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()


setup(
    name="snapdelay",
    version=__version__,
    author="Hasssan-Hasssan",
    author_email="abolfazl.hassanzade.81@gmail.com",
    description="Take a screenshot after a configurable delay",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/hasssan-hasssan/snapdelay",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    install_requires=[
        "Pillow",
    ],
    entry_points={
        "console_scripts": [
            "snapdelay=snapdelay.cli:main",
        ],
    },
)
