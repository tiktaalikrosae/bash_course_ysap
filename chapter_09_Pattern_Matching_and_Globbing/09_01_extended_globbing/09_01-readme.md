
    ## 09.01 EXTENDED GLOBBING	 
    	<!History Expansion>
    		"set -H" scans each command line for ! and replaces it with text 
    			from your command line history
    
    		Example
    			echo hello
    			echo !$
    				will expand to echo hello
    				because !$ means "the last argument of the previous command"
    		Common history 
    			!!		entire previous command
    			!$		last argument of the previous command
    			!^		first argument of the previous command
    			!n		command number n
    			!string 	last command starting with string	
    
    	<!Extended Globbing>
    		"shopt -s extglob" enables extended globiing patterns
    			adds pattern operators beyond "*,? and []"
    		
    		?(pat)	zero or one match of pat
    		*(pat)	zero or more matches of pat
    		+(pat)	one or more matches of pat
    		@(pat)	exactly one match of pat
    		!(pat)	anything except pat
