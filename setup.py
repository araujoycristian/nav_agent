from setuptools import find_packages, setup

setup(
    name="nav-agent",
    version="1.0.0",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "selenium==4.35.0",
        "beautifulsoup4==4.13.5",
        "pyautogui==0.9.54",
        "pyyaml==6.0.2",
    ],
    entry_points={
        "console_scripts": [
            "nav-agent=nav_agent.main:main",
        ],
    },
)
