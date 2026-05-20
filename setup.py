from setuptools import find_packages, setup

package_name = 'turtle_node'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sami',
    maintainer_email='sami.leroux75@gmail.com',
    description='Unicycle paper controller adapted for turtlesim',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'unicycle_controller_node = turtle_node.unicycle_controller:main',
        ],
    },
)
