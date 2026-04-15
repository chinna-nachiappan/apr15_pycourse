#timer_decorator.py

import time

def mytimer(func):
    def wrapper (*args, **kwarg):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print (f"duration: {end - start}")
        return result
    return wrapper

    def wrapper():
        pass
    
    return wrapper


def slow_function (n):
    answer = sum(range(100000 * n))
    return answer
    
    answer = sum(range(1000))
    
    
slow_function()