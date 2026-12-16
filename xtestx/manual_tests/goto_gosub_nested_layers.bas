DIM value AS I32
value = 0
GOSUB first_level
ASSERT value = 111
GOTO finished

first_level:
value = value + 1
GOSUB second_level
value = value + 100
RETURN

second_level:
value = value + 10
RETURN

finished:
PRINT "PASS_GOTO_GOSUB_NESTED"
