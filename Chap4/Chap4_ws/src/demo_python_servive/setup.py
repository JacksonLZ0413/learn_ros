from setuptools import find_packages, setup

package_name = 'demo_python_servive'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),      
        ('share/' + package_name+"/resource", ['resource/default.jpg','resource/test1.jpg']),


    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='funanlu',
    maintainer_email='jacksonlu0413@foxmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'learn_face_detect=demo_python_servive.learn_face_detect:main',
            'face_detect_node=demo_python_servive.face_detect_node:main',
            'face_detect_client_node=demo_python_servive.face_detect_client_node:main',
        ],
    },
)
