Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
bool(False)
False
bool(1)
True
l.append=10
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    l.append=10
NameError: name 'l' is not defined
l=[]
type(l)
<class 'list'>
l.append(10_
         
SyntaxError: invalid decimal literal
l.append(10)
         
l.append(20)
         
l.append(30)
         
l.append(10)
         
print(l)
         
[10, 20, 30, 10]
x=[10,20,128]
         
b[0]=156
         
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    b[0]=156
NameError: name 'b' is not defined
x=[10,20,156]
         
b=bytearray(x)
         
b[0]=156
         

b[0]=256
         
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    b[0]=256
ValueError: byte must be in range(0, 256)
l.append('ankit')
         
print(l)
         
[10, 20, 30, 10, 'ankit']
l.append(ank)
         
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    l.append(ank)
NameError: name 'ank' is not defined. Did you mean: 'any'?
l.append(ank)
         
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    l.append(ank)
NameError: name 'ank' is not defined. Did you mean: 'any'?

>>> l.append(ank)
...          
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    l.append(ank)
NameError: name 'ank' is not defined. Did you mean: 'any'?
>>> l.append(none)
...          
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    l.append(none)
NameError: name 'none' is not defined. Did you mean: 'None'?
>>> l.append(None)
...          
>>> print(l)
...          
[10, 20, 30, 10, 'ankit', None]
>>> l(1)
...          
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    l(1)
TypeError: 'list' object is not callable
>>> l[0]
...          
10
>>> l[-1]
...          
>>> l[5]
...          
>>> l[2]
...          
30
>>> l[5]
...          
>>> 
>>> l[1:5]
...          
[20, 30, 10, 'ankit']
