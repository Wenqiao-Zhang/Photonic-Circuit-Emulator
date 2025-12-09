from laser_circuit import LaserCircuit
from circuit_for_testing import get_my_lasercircuit
from run import set_pulse_sequence

'''
Name:   Wenqiao Zhang
SID:    540434437
Unikey: wzha0623

This test program checks if the set_pulse_sequence function is implemented
correctly.

You can modify this scaffold as needed (changing function names, parameters, 
or implementations...), however, DO NOT ALTER the code in circuit_for_testing 
file, which provides the circuit. The circuit can be retrieved by calling 
get_my_lasercircuit(), and it should be used as an argument for the 
set_pulse_sequence function when testing.

Make sure to create at least six functions for testing: two for positive cases,
two for negative cases, and two for edge cases. Each function should take
different input files.

NOTE: Whenever we use ... in the code, this is a placeholder for you to
replace it with relevant code.
'''


def positive_test_1(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    '''
    Positive test case to verify the set_pulse_sequence function.

    Paramaters
    ----------
    my_circuit      - the circuit instance for testing
    pulse_file_path - path to the pulse sequence file
    '''
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 100
    correct_direction_0 = 'S'
    correct_frequency_1 = 256
    correct_direction_1 = 'E'
    # the frequency of C is '0' is because it has not been set pulse sequence correctly, so it has the default value 0
    correct_frequency_2 = 0
    # the direction of C is 'None' is because it has not been set pulse sequence correctly, so it has the default value None
    correct_direction_2 = None
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Positive test case 1 pass!>\n")

    # close the file
    file_obj.close()


def positive_test_2(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 200
    correct_direction_0 = 'W'
    correct_frequency_1 = 100
    correct_direction_1 = 'S'
    correct_frequency_2 = 150
    correct_direction_2 = 'E'
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Positive test case 2 pass!>\n")

    # close the file
    file_obj.close()   

def positive_test_3(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 200
    correct_direction_0 = 'N'
    correct_frequency_1 = 100
    correct_direction_1 = 'E'
    correct_frequency_2 = 150
    correct_direction_2 = 'W'
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Positive test case 3 pass!>\n")

    # close the file
    file_obj.close()   

def negative_test_1(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 100
    correct_direction_0 = 'E'
    # the frequency of B is '0' is because it has not been set pulse sequence correctly, so it has the default value 0
    correct_frequency_1 = 0
    # the direction of B is 'None' is because it has not been set pulse sequence correctly, so it has the default value None
    correct_direction_1 = None
    correct_frequency_2 = 200
    correct_direction_2 = 'S'
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Negative test case 1 pass!>\n")

    # close the file
    file_obj.close()

def negative_test_2(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 100
    correct_direction_0 = 'W'
    correct_frequency_1 = 200
    correct_direction_1 = 'E'
    # the frequency of C is '0' is because it has not been set pulse sequence correctly, so it has the default value 0
    correct_frequency_2 = 0
    # the direction of C is 'None' is because it has not been set pulse sequence correctly, so it has the default value None
    correct_direction_2 = None
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Negative test case 2 pass!>\n")

    # close the file
    file_obj.close()

def negative_test_3(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    correct_frequency_0 = 100
    correct_direction_0 = 'E'
    correct_frequency_1 = 200
    correct_direction_1 = 'S'
    # the frequency of C is '0' is because it has not been set pulse sequence correctly, so it has the default value 0
    correct_frequency_2 = 0
    # the direction of C is 'None' is because it has not been set pulse sequence correctly, so it has the default value None
    correct_direction_2 = None
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Negative test case 3 pass!>\n")

    # close the file
    file_obj.close()

def edge_test_1(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    # nothing shoud be parsed to the sequence
    correct_frequency_0 = 0
    correct_direction_0 = None
    correct_frequency_1 = 0
    correct_direction_1 = None
    correct_frequency_2 = 0
    correct_direction_2 = None
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Edge test case 1 pass!>\n")

    # close the file
    file_obj.close()

def edge_test_2(my_circuit: LaserCircuit, pulse_file_path: str) -> None: 
    # open the file
    file_obj = open(pulse_file_path)
    # run the function
    set_pulse_sequence(my_circuit, file_obj)

    # define the correct output
    # nothing shoud be parsed to the sequence
    correct_frequency_0 = 0
    correct_direction_0 = None
    correct_frequency_1 = 0
    correct_direction_1 = None
    correct_frequency_2 = 0
    correct_direction_2 = None
    # get the observed output
    get_frequency_0 = my_circuit.emitters[0].get_frequency()
    get_direction_0 = my_circuit.emitters[0].get_direction()
    get_frequency_1 = my_circuit.emitters[1].get_frequency()
    get_direction_1 = my_circuit.emitters[1].get_direction()
    get_frequency_2 = my_circuit.emitters[2].get_frequency()
    get_direction_2 = my_circuit.emitters[2].get_direction()

    # check if the boserved output equals to the observed output
    assert get_frequency_0 == correct_frequency_0 and get_direction_0 == correct_direction_0 and get_frequency_1 == correct_frequency_1 and get_direction_1 == correct_direction_1 and get_frequency_2 == correct_frequency_2 and get_direction_2 == correct_direction_2, print("\n<Positive test case 2 failed!>\n")
    print("\n<Edge test case 2 pass!>\n")

    # close the file
    file_obj.close()

if __name__ == '__main__':
    # Run each function for testing
    positive_test_1(get_my_lasercircuit(), '/home/input/pulse_sequence.in')
    positive_test_2(get_my_lasercircuit(), '/home/input/pulse_sequence_2.in')
    positive_test_3(get_my_lasercircuit(), '/home/input/pulse_sequence_3.in')
    negative_test_1(get_my_lasercircuit(), '/home/input/pulse_sequence_4.in')
    negative_test_2(get_my_lasercircuit(), '/home/input/pulse_sequence_5.in')
    negative_test_3(get_my_lasercircuit(), '/home/input/pulse_sequence_6.in')
    edge_test_1(get_my_lasercircuit(), '/home/input/pulse_sequence_7.in')
    edge_test_2(get_my_lasercircuit(), '/home/input/pulse_sequence_8.in')


