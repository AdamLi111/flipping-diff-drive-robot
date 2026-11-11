from glob import glob

from setuptools import find_packages, setup

package_name = 'diff_drive'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.xml')),
        ('share/' + package_name + '/worlds', glob('worlds/*.sdf')),
        ('share/' + package_name + '/urdf', glob('urdf/*.xacro')),
        ('share/' + package_name + '/config', glob('config/*')),
        ('share/' + package_name + '/models/jersey_barrier',
            glob('models/jersey_barrier/model.*')),
        ('share/' + package_name + '/models/jersey_barrier/meshes',
            glob('models/jersey_barrier/meshes/*')),
        ('share/' + package_name + '/models/jersey_barrier/materials/textures',
            glob('models/jersey_barrier/materials/textures/*')),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='AdamLi111',
    maintainer_email='lhc2032520067@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'flip = diff_drive.flip:main',
        ],
    },
)
