#!/usr/bin/env python3
from setuptools import setup, find_packages

setup(
    name="rigctl-mcp",
    version="1.0.0",
    description="MCP server for Hamlib rigctl radio control",
    author="Zappatta",
    python_requires=">=3.10",
    packages=find_packages(),
    install_requires=[
        "mcp>=0.1.0",
    ],
    entry_points={
        "console_scripts": [
            "rigctl-mcp=server:main",
        ],
    },
)
