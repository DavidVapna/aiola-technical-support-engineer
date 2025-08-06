# FAQ

### Q: I’m seeing `ModuleNotFoundError: No module named 'aiola'` after installing the SDK

**A:** If you installed the SDK using:
```
pip install 'aiola[mic]'
```
and still receive the error:
```
ModuleNotFoundError: No module named 'aiola'
```
please try the following steps:

1. **Verify Python Version**: Ensure your environment is using Python **3.10 or above**.
2. **Confirm Installation**: Run the following command to check if the package is listed:
   ```
   pip list | grep aiola
   ```
3. **Manually Install via IDE (if needed)**:
   - Option 1: Hover over the `aiola` import in your editor and select **Install Package**.
   - Option 2: Navigate to:
     - `File > Preferences (or Settings on macOS) > Project: [project name] > Python Interpreter`
     - Click the **+** icon, search for **aiola**, and click **Install Package**.

If the issue persists after these steps, please ensure you are not using a cached or broken environment and consider recreating your virtual environment.
