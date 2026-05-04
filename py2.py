[25bcs137@mepcolinux py1]$cat word.py
s=input("enter the string:")
words=s.split()
print("words with length greater than 5 are:")
for w in words:
    if len(w)>5:
        print(w)
[25bcs137@mepcolinux py1]$python3 word.py
enter the string:python is difficult
words with length greater than 5 are:
python
difficult
[25bcs137@mepcolinux py1]$cat position.py
s=input("enter the string:")
print("even position:",s[0::2])
print("odd position:",s[1::2])
[25bcs137@mepcolinux py1]$python3 position.py
enter the string:hemaakarthick
even position: hmaatik
odd position: eakrhc
[25bcs137@mepcolinux py1]$cat anagrams.py
s1 = input("enter first string:")
s2 = input("enter second string:")
s1 = s1.lower()
s2 = s2.lower()
s1 = s1.replace(" ", "")
s2 = s2.replace(" ", "")
if sorted(s1) == sorted(s2):
    print("the string are anagrams")
else:
    print("the strings are not anagrams")

[25bcs137@mepcolinux py1]$python3 angrams.py
python3: can't open file 'angrams.py': [Errno 2] No such file or directory
[25bcs137@mepcolinux py1]$python3 anagrams.py
enter first string:silent
enter second string:listen
the string are anagrams
[25bcs137@mepcolinux py1]$cat password.py
p=input("enter your password:")
digit=0
lower=0
upper=0
special=0
no_space=1
length=0
if len(p)>=8 and len(p)<=15:
    length=1
for ch in p:
    if ch.isdigit():
        digit=1
    if ch.islower():
        lower=1
    if ch.isupper():
        upper=1
    if ch.isalnum()==0 and ch.isspace()==0:
        special=1
    if ch.isspace():
        no_space=0
if length and digit and lower and upper and special and no_space:
        print("valid password")
else:
        print("invalid password")
[25bcs137@mepcolinux py1]$python3 password.py
enter your password:Hemaakarthick@2672
invalid password
[25bcs137@mepcolinux py1]$python3 password.py
enter your password:Hemaa@2627
valid password
[25bcs137@mepcolinux py1]$cat repeat.py
n=input("enter string:")
opt=""
for x in n:
    if x.isalpha():
        opt=opt+x
        prev=x
    else:
        opt=opt+prev*(int(x)-1)
print(opt)


[25bcs137@mepcolinux py1]$python3 repeat.py
enter string:h3k4
hhhkkkk
[25bcs137@mepcolinux py1]$cat replace.py
s=input("enter a string:")
if len(s)<3:
    result=s
elif s.endswith("ing"):
    result=s+"ly"
else:
    result=s+"ing"
print("result:",result)

[25bcs137@mepcolinux py1]$python3 replace.py
enter a string:abc
result: abcing
[25bcs137@mepcolinux py1]$cat occurance.py
s=input("enter a string:")
visited=""
for ch in s:
    if ch not in visited:
        count=0
        for c in s:
            if c==ch:
                count+=1
        print(ch,":",count)
        visited+=ch

[25bcs137@mepcolinux py1]$python3 occurence.py
python3: can't open file 'occurence.py': [Errno 2] No such file or directory
[25bcs137@mepcolinux py1]$puthon3 occurance.py
bash: puthon3: command not found
[25bcs137@mepcolinux py1]$python3 occurance.py
enter a string:hemaa
h : 1
e : 1
m : 1
a : 2
[25bcs137@mepcolinux py1]$cat rotation.py
s1=input("enter the first string:")
s2=input("enter the second string:")
if len(s1)==len(s2) and s2 in (s1+s2):
    print("string s2 is rotation of s1")
else:
    print("string s2 is not rotation of s1")
[25bcs137@mepcolinux py1]$python3 rotation.py
enter the first string:care
enter the second string:race
string s2 is rotation of s1
[25bcs137@mepcolinux py1]$cat splitandjoin.py
s=input("enter the string:")
words=s.split(" ")
result="*".join(words)
print(result)

[25bcs137@mepcolinux py1]$python3 splitandjoin.py
enter the string:hii welcome
hii*welcome
[25bcs137@mepcolinux py1]$cat substring.py
s=input("enter the string:")
n=len(s)
for i in range(n):
    for j in range(i+1,n+1):
        print(s[i:j])
[25bcs137@mepcolinux py1]$python3 substring.py
enter the string:hii
h
hi
hii
i
ii
i
