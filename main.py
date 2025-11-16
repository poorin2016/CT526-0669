from mylib import myfunc

def draw_x_pattern(turns):
    result = ""
    for i in range(1, turns + 1):
        line = myfunc("x", i)
        result += line + "\n"
    return result

