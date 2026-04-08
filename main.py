import datetime
import time
import sys

# variables
current_brightness = ""

# get the current brightness
with open("/sys/class/backlight/intel_backlight/brightness", "r") as file:
    current_brightness = file.read().strip()



# detect the current time in your pc / world
time_hour = datetime.datetime.now()
print("this is the current time: {}\nthis is the current minute: {}".format(time_hour.hour, time_hour.minute))

while True:
    # detect the current time in your pc
    time_hour = datetime.datetime.now()

    # wait a little bit
    time.sleep(0.5)

    # check if is the hour to change the value
    if time_hour.hour == 22: 
        
        # open the brightness setting file
        with open('/sys/class/backlight/intel_backlight/brightness', 'r+') as brightness:
            
            # get current brightness of screen
            value = brightness.read().strip()

            # if value isn't correct, change it down
            if int(value) > 2000 and len(value) > 0:
                print('change it down to 0')
                brightness.write("10")
                # the value I let here was 0
        break

    break

# passing flags
for flags in sys.argv:
    if flags == "-n":
        print(flags)
        time.sleep(6)
        with open("/sys/class/backlight/intel_backlight/brightness", 'w') as file:
            file.write(current_brightness)