DIM value AS I32

value = 1
GOSUB add_four
GOTO finished

add_four:
value = value + 4
RETURN

finished:
ASSERT value = 5
PRINT "PASS_GOTO_GOSUB"
