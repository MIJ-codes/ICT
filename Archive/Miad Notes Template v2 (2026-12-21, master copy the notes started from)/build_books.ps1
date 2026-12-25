# Builds both full books (Book and Book_iPad) and prints their page counts.
# Run from anywhere:  powershell -File "build_books.ps1"
Set-Location $PSScriptRoot
while (Get-Process pdflatex -ErrorAction SilentlyContinue) { Start-Sleep 5 }   # let VS Code finish first
foreach ($book in 'Book', 'Book_iPad') {
    latexmk -pdf "$book.tex" | Out-Null
    $line = Select-String -Path "$book.log" -Pattern 'Output written on .*\((\d+) pages' | Select-Object -Last 1
    $err  = Select-String -Path "$book.log" -Pattern '^!' | Select-Object -First 1
    if ($err) { Write-Output "$book FAILED: $($err.Line)" }
    elseif ($line) { Write-Output "$book OK: $($line.Matches[0].Groups[1].Value) pages" }
    else { Write-Output "${book}: no output, check $book.log" }
}
