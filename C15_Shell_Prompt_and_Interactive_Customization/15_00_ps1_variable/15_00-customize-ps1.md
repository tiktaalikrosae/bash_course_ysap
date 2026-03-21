# bashrc params explained

    ## set environment
        ### LSCOLORS
                LSCOLORS configures how the ls command colors different file types on BSD-based systems as macOS
                LSCOLORS is used when you run
                ```bash
                ls -G
                ```
                #### Structure
                    The string consists of pairs of characters
                    Example: Ex Gx bE aE Cx xE hE hB aD aC aD
                    Each pair defines 
                        foreground color
                        background color
                    Ex  - foreground = E
                          background = x
                        x - default background
                  
                    Each pair coresponds to a specific file in this order
                        1 - directory
                        2 - symbolic link
                        3 - socket
                        ...
                #### Resource:
                https://www.zintis.net/LSCOLORS.html 
        
        ### PAGER
            PAGER is an environment variable that tells programs which paging program to use when displaying long text output
                export PAGER='less'

        ### Shell options
            shopt -s cdspell        enables mirror spelling 
                Example:
                existing dir Documents
                cd Documnts
                    instead of failing bash corrects it automatically
            
            shopt -s checkwinsize   ensures that bash updates terminal size variables after each command
            shopt -s extglob        enable extended globbing
            shopt -s autocd   2>/dev/null || true   # enable automatic dir change
            shopt -s dirspell 2>/dev/null || true   # enable dir spelling during tab completion 

        ## Alias for macos
            command -v system_profiler &>/dev/null &&
                alias wattage='system_profiler SPPowerDataType | grep Wattage'

                # If the macOS command system_profiler exists
                # create the alias w2atage
                # the alias prints out the power adapter wattage

        ## PS1  \[ and \]
            These are bash prompt markers
            ```bash
            \[ ... \]
            ``` 
                these tell bash "The enclosed character are non-printing"
                this is critical when using ANSI escape sequence for colors
                without them , bash miscalculates the prompt length, causing problems like
                    cursor misalignment
                    broken line wrapping
                    editing glitches 
# Resources
    https://www.gnu.org/software/bash/manual/html_node/Controlling-the-Prompt.html
