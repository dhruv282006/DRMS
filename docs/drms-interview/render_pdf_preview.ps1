param([int[]]$Pages = @(0, 5, 30, 68))
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime]
$null = [Windows.Storage.Streams.InMemoryRandomAccessStream, Windows.Storage.Streams, ContentType = WindowsRuntime]

$taskMethod = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
} | Select-Object -First 1
$actionMethod = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and -not $_.IsGenericMethod -and $_.GetParameters().Count -eq 1 -and
    $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction'
} | Select-Object -First 1

function Wait-WinRT($Operation, $ResultType) {
    $pendingTask = $taskMethod.MakeGenericMethod($ResultType).Invoke($null, @($Operation))
    $pendingTask.Wait()
    return $pendingTask.Result
}

$guideRoot = $PSScriptRoot
$pdfPath = Join-Path $guideRoot 'DRMS_Project_Interview_Guide.pdf'
$pdfFile = Wait-WinRT ([Windows.Storage.StorageFile]::GetFileFromPathAsync($pdfPath)) ([Windows.Storage.StorageFile])
$pdfDoc = Wait-WinRT ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($pdfFile)) ([Windows.Data.Pdf.PdfDocument])
Write-Output ('PDF pages: ' + $pdfDoc.PageCount)
foreach ($pageIndex in $Pages) {
    if ($pageIndex -ge $pdfDoc.PageCount) { continue }
    $page = $pdfDoc.GetPage([uint32]$pageIndex)
    $stream = [Windows.Storage.Streams.InMemoryRandomAccessStream]::new()
    $renderTask = $actionMethod.Invoke($null, @($page.RenderToStreamAsync($stream)))
    $renderTask.Wait()
    $inputStream = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($stream.GetInputStreamAt(0))
    $destination = Join-Path $guideRoot ('PDF_Preview_Page_{0:D2}.png' -f ($pageIndex + 1))
    $outputStream = [System.IO.File]::Create($destination)
    try { $inputStream.CopyTo($outputStream) }
    finally {
        $outputStream.Dispose()
        $inputStream.Dispose()
        $stream.Dispose()
        $page.Dispose()
    }
    Write-Output $destination
}
