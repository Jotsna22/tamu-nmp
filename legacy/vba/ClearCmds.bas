Attribute VB_Name = "ClearCmds"
Sub Auto_Open()
' auto_open Macro
' Macro revised 06/13/05 by jim.childers
    ActiveWindow.DisplayWorkbookTabs = True
    ActiveWindow.DisplayHeadings = True
    ActiveWindow.DisplayHorizontalScrollBar = True
    ActiveWindow.DisplayVerticalScrollBar = True
    Application.DisplayFormulaBar = True
    Application.CommandBars("Formatting").Visible = True
    Application.CommandBars("Standard").Visible = True
    Range("c2").Select
End Sub
Sub Close_Program()
' Close_Program Macro
' Macro revised 06/13/05 by jim.childers
    Range("H12").Select
        For Each w In Application.Workbooks
            w.Save
        Next w
'    Application.Quit
    Application.Dialogs(xlDialogSaveAs).Show
End Sub
Sub clear_all()
' clear_all Macro
' Macro recorded 06/20/05 by jim.childers
    Dim myCheck As Integer
    myCheck = MsgBox("Are you SURE that you want to CLEAR ALL DATA? Continue?", vbYesNo)
        If myCheck = vbYes Then
            With Application
                .Calculation = xlManual
                .MaxChange = 0.001
            End With
            ActiveWorkbook.PrecisionAsDisplayed = False
            Application.Run ("clear_ActualAppl")
            Application.Run ("clear_chickenplan_summary")
            Application.Run ("clear_chickenplan_summary")
            Application.Run ("clear_dryplan_summary")
            Application.Run ("clear_wetplan_summary")
            Application.Run ("clear_wetdryplan_summary")
            Application.Run ("clear_biosolidplan_summary")
            Application.Run ("clear_eggplan_summary")
            Application.Run ("clear_NP_CKPlan_summary")
            Application.Run ("clear_NP_SolidsPlan_summary")
            Application.Run ("clear_NP_BothPlan_summary")
            Application.Run ("clear_NP_EffPlan_summary")
            Application.Run ("clear_AWC")
            Application.Run ("clear_AdjEff")
            Application.Run ("clear_AdjSolids")
            Application.Run ("clear_CIS")
            Application.Run ("clear_EastWestTX")
            Application.Run ("HidePI_Report")
            Application.Run ("clear_BirdInfo")
            Application.Run ("clear_LitterInfo")
            Application.Run ("clear_AnalysisInfo")
            Application.Run ("clear_BioInfo")
            Application.Run ("clear_AFOInfo")
            Application.Run ("clear_Buffers")
            Application.Run ("clear_General")
            Application.Run ("go_Welcome")
            With Application
                .Calculation = xlAutomatic
                .MaxChange = 0.001
            End With
            ActiveWorkbook.PrecisionAsDisplayed = False
        End If
End Sub
Sub clear_ChickenPlan_Summary()
' Clear_ChickenPlan_Summary Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideChickenPlan")
    Sheets("ChickenPlan").Select
    Range("B3:I30").Select
    Selection.ClearContents
    Application.Run ("HideChickenPlan")
End Sub
Sub clear_NP_CkPlan_Summary()
' Clear_NP_CkPlan_Summary Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideNP_CkPlan")
    Sheets("NP_CkPlan").Select
    Range("B3:I30").Select
    Selection.ClearContents
    Application.Run ("HideNP_CkPlan")
End Sub
Sub clear_DryPlan_Summary()
' Clear_DryPlan_Summary Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnHideDryPlan")
    Sheets("DryPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideDryPlan")
End Sub
Sub clear_EggPlan_Summary()
' Clear_EggPlan_Summary Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnHideEggPlan")
    Sheets("EggPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideEggPlan")
End Sub
Sub clear_NP_BothPlan_Summary()
' Clear_NP_BothPlan_Summary Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnHideNP_BothPlan")
    Sheets("NP_BothPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideNP_BothPlan")
End Sub
Sub clear_NP_EffPlan_Summary()
' Clear_NP_EffPlan_Summary Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnHideNP_EffPlan")
    Sheets("NP_EffPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideNP_EffPlan")
End Sub
Sub clear_NP_SolidsPlan_Summary()
' Clear_NP_SolidsPlan_Summary Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnHideNP_SolidsPlan")
    Sheets("NP_SolidsPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideNP_SolidsPlan")
End Sub
Sub clear_BiosolidPlan_Summary()
' Clear_BiosolidPlan_Summary Macro
' Macro recorded 08/18/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBiosolidPlan")
    Sheets("BiosolidPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideBiosolidPlan")
End Sub
Sub clear_WetPlan_Summary()
' Clear_WetPlan_Summary Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnHideWetPlan")
    Sheets("WetPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideWetPlan")
End Sub
Sub clear_WetDryPlan_Summary()
' Clear_WetDryPlan_Summary Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnHideWetDryPlan")
    Sheets("WetDryPlan").Select
    Range("B3:H30").Select
    Selection.ClearContents
    Application.Run ("HideWetDryPlan")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_General()
