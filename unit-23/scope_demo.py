
# A local variable accessed in a function 
def local_variable():
    name = "Aice"
    return name

# A global variable
global_name = "Aice"
def global_variable():
    return global_name

# A modified gobal variable from function using the global keyword with a counter that increases across sevral calls
counter = 0
def increase_counter():
    # set a global keyword to counter to modify it
    global counter
    # increased the counter with 1
    counter += 1
    # return the counter +=1
    return counter
    


print(local_variable())
print(global_variable())
print(increase_counter())
