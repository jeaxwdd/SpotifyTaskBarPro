Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")
strPath = FSO.GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = strPath

' Safe execution: run pythonw directly with UTF-16 Unicode support
On Error Resume Next
WshShell.Run "pythonw """ & strPath & "\spotify_bar.py""", 0, False
If Err.Number <> 0 Then
    ' Fallback to PowerShell process launcher if VBS encounters path/permission errors
    Err.Clear
    WshShell.Run "powershell -NoProfile -ExecutionPolicy Bypass -Command ""Start-Process 'pythonw.exe' -ArgumentList 'spotify_bar.py' -WorkingDirectory '" & strPath & "' -WindowStyle Hidden""", 0, False
End If
On Error GoTo 0

Set FSO = Nothing
Set WshShell = Nothing
