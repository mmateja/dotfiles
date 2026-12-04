function aac-convert -d "Convert audio file to high quality AAC (.m4a)"
    set input $argv[1]

    set output (path change-extension m4a $input)

    afconvert -f m4af -d aac -u vbrq 100 $input $output
end
