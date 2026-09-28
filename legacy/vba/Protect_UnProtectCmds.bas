Attribute VB_Name = "Protect_UnProtectCmds"
Sub UnProtectMyWorkbook()
' UnProtectMyWorkbook Macro
' Macro recorded 6/21/2005 by jim.childers
    ActiveWorkbook.Unprotect "caycee123"
End Sub
Sub ProtectMyWorkbook()
' ProtectMyWorkbook Macro
' Macro recorded 6/21/2005 by Jim
    ActiveWorkbook.Protect "caycee123", Structure:=True, Windows:=False
End Sub
Sub ProtectEast_PI()
' ProtectEast_PI Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("East_PI")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectEntries()
' ProtectEntries Macro
' Macro recorded 08/11/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Entries")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectWest_PI()
' ProtectWest_PI Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("West_PI")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectEI_Dates()
' ProtectEI_Dates Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EI_Dates")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectCover()
' ProtectCover Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Cover")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectS()
' ProtectS Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("S")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectBirds()
' ProtectBirds Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Birds")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectTables()
' ProtectTables Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Tables")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectChickenPlan()
' ProtectChickenPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("ChickenPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectPI_Report()
' ProtectPI_Report Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("PI_Report")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectAdjEff()
' ProtectAdjEff Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AdjEff")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectAdjSolids()
' ProtectAdjSolids Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AdjSolids")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectAWC()
' ProtectAWC Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AWC")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectCIS()
' ProtectCIS Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("CIS")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectAFOInfo()
' ProtectAFOInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AFOInfo")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectBioInfo()
' ProtectBioInfo Macro
' Macro recorded 08/17/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BioInfo")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectAnalysisInfo()
' ProtectAnalysisInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AnalysisInfo")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectBirdInfo()
' ProtectBirdInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BirdInfo")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectGeneral()
' ProtectGeneral Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("General")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectBuffers()
' ProtectBuffers Macro
' Macro Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Buffers")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectLitterInfo()
' ProtectLitterInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("LitterInfo")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectInstructions()
' ProtectInstructions Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Instructions")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectWelcome()
' ProtectWelcome Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Welcome")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectWetDryPlan()
' ProtectWetDryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WetDryPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectWetPlan()
' ProtectWetPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WetPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectBiosolidPlan()
' ProtectBiosolidPlan Macro
' Macro recorded 08/17/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BiosolidPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectActualAppl()
' ProtectActualAppl Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("ActualAppl")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectManure()
' ProtectManure Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Manure")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectDryPlan()
' ProtectDryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("DryPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectNP_SolidsPlan()
' ProtectNP_SolidsPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_SolidsPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectNP_EffPlan()
' ProtectNP_EffPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_EffPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectNP_CkPlan()
' ProtectNP_CkPlan Macro
' Macro recorded 08/31/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_CkPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectNP_BothPlan()
' ProtectNP_BothPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_BothPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectEggPlan()
' ProtectEggPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EggPlan")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectEastTX()
' ProtectEastTX Macro
' MMacro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EastTX")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectWestTX()
' ProtectWestTX Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WestTX")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub ProtectRunoff()
' ProtectRunoff Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Runoff")
    mySheet.Select
    mySheet.Protect "caycee123", True, True, True
End Sub
Sub UnProtectManure()
' UnprotectManure Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Manure")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectBiosolidPlan()
' UnprotectBiosolidPlan Macro
' Macro recorded 08/17/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BiosolidPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectDryPlan()
' UnprotectDryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("DryPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectEastTX()
' UnprotectEastTXMacro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EastTX")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectWestTX()
' UnprotectWestTX Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WestTX")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectRunoff()
' UnprotectRunoff Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Runoff")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectWetDryPlan()
' UnprotectWetDryPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WetDryPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectWetPlan()
' UnprotectWetPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("WetPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectInstructions()
' UnprotectInstructions Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Instructions")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectIntro()
' UnprotectIntro Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Intro")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectGeneral()
' UnprotectGeneral Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("General")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectBuffers()
' UnprotectBuffers Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Buffers")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectEntries()
' UnprotectEntries Macro
' Macro recorded 08/11/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Entries")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectLitterInfo()
' UnprotectLitterInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("LitterInfo")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectBioInfo()
' UnprotectBioInfo Macro
' Macro recorded 08/17/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BioInfo")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectBirdInfo()
' UnprotectBirdInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("BirdInfo")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectAnalysisInfo()
' UnprotectAnalysisInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AnalysisInfo")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectAFOInfo()
' UnprotectAFOInfo Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AFOInfo")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectCIS()
' UnprotectCIS Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("CIS")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectAWC()
' UnprotectAWC Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AWC")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectAdjSolids()
' UnprotectAdjSolids Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AdjSolids")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectAdjEff()
' UnprotectAdjEff Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("AdjEff")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectPI_Report()
' UnprotectPI_Report Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("PI_Report")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectActualAppl()
' UnprotectActualAppl Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("ActualAppl")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectChickenPlan()
' UnprotectChickenPlan Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("ChickenPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectNP_SolidsPlan()
' UnprotectNP_SolidsPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_SolidsPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectNP_EffPlan()
' UnprotectNP_EffPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_EffPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectNP_BothPlan()
' UnprotectNP_BothPlan Macro
' Macro recorded 08/30/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_BothPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectNP_CkPlan()
' UnprotectNP_CkPlan Macro
' Macro recorded 08/31/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("NP_CkPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectEggPlan()
' UnprotectEggPlan Macro
' Macro recorded 08/29/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EggPlan")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectTables()
' UnprotectTables Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Tables")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectCover()
' UnprotectCover Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Cover")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectS()
' UnprotectS Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("S")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectBirds()
' UnprotectBirds Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("Birds")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectEast_PI()
' UnprotectEast_PI Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("East_PI")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectWest_PI()
' UnprotectWest_PI Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("West_PI")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub
Sub UnProtectEI_Dates()
' UnprotectEI_Dates Macro
' Macro recorded 06/13/05 by jim.childers
    Dim mySheet As Worksheet
    Set mySheet = Worksheets("EI_Dates")
    mySheet.Select
    mySheet.Unprotect "caycee123"
End Sub

