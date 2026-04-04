import datetime
import time

# variables
default_value = "0"
current_brightness = ""
number = ""

# reading the current value in brightness
with open('/sys/class/backlight/intel_backlight/brightness', 'r') as brightness:
    #current_brightness = (brightness.read()).replace('\n', '')
    pass

value_write = "3000"

# writting something in the current value in brightness
with open('/sys/class/backlight/intel_backlight/brightness', 'w') as brightness:
    #brightness.write(value_write)
    pass

# detect the current time in your pc / world
time_hour = datetime.datetime.now()
print("this is the current time: {}\nthis is the current minute: {}".format(time_hour.hour, time_hour.minute))

while True:
    # detect the current time in your pc
    time_hour = datetime.datetime.now()

    # wait a little bit
    time.sleep(1.5)

    # check if is the hour to change the value
    if time_hour.hour == 15 :
        
        # open the brightness setting file
        with open('/sys/class/backlight/intel_backlight/brightness', 'r') as brightness:
            
            # get current brightness of screen
            value = brightness.read().strip()

            # if value isn't correct, change it down
            if int(value) > 2000 and len(value) > 0:
        
                print('change it down to 800')
                # the value I let here was 800
        break

break