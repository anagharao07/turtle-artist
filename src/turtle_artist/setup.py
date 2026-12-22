from setuptools import setup

package_name = 'turtle_artist'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],

    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch',
         ['launch/artist.launch.py']),
         ('share/' + package_name + '/config',
         ['config/params.yaml']),
    ],

    entry_points={
        'console_scripts': [
            'shape_server = turtle_artist.shape_server:main',
            'stats_node = turtle_artist.stats_node:main',
            'tf2_broadcaster = turtle_artist.tf2_broadcaster:main',
            'tf2_follower = turtle_artist.tf2_follower:main',
        ],
    },
)