
import sorter
from emitter import Emitter
from receiver import Receiver
from photon import Photon
from mirror import Mirror
from board_displayer import BoardDisplayer

'''
Name:   Wenqiao Zhang
SID:    540434437
Unikey: wzha0623

LaserCircuit - Responsible for storing all the components of the circuit and
handling the computation of running the circuit. It's responsible for delegating 
tasks to the specific components e.g. making each emitter emit a photon, getting 
each photon to move and interact with components, etc. In general, this class is
responsible for handling any task related to the circuit.

You are free to add more attributes and methods, as long as you aren't 
modifying the existing scaffold.
'''


class LaserCircuit:


    def __init__(self, width: int, height: int):
        '''        
        Initialise a LaserCircuit instance given a width and height. All 
        lists of components and photons are empty by default.
        board_displayer is initialised to a BoardDisplayer instance. clock is
        0 by default.

        emitters:        list[Emitter]  - all emitters in this circuit
        receivers:       list[Receiver] - all receivers in this circuit
        photons:         list[Photon]   - all photons in this circuit
        mirrors:         list[Mirror]   - all mirrors in this circuit
        width:           int            - the width of this circuit board
        height:          int            - the height of this circuit board
        board_displayer: BoardDisplayer - helper class for storing and 
                                          displaying the circuit board
        clock:           int            - a clock keeping track of how many 
                                          nanoseconds this circuit has run for

        Parameters
        ----------
        width  - the width to set this circuit board to
        height - the width to set this circuit board to
        '''
        self.width = width
        self.height = height
        self.emitters = []
        self.receivers = []
        self.photons = []
        self.mirrors = []
        self.board_displayer = BoardDisplayer(width,height)
        self.clock = 0


    def emit_photons(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Gets each emitter in this circuit's list of emitters to emit a photon.
        The photons emitted should be added to this circuit's photons list.
        '''
        i = 0
        while i < len(self.emitters):
            if self.emitters[i].is_pulse_sequence_set():
                photon = self.emitters[i].emit_photon()
                self.add_photon(photon)
            i += 1


    def is_finished(self) -> bool:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Returns whether or not this circuit has finished running. The
        circuit is finished running if every photon in the circuit has been
        absorbed.

        Returns
        -------
        True if the circuit has finished running or not, else False.
        '''
        i = 0
        while i < len(self.photons):
            if not self.photons[i].is_absorbed():
                return False
            i += 1
        return True


    def print_emit_photons(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Prints the output for each emitter emitting a photon.
        
        It will also need to write the output into a
        /home/output/emit_photons.out output file. 
        
        You can assume the /home/output/ path exists.
        '''
        print(f"{self.clock}ns: Emitting photons.")
        filename = "output/emit_photons.out"
        fobj = open(filename, "a")
        i = 0
        while i < len(self.emitters):
            print(str(self.emitters[i]),file=fobj)
            i += 1
        fobj.close()


    def print_activation_times(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Prints the output for the activation times for each receiver, sorted
        by activation time in ascending order. Any receivers that have not
        been activated should not be included.
        
        It will also need to write the output into a
        /home/output/activation_times.out output file.

        You can assume the /home/output/ path exists.
        '''
        print("Activation times:")
        filename = "output/activation_times.out"
        fobj = open(filename, "a")
        receivers = sorter.sort_receivers_by_activation_time(self.receivers)
        i = 0
        while i < len(receivers):
            if receivers[i].is_activated():
                print(f"R{receivers[i].get_symbol()}: {receivers[i].get_activation_time()}ns",file=fobj)
                print(f"R{receivers[i].get_symbol()}: {receivers[i].get_activation_time()}ns")
            i += 1
        fobj.close()


    def print_total_energy(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Prints the output for the total energy absorbed for each receiver,
        sorted by total energy absorbed in descending order. Any receivers
        that have not been activated should not be included.
        
        It will also need to write the output into a
        /home/output/total_energy_absorbed.out output file.

        You can assume the /home/output/ path exists.
        '''
        print("Total energy absorbed:")
        filename = "output/total_energy.out"
        fobj = open(filename, "a")
        receivers = sorter.sort_receivers_by_total_energy(self.receivers)
        i = 0
        while i < len(receivers):
            if receivers[i].is_activated():
                print(str(receivers[i]),file=fobj)
                print(str(receivers[i]))
            i += 1
        fobj.close()
        

    
    def print_board(self) -> None:
        '''Calls the print_board method in board_displayer.'''
        self.board_displayer.print_board()
        return None


    def get_collided_emitter(self, entity: Emitter | Receiver | Photon | Mirror | None) -> Emitter | None:
        '''
        Takes in one argument entity which is either a component or a photon
        and checks if it has the same position as another emitter in the 
        circuit. 

        If it does, return the emitter already in the entity's position.
        Else, return None, indicating there is no emitter occupying entity's
        position.
        
        Parameter
        ---------
        entity - an emitter, receiver, photon or mirror

        Returns
        -------
        An emitter if it has the same position as entity, else None.
        '''
        #remove the line below once you start implementing this function
        a = self.board_displayer.board[entity.get_y()][entity.get_x()]
        if (a == "A") or (a == "B") or (a == "C") or (a == "D") or (a == "E") or (a == "F") or (a == "G") or (a == "H") or (a == "I") or (a == "J"):
            i = 0
            while i < len(self.emitters):
                if self.emitters[i].get_symbol() == a:
                    return self.emitters[i]
                i += 1


    def get_collided_receiver(self, entity: Emitter | Receiver | Photon | Mirror | None) -> Receiver | None:
        '''
        Takes in one argument entity which is either a component or a photon
        and checks if it has the same position as another receiver in the 
        circuit. 

        If it does, return the emitter already in the entity's position.
        Else, return None, indicating there is no receiver occupying entity's
        position.
        
        Parameter
        ---------
        entity - an emitter, receiver, photon or mirror

        Returns
        -------
        A receiver if it has the same position as entity, else None.
        '''
        #remove the line below once you start implementing this function
        a = self.board_displayer.board[entity.get_y()][entity.get_x()]
        if (a == "1") or (a == "2") or (a == "3") or (a == "4") or (a == "5") or (a == "6") or (a == "7") or (a == "8") or (a == "9") or (a == "0"):
            i = 0
            while i < len(self.receivers):
                if self.receivers[i].get_symbol() == a:
                    return self.receivers[i]
                i += 1


    def get_collided_mirror(self, entity: Emitter | Receiver | Photon | Mirror | None) -> Mirror | None:
        '''
        Takes in one argument entity which is either a component or a photon
        and checks if it has the same position as another mirror in the 
        circuit. 

        If it does, return the mirror already in the entity's position.
        Else, return None, indicating there is no mirror occupying entity's
        position.
        
        Parameter
        ---------
        entity - an emitter, receiver, photon or mirror

        Returns
        -------
        A mirror if it has the same position as entity, else None.
        '''
        #remove the line below once you start implementing this function
        a = self.board_displayer.board[entity.get_y()][entity.get_x()]
        if (a == "/") or (a == "\\") or (a == "<") or (a == ">") or (a == "^") or (a == "v"):
            i = 0
            while i < len(self.mirrors):
                if self.mirrors[i].get_symbol() == a:
                    return self.mirrors[i]
                i += 1



    def get_collided_component(self, photon: Photon) -> Emitter | Receiver | Mirror | None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        # will require extensions in ADD-MY-MIRRORS
        '''
        Given a photon, returns the component it has collided with (if any).
        A collision occurs if the positions of photon and the component are
        the same.

        Parameters
        ----------
        photon - a photon to check for collision with the circuit's components

        Returns
        -------
        If the photon collided with a component, return that component.
        Else, return None.

        Hint
        ----
        Use the three collision methods above to handle this.
        '''
        if self.get_collided_emitter(photon) != None:
            return self.get_collided_emitter(photon)
        elif self.get_collided_receiver(photon) != None:
            return self.get_collided_receiver(photon)
        elif self.get_collided_mirror(photon) != None:
            return self.get_collided_mirror(photon)
        else:
            return None


    def tick(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Runs a single nanosecond (tick) of this circuit. If the circuit has
        already finished, this method should return out early.
        
        Otherwise, for each photon that has not been absorbed, this method is
        responsible for moving it, updating the board to show its new position
        and checking if it collided with a component (and handling it if did
        occur). At the end, we then increment clock.
        '''
        if self.is_finished():
            return None
        else:
            self.clock += 1
            j = 0
            while j < len(self.photons):
                self.photons[j].move(self.width,self.height)
                self.board_displayer.add_photon_to_board(self.photons[j])
                if self.get_collided_component(self.photons[j]) != None:
                    self.photons[j].interact_with_component(self.get_collided_component(self.photons[j]),self.clock)
                j += 1


    def run_circuit(self) -> None:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        Runs the entire circuit from start to finish. This involves getting
        each emitter to emit a photon, and continuously running tick until the
        circuit is finished running. All output in regards of running the 
        circuit should be contained in this method.
        '''
        print("========================")
        print("   RUNNING CIRCUIT...")
        print("========================\n")
        self.emit_photons()

        self.print_emit_photons()
        i = 0
        while i < len(self.emitters):
            print(str(self.emitters[i]))
            i += 1
        print("")
        if len(self.emitters) == 0:
            print("0ns: 0/0 receiver(s) activated.")
            self.board_displayer.print_board()
            print("")
        # this loop keeps running until the circuit is finished running
        while not self.is_finished():
            # TODO: call tick     
            k = 0
            while k < 5:
                self.tick()          
                k += 1

            num = 0
            i = 0
            while i < len(self.receivers):
                if self.receivers[i].is_activated():
                    num += 1
                i += 1
            print(f"{self.clock}ns: {num}/{i} receiver(s) activated.")
            self.board_displayer.print_board()
            print("")
            # TODO: handle displaying receivers activated and board (if required)
            # HINT: you have a clock keep tracking of how many nanoseconds has passed
            
        self.print_activation_times()
        print("")
        self.print_total_energy()
        print("")
        print("========================")
        print("   CIRCUIT FINISHED!")
        print("========================")


    
    def add_emitter(self, emitter: Emitter) -> bool:
        '''
        If emitter is not an Emitter instance, return False. Else, you need to
        perform the following checks in order for any errors:
          1)  The emitter's position is within the bounds of the circuit.
          2)  The emitter's position is not already taken by another emitter in
              the circuit.
          3)  The emitter's symbol is not already taken by another emitter in 
              the circuit.
          
        If at any point a check is not passed, an error message is printed
        stating the causeof the error and returns False, skipping any further
        checks. If all checks pass, then the following needs to occur:
          1)  emitter is added in the circuit's list of emitters. emitter
              needs to be added such that the list of emitters remains sorted
              in alphabetical order by the emitter's symbol. You can assume the
              list of emitters is already sorted before you add the emitter.
          2)  emitter's symbol is added into board_displayer.
          3)  The method returns True.   

        Paramaters
        ----------
        emitter - the emitter to add into this circuit's list of emitters

        Returns
        ----------
        Returns true if all checks are passed and the emitter is added into
        the circuit.
        Else, if any of the checks are not passed, prints an error message
        stating the cause of the error and returns False, skipping any
        remaining checks.

        Hint
        ----
        Use the get_collided_emitter method to check for position collision.
        You will need to find your own way to check for symbol collisions
        with other emitters.
        '''
        if type(emitter) != Emitter:
            return Flase
        if emitter.get_x() >= self.width or emitter.get_y() >= self.height:
            print(f"Error: position ({emitter.get_x()}, {emitter.get_y()}) is out-of-bounds of {self.width}x{self.height} circuit board")       
            return False
        if self.get_collided_emitter(emitter) != None:
            print(f"Error: position ({emitter.get_x()}, {emitter.get_y()}) is already taken by emitter '{self.get_collided_emitter(emitter).get_symbol()}'")
            return False
        i = 0
        while i < len(self.emitters):
            if emitter.get_symbol() == self.emitters[i].get_symbol():
                print(f"Error: symbol '{emitter.get_symbol()}' is already taken")
                return False
            i += 1
        
        
        if len(self.emitters) == 0:
            self.emitters.append(emitter)
        elif emitter.get_symbol()[0] >= self.emitters[len(self.emitters)-1].get_symbol()[0]:
            self.emitters.append(emitter)
        else:
            i = 0
            while i < len(self.emitters):
                if emitter.get_symbol()[0] < self.emitters[i].get_symbol()[0]:
                    self.emitters.insert(i,emitter)
                    break
                i += 1
        self.board_displayer.add_component_to_board(emitter)
        return True

    def get_emitters(self) -> list[Emitter]:
        '''Returns emitters.'''
        return self.emitters

    
    def add_receiver(self, receiver: Receiver) -> bool:
        '''
        If receiver is not a Receiver instance, return False. Else, you need to
        perform the following checks in order for any errors:
          1)  The receiver's position is within the bounds of the circuit.
          2)  The receiver's position is not already taken by another emitter
              or receiver in the circuit.
          3)  The receiver's symbol is not already taken by another receiver in
              the circuit. 
             
        If at any point a check is not passed, an error message is printed stating
        the cause of the error and returns False, skipping any further checks. If 
        all checks pass, then the following needs to occur:
          1)  receiver is added in the circuit's list of receivers. receiver
              needs to be added such that the list of receivers  remains sorted
              in alphabetical order by the receiver's symbol. You can assume the
              list of receivers is already sorted before you add the receiver. 
          2)  receiver's symbol is added into board_displayer.
          3)  The method returns True.

        Paramaters
        ----------
        receiver - the receiver to add into this circuit's list of receivers

        Returns
        ----------
        Returns true if all checks are passed and the receiver is added into
        the circuit.
        Else, if any of the checks are not passed, prints an error message
        stating the cause of the error and returns False, skipping any
        remaining checks.

        Hint
        ----
        Use the get_collided_emitter and get_collided_receiver methods to
        check for position collisions.
        You will need to find your own way to check for symbol collisions
        with other receivers.
        '''
        if type(receiver) != Receiver:
            return Flase
        if receiver.get_x() >= self.width or receiver.get_y() >= self.height:
            print(f"Error: position ({receiver.get_x()}, {receiver.get_y()}) is out-of-bounds oF {self.width}x{self.height} circuit board")       
            return False
        if self.get_collided_emitter(receiver) != None:
            print(f"Error: position ({receiver.get_x()}, {receiver.get_y()}) is already taken by emitter '{self.get_collided_emitter(receiver).get_symbol()}'")
            return False
        if self.get_collided_receiver(receiver) != None:
            print(f"Error: position ({receiver.get_x()}, {receiver.get_y()}) is already taken by receiver 'R{self.get_collided_receiver(receiver).get_symbol()}'")
            return False
        i = 0
        while i < len(self.receivers):
            if receiver.get_symbol() == self.receivers[i].get_symbol():
                print(f"Error: symbol '{'R'+receiver.get_symbol()}' is already taken")
                return False
            i += 1
        self.receivers.append(receiver)
        self.receivers = sorter.sort_receivers_by_symbol(self.receivers)

        self.board_displayer.add_component_to_board(receiver)
        return True


    def get_receivers(self) -> list[Receiver]:
        '''Returns receivers.'''
        return self.receivers


    def add_photon(self, photon: Photon) -> bool:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''
        If the photon passed in is not a Photon instance, it does not add it in
        and returns False. Else, it adds photon in this circuit's list of
        photons and returns True.

        Paramaters
        ----------
        photon - the photon to add into this circuit's list of photons

        Returns
        -------
        Returns True if the photon is added in, else False.
        '''
        if type(photon) != Photon:
            return False
        else:
            self.photons.append(photon)
            self.board_displayer.add_photon_to_board(photon)
            return True


    def get_photons(self) -> list[Photon]:
        # only requires implementation once you reach RUN-MY-CIRCUIT
        '''Returns photons.'''
        return self.photons


    def add_mirror(self, mirror: Mirror) -> bool:
        # only requires implementation once you reach ADD-MY-MIRRORS
        '''
        If mirror is not a Mirror instance, return False. Else, you need to
        perform the following checks in order for any errors:
          1)  The mirror's position is within the bounds of the circuit.
          2)  The mirror's position is not already taken by another emitter, 
              receiver or mirror in the circuit.
             
        If at any point a check is not passed, an error message is printed
        stating the cause of theerror and returns False, skipping any further
        checks. If all checks pass, then the following needs to occur: 
          1)  mirror is added in the circuit's list of mirrors.
          2) mirror's symbol is added into board_displayer.
          3)   The method returns True.

        Paramaters
        ----------
        mirror - the mirror to add into this circuit's list of mirrors

        Returns
        ----------
        Returns true if all checks are passed and the mirror is added into
        the circuit.
        Else, if any of the checks are not passed, prints an error message
        stating the cause of the error and returns False, skipping any
        remaining checks.
        '''
        if type(mirror) != Mirror:
            return Flase
        if mirror.get_x() >= self.width or mirror.get_y() >= self.height:
            print(f"Error: position ({mirror.get_x()}, {mirror.get_y()}) is out-of-bounds of {self.width}x{self.height} circuit board")       
            return False
        if self.get_collided_emitter(mirror) != None:
            print(f"Error: position ({mirror.get_x()}, {mirror.get_y()}) is already taken by emitter '{self.get_collided_emitter(mirror).get_symbol()}'")
            return False
        if self.get_collided_receiver(mirror) != None:
            print(f"Error: position ({mirror.get_x()}, {mirror.get_y()}) is already taken by receiver '{self.get_collided_receiver(mirror).get_symbol()}'")
            return False
        if self.get_collided_mirror(mirror) != None:
            print(f"Error: position ({mirror.get_x()}, {mirror.get_y()}) is already taken by mirror '{self.get_collided_mirror(mirror).get_symbol()}'")
            return False
        self.mirrors.append(mirror)
        self.board_displayer.add_component_to_board(mirror)
        return True


    def get_mirrors(self) -> list[Mirror]:
        # only requires implementation once you reach ADD-MY-MIRRORS
        '''Returns mirrors.'''
        return self.mirrors

    
    def get_width(self) -> int:
        '''Returns width.'''
        return self.width


    def get_height(self) -> int:
        '''Returns height.'''
        return self.height
