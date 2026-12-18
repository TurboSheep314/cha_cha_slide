from setuptools import find_packages, setup

package_name = 'cha_cha_slide'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='TurboSheep',
    maintainer_email='russellfoxperkins@yahoo.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': ['hello = cha_cha_slide.hello_node:main',
	'perception_node = cha_cha_slide.piece_perception_node:main'
	 
       ],
    },
)
