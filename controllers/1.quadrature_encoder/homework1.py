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

# recent velocity history for smoothing
history = []

# value for the size of data to store
# i tested different values up to 15, but 7 seemed good for this case
WINDOW_SIZE = 7

# interrupt handler
def interrupt():
    cpu.wakeup()

# function to convert the two sensor values into one state number
def convert(g0, g1):
    if g0 == 0:
        if g1 == 0:
            n = 0
        else:
            n = 1
    else:
        if g1 == 1:
            n = 2
        else:
            n = 3
    return n

# moving average algorithm for smoothing the velocity readings
def smooth_velocity(v):
    history.append(v)
    if len(history) > WINDOW_SIZE:
        # using queue FIFO behavior for the history list
        history.pop(0)

    # return the average of the history
    return sum(history) / len(history)

def program():
    # initialize previous time and n for the first reading
    prev_time = 0
    prev_n = 0

    # set interrupts for both GPIO pins
    cpu.set_interrupt(0, cpu.INTERRUPT_BOTH, interrupt)
    cpu.set_interrupt(1, cpu.INTERRUPT_BOTH, interrupt)

    # main loop to wait for interrupt and calculate velocity
    while True:
        cpu.sleep()

        # collect sensor values and convert to n
        g0 = cpu.read_gpio(0)
        g1 = cpu.read_gpio(1)
        n = convert(g0, g1)

        # calculate direction + some logic to address 0 and 3 rollover
        if abs(n - prev_n) < 2:
            direction = n - prev_n
        elif abs(n - prev_n) == 3:
            direction = -1 * (n - prev_n) / 3
        else:
            direction = 0

        # print(g0, g1, n, prev_n, direction)

        # measure time between readings
        cur_time = cpu.get_time()
        dt = cur_time - prev_time

        # calculate velocity if dt is greater than 0 to avoid division by zero
        if dt > 0:
            # calculate speed of motor
            speed = math.pi / 16 / dt  # For INTERRUPT_BOTH

            # combine speed and direction
            raw_velocity = speed * direction

            # smooth velocity using moving average function defined above
            filtered_velocity = smooth_velocity(raw_velocity)

            # print to compare raw vs smoothed velocity
            print(f"raw_velocity={raw_velocity:.3f} rad/s, smoothed_velocity={filtered_velocity:.3f} rad/s, difference={filtered_velocity - raw_velocity:.3f} rad/s")

            # send velocity result to UART
            cpu.send_uart(filtered_velocity)

        # save current time to previous time
        prev_time = cur_time

        # save current n to previous n
        prev_n = n