function aac-convert -d "Convert audio file to high quality AAC (.m4a)"
    argparse d/delete-source 'q/quality=!_validate_int --min 0 --max 127' -- $argv
    or return

    set quality 100
    set -q _flag_quality; and set quality $_flag_quality

    set input $argv[1]
    set output (path change-extension m4a $input)

    afconvert -f m4af -d aac -u vbrq $quality $input $output
    or return

    if set -q _flag_delete_source; and test "$input" != "$output"
        rm $input
    end
end
