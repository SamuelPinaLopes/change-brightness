import datetime

# variables
default_value = "0"
current_brightness = ""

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
    if time_hour.hour == 20 and time_hour.minute < 5:
        with open('/sys/class/backlight/intel_backlight/brightness', 'r') as brightness:
            if brightness > 2000:
                print('change it down to 800')
                # the value I let here was 800
        break

    elif time_hour.hour == 20 and time_hour.minute == 30:
        with open('/sys/class/backlight/intel_backlight/brightness', 'r') as brightness:
            if brightness >= 800:
                print('turn the value to 400')
                # value here 400
        break

    elif time_hour.hour == 21 and time_hour.minute < 5:
        with open('/sys/class/backlight/intel_backlight/brightness', 'r') as brightness:
            if brightness >= 400:
                print('change it to 0 and keep it on 0')
                # change it to 0 and keep 0
        # run fuction to check if it's on 0 of brightness for each minute (or shorter)
        break
    