Attribute VB_Name = "GoCmds"
Sub go_Welcome()
' go_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("Welcome").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WelcomeShortcuts()
' go_WelcomeShortcuts Macro
' Macro recorded 08/21/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("Welcome").Select
    Application.Goto Reference:="R85C1"
    Application.Goto Reference:="R50C1"
    Application.Goto Reference:="R51C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_S()
' go_S Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideS")
    Sheets("S").Select
    Application.Goto Reference:="R1C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Manure_Welcome()
' go_Manure_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideManure")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ActualAppl_Welcome()
' go_ActualAppl_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideActualAppl")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Cover_Welcome()
' go_Cover_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideCover")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_S_Welcome()
' go_S_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideS")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Birds_Welcome()
' go_Birds_Welcome Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBirds")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Birds()
' go_Birds Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBirds")
    Sheets("Birds").Select
    Application.Goto Reference:="R1C6"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Cover()
' go_Cover Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCover")
    Sheets("Cover").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Manure()
' go_Manure Macro
' Macro recorded 06/14/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideManure")
    Sheets("Manure").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Instructions()
' go_Instructions Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideInstructions")
    Sheets("Instructions").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_General()
' go_General Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ActualAppl()
' go_ActualAppl Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideActualAppl")
    Sheets("ActualAppl").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Buffers()
' go_Buffers Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBuffers")
    Sheets("Buffers").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_LitterInfo()
' go_LitterInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideLitterInfo")
    Sheets("LitterInfo").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_LitterInfo_Welcome()
' go_LitterInfo_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideLitterInfo")
    Sheets("Welcome").Select
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BirdInfo()
' go_BirdInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBirdInfo")
    Sheets("BirdInfo").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BirdInfo_Welcome()
' go_BirdInfo_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBirdInfo")
    Sheets("Welcome").Select
    Application.Goto Reference:="R12C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Welcome_AnalysisInfo()
' go_AnalysisInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAnalysisInfo")
    Sheets("AnalysisInfo").Select
    Application.Goto Reference:="R2C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Welcome_AFOInfo()
' go_Welcome_AFOInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAFOInfo")
    Sheets("AFOInfo").Select
    Application.Goto Reference:="R4C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AFOInfo()
' go_AFOInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBuffers")
    Application.Run ("UnHideAFOInfo")
    Sheets("AFOInfo").Select
    Application.Goto Reference:="R4C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ChickenPlan_Welcome()
' go_ChickenPlan_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Sheets("Welcome").Select
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_CkPlan_Welcome()
' go_NP_CkPlan_Welcome Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_CkPlan")
    Sheets("Welcome").Select
    Application.Goto Reference:="R1C2"
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ChickenPlan_AdjSolids()
' go_ChickenPlan_AdjSolids Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Application.Run ("UnHideAdjSolids")
    Sheets("AdjSolids").Select
    Application.Goto Reference:="R12C9"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ChickenTables_CNMP()
' go_ChickenTables_CNMP Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Goto Reference:="R1C2"
    Application.Goto Reference:="R1C52"
    Application.Goto Reference:="R1C40"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_CkPlan_Tables()
