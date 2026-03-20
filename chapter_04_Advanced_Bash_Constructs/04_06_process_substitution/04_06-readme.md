# Word Splitting and Quoting in Bash

    ## When storing command output in a variable using command substitution
        ```bash
        words=$(grep 'zyga' /usr/share/dict/words)
        ```
        The variable 'words' contains the entire output as a single string,
        including newline characters

        Example of content:
        ```txt
        zyga
        zygadenine
        zygadenus
        zygant
        ```
        
        Internally storred as 
        "zyga\nzygadenine\nzygadenus\nzygant"

        ### Case 1 - Unquoted Variable Expansion
            ```bash
            i=0
            for word in $words; do
                echo "$word"
                ((i++))
            done
            
            echo "found $i words"

        WHAT HAPPENS:
        Because $words is unquoted, Bash performs word splitting.

        The order of operations is:
        Parameter expansion
        Word splitting
        Pathname expansion (globbing)
        Word splitting uses the IFS variable (Internal Field Separator), which by default contains:

        The loop therefore runs once per word.
        Example Output:
            ```txt
            zyga
            zygadenine
            zygadenus
            zygant
            found 4 words
            ```
        NOT RECOMENDED
        Unquoted variables can break when the data contains spaces or glob characters.
        Example problematic input:
        ```txt
        New York
        Los Angeles
        ```
        Would split into:
        ```txt
        New
        York
        Los
        Angeles
        ```

        ### Case 2 - Quoted Variable Expansion
        ```bash
        i=0
        for word in "$words"; do
            echo "$word"
            ((i++))
        done
        echo "found $i words"
        ```
        
        WHAT HAPPENS:
        When the variable is quoted, word splitting is disabled.
        Bash treats the entire variable as one single string.
        The loop runs only once, with the entire multiline string assigned to 'word'

        Example Output:
        ```txt
        zyga
        zygadenine
        zygadenus
        zygant
        found 1 words 
        ```


        ## SUMMARY
        | Loop syntax            | Word splitting | Iterations    |
        | ---------------------- | -------------- | ------------- |
        | `for word in $words`   | yes            | once per word |
        | `for word in "$words"` | no             | one iteration |

