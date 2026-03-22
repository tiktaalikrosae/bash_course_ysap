# Parameter expansion with %, %%, # and ##

## General forms
	${var%pattern}
	${var%%pattern}
	${var#pattern}
	${var##pattern}

## Direction
	% - from the end
	# - from the start
## Greediness
	( % / # ) - shortest match
	( %% / ## ) - longest match

## Examples and Deep Explanation
	
	### Shortest Suffix Removal
		v="abc/def/ghi"
		echo "${v%/*}"
	
		Suffixes matching "/*"
			/ghi - shortest
			/def/ghi
	
		Removing "shortest suffix" Result:
			abc/def

	### Longest Suffix Remocal
		v="abc/def/ghi"
		echo "${v%%/*}"

		Suffixes matching "/*"
			/ghi
			/def/ghi - longest

		Removing "longest suffix" Result:
			abc

	### Shortest Prefix Removal
		v="abc/def/ghi"
		echo "${v#*/}"
	
		Prefixes matching "*/"
			abc/ - shortest
			abc/def/
	
		Removing "shortest prefix" Result:
			def/ghi

	### Longest Prefix Removal
		v="abc/def/ghi"
		echo "${v##*/}"
	
		Prefixes matching "*/"
			abc/ 
			abc/def/ - longest
	
		Removing "longest prefix" Result:
			ghi
# Mental cheat sheet
	%   trim from right (small)
	%%  trim from right (big)
	#   trim from left  (small)
	##  trim from left  (big)

