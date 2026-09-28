Attribute VB_Name = "PI_Cmds"
Sub Clear_EastTX_Header()
' Clear_EastTX_Header Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("E3").Select
    Selection.ClearContents
    Range("E4:E6").Select
    Selection.ClearContents
    Range("G6").Select
    Selection.ClearContents
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_P_level()
' Clear_EastTX_P_level Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B9:F9").Select
    Selection.ClearContents
    Application.Goto Reference:="R9C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_inorganic_apprate()
' Clear_EastTX_inorganic_apprate Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B11:F11").Select
    Selection.ClearContents
    Application.Goto Reference:="R11C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_organic_apprate()
' Clear_EastTX_organic_apprate Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B13:F13").Select
    Selection.ClearContents
    Application.Goto Reference:="R13C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_inorganic_appmethod()
' Clear_EastTX_inorganic_appmethod Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B15:F15").Select
    Selection.ClearContents
    Application.Goto Reference:="R15C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_organic_appmethod()
' Clear_EastTX_organic_appmethod Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B17:F17").Select
    Selection.ClearContents
    Application.Goto Reference:="R17C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_proximity()
' Clear_EastTX_proximity Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B19:F19").Select
    Selection.ClearContents
    Application.Goto Reference:="R19C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_runoff()
' Clear_EastTX_runoff Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B21:F21").Select
    Selection.ClearContents
    Application.Goto Reference:="R21C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_erosion()
' Clear_EastTX_erosion Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B23:F23").Select
    Selection.ClearContents
    Application.Goto Reference:="R23C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_EastTX_Data()
