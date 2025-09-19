import random
def generator():
    x='qwertyuiopasdfghjklzxcvbnm1234567890'
    s=''
    for i in range(6):
        s+=random.choice(x)
    return s

def isAuthOk():
    return True