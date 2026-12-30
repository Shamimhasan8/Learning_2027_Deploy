Attribute VB_Name = "StudyNavigation"
Option Explicit

' Run manually in a private desktop copy. No data is changed.
Public Sub NextLesson()
    Dim tracker As Worksheet
    Dim rowNumber As Long
    Set tracker = ThisWorkbook.Worksheets("Daily")
    For rowNumber = 6 To 317
        If StrComp(CStr(tracker.Cells(rowNumber, 3).Value2), "Done", vbTextCompare) <> 0 Then
            Application.Goto Reference:=tracker.Cells(rowNumber, 2), Scroll:=True
            Exit Sub
        End If
    Next rowNumber
    MsgBox "All 312 sessions are marked Done.", vbInformation
End Sub
