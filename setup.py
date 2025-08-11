#!/usr/bin/env python3
"""
Setup script for Serverless Actor Model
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
    name="serverless-actor-model",
    version="1.0.0",
    author="Tu Nombre",
    author_email="tu-email@ejemplo.com",
    description="Sistema de procesamiento de tareas distribuido implementado con el Modelo de Actores y desplegado en AWS Lambda",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/tu-usuario/serverless-actor-model",
    project_urls={
        "Bug Tracker": "https://github.com/tu-usuario/serverless-actor-model/issues",
        "Documentation": "https://github.com/tu-usuario/serverless-actor-model#readme",
        "Source Code": "https://github.com/tu-usuario/serverless-actor-model",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Distributed Computing",
        "Topic :: Internet :: WWW/HTTP :: HTTP Servers",
        "Framework :: FastAPI",
        "Environment :: Web Environment",
        "Environment :: Cloud Environment",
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
            "bandit>=1.6",
            "safety>=1.10",
        ],
        "test": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "pytest-asyncio>=0.15",
            "httpx>=0.20",
        ],
        "docs": [
            "mkdocs>=1.2",
            "mkdocs-material>=7.0",
            "mkdocstrings>=0.15",
        ],
    },
    entry_points={
        "console_scripts": [
            "serverless-actor-model=src.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.yml", "*.yaml", "*.json", "*.md"],
    },
    keywords=[
        "actor-model",
        "serverless",
        "aws-lambda",
        "fastapi",
        "distributed-computing",
        "microservices",
        "python",
        "asyncio",
        "threading",
    ],
    platforms=["any"],
    license="MIT",
    zip_safe=False,
)
