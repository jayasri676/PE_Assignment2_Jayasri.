**AI Code Debugger**



**Assignment 2 – Prompt Engineering Laboratory**



**Project Description**



AI Code Debugger is a Python-based application that helps users identify and understand common Python syntax errors. The program accepts a Python code snippet, detects syntax errors, explains the error in simple language, and suggests a possible correction.



**Objectives**



\- Accept a Python code snippet from the user.

\- Detect common syntax errors.

\- Display the error message and error line.

\- Explain the error in simple language.

\- Suggest a possible correction.

\- Provide corrected code when possible.



**Technologies** **Used**



\- Python

\- Python "ast" module



**Features**



1\. Accepts multi-line Python code.

2\. Detects syntax errors using Python's Abstract Syntax Tree ("ast").

3\. Identifies common errors such as:

&#x20;  - Missing brackets or parentheses

&#x20;  - Missing colon

&#x20;  - Missing quotation marks

&#x20;  - Invalid syntax

4\. Provides simple explanations.

5\. Suggests corrected code for supported errors.



**How** **to** **Run**



1\. Install Python on your computer.

2\. Open the project folder.

3\. Run the following command:



**python code\_debugger.py**



4\. Enter the Python code you want to check.

5\. Type "END" on a new line to finish entering the code.

6\. The program will analyze the code and display the result.



**Sample Input 1**



print("Hello"

END



**Sample Output 1**



Syntax Error Detected!

Error: '(' was never closed



Suggested Corrected Code:

print("Hello")



**Sample Input 2**



if 10 > 5

&#x20;   print("Yes")

END



**Sample Output 2**



Syntax Error Detected!

Error: expected ':'



Suggested Corrected Code:

if 10 > 5:

&#x20;   print("Yes")



**Sample Input 3**



print("Hello)

END



**Project Files**



\- "code\_debugger.py" – Main Python program

\- "README.md" – Project description and instructions

\- "Screenshots" – Program execution screenshots



**Conclusion**



The AI Code Debugger demonstrates how Python can be used to identify syntax errors and provide simple explanations and possible corrections. The project helps beginners understand common Python programming errors and improve their debugging skills.





