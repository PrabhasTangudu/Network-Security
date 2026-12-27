from setuptools import find_packages,setup
from typing import List

def get_requirements()->List[str]:
    '''
    This is used to get the list of requirements
    '''
    requirement_lst:List[str]=[]
    try:
        with open('requirements.txt') as f:
            requirements = f.readlines()
            for req in requirements:
                requirement = req.strip()
                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)
    except FileNotFoundError:
        print("Requirement file not found")
    
    return requirement_lst             

print(get_requirements())

setup(
    name='MLNetworkSecurity',
    version='0.0.1',
    author='Prabhas Tangudu',
    author_email='prabhastangudu344@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements()
)