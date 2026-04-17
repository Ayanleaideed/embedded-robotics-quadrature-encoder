# Lab #2.2

# Settings
#   The encoder disk has 7 sets of holes, using binary code.
#   You're given a virtual CPU.
#     - cpu.sleep(): sleeps until awaken.
#     - cpu.wakeup(): wakes up CPU.
#     - cpu.set_interrupt(gpio_num, edge, handler): sets interrupt
#         on GPIO #gpio_num
#         for edge type
#           cpu.INTERRUPT_RISING
#           cpu.INTERRUPT_FALLING
#           cpu.INTERRUPT_BOTH
#         to call the handler.
#     - cpu.read_gpio(gpio_num): reads GPIO #gpio_num
#     - cpu.get_time(): reads the current time
#     - cpu.send_uart(data): sends data via uart
#         Send your calculation with this function.
#   The sensors from inner to outer are connected from GPIO0 to GPIO6.

# Objectives
#   Calculate position in rad.

import math

# GPIO 0 has the most significant bit & GPIO 6 has the least significant bit.

# Ex. If there are 3 sets of holes, binary number can be calculated as below.

#         GPIO0  GPIO1  GPIO2 | Binary number
#     ------------------------+-------
#     num   0      0      0   |   0 = 2^2 * 0 + 2 * 0 + 0
#     num   0      0      1   |   1 = 2^2 * 0 + 2 * 0 + 1
#     num   0      1      0   |   2 = 2^2 * 0 + 2 * 1 + 0
#     num   0      1      1   |   3 = 2^2 * 0 + 2 * 1 + 1
#     num   1      0      0   |   4 = 2^2 * 1 + 2 * 0 + 0
#     num   1      0      1   |   5 = 2^2 * 1 + 2 * 0 + 1
#     num   1      1      0   |   6 = 2^2 * 1 + 2 * 1 + 0
#     num   1      1      1   |   7 = 2^2 * 1 + 2 * 1 + 1

#     By carefully looking into the number, we get
#         num = 2^2 * GPIO0 + 2^1 * GPIO1 + 2^0 * GPIO2
#             = 2 * (2 * GPIO0 + GPIO1) + GPIO2

# Let num_{N} be the binary number for N GPIOs.
# Then, num_{3} = 2 * (2 * GPIO_{0} + GPIO_{1}) + GPIO_{2}
#   and num_{2} =      2 * GPIO_{0} + GPIO_{1}.
# Substituting num_{2} into num_{3}, we get
#       num_{3} = 2 * num_{2} + GPIO_{2}

# If we apply the same process for num_{4}, num_{5}, ...,
# we get a recurrence relation.
#       num_{N} = 2 * num_{N-1} + GPIO_{N-1}
#       num_{1} = GPIO_{0}

# In ME213, we learned how to write code for a recurrent relation.

#   Naive version without a loop
# --------------------------------
#   num_1 = GPIO_0
#   num_2 = 2 * num_1 + GPIO_1
#   num_3 = 2 * num_2 + GPIO_2
#   ...
#   num_7 = 2 * num_6 + GPIO_6
# -------------------------------- (We stop here because there are 7 sets of holes in the encoder disk.)

# In ME213, we also learned how to construct a loop & sliding window.
# The only difference with ME213 and this lab is that we are using Python.

# Note: Indentation is part of Python syntax.
#       Use the same number of tabs of spaces for indentation for the lines in a block.

# Syntax of Python compared to MATLAB
#
#                MATLAB  | Python
# -----+-----------------+----------------------
# for  | for i = 0:(N-1) | for i in range(N):
#      |     ...         |     ...
#      | end             |
# -----+-----------------+----------------------
# while| while cond      | while cond:
#      |     ...         |     ...
#      | end             |
# -----+-----------------+----------------------
# T/F  | true/false      | True/False

# Apply those techniques and write a loop that converts N bits to 1 binary number in a variable
# Hint: There can be many different ways, but if you apply the techniques taught in ME213, it will be like this:
#       num = 0
#       for i in range(7):
#           num = ...



# Wake the CPU up
def interrupt():

    cpu.wakeup() 


def program():

    #Starting position
    position = 0
    
    #Want the interrupt to happen on the last GPIO pin
    cpu.set_interrupt(6, cpu.INTERRUPT_BOTH, interrupt)
    
    
    while True:
        
        #Want to sleep the CPU so we only count when an interrupt happens
        cpu.sleep()
        
        #Starting number
        num = 0
        
        #Concerting our binary reading into a number
        for i in range(7):
            num = 2 * num + cpu.read_gpio(i)

        #Calculating position
        position = num * (2 * math.pi / 128)
            
        #Sends the data
        cpu.send_uart(position)