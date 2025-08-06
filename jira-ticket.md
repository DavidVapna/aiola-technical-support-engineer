[ https://davidvapna-aiola-task.atlassian.net/jira/software/projects/DP/boards/1?selectedIssue=DP-7 ]

Description:

A customer on macOS (Python 3.8) attempted to install the aiOla SDK using the documented command:
pip install ‘aiola[mic]'
after that they copied the python Quickstart example from the documentation and tried to run it and got the following error:

File "app.py", line 3, in <module>
from aiola import AiolaClient, MicrophoneStream
ModuleNotFoundError: No module named ‘aiola'.


Steps To Reproduce:
- set python enviornment 3.8 (macOS)
- in terminal run: pip install 'aiola[mic]'
- copy the Quickstart example code from the documentation. 
- run the script.


Observed Result:
Python crashes with:
ModuleNotFoundError: No module named 'aiola'


expected result:
the package should be imported and work:
“from aiola import AiolaClient, MicrophoneStream” should execute with no errors.


Logs / Error Output:
Traceback (most recent call last):
  File "...\aiOlaTask\aiolaTechnicalSupport.py", line 3, in <module>
    from aiola import AiolaClient, MicrophoneStream 
ModuleNotFoundError: No module named 'aiola'

Note: After installing via pip, the following notice appeared:
    [notice] A new release of pip is available: 23.3.1 -> 25.2
    [notice] To update, run: python.exe -m pip install --upgrade pip
Unclear if related to the issue.


Analysis:
python version was too low, user needs to update to python 3.10 version or higher
The pip install 'aiola[mic]' command may not be resolving or installing the package properly via CLI.
This suggests a potential issue with package metadata or how the dependency is resolved by pip in certain Python versions.


Resolution:
The SDK may lack proper python_requires metadata in setup.py or pyproject.toml, causing pip to install it into unsupported eviorments.
CLI-based installtion may be broken or incplete in certain setups.
As a workaround, the package can be manually installed via IDEs like PyCharm:
  1. Hover over the aiola import and choose "Install Package".
  2. Or, negivate to: File > Preferences > Project: [project name] > Python Interpreter, Click the '+' icon, search for "aiola", and install.


Next Steps:
Manual IDE-based installation shouldn't be required and can block automation or server-side deployments.
Review the `setup.py` or `pyproject.toml` file in the aiOla SDK to verify package metadata is accurate and
the install process is compatible with CLI-based pip installs.
If the package is installable only through IDEs, investigate packaging or dependency resolution issues.
Consider adding clear error handling or version checks to notify users if they're using unsupported versions.


Severity & Impact:
Medium – user is blocked from starting integration but the system itself is not affected.


Escalation Needed?:

Yes – Quickstart fails for new users, potential onboarding issue (and this is beyond support’s ability to fix alone)
