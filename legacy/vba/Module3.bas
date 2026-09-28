Attribute VB_Name = "Module3"
Sub Macro999()
Attribute Macro999.VB_ProcData.VB_Invoke_Func = " \n14"
'
' Macro999 Macro
'

'
    ActiveSheet.Shapes("Button 8").Select
    ActiveSheet.Shapes("Button 7").Select
    ActiveSheet.Shapes("Button 7").Select
    Selection.Characters.Text = "Proceed to Tables"
    With Selection.Characters(Start:=1, Length:=17).Font
        .Name = "Arial"
        .FontStyle = "Bold"
        .Size = 10
        .Strikethrough = False
        .Superscript = False
        .Subscript = False
        .OutlineFont = False
        .Shadow = False
        .Underline = xlUnderlineStyleNone
        .ColorIndex = xlAutomatic
        .TintAndShade = 0
        .ThemeFont = xlThemeFontNone
    End With
    Range("N1").Select
    ActiveSheet.Shapes("Button 7").Select
End Sub
