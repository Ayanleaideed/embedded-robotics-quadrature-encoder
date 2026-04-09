# Lab #2.1

# Settings
#   The encoder disk has 2 sets of 8 holes each.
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
#   The inner and outer sensors are connected to GPIO0 and GPIO1, respectively.

# Objectives
#   Calculate velocity in rad/s.
#   (extra) The calculated velocity will be fluctuating. Survey or bring your own idea.
#   (extra) Implment the idea.

import math

# To read signal A: A = cpu.read_gpio(0)
# To read signal B: B = cpu.read_gpio(1)

def program():

