Attribute VB_Name = "Module7"
Sub linkstep1()
Attribute linkstep1.VB_ProcData.VB_Invoke_Func = " \n14"
'
' linkstep1 Macro
'

'
    Application.Run "(go_AdjEff)"
    ActiveSheet.Unprotect
    Sheets("Fixes").Select
    Application.Run "(go_AdjSolids)"
    ActiveSheet.Unprotect
    Sheets("Fixes").Select
    Application.Run "(go_CIS)"
    ActiveSheet.Unprotect
    Sheets("Fixes").Select
    Application.Run "(go_ChickenPlan)"
    ActiveSheet.Unprotect
    Application.Run "(go_Tables)"
    ActiveSheet.Unprotect
    Application.Run "(go_s)"
    ActiveSheet.Unprotect
    Sheets("Fixes").Select
End Sub
Sub linkstep2()
Attribute linkstep2.VB_ProcData.VB_Invoke_Func = " \n14"
'
' linkstep2 Macro
'

'
    Application.Run "(go_AdjEff)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
    Sheets("Fixes").Select
    Application.Run "(go_AdjSolids)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
    Sheets("Fixes").Select
    Application.Run "(go_ChickenPlan)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
    Application.Run "(go_Tables)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
     Application.Run "(go_s)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
    Sheets("Fixes").Select
    Application.Run "(go_CIS)"
    ActiveSheet.Protect DrawingObjects:=True, Contents:=True, Scenarios:=True
    
    Sheets("Welcome").Select
    ActiveWindow.ScrollRow = 34
    ActiveWindow.ScrollRow = 33
    ActiveWindow.ScrollRow = 31
    ActiveWindow.ScrollRow = 29
    ActiveWindow.ScrollRow = 28
    ActiveWindow.ScrollRow = 24
    ActiveWindow.ScrollRow = 20
    ActiveWindow.ScrollRow = 16
    ActiveWindow.ScrollRow = 14
    ActiveWindow.ScrollRow = 13
    ActiveWindow.ScrollRow = 9
    ActiveWindow.ScrollRow = 6
    ActiveWindow.ScrollRow = 5
    ActiveWindow.ScrollRow = 3
    ActiveWindow.ScrollRow = 1
    Range("B8").Select
End Sub
