# Written by: David Martin
# Date Created: Nov 02 2025
# Version 1.0.1


import time
import datetime
import kismet_rest

# global list for detected devices so it can be used throughout the program
global detected_devices

# Function to write detected_devices list to file via log
def write_to_file():

	# get date and time for log file name
	file_date = str(datetime.datetime.now())
	file_date = file_date[0:10]+"_"+file_date[11:19]

	# open file and write each line
	# Not error checked strings as can contain other items such as SSID on odd message_string(s), but great for proof of concept
	# Possible with regular expressions but i am not adept at those
	with open("Kismet_log_" + file_date + ".log", "w") as kismet_log:
		for mac in detected_devices:
			kismet_log.write("Detected Device Mac: " + mac + "\n")

	# Notify user
	print(f"\nFile 'Kismet_Log_{file_date}.log' created\n\n")

# Get mac address from message_string by selecting last item in list
def get_mac_addr(msg):
	word_list = msg.split()
	return word_list[-1]


# Get new device query to API for parsing
def get_new_devices():
	
	#Create empty return list
	msg_list = []

	# Query API
	msg = kismet_rest.Messages(username="dave", password="dave")

	for message in msg.all():

		# loop through messagebus.list (list of messages)
		for i in message["kismet.messagebus.list"]:

			# Grab message string from dictionary
			message_string =  i["kismet.messagebus.message_string"]

			# Get MAC from string
			mac = get_mac_addr(message_string)

			# If we haven't seen the MAC, add to global list and append to return message
			if mac not in detected_devices:
				detected_devices.append(mac)
				msg_list.append(message_string)

	# Return message list to be printed
	return msg_list

# intiialize global variable as list
detected_devices = []

# runtime loop
while True:
	
	# Menu system
	print("\n\nMenu\n 1. List New Devices\n 2. List All Detected Devices\n")
	print(" 3. Write All Detected Devices To File\n 4. Quit")

	# User input
	print("Enter a number(1,2,3,4): ", end="")
	usr_input = input()

	# If 1, get new devices seen
	if usr_input == "1":
		devices = get_new_devices()
		for i in devices:
			print(i)

	# If 2, show all detected devices from detected devices global list
	elif usr_input == "2":
		for i in detected_devices:
			print("Detected Device Mac: ", i)

	# If 3, write detected devices global list to a log file
	elif usr_input == "3":
		write_to_file()

	# If 4, end the program
	elif usr_input == "4":
		break

	# Alert user if bad input
	else:
		print("Invalid Input")


# This was written in kali terminal with nano, as such it may not conform to python's PEP 8.

