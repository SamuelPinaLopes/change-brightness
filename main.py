from datetime import datetime 

# class datetime.time(hour=0, minute=0, second=0, microsecond=0, tzinfo=None, *, fold=0)¶
time = datetime.now().hour
time2 = datetime.now()
print(time)

print("second time: {}".format(time2.hour))