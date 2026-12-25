from setuptools import setup, find_packages
from typing import List
def getrequirements(filename:str)->List[str]:
    '''
    Read requirements from a file and return a list of strings.
    '''
    requirements=[]
    HYPEN_E_DOT='-e .'
    with open(filename) as filepath:
        requirements = filepath.readlines()
        requirements=[req.replace("\n","")for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements    
setup(
name='mlproject',
version='0.0.1',
author='Ajay',
author_email='chavanajay52705@gmail.com',
packages=find_packages(),
requirements=getrequirements('requirements.txt')
)