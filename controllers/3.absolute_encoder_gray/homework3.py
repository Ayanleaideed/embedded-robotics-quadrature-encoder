# Lab #4.3

# Settings
#   The encoder disk has 7 sets of holes, using Gray code.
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

# This function converts a number in gray code to a binary number
def gray_to_bin(num):
    mask = num
    while mask:
        mask = mask >> 1
        num = num ^ mask
    return num






def program():
    # Convert the GPIO values to a number (the process is the same to the one in 2.2)
    num = ...

    # Convert the gray code to binary code
    num = gray_to_bin(num)

    # Now you got the number for the position
