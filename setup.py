#!/usr/bin/env python3
"""
ReqForge-CLI Setup Script
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="reqforge-cli",
    version="1.0.0",
    author="ReqForge Team",
    author_email="hello@reqforge.dev",
    description="🚀 Lightweight Terminal HTTP Request Intelligent Testing & Mock Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/ReqForge/reqforge-cli",
    py_modules=["reqforge"],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing",
        "Topic :: Internet :: WWW/HTTP",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "reqforge=reqforge:main",
        ],
    },
    keywords="http api testing mock cli terminal rest curl postman",
    project_urls={
        "Bug Reports": "https://github.com/ReqForge/reqforge-cli/issues",
        "Source": "https://github.com/ReqForge/reqforge-cli",
    },
)
