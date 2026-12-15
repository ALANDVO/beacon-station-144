from setuptools import setup, find_packages

setup(
    name="beacon-station-144",
    version="0.1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "beacon-station=beacon_station.cli:main",
        ],
    },
    python_requires=">=3.8",
    description="A collection of DESIGN.md files analysis by popular brand design systems",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/VoltAgent/awesome-design-md",
    author="Alan Vo",
    author_email="alanvo@gmail.com",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
