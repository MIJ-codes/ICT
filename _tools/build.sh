# bash _tools/build.sh <ChapterN_Name | Book | Sample_...>   Waits for VS Code's own build, then builds and prints the problems.
# A chapter lives in Chapters/<ChNN name>/Notes/ and is built there (its PDF stays beside its .tex).
cd "$(dirname "$0")/.." || exit 1
ROOT="$PWD"
for i in $(seq 60); do tasklist | grep -qiE "pdflatex|latexmk" || break; sleep 4; done
if [ -f "$1.tex" ]; then f="$1.tex"; else f="$(find Chapters -path "*/Notes/$1.tex" | head -1)"; fi
[ -n "$f" ] || { echo "no $1.tex"; exit 1; }
d="$(dirname "$f")"
latexmk -g -r "$ROOT/latexmkrc" -pdf -cd "$f" > /dev/null 2>&1; echo exit $?
grep -nE '^!|Output written|undefined|Overfull|Missing char' "$d/$1.log"
