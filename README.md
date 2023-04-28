# Video tracker

Made by [Clément Boillot](https://gitlab.emi.u-bordeaux.fr/clboillot) and
[Lucas Rivoal](https://gitlab.emi.u-bordeaux.fr/lrivoal) created as part of the
subject "Développement logiciel" in first year.


## Table of content

1. [Dependencies](#dependencies)
2. [Run the application](#run-the-application)
3. [Unit tests](#unit-tests)
4. [Virtual environment](#virtual-environment)
5. [Code Style](#code-style)
6. [List of Issues](#list-of-issues)


## Dependencies

All these dependencies are needed to run the app.

### Step 1. Install tkinter

The [tkinter](https://docs.python.org/fr/3/library/tkinter.html) package is the
main package of this application. It is used to display and to interact with the
GUI.

First, let's see if tkinter is installed in your system:

On Unix / macOS:Issues.png
python3 -m tkinter
```

On Windows:
```shell
py -m tkinter
```

This line should open a window demonstrating a simple Tk interface, letting you
know that tkinter is properly installed on your system.

If not, install it with these commands depending on your system:

#### Windows
Should be installed by default with python.

#### macOS
You will need the [brew](https://brew.sh/) package manager for this one
```shell
brew install python-tk@3.11
```
(replace `@3.11` with the version of Python you are using. Example `@3.9`)

#### Arch Linux
```shell
sudo pacman -Sy tk
```

#### Ubuntu
```shell
sudo apt install python3-tk
```

### Step 2. Install external dependencies

_As we are installing and using packages, in order to avoid conflicts, using a
python [virtual environment](#virtual-environment) is recommended (but 100%
optional)._

The python packages are listed in [requirements.txt](./requirements.txt).
You can install them easily with:
```shell
pip install -r requirements.txt
```

To run the test, more dependencies are required. To learn more, click
[here](#unit-tests).


## Run the application

_If you installed the packages with a [virtual env](#virtual-environment),
remember to activate it before to run it._

On Unix / macOS:
```shell
python3 run.py
```

On Windows:
```powershell
py run.py
```


## Unit tests

Unit tests are created with the default unittest package of python.

To run the unit tests, two additional python packages are necessary:
- [pytest](https://pypi.org/project/pytest) will run all function that start
with `test` in the selected range, and display the results in a clear interface
- [coverage](https://pypi.org/project/coverage) will run the tests, and generate
with the result a `.coverage` (which is gitignored), then can display the code
coverage of our tests

### Step 1. Install the dependencies
The python packages are listed in [requirements.txt](tests/requirements.txt).
You can install them easily with:
```shell
pip install -r tests/requirements.txt
```

### Step 2. Run with unittest
You can run the unit tests with the package _pytest_ or with the default module
_unittest_:
```shell
pytest -v
```
```shell
python3 -m unittest -v
```

### Step 3. Run the coverage
_If you installed the packages with a [virtual env](#virtual-environment),
remember to activate it before to run it._

If you want to have the coverage, you need to run the unittest with the pytest
module:
```shell
coverage run --source=app -m pytest
```
And then run to show the report:
```shell
coverage report -m
```


## Virtual environment

Official Python virtual environment documentation:
[here](https://docs.python.org/3/library/venv.html)

> The use of virtual environment is recommended (but optional) to install python
> packages with pip.

A virtual environment is, to make short, a local python interpreter for one
project, so that the version of the packages of the different projects on the
computer don't overlap on each others.

### On Linux / macOS:
```shell
python3 -m venv venv
source venv/bin/activate
```

### On Windows:Issues.png
```powershell
py -m venv venv
chmod +x venv/bin/activate
.\venv\Scripts\activate
```
**Note:** A virtual environment install packages only in the selected
environment. If you quit the environment (using the `deactivate` command) or if
you close the shell, you will not have access to the packages. You need to
re-activate the environment using the final command (you don't need to re-create
it every time!).


## Code style

⚠︎ The code needs to be compatible with python3.7.3 as it's the version installed
on the CREMI'S computers.

At the root of the project is a [.editorconfig](./.editorconfig) file to allow
different editors and environment to use the (almost) same config.

To keep the structure of the code clean and without inconsistencies, the Python
code follow the [PEP 8](https://peps.python.org/pep-0008) rules, as they are an
official document and of the Python foundation, and help maintain readability,
and most important, consistency.

The docstrings are writen according to the
[PEP 257](https://peps.python.org/pep-0257/) and the
[Google](https://github.com/google/styleguide/blob/gh-pages/pyguide.md#38-comments-and-docstrings)
's docstrings style.


## List of issues 

![Issues.png](./assets/Issues.png)
