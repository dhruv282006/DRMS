param([string]$FileName = 'DRMS_Group_54_Blackbook_Report.docx')
$ErrorActionPreference = 'Stop'
$reportPath = Join-Path $PSScriptRoot $FileName
$pdfPath = [System.IO.Path]::ChangeExtension($reportPath, '.pdf')
$word = $null
$document = $null
$existingWordIds = @(Get-Process -Name WINWORD -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Id)
$exportSaved = $false
$ownedWordId = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.Options.BackgroundSave = $false
    $word.Options.PrintBackground = $false
    $newWordIds = @(Get-Process -Name WINWORD -ErrorAction SilentlyContinue | Where-Object { $_.Id -notin $existingWordIds } | Select-Object -ExpandProperty Id)
    if ($newWordIds.Count -eq 1) { $ownedWordId = $newWordIds[0] }
    Write-Output 'Opening generated report in hidden Word instance...'
    $document = $word.Documents.Open($reportPath, $false, $false)
    Write-Output 'Updating pagination and report fields...'
    $document.Repaginate()
    $null = $document.Fields.Update()
    foreach ($toc in $document.TablesOfContents) { $toc.Update() }
    foreach ($styleId in @(-20, -21, -22)) {
        $tocStyle = $document.Styles.Item($styleId)
        $tocStyle.Font.Name = 'Times New Roman'
        $tocStyle.Font.Size = 11
        $tocStyle.ParagraphFormat.LineSpacingRule = 0
        $tocStyle.ParagraphFormat.SpaceBefore = 0
        $tocStyle.ParagraphFormat.SpaceAfter = 4
    }
    # Word appends an empty field-end paragraph after generated contents.
    # Compact empty paragraphs so a full list does not create a blank leaf.
    foreach ($paragraph in $document.Paragraphs) {
        if ($paragraph.Range.Text -match '^[\r\n\f\s]*$' -and $paragraph.Range.InlineShapes.Count -eq 0) {
            $paragraph.Range.Font.Size = 1
            $paragraph.Format.SpaceBefore = 0
            $paragraph.Format.SpaceAfter = 0
            $paragraph.Format.LineSpacingRule = 4
            $paragraph.Format.LineSpacing = 1
        }
    }
    $document.Repaginate()
    foreach ($toc in $document.TablesOfContents) { $toc.UpdatePageNumbers() }
    $document.Save()
    Write-Output 'Exporting matching PDF...'
    $document.ExportAsFixedFormat($pdfPath, 17)
    $exportSaved = $true
    Write-Output ('Pages: ' + $document.ComputeStatistics(2))
    Write-Output $reportPath
    Write-Output $pdfPath
} finally {
    # Close can block indefinitely in this machine's hidden Office session.
    # Only stop the newly created, invisible instance after synchronous saves.
    if ($exportSaved -and $ownedWordId) {
        Stop-Process -Id $ownedWordId -Force -ErrorAction SilentlyContinue
    } else {
        if ($document) { try { $document.Close(0) } catch { } }
        if ($word) { try { $word.Quit() } catch { } }
    }
    if ($document) { [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($document) }
    if ($word) { [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
