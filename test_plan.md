Name:   Wenqiao Zhang
SID:    540434437
Unikey: wzha0623

**Test Cases**
Table 1. Summary of test cases for parse_pulse_sequence
| File Name             | Function Name   | Description                                                                        | Expected Error Message(s) (if any)                    | Pass/Fail |
| --------------------- | ----------------| ---------------------------------------------------------------------------------- | ----------------------------------------------------- | --------- |
| pulse_sequence.in     | positive_test_1 | Positive Case - Configure the frequency and direction for 2 emitters               |                           None                        |   Pass    |
| pulse_sequence_2.in   | positive_test_2 | Positive Case - Configure the frequency and direction for 3 emitters               |                           None                        |   Pass    |
| pulse_sequence_3.in   | positive_test_3 | Positive Case - Configure the frequency and direction for 3 out-of order emitters  |                           None                        |   Pass    |
| pulse_sequence_4.in   | negative_test_1 | Negative Case - Configure the frequency and direction for nonexistent emitter 'D'  |          Error: emitter 'D' does not exist            |   Pass    |
| pulse_sequence_5.in   | negative_test_2 | Negative Case - Configure the frequency without giving the direction               |        Error: <symbol> <frequency> <direction>        |   Pass    |
| pulse_sequence_6.in   | negative_test_3 | Negative Case - Configure the frequency and direction for emitter 'A' repeatedly   | Error: emitter 'A' already has its pulse sequence set |   Pass    |
| pulse_sequence_7.in   |   edge_test_1   | Edge Case - the empty file                                                         |                           None                        |   Pass    |
| pulse_sequence_8.in   |   edge_test_2   | Edge Case - four lines of "        \n"                                             |        Error: <symbol> <frequency> <direction>        |   Pass    |
