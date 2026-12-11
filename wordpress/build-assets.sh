#!/bin/sh
# Joins the CSS sources into one minified file (one request). Edit the files in assets/css/src, then run this.
cd "$(dirname "$0")/simpliigence-by-design/assets/css" && cat src/*.css | python3 -c '
import re, sys
s = sys.stdin.read()
s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)          # comments
s = re.sub(r"\s+", " ", s)                            # whitespace
s = re.sub(r"\s*([{};,>])\s*", r"\1", s)              # around punctuation (not ":" - keeps selectors like a :hover intact)
s = re.sub(r":\s+", ":", s)
s = s.replace(";}", "}")
sys.stdout.write(s.strip())
' > sbd.css && echo "sbd.css $(wc -c < sbd.css) bytes"
