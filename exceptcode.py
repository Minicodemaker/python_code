
def func(x):

    try:
        x=1/0

    except Exception as e:
        print(ZeroDivisionError)   

func(1)         
