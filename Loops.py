#1. Exponential backoff
    #Implement an exponential backoff strategy that
    #doubles the wait time b/w retries,starting from 1 second, but stops after 5 retries

#1st method.
import time     #because we r using sleep()
wait_time = 1
max_retries = 5
attempts = 0

while attempts < max_retries:
    print('Attempt',(attempts+1), ':', 'Wait-Time',(wait_time))
    time.sleep(wait_time)       #Actual halt    ----    #slepp(x) - pause prog for x seconds
    wait_time *= 2
    attempts += 1


#2nd method.
import time
start_wait = 1
max_retries = 5

for attempt in range(1, max_retries + 1):
    print(f"Attempt {attempt} - Wait Time: {start_wait} seconds")
    time.sleep(start_wait)
    start_wait *= 2   # double the wait time

#------------------------------

#2. Reverse a string using a loop

str = 'Sitaram'
reversed_str = ''

#analyze the diff b/w these two loops
# for char in str:
#     reversed_str = reversed_str + char
#     print(reversed_str)

for char in str:
    reversed_str = char + reversed_str
    print(reversed_str)

print(reversed_str)