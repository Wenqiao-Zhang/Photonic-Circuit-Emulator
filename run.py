import sys
import input_parser
from emitter import Emitter
from receiver import Receiver
from mirror import Mirror
from laser_circuit import LaserCircuit

'''
Name:   Wenqiao Zhang
SID:    540434437
Unikey: wzha0623

run - Runs the entire program. It needs to take in the inputs and process them
into setting up the circuit. The user can specify optional flags to perform
additional steps, such as -RUN-MY-CIRCUIT to run the circuit and -ADD-MY-MIRRORS
to include mirrors in the circuit.

You are free to add more functions, as long as you aren't modifying the
existing scaffold.
'''


def is_run_my_circuit_enabled(args: list[str]) -> bool:
    # only requires implementation once you reach RUN-MY-CIRCUIT
    '''
    Returns whether or not '-RUN-MY-CIRCUIT' is in args.
    
    Parameters
    ----------
    args - the command line arguments of the program
    '''
    i = 0
    while i < len(args):
        if '-RUN-MY-CIRCUIT' == args[i]:
            return True
        i += 1
    return False


def is_add_my_mirrors_enabled(args: list[str]) -> bool:
    # only requires implementation once you reach ADD-MY-MIRRORS
    '''
    Returns whether or not '-ADD-MY-MIRRORS' is in args.
    
    Parameters
    ----------
    args - the command line arguments of the program
    '''
    i = 0
    while i < len(args):
        if '-ADD-MY-MIRRORS' == args[i]:
            return True
        i += 1
    return False


def initialise_circuit() -> LaserCircuit:
    # only requires implementation once you reach GET-MY-INPUTS
    '''
    Gets the inputs for the board size, emitters and receivers and processes
    it to create a LaserCircuit instance and return it. You should be using
    the functions you have implemented in the input_parser module to handle
    validating each input.

    Returns
    -------
    A LaserCircuit instance with a width and height specified by the user's
    inputted size. The circuit should also include each emitter and receiver
    the user has inputted.
    '''
    print("Creating circuit board...")
    while True:
        user_input = input("> ")
        t = input_parser.parse_size(user_input)
        if t == None:
            continue
        else:
            lasercircuite = LaserCircuit(t[0],t[1])
            print(f"{t[0]}x{t[1]} board created.")
            break
    print("\nAdding emitter(s)...")
    i = 0
    while i < 10:
        user_input = input("> ")
        if user_input == "END EMITTERS":
            break
        emitter = input_parser.parse_emitter(user_input)
        if emitter == None:
            continue
        else:
            if lasercircuite.add_emitter(emitter):
                i += 1
    print(f"{i} emitter(s) added.")
    print("\nAdding receiver(s)...")
    i = 0
    while i < 10:
        user_input = input("> ")
        if user_input == "END RECEIVERS":
            break
        receiver = input_parser.parse_receiver(user_input)
        if receiver == None:
            continue
        else:
            if lasercircuite.add_receiver(receiver):
                i += 1
    print(f"{i} receiver(s) added.")
    return lasercircuite


def set_pulse_sequence(circuit: LaserCircuit, file_obj) -> None:
    # only requires implementation once you reach RUN-MY-CIRCUIT
    '''
    Handles setting the pulse sequence of the circuit. 
    The lines for the pulse sequence will come from the a file named
    /home/input/<file_name>.in. 
    You should be using the functions you have implemented in the input_parser module 
    to handle validating lines from the file.

    Parameter
    ---------
    circuit - The circuit to set the pulse sequence for.
    file_obj - A file like object returned by the open()
    '''
    print("Setting pulse sequence...")
    ls = circuit.emitters
    ls_set = []
    line = file_obj.readline()
    i = 1
    while line:
        print("-- (",end='')
        m = 0
        s = ''
        while m < len(ls):
            n = 0
            flag_remained = True
            while n < len(ls_set):
                if ls[m] == ls_set[n]:
                    flag_remained = False
                    break
                n += 1
            if flag_remained:
                s += ls[m].get_symbol() + ", "
            m += 1
        s = s.strip(", ")
        print(s,end=")\n")
        print(f"Line {i}:",line.strip("\n"))

        line = line.strip("\n").strip(" ")
        if input_parser.parse_pulse_sequence(line) == None:
            i += 1
            line = file_obj.readline()
            continue
        user_input = line.split(" ")
        flag = False
        j = 0
        while j < len(ls):
            if ls[j].get_symbol() == user_input[0]:
                flag = True
                break
            j += 1
        flag_set = False
        k = 0
        while k < len(ls_set):
            if ls_set[k].get_symbol() == user_input[0]:
                flag_set = True
                break
            k += 1
        if flag == False:
            print(f"Error: emitter '{user_input[0]}' does not exist")
        elif flag_set == True:
            print(f"Error: emitter '{user_input[0]}' already has its pulse sequence set")
        else:
            ls_set.append(ls[j])
            circuit.emitters[j].set_pulse_sequence(int(user_input[1]),user_input[2])
        line = file_obj.readline()
        i += 1
    print("Pulse sequence set.")


def add_mirrors(circuit: LaserCircuit) -> None:
    # only requires implementation once you reach ADD-MY-MIRRORS
    '''
    Handles adding the mirrors into the circuit. You should be using the
    functions you have implemented in the input_parser module to handle
    validating each input. 
    
    Parameters
    ----------
    circuit - the laser circuit to add the mirrors into
    '''
    print("Adding mirror(s)...")
    i = 0
    while True:
        user_input = input("> ")
        if user_input == "END MIRRORS":
            break
        mirror = input_parser.parse_mirror(user_input)
        if mirror == None:
            continue
        else:
            if circuit.add_mirror(mirror):
                i += 1
    print(f"{i} mirror(s) added.")


def main(args: list[str]) -> None:
    # only requires implementation once you reach GET-MY-INPUTS
    # will require extensions in RUN-MY-CIRCUIT and ADD-MY-MIRRORS
    '''
    Responsible for running all code related to the program.

    Parameters
    ----------
    args - the command line arguments of the program
    '''

    #remove the line below once you start implementing this function
    lasercircuit = initialise_circuit()
    if is_add_my_mirrors_enabled(args):
        print("")
        print("<ADD-MY-MIRRORS FLAG DETECTED!>")
        print("")
        add_mirrors(lasercircuit)
    print("")
    lasercircuit.board_displayer.print_board()
    print("")
    if is_run_my_circuit_enabled(args):
        print('<RUN-MY-CIRCUIT FLAG DETECTED!>')
        print("")
        try:
            fobj = open("input/pulse_sequence.in", 'r')
    
            set_pulse_sequence(lasercircuit,fobj)
            fobj.close()
            print("")
            lasercircuit.run_circuit()

        except FileNotFoundError:
            print("Error: -RUN-MY-CIRCUIT flag detected but /home/input/pulse_sequence.in does not exist")
            return None


if __name__ == '__main__':
    '''
    Entry point of program. We pass the command line arguments to our main
    program. We do not recommend modifying this.
    '''
    main(sys.argv)
