import os
from glob import glob
from setuptools import setup

package_name = 'turtlebot3_final_project'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/worlds', glob('worlds/*.world')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='connerbrown428',
    maintainer_email='your_email_here',
    description='Final project package',
    license='Apache License 2.0',
    tests_require=['pytest'],
)

