import time

# Epoch = A date and time from which a computer measures system time.

# print(time.ctime(1000000)) # Convert a time expressed in seconds since epoch to a readable string.
                     # Epoch = When your computer thinks when time began (Reference Point).

# print(time.time()) # Return current seconds since epoch.

# print(time.ctime(time.time()))
 
# time_object = time.localtime()
# print(time_object)

# time_object = time.gmtime() # < UTC 

# local_time = time.strftime("%B %d %Y %H:%M:%S", time_object)
# print(local_time)

# UTC = Coordinated Universal Time or UTC is the primary time standard by which
#       the world regulates clocks and time.
#       It is within about 1 second of mean solar time at 0° longitude, and is 
#       not adjusted for daylight saving time.

# time_string = "30 April, 2023"
# time_object = time.strptime(time_string, "%d %B, %Y")
# print(time_object)

# (year, month, day, hours, minutes, secs, #day of the week, #day of the year, dst)

# time_tuple = (2020, 4, 20, 4, 20, 0, 0, 0, -1)
# time_string = time.asctime(time_tuple)
# print(time_string)

# (year, month, day, hours, minutes, secs, #day of the week, #day of the year, dst)

time_tuple = (2020, 4, 20, 4, 20, 0, 0, 0, -1)
time_string = time.mktime(time_tuple)
print(time_string)