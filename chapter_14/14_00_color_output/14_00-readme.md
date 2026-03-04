# Coloring Output

    ## ANSI escape sequences
        "ANSI escape sequence instruct your terminal on how to display things"
        Are special byte sequences sent to the terminal 
            - control formatting
            - control colors
            - cursor movement 
            - screen behavior 

        An ANSI escape sequence 
            - General form: ESC [ parameters final-leter
            - starts with the ESC character
                - ASCII value: 27
                - Hex: 0x1B
            - Written in text as \e or \033
            - followed by [ (for most sequences)
                - CSI (Control Sequence Introducer)
                - tells the terminal : "what follows is a control sequence with parameters and a command"
            - ends with the final command letter(final byte)
                - most common:
                    1. m - text attributes
                        \e[31m  # red    
                        \e[1m   # bold   
                        \e[0m   # reset    

                    2. Cursor movement (H/f)
                        \e[10;20H   # row 10, column 20

                    3. Screen and line clearing
                        J - clear screen
                            \e[2J   # clear entire screen
                        K - clear line
                            \e[0K   # clear from the cursor to the end of the line

        Common text formatting codes
            \e[0m       Reset all formatting

        Some colouring syntax
            ESC [ parameter1; parameter2; ... final-letter
            Example:
                \e[38;5;200m            
                    \e          - ESC (ASCII 27)
                    [           - CSI (Control Sequence Introducer)
                    38;5;1      - Params
                    m           - final command letter (SGR - Select Graphic Rendition)

                    Params explained:
                    First:
                        38  - select foreground colour
                        48  - select background colour
                    Second:     
                        5   - 256 - indexed color palette
                        2   - RGB - true colour   (red;green;blue) 
                    Third:
                        1   - red

# Resources
    ## Ascii Table:
            https://www.ascii-code.com/
    ## ANSI Escape Sequence Cheat Sheet:
            https://gist.github.com/ConnerWill/d4b6c776b509add763e17f9f113fd25b 
