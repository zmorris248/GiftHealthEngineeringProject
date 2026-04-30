# Zach Morris - GiftHealth Engineering Project - 4-30-26

## Design and Thought Process
I decided to go with an object-oriented approach, separating functionality between three classes:
PharmacySystem, Patient, and Prescription. The Prescription class contains basic information about each prescription, such as fill counts, return counts,
and net income. Each Prescription object belongs to a Patient object. The Patient object tracks patient information and contains all prescriptions
associated with that patient. Each patient belongs to a PharmacySystem class. The PharmacySystem class acts as coordinator that can take input
from text, process it as events, store all the necessary information, and aggregate data into desired output channels.

Reading the project description, I quickly identified the three classes named above and events as main components that the project revolved around.
Choosing to design my architecture around these main components was influenced by numerous factors. Following this design, 
the code is separated in a way that reflects the context of the project. I think this makes the code base more simple and easier to understand and reason about. 
The modularization of the code base made it much easier to isolate and test each individual functionality in unit tests, as well as 
test the system as a whole in integration tests. Handling exceptions during event processing became simpler because 
I did not need to worry adding validation checks at every layer of the code, but only when it was necessary. An example of this would be 
processing a 'filled' event for a prescription that didn't exist. I had implemented a check at the patient level that when filling a prescription, the prescription 
had to exist in the patients list of prescriptions prior, or no action was taken. Because of this, I did not need to make the PharmacySystem event processing 
more complicated with various error handling for all potential scenarios.

Even though I just described it as an advantage of this design, I think simplicity can also be considered a 
trade-off as well. This curernt code design works well with this simple project, but would not be fit to handle a larger and more complex system. 
For example, if event input and output had more data involved and more variations of how input and output was going to be formatted, the event processing 
would need to be redesigned from the simple function it is currently to something more robust, like being its own module.


## Executing the Code
This code was written with Python 3.12 and I would advise using Python 3.12 to execute it.
To run the program, navigate to the project root and use one of the two commands below.
If using a .txt file as input, you can run the main program using the following command:
`python main.py /path/to/input_text_file`
Note: You will need to modify the path to the text file to its actual path.

Else if using stdin as input, execute the following command:
`cat path/to/input_text_file | python main.py`
Note: You will need to modify the path to the text file to its actual path.


## Testing
My testing strategy involved an extensive unit testing suite to test the individual methods 
of each class and an integration test suite to ensure that the system functioned together as expected and 
would yield the proper outputs for a given input. Both unit testing and integration testing involved testing 
happy paths (proper input behavior, all events formed properly and in the correct order) and sad paths
(misformed inputs, events in incorrect order, etc...). Testing was implemented using the python unittest library. 

Print statements were also used in the code during development for debugging and ensuring proper error handling. They were commented out 
so as to not interfere with the expected output in stdout, but I decided to leave them in commented as placeholders for 
where I would place exception handling and/or logging for a more complex project.

To run the testing suite navigate to the project root and run:
`
python -m unittest discover -s /path/to/GiftHealthEngineeringProject/tests -t /path/to/GiftHealthEngineeringProject/tests --quiet
`
Note: You will need to modify the paths to reflect the absolute path to project root

## Assumptions:
- A patient cannot have two prescriptions with the same name
- Creating a prescription with the same name will not overwrite the previous prescription and no action will be taken
- There will not be two patients with the same name in the same pharmacy system
- The output can have patients in any order