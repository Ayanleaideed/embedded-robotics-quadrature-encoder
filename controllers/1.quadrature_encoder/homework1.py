# Lab #3.1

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

def interrupt():
    # Some GPIO pins changed. Let's wake up CPU.
    cpu.wakeup()
    
def convert(g0, g1):
    if g0 == 0:
        if g1 == 0:
            n = 0
        else: n = 1
    else:
        if g1 == 1:
            n = 2
        else: n = 3
    return n

def program():
# variable to store previous time point
    prev_time = 0
    prev_n = 0
    
    # Ask the CPU to call the above function when GPIO 0 changes.
    #cpu.set_interrupt(0, cpu.INTERRUPT_RISING, interrupt) # Interrupt when GPIO0:L->H
    cpu.set_interrupt(0, cpu.INTERRUPT_BOTH, interrupt) # Interrupt when GPIO0:L->H or GPIO0:H->L
    cpu.set_interrupt(1, cpu.INTERRUPT_BOTH, interrupt)
    
    while True:
        # We don't have any thing to do now until interrupt, so let's sleep.
        cpu.sleep()

        # If we're here, it means that the CPU Woke up.
        
        #collect sensor values and convert to n
        g0 = cpu.read_gpio(0)
        g1 = cpu.read_gpio(1)
        n = convert(g0,g1)       
        
        if (abs(n - prev_n) < 2):
            direction = n - prev_n
        elif abs(n - prev_n) == 3:
            direction = -1 * (n - prev_n)/3
        
        print(g0, g1, n, prev_n, ((prev_n + 1) % 4), direction)
        
        # Get current time and measure time difference dt.
        cur_time = cpu.get_time()
        dt = cur_time - prev_time

        # Calculate speed using dt.
        speed = math.pi / 16 / dt # For INTERRUPT_BOTH
        
        velocity = speed * direction
        
        # Send the result to UART
        cpu.send_uart(velocity)

        # store the current time so that we can calculate the speed at the next GPIO change.
        prev_time = cur_time
        #save current n to previous n
        prev_n = n
