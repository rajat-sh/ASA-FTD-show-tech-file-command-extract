Sometime it is useful to extract command output from ASA/FTD show tech files such as show run for lab repro. Attached script will do the same task, it will create a new file with the specified command output. It works when there is a single output block or multiple such as with mulpile context asa.

 

Example

 

 

RAJATSH-M-V7QW:~ rajatsh$ python3 c.py

Enter path to the input file: tech2.log

Enter commands separated by commas (e.g., show running-config, show asp drop): show running-config, show asp drop

 

--- Processing command: 'show running-config' ---

Wrote block 1 for "show running-config" to: "show_running-config.txt"

 

--- Processing command: 'show asp drop' ---

Wrote block 1 for "show asp drop" to: "show_asp_drop.txt"

RAJATSH-M-V7QW:~ rajatsh$ python3 c.py

Enter path to the input file: tech1

Enter commands separated by commas (e.g., show running-config, show asp drop): show running-config, show asp drop

 

--- Processing command: 'show running-config' ---

Wrote block 1 for "show running-config" to: "show_running-config_1.txt"

Wrote block 2 for "show running-config" to: "show_running-config_2.txt"

Wrote block 3 for "show running-config" to: "show_running-config_3.txt"

 

--- Processing command: 'show asp drop' ---

Wrote block 1 for "show asp drop" to: "show_asp_drop_1.txt"

Wrote block 2 for "show asp drop" to: "show_asp_drop_2.txt"
