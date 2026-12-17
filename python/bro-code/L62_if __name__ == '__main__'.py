# ************************************
# if __name__ == '__main__'
# ************************************

# y : tho?
# 1. Module can be run as standalone program.
# 2. Module can be imported and used by other modules.

# Python interpreter sets "special variables", one of which is __name__
# Then Python will execute the code found within __main__

if __name__ == '__main__':
    print("Running this module directly")
else:
    print("Running this module indirectly")

# Python interpreter sets "special variables", one of which is __name__
# Pyhon will assign the __name__ variable a value of '__main__' if it's 
# the inicial module being run

import Lists

print(__name__)
print(Lists.__name__)