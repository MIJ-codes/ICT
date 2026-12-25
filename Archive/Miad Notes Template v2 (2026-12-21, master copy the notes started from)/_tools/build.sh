# bash _tools/build.sh <name without .tex>   Waits for VS Code's own build, then builds and prints the problems.
cd "$(dirname "$0")/.." || exit 1
for i in $(seq 60); do tasklist | grep -qiE "pdflatex|latexmk" || break; sleep 4; done
latexmk -g -r latexmkrc -pdf "$1.tex" > /dev/null 2>&1; echo exit $?
grep -nE '^!|Output written|undefined|Overfull|Missing char' "$1.log"
