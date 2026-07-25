from setuptools import find_packages, setup

package_name = 'sub_pub_pkg'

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
    maintainer='rtree',
    maintainer_email='rtree@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'matrix1d_talker = sub_pub_pkg.matrix1d_talker:main',
        'matrix1d_listener = sub_pub_pkg.matrix1d_listener:main',
        'matrix2d_talker = sub_pub_pkg.matrix2d_talker:main',
    	'matrix2d_listener = sub_pub_pkg.matrix2d_listener:main',
    	'talker3 = sub_pub_pkg.talker3:main',
	'listener3 = sub_pub_pkg.listener3:main',
	'calculator = sub_pub_pkg.calculator:main',
	'updowngame = sub_pub_pkg.updowngame:main',
    ],
},
)