' Clear_General Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B7:B18").Select
    Selection.ClearContents
    Range("B27:B31").Select
    Selection.ClearContents
    Range("B7").Select
    Application.Run ("HideGeneral")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_Buffers()
' Clear_Buffers Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBuffers")
    Sheets("Buffers").Select
    Range("A7:F86").Select
    Selection.ClearContents
    Range("I7:I86").Select
    Selection.ClearContents
    Range("A7").Select
    Application.Run ("HideBuffers")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_AFOInfo()
' Clear_AFOInfo Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAFOInfo")
    Sheets("AFOInfo").Select
    Range("B4:B10").Select
    Selection.ClearContents
    Range("B12:B14").Select
    Selection.ClearContents
    Range("B4").Select
    Application.Run ("HideAFOInfo")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_ActualAppl()
' Clear_ActualAppl Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideActualAppl")
    Sheets("ActualAppl").Select
    Range("M9:N88").Select
    Selection.ClearContents
    Range("A1").Select
    Range("M9").Select
    Application.Run ("HideActualAppl")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_AnalysisInfo()
' Clear_AnalysisInfo Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAnalysisInfo")
    Sheets("AnalysisInfo").Select
    Range("B4").Select
    Selection.ClearContents
    Range("B6:B11").Select
    Selection.ClearContents
    Range("B13:B18").Select
    Selection.ClearContents
    Range("E8").Select
    Selection.ClearContents
    Range("E15").Select
    Selection.ClearContents
    Range("B5").Select
    Application.Run ("HideAnalysisInfo")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_BioInfo()
' Clear_ABioInfo Macro
' Macro recorded 08/18/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBioInfo")
    Sheets("BioInfo").Select
    Range("B4:B12").Select
    Selection.ClearContents
    Range("D6").Select
    Selection.ClearContents
    Range("B4").Select
    Application.Run ("HideBioInfo")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_LitterInfo()
' Clear_LitterInfo Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideLitterInfo")
    Sheets("LitterInfo").Select
    Range("B4:B10").Select
    Selection.ClearContents
    Range("B12:B13").Select
    Selection.ClearContents
    Range("B15:B20").Select
    Selection.ClearContents
    Range("B22").Select
    Selection.ClearContents
    Range("B4").Select
    Application.Run ("HideLitterInfo")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_BirdInfo()
' Clear_BirdInfo Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBirdInfo")
    Sheets("BirdInfo").Select
    Range("B5:B9").Select
    Selection.ClearContents
    Range("B11:B16").Select
    Selection.ClearContents
    Range("B5").Select
    Application.Run ("HideBirdInfo")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_CIS()
' Clear_CIS Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Range("C6:G85").Select
    Selection.ClearContents
    Range("l6:l85").Select
    Selection.ClearContents
    Range("n6:r85").Select
    Selection.ClearContents
    Range("C6").Select
    Application.Run ("HideCIS")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_AdjSolids()
' Clear_AdjSolids Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAdjSolids")
    Sheets("AdjSolids").Select
    Range("u12:u51").Select
    Selection.ClearContents
    Range("u59:u98").Select
    Selection.ClearContents
    Range("w12:w51").Select
    Selection.ClearContents
    Range("w59:w98").Select
    Selection.ClearContents
    Range("u12").Select
    Application.Run ("HideAdjSolids")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_AdjEff()
' Clear_AdjEff Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAdjEff")
    Sheets("AdjEff").Select
    Range("l12:l51").Select
    Selection.ClearContents
    Range("l58:l97").Select
    Selection.ClearContents
    Range("n12:n51").Select
    Selection.ClearContents
    Range("n58:n97").Select
    Selection.ClearContents
    Range("l12").Select
    Application.Run ("HideAdjEff")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub clear_AWC()
' Clear_AWC Macro
' Macro recorded 06/20/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAWC")
    Sheets("AWC").Select
    Range("B7:B86").Select
    Selection.ClearContents
    Range("D7:F86").Select
    Selection.ClearContents
    Range("H7:J86").Select
    Selection.ClearContents
    Range("L7:N86").Select
    Selection.ClearContents
    Range("P7:R86").Select
    Selection.ClearContents
    Range("B7").Select
    Application.Run ("HideAWC")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub CopyActualApp_NewFile()
' CopyActualApp_NewFile Macro
' Macro recorded 8/10/2005 by jim.childers
    Sheets("ActualAppl").Copy
    Application.Run ("UnProtectActualAppl")
    Range("A9:J48").Select
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Range("A49:L49").Select
    Application.CutCopyMode = False
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Range("A56:J95").Select
    Application.CutCopyMode = False
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Range("A96:L96").Select
    Application.CutCopyMode = False
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Range("I50:L51").Select
    Application.CutCopyMode = False
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Range("I3:L4").Select
    Application.CutCopyMode = False
    Selection.Copy
    Selection.PasteSpecial Paste:=xlPasteValues
    Application.CutCopyMode = False
    Range("A2").Select
    Application.Run ("ProtectActualAppl")
    Application.Run ("ProtectMyWorkbook")
        For Each w In Application.Workbooks
            w.Save
        Next w
    Application.Dialogs(xlDialogSaveAs).Show
End Sub

