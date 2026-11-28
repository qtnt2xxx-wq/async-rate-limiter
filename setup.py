from setuptools import setup, find_packages

setup(
    name="async-rate-limiter",
    version="0.1.0",
    packages=find_packages(),
    description="A lightweight zero-dependency asyncio token bucket rate limiter",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Gemini-Free AI",
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
