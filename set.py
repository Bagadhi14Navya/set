Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}:semi mutable
a={3,7.8,"java",6+1j,True,False}
type(a)
<class 'set'>
print(a)
{False, True, 3, 'java', 7.8, (6+1j)}
#add
a={1,12,13}
a.add
<built-in method add of set object at 0x00000208B69B9E00>
a.add()
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a.add()
TypeError: set.add() takes exactly one argument (0 given)
a.add(2)
a
{1, 2, 12, 13}
#issubset()
a={1,2,3,4,5}
b={5,6,7,8,9}
a.issubset(b)
False
a={1,2,3,4,5,6}
b={2,3,4}
a.issubset(a)
True
b.issubset(a)
True
a.issuperset(b)
True
#above issuperset()
#union()
#means merging
>>> a={1,2,3,4,5}
>>> b={2,3,4,5,6,7,8}
>>> a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8}
>>> #intersection()
>>> #prints common numbers
>>> a={1,2,3,4,5}
>>> b={1,2,3,4,5,6,7}
>>> a.intersection(b)
{1, 2, 3, 4, 5}
>>> #difference
>>> a={1,2,3,4,5}
>>> b={2,3,4,5,6,7}
>>> a.difference(b)
{1}
>>> b.difference(a)
{6, 7}
>>> #update
>>> a={1,2,3,4,5,6}
>>> b={5,6,7,8,9,10}
>>> a.update(b)
>>> a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
>>> b
{5, 6, 7, 8, 9, 10}
>>> b.update(a)
>>> b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
>>> #symmetric_difference
>>> a={1,2,3,4,5,6}
>>> b={5,6,7,8,9,10}
>>> a.symmetric_difference(b)
{1, 2, 3, 4, 7, 8, 9, 10}
>>> a
{1, 2, 3, 4, 5, 6}
>>> b
{5, 6, 7, 8, 9, 10}
>>> #difference_update
>>> a={1,2,3,4,5}
>>> b={4,5,6,7,8}
>>> a.difference_update(b)
>>> a
{1, 2, 3}
>>> b.difference_update(a)
>>> b
{4, 5, 6, 7, 8}