' Clear_EastTX_Data Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B9:F9").Select
    Selection.ClearContents
    Range("B11:F11").Select
    Selection.ClearContents
    Range("B13:F13").Select
    Selection.ClearContents
    Range("B15:F15").Select
    Selection.ClearContents
    Range("B17:F17").Select
    Selection.ClearContents
    Range("B19:F19").Select
    Selection.ClearContents
    Range("B21:F21").Select
    Selection.ClearContents
    Range("B23:F23").Select
    Selection.ClearContents
    Application.Goto Reference:="R8C2"
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R7C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Post_EastTX()
' Post_EastTX Macro
' Macro recorded 06/15/05 by jim.childers
    Dim myCheck As Integer
    myCheck = MsgBox("W A R N I N G!!  Are you SURE that ALL ENTRIES ARE CORRECT?  This is the FINAL opportunity to MAKE CHANGES to the PI Data for this field.  Changes made later will require DELETING AND RE-ENTERING PI information for ALL FIELDS.  Continue?", vbYesNo)
        If myCheck = vbYes Then
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("UnProtectHideETX")
            Application.Run ("UnProtectHideP_Report")
            Sheets("EastTX").Select
            Range("E3").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("C4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("E4").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("B4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("E5").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("D4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("E6").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("E4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G9").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("F4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G11").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("G4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G13").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("H4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G15").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("I4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G17").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("J4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G19").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("K4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G21").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("L4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G23").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("M4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G24").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("N4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("D25").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("O4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("EastTX").Select
            Range("G6").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("P4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Application.Run ("UnProtectMyWorkbook")
            
            Application.Run ("ProtectMyWorkbook")
            Sheets("EastTX").Select
            Application.Run ("ProtectEastTX")
            Application.Goto Reference:="R3C5"
        Else
        End If
End Sub
Sub Post_WestTX()
' Post_WestTX Macro
' Macro recorded 06/15/05 by jim.childers
    Dim myCheck As Integer
    myCheck = MsgBox("W A R N I N G!!  Are you SURE that ALL ENTRIES ARE CORRECT?  This is the FINAL opportunity to MAKE CHANGES to the PI Data for this field.  Changes made later will require DELETING AND RE-ENTERING PI information for ALL FIELDS.  Continue?", vbYesNo)
        If myCheck = vbYes Then
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("UnProtectHideWTX")
            Application.Run ("UnProtectHideP_Report")
            Sheets("WestTX").Select
            Range("E3").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("C4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("E4").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("B4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("E5").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("D4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("E6").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("E4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G9").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("F4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G11").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("G4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G13").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("H4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G15").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("I4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G17").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("J4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G19").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("K4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G21").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("L4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G23").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("M4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G24").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("N4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("D25").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("O4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Sheets("WestTX").Select
            Range("G6").Select
            Selection.Copy
            Sheets("PI_Report").Select
            Range("P4").Select
            Selection.End(xlDown).Select
            ActiveCell.Offset(1, 0).Range("A1").Select
            Selection.PasteSpecial Paste:=xlPasteValues
            Application.Run ("UnProtectMyWorkbook")
            
            Application.Run ("ProtectMyWorkbook")
            Sheets("WestTX").Select
            Application.Run ("ProtectWestTX")
            Application.Goto Reference:="R3C5"
        Else
        End If
End Sub
Sub Clear_WestTX_Header()
' Clear_WestTX_Header Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("E3").Select
    Selection.ClearContents
    Range("E4:E6").Select
    Selection.ClearContents
    Range("G6").Select
    Selection.ClearContents
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_P_level()
' Clear_WestTX_P_level Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B9:F9").Select
    Selection.ClearContents
    Application.Goto Reference:="R9C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_inorganic_apprate()
' Clear_WestTX_inorganic_apprate Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B11:F11").Select
    Selection.ClearContents
    Application.Goto Reference:="R11C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_organic_apprate()
' Clear_WestTX_organic_apprate Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B13:F13").Select
    Selection.ClearContents
    Application.Goto Reference:="R13C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_inorganic_appmethod()
' Clear_WestTX_inorganic_appmethod Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B15:F15").Select
    Selection.ClearContents
    Application.Goto Reference:="R15C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_organic_appmethod()
' Clear_WestTX_organic_appmethod Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B17:F17").Select
    Selection.ClearContents
    Application.Goto Reference:="R17C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_proximity()
' Clear_WestTX_proximity Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B19:F19").Select
    Selection.ClearContents
    Application.Goto Reference:="R19C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_erosion()
' Clear_WestTX_erosion Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B23:F23").Select
    Selection.ClearContents
    Application.Goto Reference:="R23C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_runoff()
' Clear_WestTX_runoff Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B21:F21").Select
    Selection.ClearContents
    Application.Goto Reference:="R21C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Clear_WestTX_Data()
' Clear_WestTX_Data Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Range("B9:F9").Select
    Selection.ClearContents
    Range("B11:F11").Select
    Selection.ClearContents
    Range("B13:F13").Select
    Selection.ClearContents
    Range("B15:F15").Select
    Selection.ClearContents
    Range("B17:F17").Select
    Selection.ClearContents
    Range("B19:F19").Select
    Selection.ClearContents
    Range("B21:F21").Select
    Selection.ClearContents
    Range("B23:F23").Select
    Selection.ClearContents
    Application.Goto Reference:="R8C2"
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R7C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_EastTX()
' Print_EastTX Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    With ActiveSheet.PageSetup
        .CenterHeader = "&""Arial,Bold""&14Waste Utilization and Nutrient Management Plan"
        .LeftFooter = "&""Arial,Regular""&10printed on &D &T"
        .LeftMargin = Application.InchesToPoints(0.25)
        .RightMargin = Application.InchesToPoints(0.25)
        .TopMargin = Application.InchesToPoints(0.75)
        .BottomMargin = Application.InchesToPoints(0.3)
        .HeaderMargin = Application.InchesToPoints(0.25)
        .FooterMargin = Application.InchesToPoints(0.5)
        .CenterHorizontally = True
        .Orientation = xlPortrait
        .PaperSize = xlPaperLetter
        .PrintGridlines = False
        .Zoom = 98
    End With
    Range("A3:G36").Select
    ActiveSheet.PageSetup.PrintArea = "$A$3:$G$36"
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Application.Goto Reference:="R1C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_WestTX()
' Print_WestTX Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    With ActiveSheet.PageSetup
        .CenterHeader = "&""Arial,Bold""&14Waste Utilization and Nutrient Management Plan"
        .LeftFooter = "&""Arial,Regular""&10printed on &D &T"
        .LeftMargin = Application.InchesToPoints(0.25)
        .RightMargin = Application.InchesToPoints(0.25)
        .TopMargin = Application.InchesToPoints(0.75)
        .BottomMargin = Application.InchesToPoints(0.3)
        .HeaderMargin = Application.InchesToPoints(0.25)
        .FooterMargin = Application.InchesToPoints(0.5)
        .CenterHorizontally = True
        .Orientation = xlPortrait
        .PaperSize = xlPaperLetter
        .PrintGridlines = False
        .Zoom = 92
    End With
    Range("A3:G36").Select
    ActiveSheet.PageSetup.PrintArea = "$A$3:$G$36"
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Application.Goto Reference:="R1C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub Print_PI_Report()
' Print_PI_Report Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    With ActiveSheet.PageSetup
        .PrintTitleRows = "$3:$7"
        .CenterHeader = "&""Arial,Bold""&14PI Index by Field"
        .LeftMargin = Application.InchesToPoints(0.25)
        .RightMargin = Application.InchesToPoints(0.25)
        .TopMargin = Application.InchesToPoints(0.75)
        .BottomMargin = Application.InchesToPoints(0#)
        .HeaderMargin = Application.InchesToPoints(0.25)
        .CenterHorizontally = True
        .Orientation = xlLandscape
        .PaperSize = xlPaperLetter
        .PrintGridlines = False
        .Zoom = 99
    End With
    Range("B8:P34").Select
    ActiveSheet.PageSetup.PrintArea = "$B$8:$P$34"
    ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
    Application.Goto Reference:="R3C1"
    Range("B35").Select
    If (ActiveCell = "") Then
        Application.Goto Reference:="R8C2"
        Application.Goto Reference:="R3C1"
        Exit Sub
    Else
        With ActiveSheet.PageSetup
            .PrintTitleRows = "$4:$7"
            .CenterHeader = "&""Arial,Bold""&14PI Index by Field"
            .LeftFooter = "&""Arial,Regular""&10Printed on &D &T"
            .LeftMargin = Application.InchesToPoints(0.25)
            .RightMargin = Application.InchesToPoints(0.25)
            .TopMargin = Application.InchesToPoints(0.75)
            .BottomMargin = Application.InchesToPoints(0#)
            .HeaderMargin = Application.InchesToPoints(0.25)
            .FooterMargin = Application.InchesToPoints(0#)
            .CenterHorizontally = True
            .Orientation = xlLandscape
            .PaperSize = xlPaperLetter
            .PrintGridlines = False
            .Zoom = 99
        End With
        Range("B35:P61").Select
        ActiveSheet.PageSetup.PrintArea = "$B$35:$P$61"
        ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
        Application.Goto Reference:="R3C1"
        Range("B62").Select
        If (ActiveCell = "") Then
            Application.Goto Reference:="R8C2"
            Application.Goto Reference:="R3C1"
            Exit Sub
        Else
            With ActiveSheet.PageSetup
                .PrintTitleRows = "$4:$7"
                .CenterHeader = "&""Arial,Bold""&14PI Index by Field"
                .LeftFooter = "&""Arial,Regular""&10Printed on &D &T"
                .LeftMargin = Application.InchesToPoints(0.25)
                .RightMargin = Application.InchesToPoints(0.25)
                .TopMargin = Application.InchesToPoints(0.75)
                .BottomMargin = Application.InchesToPoints(0#)
                .HeaderMargin = Application.InchesToPoints(0.25)
                .FooterMargin = Application.InchesToPoints(0#)
                .CenterHorizontally = True
                .Orientation = xlLandscape
                .PaperSize = xlPaperLetter
                .PrintGridlines = False
                .Zoom = 99
            End With
            Range("B62:P87").Select
            ActiveSheet.PageSetup.PrintArea = "$B$62:$P$87"
            ActiveWindow.SelectedSheets.PrintOut Copies:=1, Collate:=True
            Application.Goto Reference:="R3C1"
        End If
        Application.Goto Reference:="R8C2"
        Application.Goto Reference:="R3C1"
    End If
Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_EastWestTX()
' clear_EastWestTX Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideEastTX")
    Sheets("EastTX").Select
    Application.Run "Clear_EastTX_Header"
    Application.Run "Clear_EastTX_Data"
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C2"
    Application.Run ("HideEastTX")
    Application.Run ("UnHideWestTX")
    Sheets("WestTX").Select
    Application.Run "Clear_WestTX_Header"
    Application.Run "Clear_WestTX_Data"
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C2"
    Application.Run ("HideWestTX")
    Application.Run ("UnHidePI_Report")
    Sheets("PI_Report").Select
    Application.Run "Clear_PI_Report"
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C3"
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C3"
End Sub
Sub clear_EastTX_WestTX()
' clear_EastTX_WestTX Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Dim myCheck As Integer
    myCheck = MsgBox("Do Not Erase the PI worksheets unless you have made an error in posting to the PI_Report. Are you sure that you want to CLEAR ALL PI DATA? Continue?", vbYesNo)
        If myCheck = vbYes Then
            Application.Run ("UnHideEastTX")
            Sheets("EastTX").Select
            Application.Run "Clear_EastTX_Header"
            Application.Run "Clear_EastTX_Data"
            Application.Goto Reference:="R1C1"
            Application.Goto Reference:="R3C2"
            Application.Run ("HideEastTX")
            Application.Run ("UnHideWestTX")
            Sheets("WestTX").Select
            Application.Run "Clear_WestTX_Header"
            Application.Run "Clear_WestTX_Data"
            Application.Goto Reference:="R1C1"
            Application.Goto Reference:="R3C2"
            Application.Run ("HideWestTX")
            Application.Run ("UnHidePI_Report")
            Sheets("PI_Report").Select
            Application.Run "Clear_PI_Report"
            Application.Goto Reference:="R1C1"
            Application.Goto Reference:="R3C3"
            Application.Run ("UnProtectMyWorkbook")
        End If
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_PI_Report()
' clear_PI_Report Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("PI_Report").Select
    Application.Goto Reference:="R1C1"
    Range("B8:P87").Select
    Application.Run ("UnProtectPI_Report")
    Selection.ClearContents
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C3"
        
End Sub

