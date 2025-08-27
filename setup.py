from setuptools import setup, find_packages
package_name = 'ugv_pure_pursuit'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/demo.launch.py']),
        ('share/' + package_name + '/params', ['ugv_pure_pursuit/params/default.yaml']),
        ('share/' + package_name + '/README.md', ['README.md']),
        ('share/' + package_name + '/LICENSE', ['LICENSE']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='you@example.com',
    description='ugv_pure_pursuit - ROS 2 demo',
    license='MIT',
    entry_points={
        'console_scripts': [
            'controller = ugv_pure_pursuit.nodes.controller:main',
        ],
    },
)
