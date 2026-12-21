# Builds the book (phone/iPad version, plain links) and prints its page count.
# Run from anywhere:  powershell -ExecutionPolicy Bypass -File "build_books.ps1"
Set-Location $PSScriptRoot
while (Get-Process pdflatex -ErrorAction SilentlyContinue) { Start-Sleep 5 }   # let VS Code finish first
latexmk -pdf "Book.tex" | Out-Null
$line = Select-String -Path "Book.log" -Pattern 'Output written on .*\((\d+) pages' | Select-Object -Last 1
$err  = Select-String -Path "Book.log" -Pattern '^!' | Select-Object -First 1
if ($err) { Write-Output "Book FAILED: $($err.Line)" }
elseif ($line) { Write-Output "Book OK: $($line.Matches[0].Groups[1].Value) pages" }
else { Write-Output "Book: no output, check Book.log" }
