from setuptools import setup

setup(
    name="wolfscan",
    version="1.0.0",
    author="Lee",
    author_email="",
    description="Fast Network Scanner with CVE Correlation",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    py_modules=[
        "wolfscan",
        "resolver",
        "scanner",
        "banner",
        "cve_lookup"
    ],
    install_requires=[
        "python-nmap",
        "requests",
        "rich",
        "python-dotenv"
    ],
    entry_points={
        "console_scripts": [
            "wolfscan=wolfscan:main"
        ]
    },
    python_requires=">=3.9",
)