' go_NP_CkPlan_Tables Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_CkPlan")
    Application.Run ("UnHideChickenPlan")
    Sheets("ChickenPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Goto Reference:="R1C52"
    Application.Goto Reference:="R1C40"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ChickenPlan_CIS()
' go_ChickenPlan_CIS Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Application.Goto Reference:="R6C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AFOInfo_Welcome()
' go_AFOInfo_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAFOInfo")
    Sheets("Welcome").Select
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BioInfo()
' go_BioInfo Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBioInfo")
    Sheets("BioInfo").Select
    Application.Goto Reference:="R4C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_CIS()
' go_CIS Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Application.Goto Reference:="R6C4"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Tables_CIS()
' go_Tables_CIS Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Application.Goto Reference:="R6C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_CIS_Welcome()
' go_CIS_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideCIS")
    Sheets("Welcome").Select
    Application.Goto Reference:="R10C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AWC()
' go_AWC Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAWC")
    Sheets("AWC").Select
    Application.Goto Reference:="R7C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_CIS_AWC()
' go_CIS_AWC Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideCIS")
    Application.Run ("UnHideAWC")
    Sheets("AWC").Select
    Application.Goto Reference:="R7C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AWC_Welcome()
' go_AWC_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAWC")
    Sheets("Welcome").Select
    Application.Goto Reference:="R12C8"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjSolids()
' go_AdjSolids Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAdjSolids")
    Sheets("AdjSolids").Select
    Application.Goto Reference:="R12C9"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjSolids_Welcome()
' go_AdjSolids_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjSolids")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjEff()
' go_AdjEff Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideAdjEff")
    Sheets("AdjEff").Select
    Application.Goto Reference:="R12C9"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjEff_Welcome()
' go_AdjEff_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjEff")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetDryPlan_Tables()
' go_WetDryPlan_Tables Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetDryPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_BothPlan_Tables()
' go_NP_BothPlan_Tables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_BothPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EggPlan_Tables()
' go_EggPlan_Tables Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEggPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetPlan_Tables()
' go_WetPlan_Tables Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_SolidsPlan_Tables()
' go_NP_SolidsPlan_Tables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_SolidsPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_EffPlan_Tables()
' go_NP_EffPlan_Tables Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_EffPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_DryPlan_Tables()
' go_DryPlan_Tables Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideDryPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BiosolidPlan_Tables()
' go_BiosolidPlan_Tables Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBiosolidPlan")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BirdInfo_PI_Report()
' go_BirdInfo_PI_Report Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBirdInfo")
    Application.Run ("UnHidePI_Report")
    Application.Run ("go_PI_Report")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_PI_Report()
' go_PI_Report Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHidePI_Report")
    Sheets("PI_Report").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EastTX_PI_Report()
' go_EastTX_PI_Report Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEastTX")
    Application.Run ("UnHidePI_Report")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_ChickenPlan_NMP()
' go_ChickenPlan_NMP Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideChickenPlan")
    Application.Run ("UnhideLitterInfo")
    Sheets("LitterInfo").Select
    Range("B13").Select
    If (ActiveCell = "Yes") Then
        Application.Run ("HideLitterInfo")
        Application.Run ("UnHideChickenPlan")
        Sheets("ChickenPlan").Select
        Application.Goto Reference:="R1C2"
    Else
        If (ActiveCell = "No") Then
            Application.Run ("HideLitterInfo")
            Application.Run ("UnHideNP_CkPlan")
            Sheets("NP_CkPlan").Select
            Application.Goto Reference:="R1C2"
        End If
    End If
End Sub
Sub go_ChickenPlan()
' go_ChickenPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideChickenPlan")
    Sheets("ChickenPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BiosolidPlan()
' go_BiosolidPlan Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideBiosolidPlan")
    Sheets("BiosolidPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Tables()
' go_Tables Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Tables_Welcome()
' go_Tables_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_DryPlan()
' go_DryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideDryPlan")
    Sheets("DryPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_CkPlan()
' go_NP_CkPlan Macro
' Macro recorded 08/31/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideNP_CkPlan")
    Sheets("NP_CkPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EggPlan()
' go_EggPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideEggPlan")
    Sheets("EggPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_SolidsPlan()
' go_NP_SolidsPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideNP_SolidsPlan")
    Sheets("NP_SolidsPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_SolidsPlan_Welcome()
' go_NP_SolidsPlan_Welcome Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_SolidsPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EggPlan_Welcome()
' go_EggPlan_Welcome Macro
' Macro recorded 08/29/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEggPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_DryPlan_Welcome()
' go_DryPlan_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideDryPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BiosolidPlan_Welcome()
' go_BiosolidPlan_Welcome Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBiosolidPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetPlan()
' go_WetPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideWetPlan")
    Sheets("WetPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetPlan_Welcome()
' go_WetPlan_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_EffPlan_Welcome()
' go_NP_EffPlan_Welcome Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_EffPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_EffPlan()
' go_NP_EffPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideNP_EffPlan")
    Sheets("NP_EffPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetDryPlan()
' go_WetDryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideWetDryPlan")
    Sheets("WetDryPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_BothPlan()
' go_NP_BothPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideNP_BothPlan")
    Sheets("NP_BothPlan").Select
    Application.Goto Reference:="R1C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WetDryPlan_Welcome()
' go_WetDryPlan_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWetDryPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_NP_BothPlan_Welcome()
' go_NP_BothPlan_Welcome Macro
' Macro recorded 08/30/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideNP_BothPlan")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EastTX()
' go_EastTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideEastTX")
    Sheets("EastTX").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_PI_Report_EastTXWestTX()
' go_PI_Report_EastTXWestTX Macro
' Macro recorded 07/19/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HidePI_Report")
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("H8").Select
        If (ActiveCell = ">25.0 inches") Then
            Application.Run ("HideGeneral")
            Application.Run ("UnHideEastTX")
            Sheets("EastTX").Select
            Application.Goto Reference:="R3C5"
            Application.Run ("ProtectMyWorkbook")
        Else
            If (ActiveCell = "<25.0 inches") Then
                Application.Run ("HideGeneral")
                Application.Run ("UnHideWestTX")
                Sheets("WestTX").Select
                Application.Goto Reference:="R3C5"
                Application.Run ("ProtectMyWorkbook")
            End If
        End If
End Sub
Sub go_PI_Report_EastTX()
' go_PI_Report_EastTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HidePI_Report")
    Application.Run ("UnHideEastTX")
    Sheets("EastTX").Select
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EastTX_Welcome()
' go_EastTX_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEastTX")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_PI_Report_WestTX()
' go_PI_Report_WestTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HidePI_Report")
    Application.Run ("UnHideWestTX")
    Sheets("WestTX").Select
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WestTX()
' go_WestTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideWestTX")
    Sheets("WestTX").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WestTX_Welcome()
' go_WestTX_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWestTX")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_WestTX_Runoff()
' go_WestTX_Runoff Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideWestTX")
    Application.Run ("UnHideRunoff")
    Sheets("Runoff").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_EastTX_Runoff()
' go_EastTX_Runoff Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideEastTX")
    Application.Run ("UnHideRunoff")
    Sheets("Runoff").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Runoff()
' go_Runoff Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("UnHideRunoff")
    Sheets("Runoff").Select
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R3C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Runoff_WestTX()
' go_Runoff_WestTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideRunoff")
    Application.Run ("go_WestTX")
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Runoff_EastTX()
' go_Runoff_EastTX Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideRunoff")
    Application.Run ("go_EastTX")
    Application.Goto Reference:="R1C1"
    Application.Goto Reference:="R5C5"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Runoff_Welcome()
' go_Runoff_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideRunoff")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Buffers_Welcome()
' go_Buffers_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBuffers")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AFOInfo_Next()
' go_AFOInfo_Next Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("AFOInfo").Select
    Range("F14").Select
    If (ActiveCell = 0) Then
        myCheck = MsgBox("ERROR - No Entry either in Cell B5 or Cell B14.  You Must Correct it Now!", vbOK)
        Exit Sub
    End If
    Range("F14").Select
    If (ActiveCell = 1) Then
        myCheck = MsgBox("ERROR - You must have a waste analysis.  You must correct it before you can go on!", vbOK)
        Application.Goto Reference:="R14C2"
        Exit Sub
    End If
    Application.Run ("HideAFOInfo")
    Application.Run ("UnHideAnalysisInfo")
    Sheets("AnalysisInfo").Select
    Application.Goto Reference:="R5C2"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BioInfo_Next()
' go_BioInfo_Next Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("BioInfo").Select
    Range("B5").Select
    If (ActiveCell = "") Then
        myCheck = MsgBox("ERROR - No Entry in Cell B5.  You Must Correct it Now!", vbOK)
        Exit Sub
    End If
    Application.Run ("HideBioInfo")
    Application.Run ("UnHidePI_Report")
    Sheets("PI_Report").Select
    Application.Goto Reference:="R3C1"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AnalysisInfo_Welcome()
' go_AnalysisInfo_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAnalysisInfo")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_BioInfo_Welcome()
' go_BioInfo_Welcome Macro
' Macro recorded 08/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBioInfo")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_PI_Report_Welcome()
' go_PI_Report_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HidePI_Report")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_General_Welcome()
' go_General_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideGeneral")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Instructions_FlowChart()
' go_Instructions_FlowChart Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Goto Reference:="R3C30"
    Application.Goto Reference:="R3C9"
End Sub
Sub go_Instructions_NUP()
' go_Instructions_NUP Macro
' Macro recorded 09/09/05 by jim.childers
    Application.Goto Reference:="R3C50"
    Application.Goto Reference:="R4C27"
End Sub
Sub go_Instructions_Welcome()
' go_Instructions_Welcome Macro
' Macro recorded 06/13/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideInstructions")
    Application.Run ("go_Welcome")
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_General_Next()
' go_General_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Range("B28").Select
    If (ActiveCell = "") Then
        myCheck = MsgBox("ERROR - No Entry in Cell B28.  You Must Correct it Now!", vbYes)
            If myCheck = vbYes Then
                Exit Sub
            End If
    Else
            Application.Run ("HideGeneral")
            Application.Run ("UnHideBuffers")
            Sheets("Buffers").Select
            Application.Goto Reference:="R7C1"
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AnalysisInfo_Next()
' go_General_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("AnalysisInfo").Select
    Range("B4").Select
    If (ActiveCell = "") Then
        myCheck = MsgBox("ERROR - No Entry in Cell B4.  You Must Correct it Now!", vbYes)
            If myCheck = vbYes Then
                Exit Sub
            End If
    Else
        Application.Run ("HideAnalysisInfo")
        Application.Run ("UnHidePI_Report")
        Sheets("PI_Report").Select
        Application.Goto Reference:="R8C2"
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_LitterInfo_Next()
' go_LitterInfo_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Sheets("LitterInfo").Select
    Range("B13").Select
    If (ActiveCell = "") Then
        myCheck = MsgBox("ERROR - No Entry in Cell B13.  You Must Correct it Now!", vbYes)
            If myCheck = vbYes Then
                Application.Run ("HideLitterInfo")
                Exit Sub
            End If
    Else
            If (ActiveCell = "Yes") Then
                Application.Run ("HideLitterInfo")
                Application.Run ("UnHideBirdInfo")
                Sheets("BirdInfo").Select
                Application.Goto Reference:="R7C2"
            Else
                Application.Run ("HideLitterInfo")
                Application.Run ("UnHidePi_Report")
                Sheets("PI_Report").Select
                Application.Goto Reference:="R2C1"
            End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_TypeWaste()
' go_TypeWaste Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideBuffers")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B28").Select
    If (ActiveCell = "Dry Poultry") Then
        Application.Run ("HideGeneral")
        Application.Run ("UnHideLitterInfo")
        Sheets("LitterInfo").Select
        Application.Goto Reference:="R4C2"
    Else
        If (ActiveCell = "Biosolids") Then
            Application.Run ("HideGeneral")
            Application.Run ("UnHideBioInfo")
            Sheets("BioInfo").Select
            Application.Goto Reference:="R4C2"
        Else
            Application.Run ("HideGeneral")
            Application.Run ("UnHideAFOInfo")
            Sheets("AFOInfo").Select
            Application.Goto Reference:="R4C2"
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_CropInfo()
' go_CropInfo Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HidePI_Report")
    Application.Run ("UnHideCIS")
    Sheets("CIS").Select
    Application.Goto Reference:="R6C3"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AWC_Next()
' go_AWC_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAWC")
    Application.Run ("UnHideAdjEff")
    Sheets("AdjEff").Select
    Application.Goto Reference:="R12C9"
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Solids_Next()
' go_Solids_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Sheets("CIS").Select
    Range("t5").Select
        If (ActiveCell >= 1) Then
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("HideCIS")
            Application.Run ("UnHideAWC")
            Sheets("AWC").Select
            Application.Goto Reference:="R7C2"
        Else
            Application.Run ("UnProtectMyWorkbook")
            Application.Run ("HideCIS")
            Application.Run ("UnHideGeneral")
            Sheets("General").Select
            Range("B28").Select
            If (ActiveCell = "Dry Poultry") Then
                Application.Run ("HideGeneral")
                Application.Run ("UnHideAdjSolids")
                Sheets("AdjSolids").Select
                Application.Goto Reference:="R12C11"
            Else
                If (ActiveCell = "Biosolids") Then
                    Application.Run ("HideGeneral")
                    Application.Run ("UnHideAdjSolids")
                    Sheets("AdjSolids").Select
                    Application.Goto Reference:="R12C11"
                Else
                    Application.Run ("HideGeneral")
                    Application.Run ("UnHideAnalysisInfo")
                    Sheets("AnalysisInfo").Select
                    Range("B4").Select
                    If (ActiveCell = "Solids Only") Then
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideAdjSolids")
                        Sheets("AdjSolids").Select
                        Application.Goto Reference:="R12C9"
                    Else
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideAdjEff")
                        Sheets("AdjEff").Select
                        Application.Goto Reference:="R12C9"
                    End If
                End If
            End If
        End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjEff_Next()
' go_AdjEff_Next Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjEff")
    Application.Run ("UnHideAnalysisInfo")
    Sheets("AnalysisInfo").Select
    Range("B4").Select
    If (ActiveCell = "Both Effluent and Solids") Then
        Application.Run ("HideAnalysisInfo")
        Application.Run ("UnHideAdjSolids")
        Sheets("AdjSolids").Select
        Application.Goto Reference:="R12C9"
    Else
        If (ActiveCell = "Effluent Only") Then
        Application.Run ("HideAnalysisInfo")
        Application.Run ("UnHideTables")
        Sheets("Tables").Select
        Application.Goto Reference:="R3C2"
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjEff_Tables()
' go_AdjEff_Tables Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjEff")
    Application.Run ("UnHideTables")
    Sheets("Tables").Select
    Range("B1").Select
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjSolids_Tables()
' go_AdjSolids_Tables Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjSolids")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B28").Select
    If (ActiveCell = "Dry Poultry") Then
        Application.Run ("HideGeneral")
        Application.Run ("UnHideChickenPlan")
        Sheets("ChickenPlan").Select
        Application.Goto Reference:="R1C2"
        Application.Goto Reference:="R1C53"
        Application.Goto Reference:="R1C40"
    Else
        If (ActiveCell = "Biosolids") Then
            Application.Run ("HideGeneral")
            Application.Run ("UnHideTables")
            Sheets("Tables").Select
            Application.Goto Reference:="R3C2"
        Else
            Application.Run ("HideGeneral")
            Application.Run ("UnHideAnalysisInfo")
            Sheets("AnalysisInfo").Select
            Range("B4").Select
            If (ActiveCell = "Solids Only") Then
                Application.Run ("HideAnalysisInfo")
                Application.Run ("UnHideTables")
                Sheets("Tables").Select
                Application.Goto Reference:="R3C2"
            Else
                If (ActiveCell = "Effluent Only") Then
                    Application.Run ("HideAnalysisInfo")
                    Application.Run ("UnHideTables")
                    Sheets("Tables").Select
                    Application.Goto Reference:="R3C2"
                Else
                    If (ActiveCell = "Both Effluent and Solids") Then
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideTables")
                        Sheets("Tables").Select
                        Application.Goto Reference:="R3C2"
                    Else
                    End If
                End If
            End If
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjEff_CNMP()
' go_AdjEff_CNMP Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjEff")
    Application.Run ("UnHideAnalysisInfo")
    Sheets("AnalysisInfo").Select
    Range("B4").Select
        If (ActiveCell = "Effluent Only") Then
            Application.Run ("HideAnalysisInfo")
            Application.Run ("UnHideWetPlan")
            Sheets("WetPlan").Select
            Application.Goto Reference:="R1C2"
        Else
            If (ActiveCell = "Both Effluent and Solids") Then
            Application.Run ("HideAnalysisInfo")
            Application.Run ("UnHideWetDryPlan")
            Sheets("WetDryPlan").Select
            Application.Goto Reference:="R1C2"
            End If
        End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_AdjSolids_CNMP()
' go_AdjSolids_CNMP Macro
' Macro recorded 06/15/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideAdjSolids")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B28").Select
    If (ActiveCell = "Dry Poultry") Then
        Application.Run ("HideGeneral")
        Application.Run ("UnHideLitterInfo")
        Sheets("LitterInfo").Select
        Range("B13").Select
        If (ActiveCell = "Yes") Then
            Application.Run ("HideLitterInfo")
            Application.Run ("UnHideChickenPlan")
            Sheets("ChickenPlan").Select
            Application.Goto Reference:="R1C2"
        Else
            If (ActiveCell = "No") Then
                Application.Run ("HideLitterInfo")
                Application.Run ("UnHideNP_CkPlan")
                Sheets("NP_CkPlan").Select
                Application.Goto Reference:="R1C2"
            Else
            End If
        End If
    Else
        If (ActiveCell = "Biosolids") Then
            Application.Run ("HideGeneral")
            Application.Run ("UnHideBiosolidPlan")
            Sheets("BiosolidPlan").Select
            Application.Goto Reference:="R1C2"
        Else
            Application.Run ("HideGeneral")
            Application.Run ("UnHideAnalysisInfo")
            Sheets("AnalysisInfo").Select
            Range("B4").Select
            If (ActiveCell = "Solids Only") Then
                Application.Run ("HideAnalysisInfo")
                Application.Run ("UnHideDryPlan")
                Sheets("DryPlan").Select
                Application.Goto Reference:="R1C2"
            Else
                If (ActiveCell = "Effluent Only") Then
                    Application.Run ("HideAnalysisInfo")
                    Application.Run ("UnHideWetPlan")
                    Sheets("WetPlan").Select
                    Application.Goto Reference:="R1C2"
                Else
                    If (ActiveCell = "Both Effluent and Solids") Then
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideWetDryPlan")
                        Sheets("WetDryPlan").Select
                        Application.Goto Reference:="R1C2"
                    Else
                    End If
                End If
            End If
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Tables_AdjSolids()
' go_Tables_AdjSolids Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B28").Select
    If (ActiveCell = "Dry Poultry") Then
        Application.Run ("HideGeneral")
        Application.Run ("UnHideAdjSolids")
        Sheets("AdjSolids").Select
        Application.Goto Reference:="R12C9"
    Else
        If (ActiveCell = "Biosolids") Then
            Application.Run ("HideGeneral")
            Application.Run ("UnHideAdjSolids")
            Sheets("AdjSolids").Select
            Application.Goto Reference:="R12C9"
        Else
            Application.Run ("HideGeneral")
            Application.Run ("UnHideAnalysisInfo")
            Sheets("AnalysisInfo").Select
            Range("B4").Select
            If (ActiveCell = "Solids Only") Then
                Application.Run ("HideAnalysisInfo")
                Application.Run ("UnHideAdjSolids")
                Sheets("AdjSolids").Select
                Application.Goto Reference:="R12C9"
            Else
                If (ActiveCell = "Both Effluent and Solids") Then
                    Application.Run ("HideAnalysisInfo")
                    Application.Run ("UnHideAdjEff")
                    Sheets("AdjEff").Select
                    Application.Goto Reference:="R12C9"
                Else
                    If (ActiveCell = "Effluent Only") Then
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideAdjEff")
                        Sheets("AdjEff").Select
                        Application.Goto Reference:="R12C9"
                    Else
                    End If
                End If
            End If
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
Sub go_Tables_WastePlan()
' go_Tables_WastePlan Macro
' Macro recorded 06/17/05 by jim.childers
    Application.Run ("UnProtectMyWorkbook")
    Application.Run ("HideTables")
    Application.Run ("UnHideGeneral")
    Sheets("General").Select
    Range("B28").Select
    If (ActiveCell = "Egg Operation") Then
        Application.Run ("HideGeneral")
        Application.Run ("UnHidewetPlan")
        Sheets("wetPlan").Select
        Application.Goto Reference:="R1C2"
    Else
        Application.Run ("HideGeneral")
        Application.Run ("UnhideLitterInfo")
        Sheets("LitterInfo").Select
        Range("B13").Select
        If (ActiveCell = "Yes") Then
            Application.Run ("HideLitterInfo")
            Application.Run ("UnHideChickenPlan")
            Sheets("ChickenPlan").Select
            Application.Goto Reference:="R1C2"
        Else
            If (ActiveCell = "No") Then
                Application.Run ("HideLitterInfo")
                Application.Run ("UnHideChickenPlan")
                Sheets("ChickenPlan").Select
                Application.Goto Reference:="R131C2"
                Application.Goto Reference:="R101C2"
            Else
                Application.Run ("HideLitterInfo")
                Application.Run ("UnHideGeneral")
                Sheets("General").Select
                Range("B28").Select
                If (ActiveCell = "Biosolids") Then
                    Application.Run ("HideGeneral")
                    Application.Run ("UnHideBiosolidPlan")
                    Sheets("BiosolidPlan").Select
                    Application.Goto Reference:="R1C2"
                Else
                    Application.Run ("HideLitterInfo")
                    Application.Run ("UnHideAnalysisInfo")
                    Sheets("AnalysisInfo").Select
                    Range("F3").Select
                    If (ActiveCell = "Effluent Only") Then
                        Application.Run ("HideAnalysisInfo")
                        Application.Run ("UnHideWetPlan")
                        Sheets("WetPlan").Select
                        Application.Goto Reference:="R1C2"
                    Else
                        If (ActiveCell = "Solids Only") Then
                            Application.Run ("HideAnalysisInfo")
                            Application.Run ("UnHideDryPlan")
                            Sheets("DryPlan").Select
                            Application.Goto Reference:="R1C2"
                        Else
                            If (ActiveCell = "Both Effluent and Solids") Then
                                Application.Run ("HideAnalysisInfo")
                                Application.Run ("UnHideWetDryPlan")
                                Sheets("WetDryPlan").Select
                                Application.Goto Reference:="R1C2"
                            Else
                                If (ActiveCell = "Effluent Only NP") Then
                                    Application.Run ("HideAnalysisInfo")
                                    Application.Run ("UnHideNP_EffPlan")
                                    Sheets("NP_EffPlan").Select
                                    Application.Goto Reference:="R1C2"
                                Else
                                    If (ActiveCell = "Solids Only NP") Then
                                        Application.Run ("HideAnalysisInfo")
                                        Application.Run ("UnHideNP_SolidsPlan")
                                        Sheets("NP_SolidsPlan").Select
                                        Application.Goto Reference:="R1C2"
                                    Else
                                        If (ActiveCell = "Both Effluent and Solids NP") Then
                                            Application.Run ("HideAnalysisInfo")
                                            Application.Run ("UnHideNP_BothPlan")
                                            Sheets("NP_BothPlan").Select
                                            Application.Goto Reference:="R1C2"
                                        End If
                                    End If
                                End If
                            End If
                        End If
                    End If
                End If
            End If
        End If
    End If
    Application.Run ("ProtectMyWorkbook")
End Sub
