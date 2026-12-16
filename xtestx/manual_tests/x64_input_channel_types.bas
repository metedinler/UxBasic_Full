OPEN "xtestx/manual_tests/x64_input_channel_types.txt" FOR INPUT AS #31

DIM whole AS INTEGER
DIM singleValue AS SINGLE
DIM doubleValue AS DOUBLE
DIM firstText AS STRING
DIM secondText AS STRING

INPUT #31, whole, singleValue, doubleValue, firstText, secondText
CLOSE #31

PRINT whole
PRINT singleValue
PRINT doubleValue
PRINT firstText
PRINT secondText
