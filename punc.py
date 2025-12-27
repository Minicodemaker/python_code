import string

s="hello? how are' you!!"

print(s.translate(s.maketrans('','', string.punctuation)))