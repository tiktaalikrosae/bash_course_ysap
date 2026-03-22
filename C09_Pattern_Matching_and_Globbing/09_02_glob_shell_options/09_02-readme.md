
    ## 09.02 EXTENDED GLOBBING	 
    	<!bash globbing options>
    		globstar - recursive ** matching
    			Enables the ** to match directories recursive
    
    		nullglob
    			Unmatched patterns disapear
    
    		dotglob
    			include dotfiles
    
    	<!Extended Globbing>
    		"shopt -s extglob" enables extended globiing patterns
    			adds pattern operators beyond "*,? and []"
    		
    		?(pat)	zero or one match of pat
    		*(pat)	zero or more matches of pat
    		+(pat)	one or more matches of pat
    		@(pat)	exactly one match of pat
    		!(pat)	anything except pat
