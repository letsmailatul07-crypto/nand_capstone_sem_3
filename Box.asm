// K = 80 pixels. Wait for a key press, then draw an 80x80 black square
// at the top-left of the Hack screen. Nothing is drawn at startup.

(WAIT_FOR_KEY)
    @KBD
    D=M
    @WAIT_FOR_KEY
    D;JEQ

    @SCREEN
    D=A
    @address
    M=D
    @row
    M=0

(ROW_LOOP)
    @column
    M=0

(COLUMN_LOOP)
    @address
    A=M
    M=-1

    @address
    M=M+1

    @column
    M=M+1
    @5
    D=A
    @column
    D=M-D
    @COLUMN_LOOP
    D;JLT

    // A screen row is 32 words; 5 were filled, so skip 27.
    @27
    D=A
    @address
    M=D+M

    @row
    M=M+1
    @80
    D=A
    @row
    D=M-D
    @ROW_LOOP
    D;JLT

(DONE)
    @DONE
    0;JMP
