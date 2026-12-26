
#!/usr/bin/env bash

if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
    echo "Usage: bash notes_check.sh <folder>" >&2
    exit 1
fi

folder="$1"

echo "Text and BRF file count:"
find "$folder" -maxdepth 1 -type f | awk 'tolower($0) ~ /\.(txt|brf)$/ { count++ } END { print count+0 }'

echo "Total size in bytes:"
find "$folder" -maxdepth 1 -type f -printf '%s\n' |
    awk '{ total += $1 } END { print total+0 }'

echo "Numbered files:"
find "$folder" -maxdepth 1 -type f -printf '%f\n' |
    grep -Ei ' \([0-9]+\)(\.[^.]+)?$' |
    sort

echo "Disk space warning:"
available=$(df -P "$folder" | awk 'NR==2 {print $5}' | tr -d '%')

if [ "$available" -ge 90 ]; then
    echo "WARNING: Less than 10% disk space is free." >&2
else
    echo "Disk space is sufficient."
fi
