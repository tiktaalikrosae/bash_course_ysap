# 05_00-cut-and-tr
# 05_01-sed-awk-and-grep
# 05_02-find


## basic use cases
    ### use CUT to select FIELDS or COLUMNS
    	#### CUT is delimiter-based
    	#### TR is character-based
    ### use TR to transform or delete characters


	<Important>
		You should not modify /etc/passwd content manually, there are tools which can be used

		chsh
			change shell
		usermod
			modify a users account	

	<Syntax sed>
		sed is not bound to using "/" as delimiter, you can use other symbols
			Example:
				$ cat /etc/passwd | cut -d : -f 1,7 | grep ubuntu
				ubuntu:/bin/bash

				$ cat /etc/passwd | cut -d : -f 1,7 | grep ubuntu | sed -e 's/u../buddy/' -e 's#bash#fish#'
				buddyntu:/bin/fish	

	<Usage sed>
		you can use sed to print to stdout a range of lines from a file
			Example: 
				cat file.txt | sed -n 'n,mp'
					this will print the lines in the range (n,m) from the file.txt file	

	<Syntax awk>
		awk is pattern scanning and processing language
			Example:
				$ cat /etc/passwd | awk '{ print $0 }'
					this will print the full lines of the input "/etc/passwd" file
				$ cat /etc/passwd | awk '{ print $0 }'
					this will print the first field

		<Important>
			awk uses "space" as field separator
			you can specify a different separator using the "-F" flag
				Example: 
					$ cat /etc/passwd | awk -F: '{ print $0 }'
						this will use ":" as field separator
					$ cat /etc/passwd | awk -F: '{ print $1 $7}'
						the same separator, it will print the fields 1 and 7
					$ cat /etc/passwd | awk -F: '{ print $1, $7}'
						the output will be "space" separated
		<Examples>
			$ cat /etc/passwd | awk -F: '$1 == "ubuntu" {print $1, $7}'
				"field no n of the current line - conditional
				if the first field matches the conditional, awk will print the fields 1 & 7
			$ < /etc/passwd awk -F: '$1 == "ubuntu" {print $1, $7}'
				same as previous just reading in from the file as stdin

			$ awk -F: '{ printf("%s is using %s as shell\n", $1 ,$7) }' /etc/passwd
				there is a printf notation built into awk

	<Usage sort && uniq && wc>
		<Example>
			$ </etc/passwd awk -F: '{ print $1 }' | sort |uniq -c
			1 _apt
      			1 backup
      			1 bin
      			1 daemon 
			...
			it will sort the elements and print the number of occurences

			$ man ls | grep file | wc -l
				counts the number of lines
			$ man ls | grep file | wc -w
				counts the number of words
			$ man ls | grep file | wc -c
				counts the number of characters (bytes)
			$ man ls | grep file | wc 
			70     738    5153
				all of the above

	<Usage find && xargs>
		<Example find>
			$ find /usr/share/ -type f -name '*.txt' -exec echo hi i found a file {} yay ';'
				"-exec" flag tells find command , for each file that matches the criteria so far, execute a command
				the general form is 
					-exec command arguments {} \;
					-exec command arguments {} ';'

			$ find ... -exec command {} +
				this is a variant of find ... -exec that changes how often the command is executed
				
				$ find -type f -exec rm {} \;
					rm file1
					rm file2
					rm file3
				$ find -type f -exec {} +
					rm file1 file2 file3	

		<xargs command> 
			xargs reads items from standard input (stdin) and executes a command using those items as arguments	
			in practical terms it acts like a bridge between a command that produces output and a command which expects
			command-line arguments

		<Example xargs>
			$ find . -name '*.txt' | xargs rm
				turns the output of find into arguments for rm

			$ echo a b c d e f | xargs -n 2 echo
				a b
				c d 
				e f
			$ echo a b c | xargs -t echo
				echo a b c
				a b c 
				this flag is useful for debugging (check what is executed)
			$ find . -name '*.txt' | xargs -I {} echo Found file: {} 2>/dev/zero
				by default xargs appends arguments at the end of the command
				"-I" allows to insert arguments anywhere
			$ find . -type f -name '*.txt' -print0 |xargs -0 -I {} echo found file : {} 2>/dev/null
				safe usage with null delimiters	
				"-print0" separates the files with a null byte
				"-0" tells xargs to expect null-separated input


	<Examples tr>
		transform or delete characters
		Examples:
			tr 'a-z' 'A-Z' <string>
				Uppercase text
			tr -d '0-9' <string>
				Remove digits
			tr -d '[:space:]' <string>
				Remove spaces
			tr -s ' ' <string>
				Collapse spaces
					Example: 
					$ echo "some random    string    with spaces" | tr -s ' '
					some random string with spaces
					tr -s ' ' < input.txt > output.txt
					OR
					cat input.txt | tr -s ' '
			tr -s '\n' 
				Collapse blank lines
			tr '[:lower:]' '[:upper:]' 
				Case convert
    <Examples cut>

		extract field
		Examples:
			cut -d: -f1 /etc/passwd
				extracts first field, delimiter ":"
			cut -d: -f1-3 file
				extracts fields 1-3
			cut -c1-5 file
				select chars, 1-5
		        cut -d: -f2 -s file
				skip unmatched lines	
