# Coloring Output

    ## ANSI escape sequences
        "ANSI escape sequence instruct your terminal on how to display things"
        Are special byte sequences sent to the terminal 
            - control formatting
            - control colors
            - cursor movement 
            - screen behavior 
    
    ## Syntax
        echo $'...'
        OR
        printf "..."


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
        ## Examples:
            echo $'\e[33mHello World\e[0m'
                \e  ESC
                \n  newline
                \t  tab            

            printf "\033[33mHello World\033[0m\n"
# tput command
    ## Definition
        'tput' is a command that queries terminal capability database(termininfo) to control terminal features
            like colors, cursor movement, and text attributes.
        'tput' is preffered over raw ANSI escape codes because it adapts to the capabilities of the current terminal
            ($TERM)

    ## Basic Syntax
        tput <capability>
    ## Check terminal capabilities
        $ infocmp
    ## Examples
        tput bold
        echo "bold text"
    ## Common tput cheat sheet
        
        ### Reset / attributes 
        tput sgr0   reset all attributes
        tput bold   bold text
        tput dim    dim text
        tput smul   underline start
        tput rmul   underline end
        tput rev    reverse video
        tput invis  invisible text 
        tput blink  blinking text
        
        ### Foreground colors
        tput setaf 0    black
        tput setaf 1    red
        tput setaf 2    green 
        tput setaf 3    yellow 
        tput setaf 4    blue 
        tput setaf 5    magenta 
        tput setaf 6    cyan  
        tput setaf 7    white 

        ### Background colors
        tput setab 0    black
        tput setab 1    red
        tput setab 2    green
        tput setab 3    yellow
        tput setab 4    blue
        tput setab 5    magenta
        tput setab 6    cyan
        tput setab 7    white

        ### Cursor control
        tput clear      clear screen
        tput home       move cursor to top-left
        tput cup r c    move cursor to row / column
        tput sc         save cursor position
        tput rc         restore cursor position
        tput civis      hide cursor
        tput cnom       show cursor

        ## Screen / Terminal info
        tput cols       number of columns
        tput lines      number of rows
        tput longname   terminal description

        ### Deleting / editing
        tput el     clear to the end of line
        tput ed     clear to the end of screen
        tput dl1    delete one line
        tput il1    insert one line

   ## Useful scripting pattern
        ```bash
        bold=$(tput bold)
        red=$(tput setaf 1)
        green=$(tput setaf 2)
        reset=$(tput sgr0) 
    
        echo "${green}SUCCESS{reset}"
        echo "{red}ERROR{reset}"
        ```
   ## Quick reference block
        tput bold       # bold
        tput sgr0       # reset
        tput setaf N    # foreground color
        tput setab N    # background color
        tput clear      # clear screen
        tput cup r c    # move cursor
        tput cols       # terminal width
        tput lines      # terminal height
# Resources
    ## Ascii Table:
            https://www.ascii-code.com/
    ## ANSI Escape Sequence Cheat Sheet:
            https://gist.github.com/ConnerWill/d4b6c776b509add763e17f9f113fd25b 
    ## tput command
            https://www.linuxcommand.org/lc3_adv_tput.php
