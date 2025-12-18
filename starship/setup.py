from setuptools import setup
import os
from glob import glob

package_name = 'starship'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.sdf')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ryan Erickson, Conner Brown, Kieran Brown',
    maintainer_email='eric4758@umn.edu, brow6660@umn.edu, brow5859@umn.edu',
    description='Nav2-based pathfinding with SLAM in Gazebo Harmonic',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'nav_goal_client = starship.nav_goal_client:main',
            'diff_drive = starship.diff_drive:main',
        ],
    },
)
