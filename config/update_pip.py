import os
import subprocess

# Get the list of outdated packages
outdated_packages = subprocess.check_output([ 'pip', 'list', '--outdated' ])
outdated_packages = outdated_packages.decode('utf-8').splitlines()

# Extract the package names and upgrade them
for package in outdated_packages:
    if ' ' in package:  # Skip the header row
        package_name = package.split()[0]
        subprocess.run([ 'pip', 'install', '--upgrade', package_name ])