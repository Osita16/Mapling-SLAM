from setuptools import find_packages, setup

package_name = 'mapling_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        (
            'share/' + package_name,
            ['package.xml'],
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='oshii',
    maintainer_email='osita.230103026@iiitbh.ac.in',
    description='Mapling robot controller package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'move_robot = mapling_controller.move_robot:main',
        ],
    },
)
